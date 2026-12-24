"""Shared Blender helpers: materials from the game's palette, a small mesh builder, camera, light, render."""
import bpy,math,json,os,random
from mathutils import Matrix,Vector
HERE=os.path.dirname(os.path.abspath(__file__)); PAL=json.load(open(os.path.join(HERE,"palette.json")))
rad=math.radians; V=Vector; TAU=math.tau
METAL={"Steel":.85,"Bronze":.85,"Gold":1,"Iron":.7,"Chrome":1,"Brass":.95,"Starmetal":.8}
GLOW={"Glow":2.5,"Fire":3,"Rune":2.5,"Aether":2.2,"Ray":3,"Neon":3,"Plasma":3,"Mana":2.2,"Arcane":1.6,"Solar":1.6,"Prism":1,"Void":.6,"Rift":1.6,"Chrono":1.4}
ROUGH={"Steel":.28,"Bronze":.32,"Gold":.25,"Chrome":.12,"Brass":.28,"Iron":.45,"Starmetal":.25,"Pearl":.3,"Marble":.4,"Synth":.35}
_mats={}
def srgb(h): return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/3294 for i in(0,2,4))
def mat(name):
    """'Steel' = the ramp's main tone; 'Steel1' darker, 'Steel3' light; '#rrggbb' any colour; suffix '!' glows, '~' is glass."""
    if name in _mats: return _mats[name]
    n=name.rstrip("!~"); glow=name.endswith("!"); glass=name.endswith("~"); base=n.rstrip("0123456789"); em=0; me=0; ro=.72
    if n[0]=="#": hx=n[1:]
    else:
        r=PAL.get(base) or PAL["Cloth"]; i=int(n[len(base):]) if n!=base else 2; hx=r[min(i,len(r)-1)]; me=METAL.get(base,0); ro=ROUGH.get(base,.72)
        if me and i==2: hx=r[min(len(r)-1,2)]
    if glow: em=GLOW.get(base,2.2)
    m=bpy.data.materials.new(name); m.use_nodes=True; b=next(x for x in m.node_tree.nodes if x.type=="BSDF_PRINCIPLED"); c=srgb(hx)+(1,)
    b.inputs["Base Color"].default_value=c; b.inputs["Metallic"].default_value=me; b.inputs["Roughness"].default_value=.06 if glass else ro
    if em: b.inputs["Emission Color"].default_value=c; b.inputs["Emission Strength"].default_value=em
    if glass: b.inputs["Coat Weight"].default_value=1
    if n=="Ink": b.inputs["Roughness"].default_value=.34
    _mats[name]=m; return m
PAL["Ink"]=["0c0a12","120f1a","17131f","2a2438"]; PAL["Blood"]=["3a0a10","5e1218","8a1c22","b4342f"]

def basis(z,x=(1,0,0)):
    """Rotation whose Z axis is z and X axis leans to x."""
    z=V(z).normalized(); x=V(x); x=x-z*x.dot(z)
    if x.length<1e-5: x=V((0,1,0)) if abs(z.y)<.9 else V((1,0,0)); x=x-z*x.dot(z)
    x.normalize(); y=z.cross(x); return Matrix((x,y,z)).transposed()
