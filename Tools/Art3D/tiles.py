"""Pieces that join tile to tile: walls, gates, bridges, roads, rails and the aqueduct.
blender -b --factory-startup -P tiles.py -- <outdir> [names]
Tile units: x 0..1 to the right, y 0..1/.766 back, z up; no slant, so neighbours meet exactly. Pieces run a little past
the tile and info.json says where to trim them (crop: x0,x1,y0,y1 in tiles, None = leave)."""
import sys,os,json,time,traceback; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *; from kit import *; import kit
Q=1/.766; MID=Q/2; WL=-.2; PX=96; EXT=1   # EXT 0: pieces end exactly at the tile's edge (3D models); 1: run on a little (pictures, trimmed later)
def rnd(*a): return (hash(a)&0xffff)/65535
# ---------------------------------------------------------------- walls: one pattern unit = one tile of run
def blocks(p,u0,u1,h,t,m,bw=.25,bh=.13,z=0,gap=.012,slope=0):
    c=ramp(m); n=round(h/bh); bh=h/n
    for r in range(n):
        o=(r%2)*bw/2; i=math.floor((u0-o)/bw)
        while o+i*bw<u1-1e-6:
            a,b=max(u0,o+i*bw),min(u1,o+(i+1)*bw)
            if b-a>.01: q=rnd(r,(i*2+r%2)%round(2/bw)%round(1/bw)); tt=t+slope*(1-(r+.5)/n); p.box(((a+b)/2,0,z+(r+.5)*bh),(b-a-gap*(b<u1)-gap*(a>u0),tt,bh-gap),c[1] if q<.55 else c[2] if q<.75 else c[0],.014)
            i+=1
    p.box(((u0+u1)/2,0,z+h/2),(u1-u0,t-.03,h-.02),c[-1] if 0 else c[0],.0)
def every(u0,u1,n,off=.5):
    i=math.floor(u0*n-off); 
    while (i+off)/n<u1-1e-6:
        if (i+off)/n>u0+1e-6: yield i%n,(i+off)/n
        i+=1
def cren(p,u0,u1,z,t,n,m,h=.16,frac=.56):
    for i,u in every(u0,u1,n): p.box((u,0,z+h/2),(frac/n,t,h),m,.02)
