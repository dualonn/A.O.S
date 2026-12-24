"""Builds a stickman in his kit from a unit's data (units.json) and poses him."""
from core import *
import gear,poses
W_PER_M=.6           # world tiles per model unit: a man is about 0.8 tiles tall
PPT=128              # pixels per tile
HIPZ,SHZ=.68,1.12; UL,LL=.255,.235; TL,SL=.325,.325
LEAN=Matrix.Rotation(-rad(20),4,RT)@Matrix.Rotation(AZ-rad(38),4,"Z")
def special(name,build):
    if name in _sp and _sp[name].name in bpy.data.materials: return _sp[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; build(m.node_tree); _sp[name]=m; return m
_sp={}
def halo(col,strength=1.6):
    """Soft light that fades out at its rim."""
    def b(nt):
        nt.nodes.clear(); o=nt.nodes.new("ShaderNodeOutputMaterial"); mx=nt.nodes.new("ShaderNodeMixShader"); e=nt.nodes.new("ShaderNodeEmission"); t=nt.nodes.new("ShaderNodeBsdfTransparent"); l=nt.nodes.new("ShaderNodeLayerWeight"); p=nt.nodes.new("ShaderNodeMath"); p.operation="POWER"; p.inputs[1].default_value=2.2; s=nt.nodes.new("ShaderNodeMath"); s.operation="SUBTRACT"; s.inputs[0].default_value=1; l.inputs[0].default_value=.5
        hx=col[1:] if col[0]=="#" else (PAL.get(col) or PAL["Glow"])[2]; e.inputs[0].default_value=srgb(hx)+(1,); e.inputs[1].default_value=strength
        nt.links.new(l.outputs["Facing"],s.inputs[1]); nt.links.new(s.outputs[0],p.inputs[0]); k=nt.nodes.new("ShaderNodeMath"); k.operation="MULTIPLY"; k.inputs[1].default_value=.55; nt.links.new(p.outputs[0],k.inputs[0]); nt.links.new(k.outputs[0],mx.inputs[0]); nt.links.new(t.outputs[0],mx.inputs[1]); nt.links.new(e.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0])
    return special("halo"+col,b)
def glassmat():
    def b(nt): n=next(x for x in nt.nodes if x.type=="BSDF_PRINCIPLED"); n.inputs["Base Color"].default_value=(.75,.92,1,1); n.inputs["Alpha"].default_value=.2; n.inputs["Roughness"].default_value=.05
    return special("bubble",b)
def trailmat(col):
    def b(nt):
        nt.nodes.clear(); o=nt.nodes.new("ShaderNodeOutputMaterial"); mx=nt.nodes.new("ShaderNodeMixShader"); e=nt.nodes.new("ShaderNodeEmission"); t=nt.nodes.new("ShaderNodeBsdfTransparent"); a=nt.nodes.new("ShaderNodeAttribute"); a.attribute_name="fade"
        hx=col[1:] if col[0]=="#" else PAL[col][2]; e.inputs[0].default_value=srgb(hx)+(1,); e.inputs[1].default_value=1.5; nt.links.new(a.outputs["Fac"],mx.inputs[0]); nt.links.new(t.outputs[0],mx.inputs[1]); nt.links.new(e.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0])
    return special("trail"+col,b)
def frame_m(a,b,front):
    m=basis(V(b)-V(a),front).to_4x4(); m.translation=V(a); return m
def reach(a,t,l1,l2,pole):
    """Where the joint goes when a limb from a reaches for t; also the reachable end."""
    a,t=V(a),V(t); d=t-a; n=min(d.length,(l1+l2)*.999); d=d.normalized() if d.length>1e-6 else V((0,0,-1)); t=a+d*n; c=(l1*l1+n*n-l2*l2)/(2*max(n,1e-4)); h=math.sqrt(max(0,l1*l1-c*c)); p=V(pole); p=p-d*p.dot(d); p=p.normalized() if p.length>1e-5 else V((0,0,1)); return a+d*c+p*h,t