class Part:
    """Collects geometry in one local space, then becomes a single object."""
    def __init__(s,name): s.name=name; s.v=[]; s.f=[]; s.m=[]; s.sm=[]; s.mats=[]; s.T=Matrix(); s.stack=[]
    def push(s,m): s.stack.append(s.T); s.T=s.T@m
    def pop(s): s.T=s.stack.pop()
    def add(s,vs,fs,mt,smooth=False):
        k=len(s.v); s.v+=[tuple(s.T@V(p)) for p in vs]
        if mt not in s.mats: s.mats.append(mt)
        i=s.mats.index(mt); s.f+=[tuple(a+k for a in f) for f in fs]; s.m+=[i]*len(fs)
        s.sm+=(smooth if isinstance(smooth,list) else [smooth]*len(fs))
    def tube(s,rings,mt,n,caps=True,smooth=True):
        """rings: list of n-point loops."""
        vs=[p for r in rings for p in r]; k=len(rings); fs=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k-1) for i in range(n)]; sm=[smooth]*len(fs)
        if caps: fs+=[tuple(range(n))[::-1],tuple(range((k-1)*n,k*n))]; sm+=[False,False]
        s.add(vs,fs,mt,sm)
    def rod(s,a,b,r,mt,r2=None,n=10):
        a,b=V(a),V(b); q=basis(b-a); r2=r if r2 is None else r2
        s.tube([[p+q@V((rr*math.cos(i/n*TAU),rr*math.sin(i/n*TAU),0)) for i in range(n)] for p,rr in((a,r),(b,max(r2,.0008)))],mt,n,True,n>4)
    def path(s,ps,r,mt,r2=None,n=8):
        r2=r if r2 is None else r2; ps=[V(p) for p in ps]; k=len(ps); rs=[]
        for i,p in enumerate(ps):
            d=ps[min(i+1,k-1)]-ps[max(i-1,0)]; q=basis(d,(0,0,1) if abs(d.normalized().z)<.9 else (1,0,0)); rr=r+(r2-r)*i/(k-1); rs.append([p+q@V((rr*math.cos(j/n*TAU),rr*math.sin(j/n*TAU),0)) for j in range(n)])
        s.tube(rs,mt,n)
    def lathe(s,prof,mt,c=(0,0,0),sq=(1,1),n=24,smooth=True,caps=True,wave=None):
        """prof: [(radius,z)...] turned round Z. wave(angle,j)->(dr,dz) for cloth."""
        rs=[]
        for j,(r,z) in enumerate(prof):
            l=[]
            for i in range(n):
                a=i/n*TAU; dr,dz=wave(a,j) if wave else(0,0); l.append((c[0]+(r+dr)*math.cos(a)*sq[0],c[1]+(r+dr)*math.sin(a)*sq[1],c[2]+z+dz))
            rs.append(l)
        s.tube(rs,mt,n,caps,smooth)
    def ball(s,c,r,mt,n=16,cut=None):
        """r number or (x,y,z). cut=(lo,hi) keeps a band of latitude, -1..1."""
        rx,ry,rz=(r,r,r) if not isinstance(r,tuple) else r; lo,hi=cut or(-1,1); a0,a1=math.asin(lo),math.asin(hi); m=max(4,n//2)
        s.tube([[(c[0]+rx*math.cos(t)*math.cos(i/n*TAU)+0,c[1]+ry*math.cos(t)*math.sin(i/n*TAU),c[2]+rz*math.sin(t)) for i in range(n)] for t in[a0+(a1-a0)*j/m for j in range(m+1)]],mt,n)
    def box(s,c,d,mt,ch=None,rot=None):
        """Chamfered box centred at c, size d."""
        w,h,l=(x/2 for x in d); e=min(d)*.14 if ch is None else ch; e=min(e,min(d)*.45); M=Matrix.Translation(c)@(rot or Matrix())
        s.push(M); loop=lambda x,y:[(x,-y+e),(x,y-e),(x-e,y),(-x+e,y),(-x,y-e),(-x,-y+e),(-x+e,-y),(x-e,-y)]
        s.tube([[(px,py,z) for px,py in loop(w-i,h-i)] for z,i in((-l,e),(-l+e,0),(l-e,0),(l,e))],mt,8,True,False); s.pop()
    def slab(s,pts,o,ax,ay,th,mt):
        o,ax,ay=V(o),V(ax).normalized(),V(ay).normalized(); n=ax.cross(ay)*th; k=len(pts); v=[o+ax*x+ay*y-n/2 for x,y in pts]; s.add(v+[p+n for p in v],[tuple(range(k))[::-1],tuple(range(k,2*k))]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)],mt)
    def ring(s,c,R,r,mt,nrm=(0,0,1),sq=(1,1),n=28,arc=None,m=8):
        q=basis(nrm); a0,a1=arc or(0,TAU); closed=arc is None; k=n if closed else n+1; vs=[]
        for i in range(k):
            a=a0+(a1-a0)*i/n
            for j in range(m): t=j/m*TAU; vs.append(V(c)+q@V(((R+r*math.cos(t))*math.cos(a)*sq[0],(R+r*math.cos(t))*math.sin(a)*sq[1],r*math.sin(t))))
        s.add(vs,[(i*m+j,((i+1)%k)*m+j,((i+1)%k)*m+(j+1)%m,i*m+(j+1)%m) for i in range(n) for j in range(m)],mt,True)
    def star(s,c,R,r,ax,ay,th,mt,k=5): s.slab([((R if i%2==0 else r)*math.sin(i*math.pi/k),(R if i%2==0 else r)*math.cos(i*math.pi/k)) for i in range(2*k)],c,ax,ay,th,mt)
    def tufts(s,pts,l,r,mts,seed=1,out=.5):
        rg=random.Random(seed)
        for p,d in pts: s.rod(p,V(p)+V(d)*l*rg.uniform(.7,1.2),r,rg.choice(mts),.001,n=4)
    def build(s):
        if not s.v: return None
        me=bpy.data.meshes.new(s.name); me.from_pydata(s.v,[],s.f); 
        for m in s.mats: me.materials.append(mat(m))
        me.polygons.foreach_set("material_index",s.m); me.polygons.foreach_set("use_smooth",s.sm); me.update(); me.validate()
        o=bpy.data.objects.new(s.name,me); bpy.context.scene.collection.objects.link(o); return o

