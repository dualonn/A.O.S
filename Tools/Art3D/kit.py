"""Building kit. Units are tiles; x runs right 0..W, y runs back 0..D (deeper than the footprint, since depth is seen at an angle), z up.
A K holds the still part (p) and the moving part (a) of one building at one level (lv 1..4) and moment (t 0..1)."""
from core import *
import machines as MC, beasts
Ry=lambda a:Matrix.Rotation(rad(a),4,"Y"); Rz=lambda a:Matrix.Rotation(rad(a),4,"Z"); Rx=lambda a:Matrix.Rotation(rad(a),4,"X"); Tr=lambda x,y,z=0:Matrix.Translation((x,y,z))
# age: wall, base, roof, roof kind, trim, glow, yard, pole flag
AGE={"StoneAge":("hide","Wood","Thatch","thatch","Wood1","Fire","Dirt"),"BronzeAge":("mud","Mud1","Mud3","flat","Wood","Fire","Dirt"),"IronAge":("stone","Stone1","Thatch","thatch","Wood1","Fire","Dirt"),"ClassicalAge":("plaster","Stone3","Tile","tile","Marble","Fire","Sand"),"MedievalAge":("timber","Stone","Coal3","tile","Wood1","Glow","Dirt"),"RenaissanceAge":("plaster","Stone3","Tile","tile","Wood","Glow","Dirt"),"EnlightenmentAge":("brick","Stone3","Coal3","tile","Linen3","Glow","Dirt"),"IndustrialAge":("brick","Stone1","Starmetal1","tin","Iron","Glow","Dirt1"),"ModernAge":("concrete","Stone1","Olive","tin","Iron3","Glow","Stone1"),"ElectricAge":("synth","Stone","#4cc4b8","tin","Chrome","Neon","Sand"),"InformationAge":("glass","Stone1","Stone3","flat","Chrome","Neon","Stone1"),"ArcaneAge":("arcane","Moonstone1","#6a3ab8","tile","Gold","Rune","Stone1"),"AstralAge":("astral","Astral1","#3f63c8","tin","Gold","Neon","Stone1"),"StellarAge":("solar","Marble","Solar","tin","Gold","Solar","Sand"),"InterstellarAge":("phase","Coal","#2b3d5c","tin","Chrome","Phase","Stone1"),"GalacticAge":("void","#1a1230","#47308a","tin","Chrome","#ff6af0","Stone1"),"UniversalAge":("pearl","Marble","Gold","tin","Gold","Prism","Sand")}
WALL=dict(hide="Leather3",mud="#cfa06a",stone="#a39d9c",plaster="#efdcb4",timber="#f0deb0",brick="#b0503a",concrete="#b4b1aa",synth="#eef3f6",glass="#2e4258",arcane="#d6d0e6",astral="#3a57b8",solar="#f6f0e2",phase="#28344e",void="#2a1d4c",pearl="#f7ecd0",cosmic="#2a1d4c",wood="Wood",log="Wood",tin="#8d9aa6",marble="#eeecf2",castle="#8f8a90",sand="#e8c98e",redwood="#94482f")
BITS=dict(mud=("#bb8a54","#dcb27c"),stone=("#bab3b0","#87807f"),brick=("#c66a4a","#8f3c32"),castle=("#a7a1a4","#75707a"),arcane=("#e6e1f2","#b9b2d2"),solar=("#ffffff","#e6d9b8"),concrete=("#c4c1ba","#a29f98"),sand=("#d6b276","#f4dcaa"),pearl=("#fffaf0","#f2cfe0","#cfe8f6"),marble=("#ffffff","#d8d5e2"))
def ramp(m): 
    if m=="Thatch": return ("#cf9a3e","#d9a648","#e2b454","#bd8a32")
    if m[0]=="#":
        c=[int(m[i:i+2],16) for i in(1,3,5)]; f=lambda k:"#"+"".join(f"{max(0,min(255,round(v*k)))  :02x}" for v in c); return (m,f(1.1),f(.9),f(1.03))
    h=PAL[m.rstrip("0123")][min(3 if m[-1]=="3" else 1 if m[-1]=="1" else 2,len(PAL[m.rstrip("0123")])-1)]; return ramp("#"+h)