def cap(p,u0,u1,z,t,h,m): p.box(((u0+u1)/2,0,z+h/2),(u1-u0,t,h),m,.0 if u1-u0>1.4 else .012)
def field(p,u0,u1,z0,z1,m): p.add([(u0,-.02,z0),(u1,-.02,z0),(u1,-.02,z1),(u0,-.02,z1),(u0,.02,z0),(u1,.02,z0),(u1,.02,z1),(u0,.02,z1)],[(0,1,2,3),(3,2,6,7)],m+"~")
def run(p,s,u0,u1):
    L=u1-u0; c=(u0+u1)/2
    if s==0:
        for i,u in every(u0,u1,6): r=.082; h=.72+.09*rnd(i,3); p.lathe([(r,0),(r,h),(.012,h+.13)],ramp("Wood")[i%3],(u,0,0),n=9)
        [p.box((c,-.085,z),(L,.045,.055),"Wood1",0) for z in(.25,.56)]
        [p.box((u,-.105,z),(.035,.03,.1),"Straw1",.005) for z in(.25,.56) for _,u in every(u0,u1,3)]
    elif s==1:
        p.box((c,0,.32),(L,.32,.64),"#c8965c",0); blocks(p,u0,u1,.6,.335,"Sand" if 0 else "#cfa06a",.25,.12); p.box((c,0,.67),(L,.38,.07),"#b98450",0); [p.rod((u,-.2,.52),(u,-.26,.52),.022,"Wood1",n=6) for _,u in every(u0,u1,4)]; [p.box((u,0,.74),(.16,.3,.08),"#dcb07c",.03) for _,u in every(u0,u1,3)]
    elif s==2: blocks(p,u0,u1,.62,.32,"Stone",.25,.125); [p.box((u,0,.665),(.24,.37,.075),"Stone3" if i%2 else "Stone",.02) for i,u in every(u0,u1,4)]
    elif s==3: blocks(p,u0,u1,.7,.34,"#c9b48c",.333,.14); cap(p,u0,u1,.7,.42,.06,"#a8916a"); cren(p,u0,u1,.76,.4,3,"#d8c49c",.14)
    elif s==4:
        blocks(p,u0,u1,.86,.38,"#8f8a90",.25,.123,slope=.06); cap(p,u0,u1,.86,.5,.06,"#77727a"); [p.box((u,-.23,.81),(.07,.06,.09),"#6a656e",.01) for _,u in every(u0,u1,6)]
        for i,u in every(u0,u1,3): p.box((u,-.19,.99),(.19,.1,.17),"#a09aa2",.015); p.box((u,.19,.99),(.19,.1,.17),"#a09aa2",.015)
        [p.box((u,-.205,.5),(.035,.03,.2),"Ink",.004) for _,u in every(u0,u1,1)]
    elif s==5: blocks(p,u0,u1,.66,.36,"#b0503a",.2,.083,slope=.16); cap(p,u0,u1,.66,.48,.08,"#d8c8a8"); [p.box((u,-.02,.36),(.09,.5,.7),"#c8b490",.015) for _,u in every(u0,u1,1)]
    elif s==6: blocks(p,u0,u1,.56,.42,"#bfae8c",.333,.14,slope=.26); cap(p,u0,u1,.56,.52,.07,"#e4d8bc"); p.box((c,.03,.65),(L,.34,.07),"Grass",0); [p.box((u,-.31,.3),(.07,.1,.56),"#d4c6a4",.02,Rx(-14)) for _,u in every(u0,u1,2)]
    elif s==7:
        p.box((c,0,.4),(L,.26,.8),"Iron",0)
        for i,u in every(u0,u1,3): p.box((u,-.14,.36),(.31,.03,.62),"Iron3" if i%2 else "Iron2" if 0 else "Steel",.015); [p.ball((u+a*.12,-.16,.36+b*.27),.014,"Chrome",6) for a in(-1,1) for b in(-1,0,1)]
        p.box((c,-.02,.76),(L,.32,.07),"Bronze",0); cap(p,u0,u1,.8,.3,.05,"Iron1"); [p.box((u,.0,.89),(.13,.24,.1),"Iron3",.015) for _,u in every(u0,u1,3)]
    elif s==8:
        [p.box((u,0,.38),(.485,.2,.76),"#b4b1aa",.02) for _,u in every(u0,u1,2)]; p.box((c,0,.37),(L,.16,.72),"#8a8780",0); p.box((c,0,.05),(L,.42,.1),"#9a978f",0)
        [p.box((u,-.11,.6),(.3,.015,.05),"#d8a83a",.002) for _,u in every(u0,u1,2)]; [p.rod((u,0,.74),(u,-.05,.98),.014,"Iron") for _,u in every(u0,u1,2)]
        n=int(L*28+.5); p.path([(u0+L*i/n,.075*math.cos((u0+L*i/n)*TAU*7),.9+.075*math.sin((u0+L*i/n)*TAU*7)) for i in range(n+1)],.009,"Chrome")
    elif s in(9,10):
        m,b=(("Neon","Synth") if s==9 else ("#7ae8ff","Chrome")); p.box((c,0,.06),(L,.26,.12),b,0); p.box((c,-.135,.07),(L,.02,.03),m+"!",0); field(p,u0,u1,.12,.8,m)
        if s==9: [p.box((c,-.025,z),(L,.012,.016),m+"3!" if 0 else m+"!",0) for z in(.28,.46,.64,.8)]
        else: [p.path([(u+.135*math.cos(a),-.03,z+.115*math.sin(a)) for a in[j*TAU/6 for j in range(7)]],.012,"#d8f8ff!") for j,z in((0,.26),(1,.46),(0,.66)) for _,u in every(u0,u1,4,.5 if j else 0) if u0+.1<u<u1-.1]
        for _,u in every(u0,u1,1): p.box((u,0,.46),(.12,.18,.92),b,.03); p.box((u,-.095,.5),(.035,.02,.5),m+"!",.005); p.ball((u,0,.97),.06,m+"!",10)
    elif s==11: blocks(p,u0,u1,.72,.32,"Moonstone",.333,.144); cap(p,u0,u1,.72,.38,.07,"Moonstone1"); [(p.box((u,-.172,.4),(.04,.02,.26),"Rune!",.004),p.box((u+.05*(1 if i else -1),-.172,.45+.08*i),(.09,.02,.03),"Rune!",.004,Ry(30*(1 if i else -1)))) for i,u in every(u0,u1,2)]; [p.lathe([(.05,0),(.01,.14)],"Rune3!",(u,0,.79),n=6,smooth=False) for _,u in every(u0,u1,2)]
    elif s==12: p.box((c,0,.38),(L,.28,.76),"#3a57b8",0); [p.box((u,-.145,.4),(.27,.03,.56),"#4a69cc",.025) for _,u in every(u0,u1,3)]; [p.box((c,-.02,z),(L,.31,.03),"Gold",0) for z in(.08,.72)]; [p.box((u,-.155,.4),(.022,.03,.62),"Gold",.004) for _,u in every(u0,u1,3,0)]; [p.box((u,0,.82),(.16,.24,.12),"#4a69cc",.02) for _,u in every(u0,u1,3)]
    elif s==13: p.box((c,0,.38),(L,.3,.76),"#f0e8d6",0); cap(p,u0,u1,.74,.38,.07,"Gold"); p.box((c,-.01,.05),(L,.36,.1),"#d8ccb0",0); [(p.rod((u,-.14,.42),(u,-.175,.42),.1,"Gold",n=18),p.rod((u,-.17,.42),(u,-.185,.42),.06,"Solar3!",n=14),[p.box((u+.14*math.cos(a),-.158,.42+.14*math.sin(a)),(.05,.012,.02),"Gold",.002,Ry(-math.degrees(a))) for a in[j*TAU/8 for j in range(8)]]) for _,u in every(u0,u1,2)]
    elif s==14:
        p.box((c,0,.05),(L,.26,.1),"Coal1",0); field(p,u0,u1,.1,.82,"Phase"); [p.box((c,-.025,z),(L,.012,.02),"Phase3!",0) for z in(.2,.5,.8)]
        for _,u in every(u0,u1,2): p.lathe([(.1,0),(.075,.8),(.01,1.0)],"Coal1",(u,0,0),n=4,smooth=False); p.box((u,-.075,.45),(.025,.02,.45),"Phase!",.004)
    elif s==15: p.box((c,0,.38),(L,.3,.76),"#2a1d4c",0); [p.box((c,-.01,z),(L,.33,.03),"Gold" if z>.5 else "#ff6af0!",0) for z in(.08,.74)]; [p.ball((u,-.155,.14+.54*rnd(i,9)),.008+.012*rnd(i,4),"#ffffff!",6) for i,u in every(u0,u1,13)]; [p.lathe([(.075,0),(.01,.2)],"#47308a",(u,0,.76),n=4,smooth=False) for _,u in every(u0,u1,4)]
    elif s==16:
        p.box((c,0,.38),(L,.3,.76),"#efe4c8",0); cap(p,u0,u1,.74,.37,.06,"Gold"); C=("#ff8ab0!","#ffc07a!","#fff08a!","#8af0b0!","#8ac8ff!","#c09aff!")
        [p.box((u,-.155,.4),(.028,.02,.6),C[i],.004) for i,u in every(u0,u1,6)]; [p.ball((u,0,.85),.07,"Pearl",12) for _,u in every(u0,u1,3)]
    elif s==17: blocks(p,u0,u1,.52,.44,"#8f9298",.333,.13,slope=.3); cap(p,u0,u1,.52,.52,.09,"#b4b6ba"); p.box((c,-.27,.06),(L,.1,.12),"#5c7a5a",0); [p.ball((u,-.33,.06),(.09,.07,.07),"Stone1",7) for _,u in every(u0,u1,5)]
    elif s==18: p.box((c,.02,.42),(L,.16,.8),"#4a6a8a",0); [p.box((u,-.08,.42),(.2,.05,.7),"#6a8cac",.02) for _,u in every(u0,u1,4)]; p.box((c,0,.86),(L,.26,.08),"#e8b83a",0); [p.box((u,-.135,.86),(.05,.015,.075),"Ink",.0,Ry(25)) for _,u in every(u0,u1,8)]; [(p.box((u,0,.5),(.14,.36,1.0),"#b4b1aa",.03),p.ball((u,-.1,1.03),.045,"#ff5a3a!",8)) for _,u in every(u0,u1,1)]
    elif s==19:
        q=[(-.42,0),(-.2,.34),(.2,.34),(.42,0)]; p.add([(u,y,z) for u in(u0,u1) for y,z in q],[(0,4,5,1),(1,5,6,2),(2,6,7,3)],"Dirt"); q=[(-.36,.12),(-.2,.37),(.2,.37),(.36,.12)]; p.add([(u,y,z) for u in(u0,u1) for y,z in q],[(0,4,5,1),(1,5,6,2),(2,6,7,3)],"Grass")
        [p.ball((u,-.33+.1*rnd(i,2),.1+.05*rnd(i,1)),(.07,.05,.05),ramp("Stone")[i%3],7) for i,u in every(u0,u1,7)]; [p.ball((u,-.1+.25*rnd(i,7),.39),(.05,.04,.04),"Leaf",6) for i,u in every(u0,u1,4)]
    elif s==20: p.box((c,.03,.36),(L,.08,.7),"Steel",0); [p.box((u,-.02,.36),(.28,.05,.62),"Chrome",.02) for _,u in every(u0,u1,3)]; p.box((c,.02,.72),(L,.16,.05),"#e8b83a",0); [(p.box((u,0,.38),(.07,.18,.8),"Iron3",.015),p.rod((u,.1,.5),(u,.36,.02),.025,"Iron3")) for _,u in every(u0,u1,3,0)]