AZ,EL=rad(11),rad(50)
RT=V((math.cos(AZ),math.sin(AZ),0)); DV=V((math.cos(EL)*math.sin(AZ),-math.cos(EL)*math.cos(AZ),math.sin(EL))); UP=DV.cross(RT).normalized()
def setup(samples=48,units=True,turn=False):
    bpy.ops.wm.read_factory_settings(use_empty=True); _mats.clear(); sc=bpy.context.scene; r=sc.render; r.engine="CYCLES"; c=sc.cycles
    c.samples=samples; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.max_bounces=4; c.use_denoising=True; c.denoising_use_gpu=True; r.use_persistent_data=True
    p=bpy.context.preferences.addons["cycles"].preferences
    try:
        p.compute_device_type="OPTIX"; p.get_devices(); on=False
        for d in p.devices: d.use=d.type=="OPTIX"; on|=d.use
        if on: c.device="GPU"
    except Exception as e: print("no gpu",e)
    r.film_transparent=True; sc.view_settings.view_transform="Standard"; r.image_settings.file_format="PNG"; r.image_settings.color_mode="RGBA"; r.resolution_percentage=100
    w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; b=next(n for n in w.node_tree.nodes if n.type=="BACKGROUND"); b.inputs[0].default_value=(.62,.74,1,1); b.inputs[1].default_value=.8
    def sun(e,d,col,shadow,ang=.12):
        l=bpy.data.lights.new("s","SUN"); l.energy=e; l.angle=ang; l.color=col; l.use_shadow=shadow; o=bpy.data.objects.new("s",l); sc.collection.objects.link(o); o.rotation_euler=V(d).to_track_quat("-Z","Y").to_euler()
    if turn:   # every direction rendered for itself: the game's own sun, over the left shoulder, and a soft fill
        q=Matrix.Rotation(AZ,3,"Z"); sun(3.0,q@V((.55,.42,-1.2)),(1,.95,.84),True); sun(.9,q@V((-.5,.6,-.7)),(.8,.9,1),False)
    elif units:   # sprites get mirrored, so the shadow falls straight back and only a shadowless light comes from the side
        q=Matrix.Rotation(AZ,3,"Z"); sun(2.3,q@V((0,.42,-1.2)),(1,.95,.84),True); sun(1.5,q@V((.9,.35,-.8)),(1,.93,.82),False)
    else: sun(3.5,(.55,.42,-1.2),(1,.94,.82),True)
    cam=bpy.data.cameras.new("c"); cam.type="ORTHO"; co=bpy.data.objects.new("c",cam); sc.collection.objects.link(co); co.rotation_euler=DV.to_track_quat("Z","Y").to_euler(); q=Matrix((RT,UP,DV)).transposed(); co.rotation_euler=q.to_euler(); sc.camera=co; return sc
def catcher(size=300):
    me=bpy.data.meshes.new("g"); me.from_pydata([(-size,-size,0),(size,-size,0),(size,size,0),(-size,size,0)],[],[(0,1,2,3)]); me.materials.append(mat("#ffffff")); o=bpy.data.objects.new("ground",me); bpy.context.scene.collection.objects.link(o); o.is_shadow_catcher=True; return o
def frame(w,h,px,ax,ay):
    """Camera window w x h model units at px pixels a unit; the origin (feet) sits ax,ay units from the lower left."""
    sc=bpy.context.scene; r=sc.render; r.resolution_x=round(w*px); r.resolution_y=round(h*px); co=sc.camera; co.data.ortho_scale=max(w,h); co.data.clip_end=200; co.location=RT*(w/2-ax)+UP*(h/2-ay)+DV*60