def about(p,deg,ax="Y"): p=V(p); return Matrix.Translation(p)@Matrix.Rotation(rad(deg),4,ax)@Matrix.Translation(-p)
class Figure:
    def __init__(s,st,scale=None,root=None):
        s.st=dict(st); d=s.st; d["skinmat"]=(d["skin"]+"2" if d.get("skin") in("Bone",) else d["skin"]) if d.get("skin") else "Ink"
        d["cls_bayonet"]=d["weapon"] in("Musket",) or d["head"] in("Shako",); s.size=scale or d["scale"]; s.style=poses.STYLE.get(d["weapon"],"cast"); s.style="claw" if d["weapon"]=="None" and not d["medic"] and not d["body"] in("Robe","Spellweave") else s.style; s.shield=d["shield"]!="None"; s.root=root or Matrix(); s.tmp=[]; s.P={}
        ink=d["skinmat"]; b=Part("body"); s.fit=gear.body(b,d["body"],d); f=s.fit; big=f.get("big"); r=.075 if big else .043; s.r=r
        b.rod((0,0,.67),(.005,0,1.2),.058,ink); b.ball((0,0,.67),.065,ink,12); s.add("body",b)
        h=Part("head"); gear.head(h,d["head"],d); h.push(Matrix.Translation((0,0,-.2))); h.rod((0,0,0),(0,0,.1),.05,ink); h.pop(); s.add("head",h)
        if d.get("glass"): x,y,z,q=d["glass"]; g=Part("glass"); g.ball((x,y,z),q,"#ffffff",24); o=g.build(); o.data.materials[0]=glassmat(); o.visible_shadow=False; s.P["glass"]=o
        for q in(1,-1):
            u=Part("au"); u.rod((0,0,0),(0,0,UL),r,ink); u.ball((0,0,0),r*1.12,ink,10); u.ball((0,0,UL),r,ink,10)
            if f["sleeve"]: u.lathe([(r*1.3,-.02),(r*1.62,.03),(r*1.5,.13),(r*1.62,.165),(r*1.1,.165)],f["sleeve"],n=16)
            if f.get("armband") and q==-1: u.lathe([(r*1.68,.05),(r*1.68,.11)],"#ffffff",n=16)
            if big: u.box((0,0,.12),(.17,.17,.2),f["sleeve"],.04)
            s.add(f"armU{q}",u); l=Part("al"); l.rod((0,0,0),(0,0,LL),r*.96,ink); l.ball((0,0,LL),.056 if not big else .1,"Leather" if f["fore"] in("Steel","Iron3") else ink,12)
            if f["fore"]:
                if f.get("wide"): l.lathe([(r*1.2,.02),(r*1.5,.08),(r*2.3,.2),(r*1.7,.195)],f["fore"],n=16)
                elif big: l.box((0,0,.12),(.17,.18,.2),f["fore"],.045)
                else: l.lathe([(r*1.25,.07),(r*1.5,.09),(r*1.35,.18),(r*1.5,.2),(r*1.1,.2)],f["fore"],n=16)
            s.add(f"armL{q}",l)
            u=Part("lu"); u.rod((0,0,0),(0,0,TL),r*1.02,ink); u.ball((0,0,TL),r*1.03,ink,10)
            if f["thigh"]: u.lathe([(r*1.8,-.02),(r*1.75,.12),(r*1.5,.27),(r*1.2,.3)],f["thigh"],n=16)
            s.add(f"legU{q}",u); l=Part("ll"); l.rod((0,0,0),(0,0,SL),r,ink)
            if f["shin"]:
                m=f["shin"]; l.lathe([(r*1.2,.1),(r*1.55,.115),(r*1.38,.27),(r*1.5,.3),(r*1.1,.31)],m,n=16)
                if m in("Steel","Bronze","Brass","Chrome") or m in("Pearl","Astral","Void","Phase","Cosmic","Moonstone","Chrono","Hive","Synth"): l.ball((r*.7,0,.03),(r*1.25,r*1.35,r*1.35),m,12)
                if big: l.box((0,0,.17),(.19,.19,.26),m,.05)
            s.add(f"legL{q}",l); t=Part("ft"); fm=f["foot"] or ink; k=1.5 if big else 1
            t.ball((.045,0,-.012),(.105*k,.058*k,.048),fm,14,(-.75,1)); t.ball((0,0,.015),.055*k,fm,10); s.add(f"foot{q}",t)
        w=Part("weapon"); gear.weapon(w,d["weapon"],d); s.top=w.top; s.glowc=w.glowc; s.add("weapon",w)
        if s.shield: z=Part("shield"); gear.shield(z,d["shield"],d); s.add("shield",z)
        s.gun=s.style in("gun","pistol")
    def add(s,k,p):
        o=p.build(); 
        if o: s.P[k]=o
    def t(s,part,M=None,mat_=None,shadow=True):
        o=part.build()
        if o:
            o.matrix_world=M or Matrix(); s.tmp.append(o); o.visible_shadow=shadow
            if mat_: o.data.materials.clear(); o.data.materials.append(mat_)
        return o
    def clear(s):
        for o in s.tmp:
            me=o.data; bpy.data.objects.remove(o)
            if me.users==0: bpy.data.meshes.remove(me)
        s.tmp=[]
    def solve(s,p):
        """Joint positions and matrices, in the figure's own space."""
        hx,hz=p["hip"]; H=Matrix.Translation((hx,0,hz)); c=(0,0,HIPZ); T=H@about(c,p["lean"])@about(c,p["twist"],"Z"); f=Matrix.Translation((0,0,p["lift"]))@about((-.2,0,.03),-p["fall"]); m={}
        m["body"]=T; m["head"]=T@Matrix.Translation((.012,0,1.385))@Matrix.Rotation(-rad(p["twist"]*.7),4,"Z")@Matrix.Rotation(rad(p["head"]),4,"Y"); m["glass"]=m["head"]; wa,wy=rad(p["wa"]),rad(p["wy"]); R3=T.to_3x3()
        d=V((math.cos(wa)*math.cos(wy),math.cos(wa)*math.sin(wy),math.sin(wa))); e=V((math.sin(wa),0,-math.cos(wa)))*(-1 if s.gun or s.style=="gun" else 1); SH=V((0,0,SHZ)); hf=SH+V(p["hf"]); hn=SH+V(p["hn"]) if not p["two"] else hf+d*p["two"]+V((0,-.02,0)); y=.165 if s.fit.get("body")!="x" else .2
        for q,h in((1,hf),(-1,hn)):
            a=T@V((0,y*q,SHZ)); el,h2=reach(a,T@h,UL,LL,R3@V((-.55,.75*q,-.75))); m[f"armU{q}"]=frame_m(a,el,R3@V((1,0,.3))); m[f"armL{q}"]=frame_m(el,h2,R3@V((1,0,.3))); m[f"hand{q}"]=h2
        m["weapon"]=Matrix.Translation(m["hand1"])@R3.to_4x4()@basis(d,e).to_4x4()@Matrix.Diagonal((*((1.45,1.45,1.0) if s.style=="gun" else (1.4,1.4,1.25) if s.style=="pistol" else (1.2,1.3,1.0)),1)); m["shield"]=Matrix.Translation(m["hand-1"])@R3.to_4x4()@Matrix.Translation((.0,-.055,0))@Matrix.Rotation(rad(24),4,"Z")@Matrix.Rotation(rad(6),4,"X")
        flat=None
        if p["fall"]>65: h=f@m["hand1"]; flat=Matrix.Translation((h.x+.12,h.y+.16,.05))@basis((-.93,.36,.0),(.36,.93,0)).to_4x4()
        for q in(1,-1):
            a=H@V((0,.062*q,HIPZ)); fx,fz,pt=p["feet"][q]; wd=p.get("wide",.085); kn,an=reach(a,V((fx,wd*q,fz)),TL,SL,(1,(.12 if wd<.1 else 1.1)*q,.1)); m[f"legU{q}"]=frame_m(a,kn,(1,0,0)); m[f"legL{q}"]=frame_m(kn,an,(1,0,.0)); m[f"foot{q}"]=Matrix.Translation(an)@Matrix.Rotation(rad(pt),4,"Y"); m[f"knee{q}"]=kn; m[f"ank{q}"]=an
        r={k:f@v for k,v in m.items()}
        if flat: r["weapon"]=flat
        return r,T,f
    def pose(s,p,fx=True,trail=None,phase=0):
        s.clear(); S=Matrix.Scale(s.size,4); W=s.root@LEAN@S; m,T,f=s.solve(p); s.m=m; s.W=W
        for k,o in s.P.items():
            if k in m: o.matrix_world=W@m[k]
            if k=="weapon": o.hide_render=bool(p.get("gone"))
        if s.fit["skirt"] and not p.get("noskirt"): s.skirt(p,m,W,T,f,phase)
        if s.st.get("cape"): s.cape(p,W@f@T,phase)
        if s.st["weapon"]=="Bow": s.bow(p,m,W)
        if fx: s.effects(p,m,W)
        if trail: s.trail(trail,W)
    def skirt(s,p,m,W,T,f,phase):
        mt,hem,trim=s.fit["skirt"]; hem=hem+.07 if .45<hem<.64 else hem; n=36; P=Part("skirt"); inv=f.inverted(); kn=[inv@m[f"knee{q}"] for q in(1,-1)]; an=[inv@m[f"ank{q}"] for q in(1,-1)]; J=7; wide=s.fit.get("wide"); rings=[]; top=T@V((0,0,.79)); seg=p.get("cape",3)
        for j in range(J+1):
            u=j/J; z=.79+(hem-.79)*u; pts=[]
            if z>.36: w=(.68-z)/.32; w=max(0,min(1,w)); leg=[V((0,.05*q,.68)).lerp(k,w) for q,k in((1,kn[0]),(-1,kn[1]))]
            else: w=(.36-z)/.32; leg=[k.lerp(a,min(1,w)) for k,a in zip(kn,an)]
            c=top.lerp(V(((leg[0].x+leg[1].x)/2,0,z+p["hip"][1]*.5)),min(1,u*1.3)); 
            if j==0: c=top
            r=.128+(.085 if wide else .05 if s.fit.get("split") else .034)*u; spread=abs(leg[0].x-leg[1].x)/2*.8
            for i in range(n):
                a=i/n*TAU; fo=1+.05*u*math.sin(a*9+phase*2)+(.03*u*math.sin(a*4-phase*TAU)); x=c.x+(r*fo+spread*.85*u)*math.cos(a)-math.sin(rad(seg))*.12*u*(1 if math.cos(a)<.2 else .3); y=c.y+(r*1.08*fo)*math.sin(a); zz=c.z+(0 if j<J or wide else .018*math.sin(a*11))
                if s.fit.get("split") and u>.35 and math.cos(a)>.8: x-=.06*u
                pts.append((x,y,zz))
            rings.append(pts)
        cut=[a_ if False else tuple(p_+(q_-p_)*.55 for p_,q_ in zip(a_,b_)) for a_,b_ in zip(rings[-2],rings[-1])]; P.tube(rings[:-1]+[cut],mt,n,False); P.tube([cut,rings[-1]],trim or mt,n,False); o=s.t(P,W@f); o.modifiers.new("s","SOLIDIFY").thickness=.018
    def cape(s,p,M,ph):
        mt=s.st["cape"]; n,k=12,12; sw=p["cape"]; vs=[]; rows=[]; x,z=-.15,1.15
        for j in range(k+1):
            q=j/k; a=rad(12+sw*(.35+q)+8*math.sin(ph*TAU-q*4.5)*q); rows.append((x,z)); x-=math.sin(a)*.86/k; z-=math.cos(a)*.86/k
        for j,(x,z) in enumerate(rows):
            q=j/k
            for i in range(n+1): u=i/n*2-1; vs.append((x+.045*q*math.cos(i*1.9)-.03*(1-u*u),u*(.19+.13*q),z))
        P=Part("cape"); P.add(vs,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(k) for i in range(n)],mt,True); P.path([(-.12,-.18,1.16),(.02,-.1,1.17),(.06,0,1.15),(.02,.1,1.17),(-.12,.18,1.16)],.022,"Gold"); o=s.t(P,M); o.modifiers.new("s","SOLIDIFY").thickness=.016
    def bow(s,p,m,W):
        g=m["hand-1"]; h=m["hand1"]; d=p.get("draw",0); aim=p["hn"][2]>-.05; f=s.B(p); fw=f@V((1,-.02,0)) if aim or d else f@V((.75,-.1,-.65)); fw.normalize(); up=(f@V((0,0,1))); up=(up-fw*up.dot(fw)).normalized(); P=Part("bow"); b=.1+.07*d; H=.42-.04*d
        pts=[g+up*(H*t)-fw*(b*t*t*1.5-(.05 if abs(t)>.9 else 0)) for t in[i/6-1 for i in range(13)]]; P.path(pts[:7],.01,"Wood",.021); P.path(pts[6:],.021,"Wood",.01); P.ball(g,.03,"Leather1",8); mid=h if d>.05 else (pts[0]+pts[-1])/2; P.path([pts[0],mid,pts[-1]],.005,"Linen3")
        if d>.05: e=g+fw*.12; P.rod(mid,e,.008,"Wood3"); P.rod(e,e+fw*.09,.022,"Steel3",.002,5); [P.rod(mid+fw*(.02+.02*i),mid+fw*(.05+.02*i)+up*.03*q,.007,s.st["team"]) for i in(0,1) for q in(1,-1)]
        s.t(P,W)
    def B(s,p): return about((-.2,0,.03),-p["fall"]).to_3x3()@Matrix.Rotation(rad(p["lean"]*.3),3,"Y")
    def tip(s,m): return m["weapon"]@V((.02 if s.gun else 0,0,s.top))
    def effects(s,p,m,W):
        fl=p.get("flash",0); gl=p.get("glow",0); col=s.glowc or "Fire"
        if fl and s.st["weapon"]!="Crossbow":
            t=s.tip(m); d=(m["weapon"].to_3x3()@V((0,0,1))).normalized(); P=Part("flash"); q=basis(d); a=.9 if fl>=1 else .5
            for i in range(7): g=i/7*TAU; P.rod(t,t+(d*(.2+.1*(i%2))+q@V((math.cos(g),math.sin(g),0))*.12)*a,.035*a,col+"3!",.002,5)
            P.rod(t,t+d*.42*a,.055*a,col+"!",.003,8); s.t(P,W,shadow=False); H=Part("h"); H.ball(t+d*.12,.26*a,"#ffffff",18); s.t(H,W,halo(col,2),False)
        if gl:
            cs=[s.tip(m)] if s.style=="staff" else [m["hand1"],m["hand-1"]]; c=col if s.style=="staff" else {"Chrono":"Rune","Leaf":"Leaf"}.get(s.st.get("crest"),"Glow" if not s.st["body"] in("TacVest","Jumpsuit","StarPlate") else "Neon")
            for t in cs:
                H=Part("h"); H.ball(t,(.1+.12*gl)*(1 if s.style=="staff" else .62),"#ffffff",18); s.t(H,W,halo(c,1.8),False); P=Part("sp")
                for i in range(int(3+5*gl)): a=i*2.4+gl*3; P.ball(V(t)+V((math.cos(a)*.17*gl,math.sin(a*1.7)*.12*gl,math.sin(a)*.17*gl+.03)),.013+.006*(i%3),c+"3!",6)
                s.t(P,W,shadow=False)
    def trail(s,tr,W):
        f0,f1=tr; n=16; vs=[]; fd=[]
        for i in range(n+1):
            p=poses.attack(s.style,s.shield,f0+(f1-f0)*i/n); m,_,_=s.solve(p)
            for w,fa in((s.top*.55,0),(s.top*1.02,.9)): vs.append(tuple(W@m["weapon"]@V((0,0,w)))); fd.append(fa*(i/n)**1.5*.8)
        me=bpy.data.meshes.new("t"); me.from_pydata(vs,[],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)]); at=me.attributes.new("fade","FLOAT","POINT"); at.data.foreach_set("value",fd); me.materials.append(trailmat(s.glowc or "#e6f4ff")); o=bpy.data.objects.new("t",me); bpy.context.scene.collection.objects.link(o); o.visible_shadow=False; s.tmp.append(o)
    def remove(s):
        s.clear()
        for o in s.P.values():
            me=o.data; bpy.data.objects.remove(o)
            if me.users==0: bpy.data.meshes.remove(me)
        s.P={}
FRAMES=[("Idle",i) for i in range(4)]+[("Walk",i) for i in range(8)]+[("Attack",i) for i in range(poses.N_ATTACK)]+[("Death",i) for i in range(poses.N_DEATH)]
def play(fig,kind,i):
    st,sh=fig.style,fig.shield
    if kind=="Idle": fig.pose(poses.idle(st,sh,i/4),phase=i/4)
    elif kind=="Walk": fig.pose(poses.walk(st,sh,i/8),phase=i/8)
    elif kind=="Attack": fig.pose(poses.attack(st,sh,i),trail=(max(1.6,i-1.5),i) if st in("slash","heavy","claw") and i in(3,4) else None,phase=i/7)
    else: fig.pose(poses.death(st,sh,i),fx=False,phase=i/6)