PH=[.0,.72,.72,.94,1.04,.8,.7,.96,.84,1.0,1.0,.86,.92,.92,1.02,.9,.92,.68,1.05,.42,.8]
PM=["Wood1","#c8965c","Stone1","#c9b48c","#8f8a90","#d8c8a8","#d4c6a4","Iron","#a8a59d","Synth","Chrome","Moonstone3","#3a57b8","#f6f0e2","Coal1","#1a1230","Pearl","#a4a6aa","#b4b1aa",None,"Iron3"]
def post(p,s,u):
    """The finished end of a wall."""
    if PM[s] is None: p.add([(u+.44*math.cos(a)*r,.42*math.sin(a)*r,z) for r,z in((1,0),(.5,.37)) for a in[i*TAU/16 for i in range(16)]]+[(u,0,.37)],[(i,(i+1)%16,(i+1)%16+16,i+16) for i in range(16)]+[(i+16,(i+1)%16+16,32) for i in range(16)],"Grass"); return
    if s==0: p.lathe([(.11,0),(.1,.9),(.012,1.06)],"Wood1",(u,0,0),n=10); return
    h=PH[s]; p.box((u,0,h/2),(.3,.46,h),PM[s],.03); p.box((u,0,h+.03),(.36,.52,.06),ramp(PM[s])[1],.02)
    if s in(9,10,11,12,13,14,15,16): p.ball((u,0,h+.12),.075,{9:"Neon!",10:"#7ae8ff!",11:"Rune!",12:"Gold",13:"Solar!",14:"Phase!",15:"#ff6af0!",16:"Prism!"}[s],12)