def bake(o,M):
    """Puts a matrix into the mesh itself; Blender objects lose any slant (shear) in theirs."""
    if o: o.data.transform(M); o.data.update(); o.matrix_world=Matrix()
    return o
class Grid:
    """Renders many frames in one image: each snap() leaves a copy of the scene in its own cell. finish() writes the sheets and grid.json."""
    def __init__(s,out,w,h,px,ax,ay,n,maxmp=7,pad=.12):
        s.out=out; s.w,s.h=w*(1+pad*0),h; s.px=px; s.ax,s.ay=ax,ay; s.cw,s.ch=round(w*px),round(h*px); per=max(1,int(maxmp*1e6/(s.cw*s.ch))); s.per=min(per,n); s.cols=max(1,min(s.per,round(math.sqrt(s.per*s.ch/s.cw)+.49))); s.rows=math.ceil(s.per/s.cols); s.per=s.cols*s.rows; s.items=[]; s.names=[]; s.page=0; s.cells={}; s.flat=(0,.24); os.makedirs(out,exist_ok=True)
    def snap(s,name):
        i=len(s.names); c,r=i%s.cols,i//s.cols; back=V((-math.sin(AZ),math.cos(AZ),0)); off=Matrix.Translation(RT*(c*s.cw/s.px)-back*(r*s.ch/s.px/math.sin(EL)))
        sc=bpy.context.scene; bpy.context.view_layer.update()
        for o in list(sc.collection.objects):
            if o.type=="MESH" and not o.hide_render and not o.is_shadow_catcher and not o.get("cell"):
                k=o.copy(); k["cell"]=1; k["back"]=r*s.ch/s.px/math.sin(EL); k.matrix_world=off@o.matrix_world; s.items.append(k)   # (joins the scene only when the page is drawn: a crowded scene is slow to change)
        s.cells[name]=(s.page,c*s.cw,r*s.ch); s.names.append(name)
        if len(s.names)==s.per: s.flush()
    def flush(s):
        if not s.names: return
        sc=bpy.context.scene; hid=[]; used={o.data for o in s.items}; [sc.collection.objects.link(o) for o in s.items]
        for o in sc.collection.objects:
            if o.type=="MESH" and not o.hide_render and not o.is_shadow_catcher and not o.get("cell"): o.hide_render=True; hid.append(o)
        rows=math.ceil(len(s.names)/s.cols); W,H=s.cols*s.cw,rows*s.ch; r=sc.render; r.resolution_x,r.resolution_y=W,H; co=sc.camera; co.data.ortho_scale=max(W,H)/s.px; co.data.clip_end=2000; co.location=RT*(W/s.px/2-s.ax)+UP*(s.ch/s.px-s.ay-H/s.px/2)+DV*400; r.filepath=os.path.join(s.out,f"grid{s.page}.png"); r.image_settings.compression=5; bpy.ops.render.render(write_still=True)
        if getattr(s,"depth",None): s.depth(s,r)
        if s.flat is not None:
            # shadows: the same shapes pressed flat on the ground, away from the camera; only their alpha is used
            fx,fy=s.flat if s.flat else (0,.24); F=Matrix(((1,0,math.cos(AZ)*fx-math.sin(AZ)*fy,0),(0,1,math.sin(AZ)*fx+math.cos(AZ)*fy,0),(0,0,.0005,0),(0,0,0,1))); c=sc.cycles; keep=(c.samples,c.use_denoising)
            for o in s.items:
                if not o.visible_shadow: o.hide_render=True
                else: me=o.data.copy(); me.transform(F@o.matrix_world); o.data=me; o.matrix_world=Matrix()   # baked: objects cannot hold a slant
            c.samples=8; c.use_denoising=False; r.filepath=os.path.join(s.out,f"shade{s.page}.png"); bpy.ops.render.render(write_still=True); c.samples,c.use_denoising=keep
        for o in hid: o.hide_render=False
        used|={o.data for o in s.items}
        bpy.data.batch_remove(s.items); bpy.data.batch_remove([m for m in used if m.users==0])
        s.items=[]; s.names=[]; s.page+=1
    def finish(s,**extra): s.flush(); json.dump(dict(cw=s.cw,ch=s.ch,px=s.ax*s.px,py=s.ay*s.px,cells=s.cells,**extra),open(os.path.join(s.out,"grid.json"),"w"))