class K:
    def __init__(s,W,D,age,lv=1,t=0,seed=1,sea=""): s.sea=sea; s.W,s.D=W,D/.766; s.age=age; s.S=AGE[age]; s.lv=lv; s.t=t; s.r=random.Random(seed); s.p=Part("still"); s.a=Part("move"); s.op=None
    @property
    def T(s): return s.S[4]
    @property
    def G(s): return s.S[5]+"!"
    def w(s,d,ph=0): return math.sin((s.t+ph)*TAU*d)
    # ---- ground
    def yard(s,m=None,x0=.04,y0=.03,x1=None,y1=None,seed=3,z=.02,rim=True):
        if s.sea=="shore": x0,y0,x1,y1=.04,.03,None,None
        m=m or s.S[6]; m={"Marble":"#cfc8b8","Pearl":"#ddd0b4"}.get(m,m); x1=s.W-.04 if x1 is None else x1; y1=s.D-.06 if y1 is None else y1; rg=random.Random(seed); cx,cy,a,b=(x0+x1)/2,(y0+y1)/2,(x1-x0)/2,(y1-y0)/2; n=34; q=[]
        for i in range(n): g=i/n*TAU; c,k=math.cos(g),math.sin(g); e=.42; q.append((cx+a*math.copysign(abs(c)**e,c)*rg.uniform(.955,1.0),cy+b*math.copysign(abs(k)**e,k)*rg.uniform(.955,1.0)))
        if rim: c2=ramp(m)[2]; s.p.add([(x,y,z*.5) for x,y in q]+[(cx,cy,z*.5)],[(i,(i+1)%n,n) for i in range(n)],c2)
        s.p.add([(cx+(x-cx)*(1-.05/a*1.0),cy+(y-cy)*(1-.05/b),z) for x,y in q]+[(cx,cy,z)],[(i,(i+1)%n,n) for i in range(n)],m); 
        for _ in range(int(a*b*7)): x,y=rg.uniform(cx-a*.85,cx+a*.85),rg.uniform(cy-b*.85,cy+b*.85); s.p.ball((x,y,z),(rg.uniform(.015,.05),rg.uniform(.015,.04),.012),ramp(m)[rg.choice((1,2))],6)
    def slab(s,x,y,w,d,h,m,z=0,ch=.02): s.p.box((x+w/2,y+d/2,z+h/2),(w,d,h),m,ch)
    def pave(s,x,y,w,d,m="Stone",z=.03,n=.3): 
        s.slab(x,y,w,d,z,ramp(m)[2],0,.005); nx,ny=max(1,round(w/n)),max(1,round(d/n)); 
        for i in range(nx):
            for j in range(ny): s.p.box((x+(i+.5)*w/nx,y+(j+.5)*d/ny,z),(w/nx-.02,d/ny-.02,.02),s.r.choice(ramp(m)[:2]+(ramp(m)[3],)),.004)
    # ---- walls
    def bits(s,x,y,w,d,z,h,m,dens=9,bw=.15,bh=.05):
        if m not in BITS: return
        for _ in range(int(w*h*dens)): s.p.box((s.r.uniform(x+bw/2,x+w-bw/2),y-.004,z+.05+(bh+.02)*s.r.randrange(max(1,int((h-.08)/(bh+.02))))),(bw,.02,bh),s.r.choice(BITS[m]),.004)
        for _ in range(int(d*h*dens*.7)): s.p.box((x+w+.004,s.r.uniform(y+bw/2,y+d-bw/2),z+.05+(bh+.02)*s.r.randrange(max(1,int((h-.08)/(bh+.02))))),(.02,bw,bh),s.r.choice(BITS[m]),.004)
    def walls(s,x,y,w,d,h,m=None,z=0,base=True,trim=True):
        m=m or s.S[0]; c=WALL.get(m,m); P=s.p; T=s.T; g=s.G
        s.slab(x,y,w,d,h,c,z,.015)
        if base and z==0: s.slab(x-.03,y-.03,w+.06,d+.06,.1,s.S[1])
        s.bits(x,y,w,d,z,h,m)
        if m=="timber":
            k=max(2,round(w/.42)); [P.box((x+w*i/k,y-.005,z+h/2),(.055,.04,h),"Wood1",.006) for i in range(k+1)]; [P.box((x+w/2,y-.006,z+q),(w+.05,.045,.055),"Wood1",.006) for q in(.04,h-.03)]; [P.rod((x+w*i/k+.02,y-.012,z+.08),(x+w*(i+1)/k-.02,y-.012,z+h-.08),.018,"Wood1") for i in(0,k-1)]; [P.box((x+w+.005,y+d*i/3,z+h/2),(.04,.055,h),"Wood1",.006) for i in range(4)]
        if m in("wood","log","redwood","tin"):
            n=max(3,int(w/.11)); cc=ramp(c)
            if m=="log": [P.rod((x-.05,y-.01,z+.05+.1*i),(x+w+.05,y-.01,z+.05+.1*i),.052,cc[i%3]) for i in range(int(h/.1))]; [P.rod((x+w+.01,y-.05,z+.05+.1*i),(x+w+.01,y+d,z+.05+.1*i),.052,cc[(i+1)%3]) for i in range(int(h/.1))]
            else: [P.box((x+w*(i+.5)/n,y-.006,z+h/2),(w/n-.014,.025,h-.02),cc[s.r.randrange(4)],.004) for i in range(n)]; n=max(3,int(d/.11)); [P.box((x+w+.006,y+d*(i+.5)/n,z+h/2),(.025,d/n-.014,h-.02),cc[s.r.randrange(4)],.004) for i in range(n)]
        if m=="glass":
            nx,nz,ny=max(2,round(w/.2)),max(2,round(h/.17)),max(2,round(d/.2)); [P.box((x+w*(i+.5)/nx,y-.008,z+h*(j+.5)/nz),(w/nx-.03,.02,h/nz-.03),s.r.choice(("#4f86a8~","#3d6c90~","#6fb4d0~","#8fe0ff!" if s.r.random()<.35 else "#4f86a8~")),.003) for i in range(nx) for j in range(nz)]; [P.box((x+w+.008,y+d*(i+.5)/ny,z+h*(j+.5)/nz),(.02,d/ny-.03,h/nz-.03),s.r.choice(("#3d6c90~","#335a7a~","#4f86a8~")),.003) for i in range(ny) for j in range(nz)]
        if m in("synth","astral","phase","void","solar","pearl") and trim:
            P.box((x+w/2,y-.004,z+h-.05),(w+.02,.03,.05),T,.006); P.box((x+w+.004,y+d/2,z+h-.05),(.03,d+.02,.05),T,.006); P.box((x+w/2,y-.006,z+.15 if z==0 else z+.05),(w*.96,.02,.022),g,.003); P.box((x+w+.006,y+d/2,z+.15 if z==0 else z+.05),(.02,d*.96,.022),g,.003); [P.box((x+w*i/k,y-.004,z+h/2),(.03,.03,h),ramp(c)[1] if m!="solar" else T,.006) for k in[max(1,round(w/.6))] for i in range(k+1)]
        if m=="void": [P.ball((s.r.uniform(x,x+w),y-.004,s.r.uniform(z+.2,z+h-.1)),.011,"#e8dcff!",5) for _ in range(int(w*h*12))]
        if m in("arcane","marble","plaster","concrete","brick","castle") and trim: P.box((x+w/2,y+d/2,z+h-.02),(w+.05,d+.05,.05),{"arcane":"Moonstone3","brick":"Linen3" if s.age=="EnlightenmentAge" else "Stone3"}.get(m,"Marble" if m=="marble" else s.S[1]),.01)
    def win(s,x,y,z,w=.15,h=.2,lit=True,fr=None,side=False,bars=True):
        P=s.p; fr=fr or {"brick":"Linen3","timber":"Wood1","mud":"Wood1","stone":"Wood1","plaster":"Wood1","concrete":"Iron1"}.get(s.S[0],s.T); g=("#ffc94d!" if s.S[0] in("hide","mud","stone","plaster","timber","brick","concrete","arcane") else s.S[5]+"!") if lit else "#5d7290~"; q=(lambda c,d:(c,d)) if not side else (lambda c,d:((c[0],c[1],c[2]),(d[1],d[0],d[2])))
        o=-1 if not side else 1; A=lambda k:(x,y+o*k,z+h/2) if not side else (x+k,y,z+h/2)
        P.box(*q(A(.0),(w+.06,.05,h+.06)),fr,.006); P.box(*q(A(.022),(w,.03,h)),g,.003); bars and P.box(*q(A(.036),(.018,.02,h)),fr,.002); c=A(.03); P.box(*q((c[0],c[1],z-.04),(w+.1,.07,.03)),fr,.005)
    def wins(s,x,y,w,z,n,ww=.15,h=.2,lit=None,**k): [s.win(x+w*(i+.5)/n,y,z,ww,h,(s.r.random()<.7) if lit is None else lit,**k) for i in range(n)]
    def winsd(s,x,y,d,z,n,ww=.15,h=.2,lit=None,**k): [s.win(x,y+d*(i+.5)/n,z,ww,h,(s.r.random()<.6) if lit is None else lit,side=True,**k) for i in range(n)]
    def door(s,x,y,w=.26,h=.42,kind=None,z=0):
        P=s.p; f=s.S[0]; sci=f in("synth","glass","astral","phase","void","solar","pearl"); P.box((x,y,z+(h+.05)/2),(w+.1,.07,h+.05),s.T if sci else {"timber":"Stone3","brick":"Linen3","stone":"Stone3","arcane":"Gold"}.get(f,s.S[1]),.012)
        if kind=="dark": P.box((x,y-.02,z+h/2),(w,.06,h),"#191420",.004)
        elif kind=="fire": P.box((x,y-.02,z+h/2),(w,.06,h),"#1d1722",.004); P.box((x,y-.05,z+h*.3),(w*.8,.03,h*.55),"#ff7a1e!",.01); P.box((x,y-.06,z+h*.2),(w*.45,.03,h*.3),"#ffd84a!",.01)
        elif sci: P.box((x,y-.025,z+h/2),(w,.05,h),ramp(WALL[f])[2] if f!="glass" else "Neon1~",.006); P.box((x,y-.05,z+h/2),(.016,.02,h),s.G,.002); P.box((x,y-.045,z+h+.045),(w,.03,.022),s.G,.003)
        else: P.box((x,y-.025,z+h/2),(w,.05,h),"Wood",.006); [P.box((x+i*w/6,y-.05,z+h/2),(.012,.012,h),"Wood0",.002) for i in(-1,1)]; [P.box((x,y-.052,z+h*q),(w,.012,.022),"Iron",.002) for q in(.2,.75)]; P.ball((x+w*.33,y-.06,z+h*.45),.018,"Gold",8)
    # ---- roofs
    def tiles(s,o,U,S_,mats,row=.1,col=.13,tl=0,tr=0,th=.035,jit=.35):
        """Shingles over a sloping quad: o lower left corner, U along the eave, S_ up the slope; tl/tr = how far the top corners come in."""
        o,U,S_=V(o),V(U),V(S_); L=S_.length; w=U.length; u=U/w; up=S_/L; n=u.cross(up); ny=max(2,round(L/row)); G={}
        for j in range(ny):
            f=j/ny; a0,a1=tl*f*w,w-tr*f*w; k=max(1,round((a1-a0)/col)); cw=(a1-a0)/k
            for i in range(-1,k+1):
                a=max(a0,a0+(i+(j%2)*.5)*cw+.004); b=min(a1,a0+(i+1+(j%2)*.5)*cw-.004)
                if b-a<.02: continue
                vs,fs=G.setdefault(s.r.choice(mats),([],[])); c=len(vs); l0,l1=j*L/ny-.02,(j+1)*L/ny
                for q,l in((0,l0),(0,l1),(1,l0),(1,l1)):
                    for x in(a,b): vs.append(tuple(o+u*x+up*l+n*(q*th*(1 if l==l0 else jit)+s.r.uniform(0,.004))))
                fs+=[(c+4,c+5,c+7,c+6),(c,c+1,c+5,c+4),(c,c+4,c+6,c+2),(c+1,c+3,c+7,c+5)]
        [s.p.add(v,f,c) for c,(v,f) in G.items()]
    def cover(s,o,U,S_,m,kind,tl=0,tr=0):
        c=ramp(m); o_,U_,S__=V(o),V(U),V(S_); n=U_.cross(S__).normalized()*.02; q=[o_,o_+U_,o_+U_*(1-tr)+S__,o_+U_*tl+S__]; s.p.add([v-n for v in q]+[v+n for v in q],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],c[2])
        if kind=="tile": s.tiles(o,U,S_,c,tl=tl,tr=tr)
        elif kind=="thatch":
            s.tiles(o,U,S_,c,row=.17,col=.3,tl=tl,tr=tr,th=.06,jit=.5); L=S__.length
            for _ in range(int(U_.length*L*85)): f=s.r.uniform(0,.86); g=s.r.uniform(tl*f+.02,1-tr*f-.02); a=o_+U_*g+S__*f+n*3.2; s.p.rod(a,a+S__.normalized()*s.r.uniform(.08,.17),.008,s.r.choice(("#b97f2a","#f7d071","#c9923a")),.005,4)
        elif kind=="plank": s.tiles(o,U,S_,c,row=S__.length/2,col=.11,tl=tl,tr=tr,th=.03)
        elif kind=="hide":
            for _ in range(int(U_.length*S__.length*2)): f,g=s.r.uniform(.05,.75),s.r.uniform(.05,.8); a=o_+U_*g+S__*f+n*1.4; s.p.slab([(0,0),(.3,.03),(.26,.24),(.02,.2)],a,U_,S__,.014,s.r.choice(c+("Fur3",)))
        else:
            k=max(2,round(U_.length/.2)); [s.p.rod(o_+U_*max(tl*0+i/k,0)+n*1.3,o_+U_*(tl+(1-tl-tr)*i/k)+S__+n*1.3,.013,c[1],n=5) for i in range(k+1)]
    def gable(s,x,y,w,d,z,h,m=None,kind=None,ov=.12,wall=None,front=False,ridge=None):
        """Ridge along x, or front=True for a gable end facing us (ridge along y)."""
        m=m or s.S[2]; kind=kind or s.S[3]; kind="tile" if kind=="flat" else kind; wc=WALL.get(wall or s.S[0],wall or s.S[0])
        if not front:
            s.p.add([(x,y,z),(x,y+d,z),(x,y+d/2,z+h),(x+w,y,z),(x+w,y+d,z),(x+w,y+d/2,z+h)],[(0,1,2),(5,4,3),(0,2,5,3),(1,4,5,2)],wc); k=ov*h/(d/2); s.cover((x-ov,y-ov,z-k),(w+2*ov,0,0),(0,d/2+ov,h+k),m,kind); s.cover((x+w+ov,y+d+ov,z-k),(-w-2*ov,0,0),(0,-d/2-ov,h+k),m,"none"); s.p.box((x+w/2,y+d/2,z+h+.02),(w+2*ov+.02,.09,.06),ridge or ramp(m)[1],.015)
        else:
            s.p.add([(x,y,z),(x+w,y,z),(x+w/2,y,z+h),(x,y+d,z),(x+w,y+d,z),(x+w/2,y+d,z+h)],[(0,1,2),(5,4,3),(0,2,5,3),(1,4,5,2)],wc); k=ov*h/(w/2); s.cover((x-ov,y+d+ov,z-k),(0,-d-2*ov,0),(w/2+ov,0,h+k),m,kind); s.cover((x+w+ov,y-ov,z-k),(0,d+2*ov,0),(-w/2-ov,0,h+k),m,kind); s.p.box((x+w/2,y+d/2,z+h+.02),(.09,d+2*ov+.02,.06),ridge or ramp(m)[1],.015); [s.p.rod((x-ov*.9 if q<0 else x+w+ov*.9,y-ov-.01,z-k),(x+w/2,y-ov-.01,z+h),.025,"Wood1" if s.S[0] in("hide","mud","stone","timber","plaster","wood") else s.T) for q in(-1,1)]
    def hip(s,x,y,w,d,z,h,m=None,kind=None,ov=.12,top=None):
        m=m or s.S[2]; kind=kind or s.S[3]; kind="tile" if kind=="flat" else kind; x-=ov; y-=ov; w+=2*ov; d+=2*ov; r=min(w,d)/2 if top is None else top; tl=r/w; q=r/d
        s.cover((x,y,z),(w,0,0),(r,r if top is None or 1 else 0,h),m,kind,0,0) if 0 else None
        def face(o,U,back): U=V(U); f=r/U.length; s.cover(o,U,V(back)*r+V((0,0,h)),m,kind,f,f)
        face((x,y,z),(w,0,0),(0,1,0)); face((x+w,y,z),(0,d,0),(-1,0,0)); face((x+w,y+d,z),(-w,0,0),(0,-1,0)); face((x,y+d,z),(0,-d,0),(1,0,0)); c=ramp(m)[1]
        if d<=w: s.p.box((x+w/2,y+d/2,z+h+.01),(max(.1,w-2*r+.06),.08+max(0,d-2*r),.06),c,.015)
        else: s.p.box((x+w/2,y+d/2,z+h+.01),(.08+max(0,w-2*r),d-2*r+.06,.06),c,.015)
        [s.p.rod(a,b,.025,c) for a,b in(((x,y,z+.02),(x+r,y+r,z+h)),((x+w,y,z+.02),(x+w-r,y+r,z+h)),((x+w,y+d,z+.02),(x+w-r,y+d-r,z+h)))]
    def flat(s,x,y,w,d,z,m=None,h=.12,wall=None,crenel=False,t=.09):
        m=m or ramp(s.S[2])[2]; c=wall or WALL.get(s.S[0]); s.slab(x+.02,y+.02,w-.04,d-.04,.03,m,z); [s.slab(*q,h,c,z,.012) for q in((x-.02,y-.02,w+.04,t),(x-.02,y+d-t+.02,w+.04,t),(x-.02,y,t,d),(x+w-t+.02,y,t,d))]
        if crenel: s.crenel(x-.02,y-.02,w+.04,d+.04,z+h,c)
    def crenel(s,x,y,w,d,z,c,s_=.13,h=.13): n=max(2,round(w/.24)); k=max(2,round(d/.24)); [s.p.box((x+.06+(w-.12)*i/n,yy,z+h/2),(s_,.1,h),c,.012) for i in range(n+1) for yy in(y+.05,y+d-.05)]; [s.p.box((xx,y+.06+(d-.12)*i/k,z+h/2),(.1,s_,h),c,.012) for i in range(1,k) for xx in(x+.05,x+w-.05)]
    def saw(s,x,y,w,d,z,n=3,h=.36,m=None,wall=None):
        m=m or s.S[2]; c=WALL.get(wall or s.S[0]); tw=w/n
        for i in range(n): a=x+i*tw; s.p.add([(a,y,z),(a+tw,y,z),(a,y,z+h),(a,y+d,z),(a+tw,y+d,z),(a,y+d,z+h)],[(0,1,2),(5,4,3),(0,2,5,3)],c); s.cover((a-.02,y+d+.04,z+h+.02),(0,-d-.08,0),(tw+.02,0,-h),m,"tin"); s.p.box((a+.01,y+d/2,z+h+.02),(.05,d+.1,.07),s.G if s.S[0]!="brick" else "#ffd36a!",.008); s.p.box((a-.03,y+d/2,z+h*.55),(.02,d*.96,h*.7),"#8fd0e8~",.004)
    def vault(s,x,y,w,d,z,h,m=None,end=None,front=True,ribs=5):
        """Half-barrel roof; the round end faces us."""
        m=m or s.S[2]; n=14; P=s.p; A=[(x+w/2-w/2*math.cos(math.pi*i/n),z+h*math.sin(math.pi*i/n)) for i in range(n+1)]; P.add([(a,yy,b) for yy in(y,y+d) for a,b in A],[(i,i+1,n+2+i,n+1+i)[::-1] for i in range(n)],m,True); P.add([(a,y+.01,b) for a,b in A],[tuple(range(n+1))[::-1]],end or WALL.get(s.S[0])); [P.path([(a,y+d*k/(ribs-1),b+.008) for a,b in A],.02,s.T,n=5) for k in range(ribs)]
    def dome(s,cx,cy,z,r,m=None,h=None,ribs=0,rm=None,drum=0,fin=True,n=28):
        m=m or s.S[2]; h=h or r; 
        if drum: s.cyl(cx,cy,z,r*.98,drum,WALL.get(s.S[0])); s.p.ring((cx,cy,z+drum),r,.03,rm or s.T,n=n); z+=drum
        s.p.ball((cx,cy,z),(r,r,h),m,n,(0,1)); [s.p.path([(cx+math.cos(a)*r*math.cos(b)*1.01,cy+math.sin(a)*r*math.cos(b)*1.01,z+h*math.sin(b)*1.01) for b in[math.pi/2*j/9 for j in range(10)]],.016,rm or s.T,n=5) for a in[i*TAU/ribs+.2 for i in range(ribs)]]
        if fin: s.p.ball((cx,cy,z+h+.05),.05,rm or s.T,10); s.p.rod((cx,cy,z+h),(cx,cy,z+h+.2),.015,rm or s.T,.004)
    def cone(s,cx,cy,z,r,h,m=None,kind=None,n=22):
        m=m or s.S[2]; kind=kind or s.S[3]; c=ramp(m); k=max(3,round(h/.13)) if kind in("tile","flat") else 3 if kind=="thatch" else 1
        for j in range(k): r0,r1=r*(1-j/k),r*(1-(j+1)/k); s.p.lathe([(r0+(.035 if k>1 else 0),z+h*j/k),(r1+.004,z+h*(j+1)/k)],c[j%len(c)],(cx,cy,0),n=n,smooth=kind!="thatch")
        if kind=="thatch":
            for _ in range(int(r*h*130)): a,u=s.r.uniform(0,TAU),s.r.uniform(-.03,.8); q=lambda t:(cx+(r*(1-t)+.03)*math.cos(a),cy+(r*(1-t)+.03)*math.sin(a),z+h*t); s.p.rod(q(u),q(u+.14),.009,s.r.choice(("#b97f2a","#f7d071","#c9923a")),.005,4)
    # ---- solids
    def cyl(s,cx,cy,z,r,h,m,r2=None,bands=0,bm=None,n=26,cap=True): s.p.lathe([(r,z),(r if r2 is None else r2,z+h)],m,(cx,cy,0),n=n); [s.p.ring((cx,cy,z+h*(i+.5)/bands),(r+(r2 if r2 is not None else r))/2*1.0+((r-(r2 if r2 is not None else r))*(.5-(i+.5)/bands)),.02,bm or s.T,n=n) for i in range(bands)]
    def rtower(s,cx,cy,r,h,m=None,top="crenel",roof=None,rh=.5,z=0,win=2):
        m=m or s.S[0]; c=WALL.get(m,m); s.cyl(cx,cy,z,r*1.06,h,c,r); s.cyl(cx,cy,z,r*1.14,.1,s.S[1]) if z==0 else None
        if m in BITS: [s.p.box((cx+math.cos(a)*(r*1.03),cy+math.sin(a)*(r*1.03),q),(.13,.05,.05),s.r.choice(BITS[m]),.006,Rz(math.degrees(a)+90)) for a,q in[(s.r.uniform(math.pi*.95,TAU*1.05),s.r.uniform(z+.12,z+h-.1)) for _ in range(int(r*h*26))]]
        for i in range(win): q=z+h*(i+.75)/(win+.3); a=-1.35 if i%2 else -1.75; s.p.box((cx+math.cos(a)*r*1.02,cy+math.sin(a)*r*1.02,q),(.08,.06,.17),"#ffc94d!" if s.G in("Fire!","Glow!") else s.G,.01,Rz(math.degrees(a)+90))
        if top=="crenel": s.cyl(cx,cy,z+h,r*1.02,.1,c,r*1.16); s.cyl(cx,cy,z+h+.1,r*1.16,.08,c); s.cyl(cx,cy,z+h+.181,r*.98,.004,s.S[1]); n=max(6,round(r*18)); [s.p.box((cx+r*1.08*math.cos(i*TAU/n),cy+r*1.08*math.sin(i*TAU/n),z+h+.24),(.1,.11,.13),c,.012,Rz(math.degrees(i*TAU/n))) for i in range(n)]
        elif top=="cone": s.cyl(cx,cy,z+h,r*1.1,.05,s.S[1]); s.cone(cx,cy,z+h+.04,r*1.32,rh,roof); s.p.ball((cx,cy,z+h+rh+.07),.035,"Gold",8)
        elif top=="dome": s.cyl(cx,cy,z+h,r*1.1,.05,s.T); s.dome(cx,cy,z+h+.04,r*1.03,roof,rh)
    def cols(s,x,y,w,n,h,z=0,r=.045,m="Marble3",ends=True): [ (s.p.rod((x+w*i/(n-1),y,z),(x+w*i/(n-1),y,z+h),r,m,r*.85,12),[s.p.box((x+w*i/(n-1),y,q),(r*2.8,r*2.8,.05),m,.008) for q in(z+.025,z+h-.02)]) for i in range(n)]
    def temple(s,x,y,w,d,h,n=6,z=0,wall="marble",roof=None,steps=2,ph=.32,m="Marble3",kind="tile"):
        for i in range(steps): s.slab(x-.08*(steps-i),y-.1*(steps-i)-.12,w+.16*(steps-i),d+.16*(steps-i)+.12,.05,"Marble" if i%2 else "Marble3",z+.05*i)
        z+=.05*steps; s.walls(x+.1,y+.16,w-.2,d-.2,h,wall,z,False,False); s.cols(x+.04,y,w-.08,n,h,z,m=m); [s.p.rod((x+w-.04,y+(d-.1)*i/4,z),(x+w-.04,y+(d-.1)*i/4,z+h),.045,m,.04,12) for i in range(1,5)]; s.slab(x-.05,y-.08,w+.1,d+.1,.09,m,z+h); s.gable(x-.02,y-.04,w+.04,d,z+h+.09,ph,roof,kind,.05,m,True); s.p.ball((x+w/2,y-.05,z+h+.09+ph*.42),.06,"Gold",10); s.door(x+w/2,y+.14,.24,h*.75,None,z); return z+h+ph
    def chim(s,x,y,z,h,r=.09,m=None,rnd=False,smoke=True,k=1):
        m=m or {"brick":"#a2442f","stone":"#8a8386","mud":"#b98a56"}.get(s.S[0],"#a2442f"); 
        if rnd: s.cyl(x,y,z,r*1.15,h,m,r*.9,3,ramp(m)[2]); s.cyl(x,y,z+h,r*1.1,.06,"Stone3")
        else: s.p.box((x,y,z+h/2),(r*2,r*2,h),m,.012); s.p.box((x,y,z+h),(r*2.5,r*2.5,.05),"Stone3",.01)
        if smoke: s.smoke(x,y,z+h+.08,k)
    def smoke(s,x,y,z,k=1,m="#dfe0e6"):
        for i in range(4):
            u=(i+s.t)/4; q=(.05+.13*u)*k*(1 if u<.75 else (1-u)*4)
            q=max(q,.002)   # (every puff is always there, so each moment has the same shape)
            rg=random.Random(int(z*50)); [s.a.ball((x+.36*u*k+rg.uniform(-q,q)*.7,y+rg.uniform(-q,q)*.5,z+.75*u*k+rg.uniform(-q,q)*.5),q*rg.uniform(.6,.9),m,9) for _ in range(5)]
    def fire(s,x,y,z=0,k=1,m="Fire",logs=True):
        if logs: [s.p.rod((x-.13*k*math.cos(b),y-.13*k*math.sin(b),z+.03),(x+.13*k*math.cos(b),y+.13*k*math.sin(b),z+.06),.025*k,"Wood1") for b in(.3,1.4,2.5)]; s.p.ball((x,y,z+.03),(.09*k,.09*k,.03),m+"!",10)
        for i in range(6): a=i*TAU/6; f=.75+.35*math.sin(s.t*TAU*2+i*2.1); s.a.rod((x+.055*k*math.cos(a),y+.055*k*math.sin(a),z+.03),(x+.02*k*math.cos(a+s.t*TAU),y,z+(.17+.12*(i%2))*k*f+.03),.05*k,m+("!" if i%2 else "3!"),.003,7)
        s.a.rod((x,y,z+.02),(x,y,z+.3*k*(1+.15*s.w(2))),.05*k,"#fff0a0!",.003,7)
    def flag(s,x,y,h=1.0,m="Blue",z=0,k=1,pole="Wood"):
        s.p.rod((x,y,z),(x,y,z+h),.018,pole); s.p.ball((x,y,z+h+.02),.03,"Gold",8); n=8; vs=[]
        for i in range(n+1): u=i/n; q=.035*math.sin(u*6-s.t*TAU)*u; vs+=[(x+.015+u*.36*k,y+q,z+h-.24*k-.03*u+q*.5),(x+.015+u*.36*k,y+q,z+h-.02-.03*u+q*.5)]
        s.a.add(vs,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],m,True)
    def banner(s,x,y,z,w=.16,h=.36,m="Blue",e="Gold"): s.p.slab([(-w/2,0),(-w/2,-h*.85),(0,-h),(w/2,-h*.85),(w/2,0)],(x,y-.02,z),(1,0,0),(0,0,1),.015,m); s.p.box((x,y-.02,z),(w+.05,.03,.025),e,.004); s.p.ball((x,y-.035,z-h*.45),(.035,.012,.035),e,8)
    # ---- props
    def crate(s,x,y,k=.2,z=0,rot=0,m="#d0a058"): s.p.box((x,y,z+k/2),(k,k,k),m,.012,Rz(rot)); s.p.box((x,y,z+k*.5),(k*1.05,k*1.05,k*.16),"#8a5630",.004,Rz(rot))
    def crates(s,x,y,n=3): s.crate(x,y,.2,0,8); n>1 and s.crate(x+.23,y+.05,.17,0,-10); n>2 and s.crate(x+.1,y+.03,.15,.2,25); n>3 and s.crate(x-.03,y-.22,.16,0,15)
    def barrel(s,x,y,z=0,k=1,m="#a9693a"): s.p.lathe([(.07*k,0),(.09*k,.1*k),(.07*k,.21*k)],m,(x,y,z),n=14); [s.p.ring((x,y,z+q*k),.082*k,.009,"Iron",n=14,m=5) for q in(.05,.155)]
    def sacks(s,x,y,n=3,m="Sand"): [s.p.ball((x+.13*(i%2)+.02*i,y+.1*(i//2),.07+(.1 if i>3 else 0)),(.09,.08,.075),ramp(m)[i%3],10) for i in range(n)]
    def pots(s,x,y,n=3,m="Tile"): [s.p.lathe([(.03,0),(.07,.06),(.06,.12),(.03,.15),(.045,.18)],ramp(m)[i%3],(x+.15*i,y+.07*(i%2),0),n=12) for i in range(n)]
    def logs(s,x,y,n=6,L=.7,m="Wood"):
        k=0; row=0
        while k<n: c=max(1,3-row); [ (s.p.rod((x,y+.13*(i+row*.5),.06+.11*row),(x+L,y+.13*(i+row*.5),.06+.11*row),.062,ramp(m)[(i+row)%4],n=10),s.p.rod((x+L,y+.13*(i+row*.5),.06+.11*row),(x+L+.006,y+.13*(i+row*.5),.06+.11*row),.045,"Wood3",n=10)) for i in range(c)]; k+=c; row+=1
    def hay(s,x,y,k=1): s.p.ball((x,y,.0),(.2*k,.18*k,.26*k),"#e2ae46",12,(0,1)); s.p.tufts([((x+.18*k*math.cos(a)*math.cos(b),y+.16*k*math.sin(a)*math.cos(b),.24*k*math.sin(b)),(math.cos(a),math.sin(a),.4)) for a,b in[(s.r.uniform(0,TAU),s.r.uniform(.1,1.4)) for _ in range(26)]],.08,.01,("#b97f2a","#f7d071"))
    def rocks(s,x,y,m="Stone",n=5,k=1): [s.p.ball((x+s.r.uniform(-.2,.2)*k,y+s.r.uniform(-.13,.13)*k,.03),(s.r.uniform(.07,.13)*k,s.r.uniform(.06,.11)*k,s.r.uniform(.07,.13)*k),ramp(m)[i%4],6) for i in range(n)]
    def gems(s,x,y,m="Rune",n=6,k=1,glow=True): [s.p.rod((x+s.r.uniform(-.13,.13)*k,y+s.r.uniform(-.09,.09)*k,0),(x+s.r.uniform(-.24,.24)*k,y+s.r.uniform(-.12,.12)*k,s.r.uniform(.14,.34)*k),.045*k,m+("!" if glow and i%2 else "3"),.004,6) for i in range(n)]
    def tree(s,x,y,k=1,m="Leaf",kind=0):
        s.p.rod((x,y,0),(x,y,.45*k),.05*k,"Wood1",.035*k)
        if kind==1: [s.p.lathe([(r*k,z*k),(.01,(z+.4)*k)],ramp(m)[i%4],(x,y,0),n=9,smooth=False) for i,(r,z) in enumerate(((.3,.2),(.24,.42),(.17,.64)))]
        else: [s.p.ball((x+a*k,y+b*k,c*k),r*k,ramp(m)[i%4],9) for i,(a,b,c,r) in enumerate(((0,0,.6,.24),(-.16,-.06,.5,.17),(.17,-.07,.5,.18),(.02,.15,.52,.18),(-.05,-.04,.78,.17),(.1,.04,.72,.15)))]
    def bush(s,x,y,k=1,m="Leaf",fl=None): [s.p.ball((x+a*k,y+b*k,.07*k),r*k,ramp(m)[i%4],8) for i,(a,b,r) in enumerate(((0,0,.12),(-.1,-.03,.09),(.1,-.02,.09)))]; fl and [s.p.ball((x+s.r.uniform(-.14,.14)*k,y-.06*k+s.r.uniform(-.05,.05),.13*k+s.r.uniform(-.04,.05)),.022,fl,6) for _ in range(6)]
    def fence(s,x0,y0,x1,y1,h=.26,m="Wood",n=None,rails=2,r=.022): a,b=V((x0,y0,0)),V((x1,y1,0)); L=(b-a).length; n=n or max(1,round(L/.3)); [s.p.rod(a+(b-a)*i/n,a+(b-a)*i/n+V((0,0,h)),r,m) for i in range(n+1)]; [s.p.rod(a+V((0,0,h*(j+1)/(rails+.3))),b+V((0,0,h*(j+1)/(rails+.3))),r*.7,ramp(m)[1]) for j in range(rails)]
    def pen(s,x,y,w,d,**k): [s.fence(*q,**k) for q in((x,y+d,x+w,y+d),(x,y,x,y+d),(x+w,y,x+w,y+d),(x,y,x+w,y))]
    def stakes(s,x0,y0,x1,y1,h=.6,m="Wood",r=.05): a,b=V((x0,y0,0)),V((x1,y1,0)); n=max(2,round((b-a).length/.1)); [ (lambda q,hh:(s.p.rod(q,q+V((0,0,hh)),r,ramp(m)[i%4],n=7),s.p.rod(q+V((0,0,hh)),q+V((0,0,hh+.1)),r,"Wood3",.004,7)))(a+(b-a)*i/n,h*s.r.uniform(.92,1.06)) for i in range(n+1)]
    def target(s,x,y,k=1,cols=("#f4ead0","Red","#f4ead0","Red")): [s.p.rod((x+q*.1*k,y+.03,0),(x,y+.02,.4*k),.018*k,"Wood1") for q in(-1,1)]; s.p.rod((x,y+.25*k,0),(x,y+.03,.38*k),.018*k,"Wood1"); [s.p.rod((x,y-.012*i,.28*k),(x,y-.03-.012*i,.28*k),(.16-.042*i)*k,c,n=18) for i,c in enumerate(cols)]; s.r.random()<.7 and s.p.rod((x+.03,y-.05,.3*k),(x+.08,y-.22,.36*k),.007,"Wood3")
    def dummy(s,x,y,m="#e2ae46"): s.p.rod((x,y,0),(x,y,.4),.022,"Wood1"); s.p.rod((x-.14,y,.3),(x+.14,y,.3),.03,m); s.p.rod((x,y,.14),(x,y,.36),.07,m,.06); s.p.ball((x,y,.45),.06,m,10)
    def rack(s,x,y,kind="spear",w=.4,n=5): s.fence(x,y,x+w,y,.24,n=1,rails=1); [ (s.p.rod((x+w*(i+.5)/n,y-.07,0),(x+w*(i+.5)/n,y+.04,.5 if kind!="sword" else .3),.011,"Wood3" if kind!="gun" else "Wood1"),s.p.rod((x+w*(i+.5)/n,y+.04,.5 if kind!="sword" else .02),(x+w*(i+.5)/n,y+.06,.6 if kind!="sword" else .34),.022,"Steel" if kind!="spear" or s.age not in("StoneAge","BronzeAge") else "Bronze",.003,5)) for i in range(n)]
    def tent(s,x,y,w=.7,d=.7,h=.5,m="Linen",stripe=None): 
        c=ramp(m); s.p.add([(x-w/2,y,0),(x+w/2,y,0),(x,y,h),(x-w/2,y+d,0),(x+w/2,y+d,0),(x,y+d,h)],[(0,2,5,3),(1,4,5,2),(3,5,4)],c[0]); s.p.add([(x-w/2,y+.02,0),(x-w*.08,y+.02,0),(x,y+.02,h),(x+w*.08,y+.02,0),(x+w/2,y+.02,0)],[(0,1,2),(2,3,4)],c[1]); s.p.add([(x-w*.09,y+.04,0),(x+w*.09,y+.04,0),(x,y+.04,h*.9)],[(0,1,2)],"#2a1f22"); s.p.rod((x,y-.02,0),(x,y-.02,h+.08),.014,"Wood1"); stripe and s.p.box((x,y+d/2,h+.005),(.06,d,.02),stripe,.004)
    def awning(s,x,y,w,d,z,m=("Red","Linen3"),post=True): n=max(3,round(w/.14)); [s.p.add([(x+w*i/n,y,z),(x+w*(i+1)/n,y,z),(x+w*(i+1)/n,y+d,z+.16),(x+w*i/n,y+d,z+.16),(x+w*i/n,y,z-.06),(x+w*(i+1)/n,y,z-.06)],[(0,1,2,3),(4,5,1,0)],m[i%2]) for i in range(n)]; post and [s.p.rod((q,y+.02,0),(q,y+.02,z),.018,"Wood1") for q in(x+.02,x+w-.02)]
    def well(s,x,y,r=.22,m="Stone",roof=True): [s.p.box((x+r*math.cos(a),y+r*math.sin(a),.05+.09*j),(.13,.1,.085),ramp(m)[(i+j)%4],.015,Rz(math.degrees(a)+90)) for j in range(3) for i,a in enumerate([k*TAU/11+j*.28 for k in range(11)])]; s.p.ball((x,y,.18),(r*.9,r*.9,.01),"Water",16); roof and ([s.p.rod((x+q*r,y,0),(x+q*r,y,.62),.025,"Wood1") for q in(-1,1)],s.p.rod((x-r,y,.48),(x+r,y,.48),.03,"Wood"),s.gable(x-r-.03,y-.2,2*r+.06,.4,.6,.2,"Tile" if s.age!="StoneAge" else "Thatch","tile" if s.age!="StoneAge" else "thatch",.05),s.p.rod((x,y,.46),(x,y,.3),.006,"Linen"),s.p.lathe([(.04,0),(.055,.09)],"Wood",(x,y,.22),n=10))
    def pool(s,x,y,rx,ry,m="Water",rim="Stone3",z=.03,glow=False): s.p.ball((x,y,z),(rx,ry,.012),m+("!" if glow else ""),30); rim and s.p.ring((x,y,z),1,.05,rim,sq=(rx,ry),n=34,m=6); [s.a.ring((x+.2*rx*q,y,z+.014),1,.0005+.022*math.sin(math.pi*((s.t+k)%1)),m.rstrip("3")+"3",sq=(rx*(.25+.5*((s.t+k)%1)),ry*(.25+.5*((s.t+k)%1))),n=22,m=4) for q,k in((-1,0),(1,.5))]
    def water(s,x,y,w,d,z=.03,m="Water"):
        if s.sea: return   # the map's own water shows here
        s.slab(x,y,w,d,.02,m,z,.002); s.p.box((x+w/2,y+d,z+.02),(w,.05,.03),"Sand3",.008); [s.a.path([(x+.12+(w-.3)*((i*.37)%1)+.05*q,y+.1+(d-.2)*((i*.61)%1)+.015*math.sin(q*2+s.t*TAU),z+.028) for q in range(5)],.011,"Water3",n=4) for i in range(int(w*d*5))]
    def dock(s,x,y,w,d,z=.12,m="Wood",ny=None): n=max(2,round(w/.11)) ; [s.p.box((x+w*(i+.5)/n,y+d/2,z),(w/n-.012,d,.035),ramp(m)[s.r.randrange(4)],.004) for i in range(n)]; [s.p.rod((q,k,-.02),(q,k,z+.1),.032,"Wood1") for q in(x+.03,x+w-.03) for k in(y+.02,y+d/2,y+d-.04)]
    def wheel(s,x,y,z,r,m="Wood",k=8,ax="y",w=.08,paddles=False,sp=1):
        s.a.push(Tr(x,y,z)@(Rx(90) if ax=="y" else Ry(90))@Rz(360/k*s.t*sp)); s.a.ring((0,0,0),r,r*.09,m,n=26); s.a.ring((0,0,w),r,r*.06,m,n=26) if paddles else None; s.a.rod((0,0,-w),(0,0,w),r*.16,"Iron"); [s.a.rod((0,0,0),(r*math.cos(i*TAU/k),r*math.sin(i*TAU/k),0),r*.05,ramp(m)[1] if m[0]!="#" else m,n=5) for i in range(k)]; paddles and [s.a.box((r*math.cos(i*TAU/k),r*math.sin(i*TAU/k),w*.5),(r*.3,.02,w*1.8),ramp(m)[2],.003,Rz(i*360/k)) for i in range(k)]; s.a.pop()
    def gear(s,x,y,z,r,m="Brass",sp=1): 
        k=10; s.a.push(Tr(x,y,z)@Rx(90)@Rz(36*s.t*sp)); s.a.ring((0,0,0),r*.72,r*.16,m,n=22); s.a.rod((0,0,-.02),(0,0,.03),r*.2,m); [s.a.box((r*.95*math.cos(i*TAU/k),r*.95*math.sin(i*TAU/k),0),(r*.24,r*.24,.05),m,.004,Rz(i*36)) for i in range(k)]; [s.a.box((0,0,0),(r*1.4,r*.13,.03),m,.004,Rz(i*36)) for i in range(5)]; s.a.pop()
    def tank(s,x,y,r=.18,h=.5,m="Chrome",z=0,band="Iron3",dome=True): s.cyl(x,y,z,r,h,m,None,2,band); dome and s.p.ball((x,y,z+h),(r,r,r*.45),ramp(m)[1],20,(0,1))
    def htank(s,x,y,z,r,L,m="Chrome",band="Iron3"): s.p.rod((x,y,z),(x+L,y,z),r,m,n=20); [s.p.ball((q,y,z),(r*.5,r,r),m,14) for q in(x,x+L)]; [s.p.ring((x+L*q,y,z),r*1.02,.014,band,(1,0,0)) for q in(.1,.5,.9)]; [s.p.box((x+L*q,y,z/2-r*.3),(.06,r*1.5,max(.05,z-r*.5)),"Iron",.01) for q in(.15,.85)]
    def pipe(s,pts,r=.035,m="Iron3"): s.p.path(pts,r,m); [s.p.ball(q,r*1.35,ramp(m)[1],8) for q in pts[1:-1]]
    def crane(s,x,y,h=1.2,L=.8,m="Wood",hook="Stone",dx=1,truss=False): 
        s.p.rod((x,y,0),(x,y,h),.045,m); [s.p.rod((x+q*.22,y+k*.12,0),(x,y,h*.55),.025,m) for q,k in((-1,-1),(1,-1),(0,1.6))]; e=(x+dx*L,y-.04,h+.14); s.p.rod((x-dx*.2,y,h-.05),e,.035,m); s.p.rod((x,y,h+.25),e,.01,"Linen1"); s.p.rod((x,y,h),(x,y,h+.27),.03,m); q=.03*s.w(1); l=h*.5+.04*s.w(1,.25); s.a.rod(e,(e[0]+q,e[1],e[2]-l),.009,"Linen1"); s.a.box((e[0]+q,e[1],e[2]-l-.08),(.18,.15,.15),hook,.02)
    def gantry(s,x,y,w,h,m="Gold",hook="Iron",d=.1): [s.p.rod((q,y,0),(q,y,h),.035,m) for q in(x,x+w)]; s.p.box((x+w/2,y,h),(w+.12,.09,.07),m,.01); u=.5+.3*s.w(1); s.a.box((x+w*u,y,h-.05),(.14,.12,.07),"Iron",.01); s.a.rod((x+w*u,y,h-.06),(x+w*u,y,h*.55),.01,"Iron3"); s.a.box((x+w*u,y,h*.5),(.16,.12,.1),hook,.01)
    def ant(s,x,y,z,h,m="Iron3",r=.02,light="#ff4a3a"): s.p.rod((x,y,z),(x,y,z+h),r,m,r*.4); light and s.a.ball((x,y,z+h),.03 if s.t<.5 else .018,light+"!",8)
    def lattice(s,x,y,z,h,w=.4,w2=.08,m="Iron3",k=None,r=.016): 
        k=k or max(3,round(h/.3)); q=lambda i,a,b:(x+a*(w+(w2-w)*i/k)/2,y+b*(w+(w2-w)*i/k)/2,z+h*i/k); C=((-1,-1),(1,-1),(1,1),(-1,1)); [s.p.rod(q(0,*c),q(k,*c),r*1.3,m,r,6) for c in C]; [ (s.p.rod(q(i,*C[j]),q(i+1,*C[(j+1)%4]),r*.7,m,n=4),s.p.rod(q(i+1,*C[j]),q(i,*C[(j+1)%4]),r*.7,m,n=4),s.p.rod(q(i+1,*C[j]),q(i+1,*C[(j+1)%4]),r*.7,m,n=4)) for i in range(k) for j in(0,1)]
    def dish(s,x,y,z,r=.25,m="Synth",d=(-.5,-.75,.65),post=.2,fed="#ff4a3a",turn=False): 
        P=s.a if turn else s.p; s.p.rod((x,y,z),(x,y,z+post),.035,"Iron3"); d=V(d); d=Matrix.Rotation(.5*s.w(1),3,"Z")@d if turn else d; q=basis(d).to_4x4(); P.push(Tr(x,y,z+post+r*.3)@q); P.lathe([(.02,0),(r*.5,r*.08),(r*.85,r*.27),(r,r*.42),(r*.97,r*.44),(r*.8,r*.31),(r*.45,r*.13),(.01,r*.05)],m,n=26,caps=False); [P.rod((r*.8*math.cos(a),r*.8*math.sin(a),r*.3),(0,0,r*.9),.009,"Iron3") for a in(0,2.1,4.2)]; P.ball((0,0,r*.9),r*.11,fed+"!",8); P.pop()
    def coil(s,x,y,z,h=.6,r=.12,m="Bronze",g="Neon",ball="Chrome"): 
        s.cyl(x,y,z,r*.55,h,"Iron"); [s.p.ring((x,y,z+h*(i+.5)/9),r*(1-.03*i),.022,m,n=18,m=6) for i in range(9)]; s.p.ball((x,y,z+h+r*.8),(r*1.5,r*1.5,r*.95),ball,18); rg=random.Random(int(s.t*8)); 
        for _ in range(3): a=rg.uniform(0,TAU); q=[(x+r*1.4*math.cos(a),y+r*1.2*math.sin(a),z+h+r)]; [q.append((q[-1][0]+math.cos(a)*.1+rg.uniform(-.05,.05),q[-1][1]+math.sin(a)*.05,q[-1][2]+rg.uniform(-.06,.12))) for _ in range(4)]; s.a.path(q,.013,g+"3!",.003,5)
    def orb(s,x,y,z,r=.16,m="Rune",ring=None,bob=.03,rk=1.5,glow=True): z+=bob*s.w(1); s.a.ball((x,y,z),r,m+("!" if glow else ""),20); ring and s.a.ring((x,y,z),r*rk,r*.09,ring,(.4*math.cos(s.t*TAU),.4*math.sin(s.t*TAU),1),n=30)
    def rings(s,x,y,z,r,m="Gold",n=3,th=.02): [s.a.ring((x,y,z),r*(1-.09*i),th,m,basis((math.cos(i*2.1),math.sin(i*2.1),.35))@V((math.sin(s.t*TAU),0,math.cos(s.t*TAU)*1.001)) if 0 else (math.cos(i*TAU/n+s.t*math.pi*2/n*0+.0)*.9,-.45+.3*math.sin(s.t*TAU+i*2),math.sin(i*1.7)*.7+.25),n=44) for i in range(n)]
    def crystal(s,x,y,z,r=.12,h=.4,m="Rune",float_=False,glow=True): P=s.a if float_ else s.p; dz=.04*s.w(1) if float_ else 0; q=(s.t if float_ else 0)*TAU/6; c=m+("!" if glow else ""); P.push(Tr(x,y,z+dz)@Rz(math.degrees(q))); P.lathe([(.003,-h/2),(r,-.05*h),(r*.8,.15*h),(.003,h/2)],c,n=6,smooth=False); P.pop()
    def solar(s,x,y,w=.4,d=.25,z=.1,tilt=35): s.p.push(Tr(x+w/2,y+d/2,z+.09)@Rx(tilt)); s.p.box((0,0,0),(w,d,.025),"Chrome",.005); n=max(2,round(w/.13)); [s.p.box((-w/2+w*(i+.5)/n,(-.25+.5*j)*d,.014),(w/n-.02,d*.44,.01),"#2c4fa8~" if (i+j)%2 else "#3a66cc~",.002) for i in range(n) for j in(0,1)]; s.p.pop(); s.p.rod((x+w/2,y+d/2,0),(x+w/2,y+d/2,z+.08),.02,"Iron3")
    def lamp(s,x,y,h=.5,g=None): g=g or s.G; s.p.rod((x,y,0),(x,y,h),.016,"Iron1" if s.S[0] in("brick","concrete","timber","plaster","glass") else s.T); s.p.ball((x,y,h+.03),.045,g,10)
    def steps(s,x,y,w,n=3,m="Marble",z=0,d=.09): [s.slab(x-w/2,y+d*i,w,d*(n-i),.05,ramp(m)[i%2],z+.05*i,.006) for i in range(n)]
    def mound(s,x,y,rx,ry,h,m="Grass",rock="Rock",mouth=True,mx=0,sup="Wood1"):
        """A hill with a mine mouth in its front."""
        rg=random.Random(5); s.p.ball((x,y,0),(rx,ry,h),rock,22,(0,1)); s.p.ball((x+.02,y+ry*.22,h*.18),(rx*.93,ry*.84,h*.9),m,22,(.1,1)); [s.p.ball((x+rx*c*math.cos(a),y+ry*c*math.sin(a),h*math.sqrt(max(0,1-c*c))*.9),(rg.uniform(.08,.17),.1,rg.uniform(.07,.13)),ramp(rock)[rg.randrange(4)],6) for c,a in[(rg.uniform(.6,.98),rg.uniform(-math.pi*.95,-.05)) for _ in range(20)]]; [s.bush(x+rx*c*math.cos(a),y+ry*.25+ry*c*math.sin(a),.8) if 0 else s.p.ball((x+rx*c*math.cos(a),y+ry*.22+ry*c*math.sin(a),h*.18+h*.88*math.sqrt(1-c*c)),(.09,.08,.07),ramp("Leaf")[rg.randrange(4)],7) for c,a in[(rg.uniform(.1,.75),rg.uniform(0,TAU)) for _ in range(7)]]
        if mouth: yy=y-ry*.98; s.p.box((x+mx,yy+.12,.26),(.5,.36,.52),rock,.05); s.p.box((x+mx,yy-.06,.23),(.38,.05,.46),"#17121a",.01); [s.p.box((x+mx+q*.22,yy-.09,.24),(.07,.08,.48),sup,.01) for q in(-1,1)]; s.p.box((x+mx,yy-.09,.5),(.58,.1,.08),sup,.01); [s.p.box((x+mx,yy-.16-.09*i,.03),(.3,.035,.02),"Wood1",.004) for i in range(5)]; [s.p.box((x+mx+q*.09,yy-.36,.05),(.02,.5,.02),"Iron3",.003) for q in(-1,1)]
    def pit(s,x,y,w,d,m="Rock",ore=None,n=3): 
        for i in range(n): k=i*.1; s.slab(x+k,y+k,w-2*k,d-2*k,.02,ramp(m)[(2,0,1)[i%3]],.03+.008*i,.004)
        for yy,h in((y+d,.34),(y+d*.82,.2)): [s.p.box((x+w*(i+.5)/7,yy+s.r.uniform(-.03,.03),h/2),(w/7+.02,.2,h*s.r.uniform(.8,1.15)),ramp(m)[i%4],.03) for i in range(7)]
        ore and [s.p.ball((s.r.uniform(x+.15,x+w-.15),s.r.uniform(y+.1,y+d*(1 if i%3==0 else .8)),.07 if i%3 else .3),s.r.uniform(.05,.09),ore if ore[-1]=="!" else ramp(ore)[i%4],6) for i in range(14)]
    def cart(s,x,y,ore="Coal",k=1): s.p.push(Tr(x,y)@Matrix.Scale(k,4)); prism=MC.prism; prism(s.p,(-.13,.13,.09),(-.19,.19,.13),.08,.24,"Iron"); [s.p.rod((q*.1,-.11,.06),(q*.1,.11,.06),.05,"Iron3",n=10) for q in(-1,1)]; [s.p.ball((s.r.uniform(-.13,.13),s.r.uniform(-.08,.08),.25),.055,ramp(ore)[i%4],6) for i in range(9)]; s.p.pop()
    def mach(s,f,x,y,k=.45,yaw=0,rd=0,T="Blue",**st): s.p.push(Tr(x,y)@Rz(yaw)@Matrix.Scale(k,4)); q=f.__code__.co_varnames[:f.__code__.co_argcount]; f(s.p,dict(dict(t=0,kind="Idle",rec=0,atk=0,arm=0,dead=0,flash=0),**st),T,*([rd] if len(q)>3 and q[3] in("rd","r","raider") else [])); s.p.pop()
    def beast(s,k,x,y,sc=.55,yaw=0,col=None,mv=True): P=s.a if mv else s.p; P.push(Tr(x,y)@Rz(yaw)@Matrix.Scale(sc,4)); beasts.draw(P,k,dict(t=s.t,kind="Idle",atk=0,dead=0),col); P.pop()
    def man(s,x,y,c="Blue",hat="Leather",z=0,k=.52): MC.crewmen(s.p,[x],c,z+.12*k,y=0,hat=hat,s=k*1.2) if 0 else (s.p.push(Tr(x,y,z)),[s.p.rod((q*.04,0,0),(q*.03,0,.2*k*1.2),.035*k,"Ink") for q in(-1,1)],MC.crewmen(s.p,[0],c,.17*k,hat=hat,s=k*1.1),s.p.pop())
    def gun(s,x,y,z,L=.6,r=.05,m="Iron",up=.12,mz="!",g=None): e=(x+L*.86,y-L*.2,z+L*up); s.p.rod((x,y,z),e,r,m,r*.8,14); d=(V(e)-V((x,y,z))).normalized(); s.p.rod(tuple(V(e)-d*.08),e,r*1.25,ramp(m)[1] if m[0]=="#" else m,r*1.25); g and s.a.ball(tuple(V(e)+d*.02),r*(1.1+.35*s.w(1)),g+"!",12)
    def garden(s,x,y,w,d,fl=("Red","#f6c83c","#ffffff","Purple")): s.slab(x,y,w,d,.05,"#6b4a30"); [s.p.ball((x+.05+(w-.1)*s.r.random(),y+.04+(d-.08)*s.r.random(),.08),.032,s.r.choice(fl+("Leaf","Leaf3")),6) for _ in range(int(w*d*90)+4)]
    def extras(s,x=None,y=None,x2=None):
        """What an upgrade adds round the yard, in the taste of the age."""
        x=.22 if x is None else x; y=.24 if y is None else y; x2=s.W-.3 if x2 is None else x2; f=s.S[0]; old=f in("hide","mud","stone","timber","plaster")
        if s.lv>=2: s.crates(x,y,min(4,s.lv+1)) if f not in("arcane","solar","pearl","void","phase","astral") else (s.crystal(x+.02,y,.17,.08,.34,s.S[5]),s.slab(x-.1,y-.08,.24,.16,.05,s.T))
        if s.lv>=3: s.barrel(x2,y) if old or f=="brick" else s.tank(x2,y,.09,.26,"Chrome"); s.lamp(x2-.22,y-.08,.44)
        if s.lv>=4: s.flag(x2+.12,y+.3,.95,pole="Wood" if old else "Chrome")