THICK=[.2,.38,.37,.42,.5,.5,.54,.32,.42,.26,.26,.38,.31,.38,.26,.33,.37,.6,.34,0,.2]
MASKS=[m for m in range(256) if not((m&16 and m&3) or (m&32 and m&6) or (m&64 and m&12) or (m&128 and m&9))]   # a slanted link only where neither side beside it is linked: 47 cases
def joint(p,s,links):
    """What stands where runs meet, turn or end: a pier a little wider and taller than the wall, so nothing pokes out of it."""
    if s==0: p.lathe([(.125,0),(.115,.92),(.012,1.1)],"Wood1",(0,0,0),n=11); p.lathe([(.135,.6),(.135,.68)],"Straw1",(0,0,0),n=11); return
    if s==19:
        n=24; p.add([(.42*math.cos(a)*r,.42*math.sin(a)*r,z) for r,z in((1,.0),(.86,.12),(.48,.372)) for a in[i*TAU/n for i in range(n)]]+[(0,0,.372)],[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],"Dirt"); p.add([(.42*math.cos(a)*r,.42*math.sin(a)*r,z) for r,z in((.86,.12),(.48,.374)) for a in[i*TAU/n for i in range(n)]]+[(0,0,.374)],[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[(i+n,(i+1)%n+n,2*n) for i in range(n)],"Grass"); return
    w=THICK[s]+.07; h=PH[s]+.05; m=PM[s]
    if s in(2,3,4,5,6,17): blocks(p,-w/2,w/2,h,w,{5:"#b0503a",6:"#bfae8c",17:"#8f9298"}.get(s,m if s!=2 else "Stone"),w/2,.125)
    else: p.box((0,0,h/2),(w,w,h),m,.025)
    p.box((0,0,h+.03),(w+.06,w+.06,.06),{2:"Stone3",3:"#a8916a",4:"#77727a",12:"Gold",13:"Gold",15:"Gold",16:"Gold",18:"#e8b83a",20:"#e8b83a"}.get(s,ramp(m)[1]),.015)
    if s in(3,4): [p.box((a*w*.36,b*w*.36,h+.12),(w*.3,w*.3,.13),"#d8c49c" if s==3 else "#a09aa2",.01) for a in(-1,1) for b in(-1,1)]
    g={9:"Neon!",10:"#7ae8ff!",11:"Rune!",12:"Gold",13:"Solar!",14:"Phase!",15:"#ff6af0!",16:"Prism!"}.get(s)
    if g: p.ball((0,0,h+.12),.075,g,12); s!=16 and p.box((0,-w/2-.004,h*.5),(w*.22,.02,h*.55),g,.004)
def wallpart(p,s,mask):
    """One wall tile for exactly these neighbours (N1 E2 S4 W8 NE16 SE32 SW64 NW128). Every arm stops at the tile's edge."""
    C=Tr(.5,MID,0); D=math.hypot(1,Q)/2; ns=Matrix(((0,-1,0,0),(Q,0,0,0),(0,0,1,0),(0,0,0,1)))
    def slant(sy): e=V((.5/D,sy*Q/2/D)); return Matrix(((e.x*D,-e.y,0,0),(e.y*D,e.x,0,0),(0,0,1,0),(0,0,0,1)))
    AX=dict(ew=(2,8,Matrix(),1.0,.5),ns=(1,4,ns,Q,.5),up=(16,64,slant(1),D,1.0),dn=(32,128,slant(-1),D,1.0)); on=[b for b in(1,2,4,8,16,32,64,128) if mask&b]
    straight=len(on)==2 and any(mask==a|b for a,b,*_ in AX.values()); pw=0 if straight else {0:.2,19:.0}.get(s,THICK[s]+.07)
    ex=0 if s in(9,10,14) else .1
    for k,(a,b,M,unit,half) in AX.items():
        x=.3 if k=="ew" else ex/unit; g=max(0,(pw/2-.03)/unit) if not straight else 0
        lo,hi=(-half-x if mask&b else 0),(half+x if mask&a else 0)
        if not(mask&(a|b)): continue
        p.push(C@M@Tr(-half,0,0))   # pattern counted from the tile's edge, so neighbours carry it on
        if straight: run(p,s,half+lo,half+hi)
        else:
            if mask&a: run(p,s,half+g,half+hi)
            if mask&b: run(p,s,half+lo,half-g)
        p.pop()
    if not straight: p.push(C); joint(p,s,on); p.pop()
    return [0 if mask&8 else None,1 if mask&2 else None,None,None]
WALLS=dict(Palisade=0,MudBrickWall=1,StoneWall=2,FortifiedWall=3,CastleWall=4,BastionWall=5,StarFortWall=6,IroncladWall=7,ConcreteWall=8,ForceFieldWall=9,HardLightWall=10,RunewardWall=11,StarwardWall=12,SunwardWall=13,PhaseWall=14,CelestialWall=15,PrimordialWall=16,SeaWall=17,SeaStormBarrier=18,DisLevee=19,DisFloodBarrier=20)
# ---------------------------------------------------------------- gates
LEAF=["Wood","Wood3","Wood1","Wood","Wood1","Wood","Wood1","Iron3","Tactical","Neon","#7ae8ff","Rune","#4a69cc","Gold","Phase","#ff6af0","Prism"]
def leaf(p,s,x0,x1,z1,energy):
    m=LEAF[s]; w=x1-x0
    if energy: field(p,x0,x1,.04,z1,m); [p.box(((x0+x1)/2,-.03,z),(w,.012,.018),m+"!",0) for z in(.2,.42,.64)]; return
    n=max(2,round(w/.09)); [p.box((x0+(i+.5)*w/n,0,z1/2+.02),(w/n-.008,.06,z1-.04),ramp(m)[(0,1,2,1)[i%4]],.008) for i in range(n)]; [p.box(((x0+x1)/2,-.035,z),(w,.02,.05),"Gold" if s>10 else "Iron",.004) for z in(.16,z1-.16)]
def gate(p,s,i):
    ew,op=i<2,i%2; h=PH[s] or .8; H=max(1.12,h+.22); m=PM[s] or "Wood1"; en=s in(9,10,11,14,15,16); top={0:"Straw",1:"#b98450",2:"Stone3",4:"#6a2f3a",5:"#94482f"}.get(s,"Gold" if s>10 else ramp(m)[1])
    def tower(x,y,w,d):
        if s==0: [p.lathe([(.075,0),(.07,H),(.01,H+.13)],ramp("Wood")[j%3],(x+a*.06,y+b*.07,0),n=9) for j,(a,b) in enumerate(((-1,-1),(1,-1),(-1,1),(1,1)))]; return
        p.push(Tr(x,y,0)); 
        if s in(1,2,3,4,5,6): blocks(p,-w/2,w/2,H,d,m if s!=5 else "#b0503a",.18,.12)
        else: p.box((0,0,H/2),(w,d,H),m,.025); p.box((0,-d/2-.005,H*.5),(w*.3,.02,H*.6),(LEAF[s]+"!") if s>8 and s!=12 else "Gold" if s==12 else "Iron3",.004)
        p.box((0,0,H+.035),(w+.07,d+.08,.07),top,.015)
        if s in(3,4): [p.box((a*w*.33,b*d*.33,H+.13),(w*.3,d*.3,.13),m,.01) for a in(-1,1) for b in(-1,1)]
        elif s in(9,10,11,12,13,14,15,16): p.ball((0,0,H+.15),.085,(LEAF[s] if s not in(12,13) else "Solar")+"!",12)
        else: p.lathe([(w*.62,H+.07),(.01,H+.3)],top,(0,0,0),n=4,smooth=False)
        p.pop()
    if ew:
        for x in(.1,.9): tower(x,MID,.2,.46)
        z=.84; p.box((.5,MID,z+.1),(.62,.3,.17),top if s else "Wood1",.02); s in(4,3) and [p.box((.28+.147*j,MID,z+.24),(.09,.3,.12),m,.01) for j in range(4)]
        if not op: [ (p.push(Tr(0,MID-.05,0)),leaf(p,s,a,b,z,en),p.pop()) for a,b in((.2,.497),(.503,.8))]
        elif not en: [ (p.push(Tr(x,MID-.1,0)@Rz(a)),leaf(p,s,0,.3,z,en),p.pop()) for x,a in((.21,-80),(.79,-100))]
    else:
        ys=(MID-.5,MID+.5)
        if not op: p.box((.5,MID,.42),(.07,.9,.84),(LEAF[s]+"~") if en else LEAF[s],0)
        elif not en: [ (p.push(Tr(.5+.1*d,y,0)@Rz(0)),leaf(p,s,0 if d>0 else -.34,.34 if d>0 else 0,.8,en),p.pop()) for d,y in((1,MID+.3),(1,MID-.25))]
        for y in reversed(ys): tower(.5,y,.42,.3)
        p.box((.5,MID,.95),(.24,.8,.16),top if s else "Wood1",.02)
    return [None]*4
# ---------------------------------------------------------------- roads: tile coordinates, y scaled by Q when placed
ARM={1:(0,1),2:(1,0),4:(0,-1),8:(-1,0)}
def lines(mask):
    b=[q for q in(1,2,4,8) if mask&q]; C=(.5,.5)
    if len(b)==2 and b not in([1,4],[2,8]):
        (a0,a1),(b0,b1)=ARM[b[0]],ARM[b[1]]; cx,cy=.5+.5*(a0+b0),.5+.5*(a1+b1); s0,s1=math.atan2(.5+.5*a1-cy,.5+.5*a0-cx),math.atan2(.5+.5*b1-cy,.5+.5*b0-cx); d=(s1-s0+math.pi)%TAU-math.pi
        return [[(cx+.5*math.cos(s0+d*i/12),cy+.5*math.sin(s0+d*i/12)) for i in range(13)]],False,b
    if not b: return [[(.2,.5),(.8,.5)]],True,b
    if len(b)==1: d=ARM[b[0]]; return [[(.5+.5*d[0]*i/4,.5+.5*d[1]*i/4) for i in range(5)]],True,b
    if len(b)==2: d=ARM[b[0]]; return [[(.5+.5*d[0]*(1-i/4),.5+.5*d[1]*(1-i/4)) for i in range(9)]],False,b
    return [[(.5+.5*ARM[q][0]*i/4,.5+.5*ARM[q][1]*i/4) for i in range(5)] for q in b],False,b
def tang(P,i): a,b=P[max(0,i-1)],P[min(len(P)-1,i+1)]; l=math.hypot(b[0]-a[0],b[1]-a[1]); return ((b[0]-a[0])/l,(b[1]-a[1])/l)
def at(P,s):
    """Point and direction a fraction s along a line."""
    s*=len(P)-1; i=min(int(s),len(P)-2); f=s-i; a,b=P[i],P[i+1]; ta,tb=tang(P,i),tang(P,i+1); t=(ta[0]+(tb[0]-ta[0])*f,ta[1]+(tb[1]-ta[1])*f); l=math.hypot(*t); return a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f,t[0]/l,t[1]/l
def ribbon(p,P,hw,z,m,off=0,ext=True):
    P=list(P)
    if ext and EXT:
        for e in(0,-1):
            x,y=P[e]; t=tang(P,0 if e==0 else len(P)-1)
            if min(abs(x),abs(1-x),abs(y),abs(1-y))<1e-6: P.insert(0,(x-t[0]*.25,y-t[1]*.25)) if e==0 else P.append((x+t[0]*.25,y+t[1]*.25))
    v=[]
    for i,(x,y) in enumerate(P): t=tang(P,i); v+=[(x-t[1]*(off+hw),(y+t[0]*(off+hw))*Q,z),(x-t[1]*(off-hw),(y+t[0]*(off-hw))*Q,z)]
    p.add(v,[(2*i+1,2*i+3,2*i+2,2*i) for i in range(len(P)-1)],m)
def disc(p,r,z,m,c=(.5,.5)): p.add([(c[0]+r*math.cos(a),(c[1]+r*math.sin(a))*Q,z) for a in[i*TAU/28 for i in range(28)]],[tuple(range(28))],m)
def road(p,kind,mask):
    L,end,b=lines(mask); hw=.33; c,rim=dict(dirt=("#b08a58","#957044"),cobble=("Stone1","Stone0" if 0 else "#6f6a72"),macadam=("#a7a29a","#7f7a72"),asphalt=("#4a4c54","#8d8f94"),rail=("#8d857c","#756d65"),maglev=("#d4d8dc","#9aa2aa"))[kind]; hw=.29 if kind in("rail","maglev") else .33
    for m,w,z in((rim,hw+.045,.012),(c,hw,.02)):
        [ribbon(p,P,w,z,m) for P in L]
        if len(b)==1 or len(b)>2: disc(p,w,z,m) if len(b)==1 else p.add([(.5-w,(.5-w)*Q,z),(.5+w,(.5-w)*Q,z),(.5+w,(.5+w)*Q,z),(.5-w,(.5+w)*Q,z)],[(0,1,2,3)],m)
        if not b: [disc(p,w,z,m,q) for q in((.2,.5),(.8,.5))]
    for li,P in enumerate(L):
        ln=sum(math.dist(P[i],P[i+1]) for i in range(len(P)-1)); inner=len(b)>2
        if kind=="dirt": [ribbon(p,P,.045,.026,"#9a7446",o) for o in(-.14,.14)]; [p.ball((x-ty*o,(y+tx*o)*Q,.02),(.03,.025,.018),"Stone",6) for j in range(int(ln*7)) for x,y,tx,ty in[at(P,(j+.5)/int(ln*7))] for o in[(rnd(mask,li,j)-.5)*.56]]
        elif kind=="cobble":
            n=round(ln*8)
            for j in range(n):
                if inner and (j+.5)/n<.3 and li%2: continue
                x,y,tx,ty=at(P,(j+.5)/n)
                for i in range(5): o=(i-2+(.25 if j%2 else -.25))*.128; q=rnd(j,i,li); p.box((x-ty*o,(y+tx*o)*Q,.025),(ln/n-.018,.115*(Q if abs(tx)>.7 else 1),.04),ramp("Stone")[0 if q<.35 else 1 if q<.75 else 3],.012,Rz(math.degrees(math.atan2(ty,tx))))
        elif kind=="macadam": [p.ball((x-ty*o,(y+tx*o)*Q,.021),(.018,.015,.006),("#8f8a82","#bdb8b0")[j%2],5) for j in range(int(ln*46)) for x,y,tx,ty in[at(P,(j+.5)/int(ln*46))] for o in[(rnd(j,li,mask)-.5)*.6]]
        elif kind=="asphalt":
            [ribbon(p,P,.012,.026,"#e8e4d8",o) for o in(-.29,.29)] if not inner else None; n=round(ln*3)
            for j in range(n):
                if inner and j==0: continue
                S=[at(P,(j+.22+.56*q/3)/n)[:2] for q in range(4)]; ribbon(p,S,.017,.027,"#f0c040",ext=False)
        elif kind=="rail":
            n=round(ln*6)
            for j in range(n): x,y,tx,ty=at(P,(j+.5)/n); a=math.atan2(tx*Q,-ty); l=math.hypot(ty,tx*Q); p.box((x,y*Q,.04),(.48*l,.075,.045),ramp("Wood")[j%3],.01,Rz(math.degrees(a)))
            for o in(-.14,.14): ribbon(p,P,.02,.095,"Chrome",o); ribbon(p,P,.028,.066,"Iron",o)
        elif kind=="maglev": ribbon(p,P,.1,.05,"#b4bcc4"); ribbon(p,P,.05,.06,"Neon!"); [ribbon(p,P,.012,.03,"#7a848e",o) for o in(-.21,.21)]
    return [0,1,0,1]
ROADS=dict(TradeRoadDirt="dirt",TradeRoadCobble="cobble",TradeRoadMacadam="macadam",TradeRoadAsphalt="asphalt",TradeRailTrack="rail",TradeMaglevGuideway="maglev")
def aqueduct(p,mask):
    b=[q for q in(1,2,4,8) if mask&q] or [2,8]; z=.62; T="#e8d8b4"; X=[0 if 8 in b else None,1 if 2 in b else None,None,None]
    def pier(x,y,w=.13,d=.24): p.box((x,y,z/2),(w,d,z),T,.012); p.box((x,y,z-.04),(w+.05,d+.05,.06),"#d0bc92",.01); p.box((x,y,.03),(w+.05,d+.05,.06),"#d0bc92",.01)
    for q in b:
        dx,dy=ARM[q]; L=(.5 if dx else Q/2)+(.3*EXT if dx else .0); c=(.5+dx*L/2,MID+dy*L/2); s=(L,.34) if dx else (.3,L)
        p.box((*c,z+.08),(*s,.16),T,0); 
        if dx: 
            [p.box((.5+dx*(.15+L)/2,MID+o*.14,z+.2),(L-.15,.06,.1),"#f4e8cc",0) for o in(-1,1)]; p.box((c[0],MID,z+.185),(L,.22,.02),"Water",0); [p.box((c[0],MID-.18,z+o),(L,.03,.03),"#d0bc92",0) for o in(.02,.15)]; pier(.5+dx*.5,MID)
            x0,x1=(.565,.935) if dx>0 else (.065,.435); r=(x1-x0)/2; A=[(x0+r-r*math.cos(a),MID-.12,z-.24+.2*math.sin(a)) for a in[i*math.pi/10 for i in range(11)]]; p.add(A+[(x1,MID-.12,z),(x0,MID-.12,z)],[tuple(range(13))[::-1]],"#dcc89e")
        else: [p.box((.5+o*.12,MID+dy*(.17+L)/2,z+.2),(.06,L-.17,.1),"#f4e8cc",0) for o in(-1,1)]; p.box((.5,c[1],z+.185),(.18,L,.02),"Water",0); dy<0 and pier(.5,MID-Q/2+.1,.22,.12)
    p.box((.5,MID,z+.08),(.3,.34,.16),T,0); p.box((.5,MID,z+.185),(.18,.22,.024),"Water",0); pier(.5,MID,.2 if len(b)!=2 else .13)
    for q,(w,d,ox,oy) in {1:(.3,.06,0,.14),4:(.3,.06,0,-.14),2:(.06,.34,.12,0),8:(.06,.34,-.12,0)}.items():
        if q not in b: p.box((.5+ox,MID+oy,z+.2),(w,d,.1),"#f4e8cc",0)
    return X
def bridge(p,s,i):
    """0 pad, 1 west end, 2 east-west, 3 east end, 4 south end, 5 north-south, 6 north end, 7/8 single."""
    ew=i in(0,1,2,3,7); wo,eo=i in(0,2,3),i in(0,1,2); no,so=i in(0,4,5),i in(0,5,6); z=.07; pad=i==0
    if s==0:
        for j in range(11):
            u=(j+.5)/11; o=(rnd(j,1)-.5)*.42; x,y=(u,.5+o) if ew else (.5+o,u); p.ball((x,y*Q,WL+.02),(.085+.03*rnd(j,5),.075,.07),ramp("Stone")[j%4],8)
        [p.ball((x,y*Q,WL-.01),(.24,.2,.025),"#d8bc84",12) for x,y in(((.25,.5),(.75,.45)) if ew else ((.5,.25),(.5,.75)))]; return [0,1,None,None]
    D=("","Wood3","#b0a89c","#8a4a34","#9aa2aa","Synth")[s]; R=("","Wood1","#8d867c","Iron","#5a6a7a","Neon!")[s]; lo,hi=(-.2*EXT if (ew and wo) else 0),(1+.2*EXT if (ew and eo) else 1); ylo,yhi=(-.12*0 if so else 0),1; hw=.36
    if ew:
        a,b=(lo,hi); y0,y1=((0,Q) if pad else (MID-hw*Q,MID+hw*Q)); w=y1-y0; p.box(((a+b)/2,(y0+y1)/2,z-.05),(b-a,w,.1),ramp(D)[1] if s!=5 else "#c8d4dc",0)
        if s==1: [p.box((u,(y0+y1)/2,z+.012),(.118,w+.05,.04),ramp(D)[(0,1,0,2)[j%4]],.01) for j,u in every(a,b,8)]
        elif s==2: [p.box((u,y0+(r+.5)*w/6,z+.005),(.235,w/6-.02,.03),ramp("Stone")[(j+r*3)%3],.01) for r in range(6) for j,u in every(a,b,4,.5 if r%2 else 0) if a+.05<u<b-.05]
        elif s==3: [p.box((u,(y0+y1)/2,z+.008),(.115,w,.03),ramp("Wood")[(j%3)],.006) for j,u in every(a,b,8)]
        elif s==4: p.box(((a+b)/2,(y0+y1)/2,z+.008),(b-a,w-.12,.02),"#4a4c54",0); [p.box((u,(y0+y1)/2,z+.021),(.16,.03,.006),"#f0c040",.0) for _,u in every(a,b,3)]
        elif s==5: p.box(((a+b)/2,(y0+y1)/2,z+.006),(b-a,w*.7,.02),"#7ae8ff~",0); [p.box((u,(y0+y1)/2,z+.018),(.02,w*.7,.006),"Neon!",0) for _,u in every(a,b,4)]
        # what is seen below the front edge
        if s==2: blocksx=[(0,.5),(.5,1)]; [p.add([(x0+.25-.2*math.cos(t),y0-.012,WL-.1+.24*math.sin(t)) for t in[k*math.pi/8 for k in range(9)]],[tuple(range(9))[::-1]],"#2c4a5c") for x0,_ in blocksx]; p.box(((a+b)/2,y0+.03,-.16),(b-a,.06,.42),"#958d82",0)
        elif s==1: [p.rod((u,y0+.04,WL-.25),(u,y0+.04,z+.0),.045,"Wood1") for _,u in every(a,b,2)]; p.box(((a+b)/2,y0,z-.06),(b-a,.05,.07),"Wood1",0)
        else: [p.box((u,y0+.05,-.18),(.1,.12,.5),("Iron","#b4b1aa","Synth")[s-3],.01) for _,u in every(a,b,1)]; p.path([(a+(b-a)*k/24,y0-.0,z-.05-.2*abs(math.sin(math.pi*(a+(b-a)*k/24-.5)))) for k in range(25)] ,.022,"Neon!" if s==5 else R)
        if not pad:
            for y in(y0,y1):
                h=.17; p.box(((a+b)/2,y,z+h),(b-a,.05 if s!=2 else .1,.045),R,0)
                if s==2: p.box(((a+b)/2,y,z+h/2),(b-a,.08,h),"#a29a8f",0)
                elif s==3: [p.path([(u-.125,y,z),(u,y,z+h),(u+.125,y,z)],.012,R) for _,u in every(a,b,4) if a+.12<u<b-.12]
                else: [p.box((u,y,z+h/2),(.045,.045,h),R,.004) for _,u in every(a,b,4)]
            for x,on in((0,not wo),(1,not eo)):
                if on: [p.box((x+(.06 if x==0 else -.06),y,z+.12),(.13,.14,.34),{1:"Wood1",2:"#8d867c",3:"Iron",4:"#5a6a7a",5:"Synth"}[s],.02) for y in(y0,y1)]
    else:
        x0,x1=.5-hw,.5+hw; p.box((.5,MID,z-.05),(2*hw,Q,.1),ramp(D)[1] if s!=5 else "#c8d4dc",0)
        if s in(1,3): [p.box((.5,u*Q,z+.012),(2*hw+(.04 if s==1 else 0),.118*Q,.04),ramp("Wood3" if s==1 else "Wood")[(0,1,0,2)[j%4]],.008) for j,u in every(0,1,8)]
        elif s==2: [p.box((x0+(c+.5)*2*hw/4,u*Q,z+.005),(2*hw/4-.02,.158*Q,.03),ramp("Stone")[(j+c*3)%3],.01) for c in range(4) for j,u in every(0,1,6)]
        elif s==4: p.box((.5,MID,z+.008),(2*hw-.1,Q,.02),"#4a4c54",0); [p.box((.5,u*Q,z+.021),(.025,.2,.006),"#f0c040",0) for _,u in every(0,1,3)]
        elif s==5: p.box((.5,MID,z+.006),(1.4*hw,Q,.02),"#7ae8ff~",0); [p.box((.5,u*Q,z+.018),(1.4*hw,.02,.006),"Neon!",0) for _,u in every(0,1,4)]
        for x in(x0,x1): p.box((x,MID,z+.17),(.05 if s!=2 else .09,Q,.045),R,0); s==2 and p.box((x,MID,z+.08),(.07,Q,.17),"#a29a8f",0); s!=2 and [p.box((x,u*Q,z+.085),(.045,.045,.17),R,.004) for _,u in every(0,1,4)]
        if not so: p.box((.5,.02,-.14),(2*hw,.06,.4),{1:"Wood1",2:"#958d82",3:"Iron",4:"#b4b1aa",5:"Synth"}[s],0)
        for y,on in((.06,not so),(Q-.06,not no)):
            if on: [p.box((x,y,z+.12),(.14,.13,.34),{1:"Wood1",2:"#8d867c",3:"Iron",4:"#5a6a7a",5:"Synth"}[s],.02) for x in(x0,x1)]
    return [0 if wo and ew else None,1 if eo and ew else None,None,None]
BRIDGES=dict(RiverFord=0,RiverBridgeWood=1,RiverBridgeStone=2,RiverBridgeIron=3,RiverBridgeSteel=4,RiverBridgeEnergy=5)
def main():
    a=sys.argv[sys.argv.index("--")+1:]; out=a[0]; INFO=json.load(open(os.path.join(HERE,"buildings.json"))); gates=[n for n in INFO if "Gate" in n and INFO[n]["size"]==[1,1]]; AG=list(AGE); J={}
    for n,s in WALLS.items(): J[n]=(MASKS,lambda p,i,s=s:wallpart(p,s,i),(.75,.6,2.7,3.0))
    for n in gates: J[n]=(4,lambda p,i,s=AG.index(INFO[n]["age"]):gate(p,s,i),(.45,.3,1.9,2.4))
    for n,s in ROADS.items(): J[n]=(16,lambda p,i,s=s:road(p,s,i),(.35,.35,1.7,1.7))
    J["UtlAqueduct"]=(16,aqueduct,(.5,.35,2.2,2.5))
    for n,s in BRIDGES.items(): J[n]=(9,lambda p,i,s=s:bridge(p,s,i),(.5,.45,2.2,2.3))
    print("gates",[(n,AG.index(INFO[n]["age"])) for n in gates]); names=a[1].split(",") if len(a)>1 else [n for n in J if not os.path.exists(os.path.join(out,n,"info.json"))]
    names=[n for n in names if n in J] if names!=["gates"] else gates
    setup(24,False); bad=[]
    for n in names:
        t0=time.time(); N,fn,(ax,ay,w,h)=J[n]
        try:
            g=Grid(os.path.join(out,n,"piece"),w,h,PX,ax,ay,len(N) if isinstance(N,list) else N); g.flat=(.4,.3) if n not in ROADS else None; crop=[]; M=Matrix.Rotation(AZ,4,"Z")
            for i in(N if isinstance(N,list) else range(N)): p=Part("t"); crop.append(fn(p,i)); o=p.build(); bake(o,M); g.snap(f"P{i}"); o.hide_render=True
            g.finish(); [bpy.data.objects.remove(o) for o in list(bpy.context.scene.collection.objects) if o.type=="MESH" and not o.is_shadow_catcher]; json.dump(dict(tile=True,pieces=N if isinstance(N,list) else list(range(N)),crop=crop),open(os.path.join(out,n,"info.json"),"w")); print("TILE",n,round(time.time()-t0,1),flush=True)
        except Exception: bad.append(n); print("FAIL",n); traceback.print_exc()
    print("BAD",bad)
if __name__=="__main__": main()
