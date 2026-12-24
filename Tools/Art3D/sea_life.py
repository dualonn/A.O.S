"""Peaceful things at sea: merchant ships by the port's tier, fishing boats, whales, rays and shoals. Drawn like the trade wagons: they only ever move."""
from core import *
import beasts
Tr=lambda x,y=0,z=0:Matrix.Translation((x,y,z) if not isinstance(x,tuple) else x)
from machines import wake,boat,crewmen,sail,boatst,flag,smoke,prism,barrel,Canoe
def crates(p,xs,z,b,m=("Wood","Wood3","Leather"),s=.26,y=.0): [p.box((x,y+(.12 if i%2 else -.12),z+b+s/2),(s,s,s),m[i%len(m)],.02) for i,x in enumerate(xs)]
def Ship0(p,st,T,r):
    b=boatst(st); wake(p,1.35,.5); boat(p,1.35,.48,.46,"Wood",.42,.42,b); sail(p,.05,.72+b,1.15,1.0,["Linen3","Blue"]*2+["Linen3"],st); flag(p,.05,0,1.85+b,T,st,.22); [p.lathe([(.1,0),(.13,.12),(.07,.28),(.08,.32)],"Roof",(x,y,.3+b),n=12) for x,y in((-.55,-.15),(-.35,.12),(.6,-.12),(.8,.1))]; crewmen(p,[-1.0],T,.3+b); 
def Ship1(p,st,T,r):
    b=boatst(st); wake(p,1.5,.55); boat(p,1.5,.52,.62,"Wood3",.35,.3,b); p.box((-1.12,0,.95+b),(.62,.72,.28),"Wood",.02); [p.box((-1.36+.24*i,-.37,1.12+b),(.12,.05,.12),"Wood3",.01) for i in range(3)]; sail(p,.1,.95+b,1.35,1.2,["Red","Linen3"]*2+["Red"],st); flag(p,.1,0,2.3+b,T,st,.24); crates(p,(-.5,.55,.85),.45,b); crewmen(p,[-1.1],T,1.08+b)
def Ship2(p,st,T,r):
    b=boatst(st); wake(p,1.9,.6); boat(p,1.9,.56,.64,"Wood",.48,.4,b,trim="Gold"); p.box((-1.35,0,.97+b),(.8,.82,.36),"Wood3",.03); [p.box((-1.6+.25*i,-.42,.95+b),(.12,.02,.13),"Glow!",.004) for i in range(3)]; p.path([(-1.2,-.555,.42+b),(0,-.57,.38+b),(1.2,-.42,.44+b)],.035,"Gold")
    for x,h,w in((-.95,.75,.75),(.0,1.0,1.1),(.95,.75,.8)): sail(p,x,.97+b,w*1.15,h*.8,["Linen3"]*5,st); sail(p,x,.97+h*.86+b,w*.85,h*.62,["Linen3","Linen3","Blue","Linen3","Linen3"],st); flag(p,x,0,1.0+h*1.55+b,T,st,.22)
    p.rod((1.75,0,.95+b),(2.4,0,1.3+b),.035,"Wood"); crates(p,(-.45,.45,.65),.6,b); crewmen(p,[1.3],T,.62+b)
def Ship3(p,st,T,r):
    b=boatst(st); wake(p,2.0,.52); boat(p,2.0,.48,.6,"Coal",.1,.24,b,"Wood3","Red"); p.box((0,0,.6+b),(2.9,.66,.06),"Wood3",.01); p.box((-.2,0,.82+b),(1.3,.52,.4),"Linen3",.03); [p.box((-.7+.2*i,-.265,.84+b),(.11,.02,.13),"Glow!",.004) for i in range(6)]; p.box((.3,0,1.14+b),(.4,.5,.26),"Wood",.02)
    for x in(-.6,-.1): p.lathe([(.13,1.0),(.12,1.8),(.14,1.83)],"Red",(x,0,b),n=16); p.ring((x,0,1.78+b),.13,.045,"Coal"); smoke(p,x,0,2.0+b,st,"Stone",1.1)
    p.rod((1.15,0,.6+b),(1.15,0,1.7+b),.03,"Wood"); p.rod((1.15,0,1.0+b),(1.6,0,1.5+b),.022,"Wood"); crates(p,(.85,1.3),.6,b); flag(p,-1.75,0,.65+b,T,st,.3)
def Ship4(p,st,T,r):
    b=boatst(st); wake(p,2.25,.6); boat(p,2.25,.56,.62,"Blue1",.02,.2,b,"Iron","Linen3"); p.box((0,0,.62+b),(3.5,.9,.06),"Iron",.01); C=("Red","Blue","Green","Gold","Roof","Linen")
    for i in range(5):
        for j in range(2):
            for z in range(1+(i*7+j*3)%3 if i else 2): p.box((-.75+.52*i,(j-.5)*.42,.82+.32*z+b),(.5,.4,.3),C[(i*2+j*3+z)%6],.012); p.box((-.75+.52*i,(j-.5)*.42-.203,.82+.32*z+b),(.44,.006,.24),C[(i*2+j*3+z)%6]+"1",.004)
    p.box((-1.5,0,1.1+b),(.5,.84,.95),"Linen3",.03); p.box((-1.24,0,1.42+b),(.02,.76,.14),"Coal1",.004); [p.box((-1.5,-.425,.85+.2*i+b),(.36,.012,.07),"Glow!",.003) for i in range(3)]; p.lathe([(.12,1.5),(.11,1.95)],"Red",(-1.62,0,b),n=14); smoke(p,-1.62,0,2.1+b,st,"Stone",.8)
def Ship5(p,st,T,r):
    b=.16+boatst(st)*1.4; wake(p,1.9,.5); p.ball((0,0,b+.14),(2.05,.58,.2),"Synth",28); p.ring((0,0,b+.12),1,.04,"Neon!",sq=(2.0,.58),n=44); [p.box((-.95+.5*i,0,b+.44),(.46,.62,.3),("Synth3","Blue","Synth3","Gold")[i],.05) for i in range(4)]; [p.box((-.95+.5*i,-.315,b+.44),(.3,.012,.05),"Neon!",.004) for i in range(4)]; p.ball((1.2,0,b+.32),(.5,.34,.26),"Mana~",20); [p.rod((-1.9,q*.28,b+.2),(-2.15-.06*math.sin(st["t"]*TAU*2),q*.28,b+.2),.09,"Neon3!",.02) for q in(-1,1)]
def Ship6(p,st,T,r):
    b=.45+boatst(st)*2; p.ball((0,0,.02),(1.7,.45,.012),"Water3",30); beasts.loft(p,[((x,0,b+.18),a,a*.5) for x,a in((-1.9,.1),(-1.4,.42),(0,.56),(1.2,.4),(2.0,.03))],"Starmetal",18); [p.crystal((-.9+.6*i,0,b+.4),.15,.55,"Mana") if hasattr(p,"crystal") else p.rod((-.9+.6*i,0,b+.35),(-.9+.6*i,0,b+.95),.15,"Mana!",.01,6) for i in range(4)]; p.path([(-1.5,-.44,b+.24),(0,-.57,b+.2),(1.2,-.41,b+.22)],.03,"Gold"); a=st["t"]*TAU; p.ring((0,0,b+.45),1.15,.03,"Mana3!",(.25*math.cos(a),.25*math.sin(a),1),n=44,sq=(1,.6))
def Fishing0(p,st,T,r): Canoe(p,st,T,r); p.ball((.25,0,.3),(.2,.13,.09),"Steel3",9); p.path([(-.6,.2,.4),(-.95,.5,.95)],.016,"Wood3"); p.path([(-.95,.5,.95),(-1.0,.62,.05)],.007,"Linen3")
def Fishing1(p,st,T,r):
    b=boatst(st); wake(p,1.05,.4); boat(p,1.05,.36,.36,"Blue",.12,.2,b,trim="Linen3"); sail(p,.15,.6+b,.85,.95,["Linen3","Linen"]*2,st); crewmen(p,[-.6],T,.2+b,hat="Straw"); [p.path([(-1.0,q*.2,.42+b),(-1.35,q*.25,.2),(-1.7,q*.12,.02)],.012,"Straw") for q in(-1,0,1)]; [p.ball((-1.35-.12*i,.22*math.sin(i*2),.04),.045,"Red3",7) for i in range(4)]
def Fishing2(p,st,T,r):
    b=boatst(st); wake(p,1.35,.44); boat(p,1.35,.4,.46,"Green",.06,.24,b,trim="Linen3"); p.box((.35,0,.72+b),(.5,.46,.5),"Linen3",.03); p.box((.61,0,.82+b),(.02,.4,.14),"Coal1",.004); p.box((.35,0,1.0+b),(.6,.54,.05),"Red",.01); p.lathe([(.08,.95),(.07,1.4)],"Coal",(.2,0,b),n=12); smoke(p,.2,0,1.5+b,st,"Stone",.7); p.rod((-.65,0,.4+b),(-.75,0,1.4+b),.03,"Wood"); p.rod((-.75,0,1.35+b),(-1.35,0,1.1+b),.022,"Wood"); [p.path([(-1.35,0,1.1+b),(-1.5,q*.3,.5),(-1.75,q*.2,.02)],.012,"Straw") for q in(-1,0,1)]; crates(p,(-.35,-.15),.42,b,s=.2); crewmen(p,[-.95],T,.28+b,hat="Gold")
def Fishing3(p,st,T,r):
    b=.12+boatst(st)*1.3; wake(p,1.2,.4); beasts.loft(p,[((x,0,b+.14),a,a*.5) for x,a in((-1.2,.18),(-.8,.36),(.3,.38),(1.0,.22),(1.35,.02))],"Synth3",16); p.ball((.35,0,b+.34),(.36,.24,.2),"Mana~",16); p.box((-.55,0,b+.4),(.5,.42,.18),"Steel3",.03); [p.ball((-.65+.12*i,.08*(i%3-1),b+.52),(.09,.04,.04),"Steel3",7) for i in range(4)]; p.ring((0,0,b+.1),1,.03,"Neon!",sq=(1.2,.4),n=36); [p.path([(-1.1,q*.2,b+.2),(-1.6,q*.25,.02)],.014,"Neon!") for q in(-1,1)]
def Whale(p,st,T,r):
    t=st["t"]; w=math.sin(t*TAU); up=.06*w; m="Blue1"; p.ball((0,0,.01),(2.0,.8,.012),"Water3",30); beasts.loft(p,[((x,0,z+up*(1-abs(x)*.3)),a,b_) for x,z,a,b_ in((1.75,.12,.12,.1),(1.5,.2,.45,.34),(.9,.26,.62,.5),(.1,.26,.6,.52),(-.8,.18,.38,.34),(-1.5,.08+.08*w,.17,.14),(-1.85,.1+.14*w,.08,.05))],"Water1" if 0 else m,20)
    [p.slab([(0,0),(-.3,.55),(-.5,.62),(-.32,0)],(-1.75,0,.12+.16*w),(1,0,0),(0,q,.25+.3*w),.05,m) for q in(-1,1)]; p.slab([(0,0),(-.28,.2),(-.3,0)],(-.55,0,.55+up),(1,0,0),(0,0,1),.05,m); [p.slab([(0,0),(-.45,.5),(-.55,.42),(-.3,0)],(.75,q*.5,.12+up),(1,0,0),(0,q,-.1+.15*w),.06,m) for q in(-1,1)]; [p.ball((1.2,q*.52,.28+up),.05,"#ffffff",8) for q in(-1,1)]; [p.path([(1.7,-.1-.08*j,.1+up),(1.2,-.42-.05*j,.14+up-.03*j)],.012,"Linen3") for j in range(3)]
    for i in range(9): u=(t*2+i/9)%1; a=i*2.4; k=.5*u; p.ball((.75-.1*u+k*.5*math.cos(a),k*.45*math.sin(a),.78+up+.95*math.sin(u*2.4)),(.07+.07*u)*(1.05-u),"#ffffff",7)
def Ray(p,st,T,r):
    t=st["t"]; F=lambda q,u:.3*u*math.sin(t*TAU-u*1.6)
    for k,(ox,oy,s) in enumerate(((0,0,1),(-1.3,.75,.62),(-1.2,-.85,.7))):
        p.push(Tr((ox,oy,.38+.08*k))@Matrix.Scale(s,4))
        for q in(-1,1): N=[(j/6) for j in range(7)]; p.add([(.75-.75*u*u-(0 if e else 1.1-.75*u),q*1.35*u,F(q,u)) for u in N for e in(1,0)],[(2*j,2*j+1,2*j+3,2*j+2) for j in range(6)],"Aether",True); p.path([(.75-.75*u*u,q*1.35*u,F(q,u)) for u in N],.03,"Mana3!",.012)
        beasts.loft(p,[((x,0,.02),a,a*.45) for x,a in((.85,.03),(.55,.17),(0,.2),(-.45,.05))],"Aether1",12); p.path([(-.4-.25*j,.08*math.sin(t*TAU-j),.02) for j in range(6)],.035,"Mana3!",.006); [p.ball((.55,q*.13,.1),.035,"#ffffff!",7) for q in(-1,1)]; p.pop()
def Shoal(p,st,T,r):
    t=st["t"]
    for i in range(11): a=t*TAU/11*1+i*TAU/11; x,y=1.2*math.cos(a),.72*math.sin(a); d=V((-1.2*math.sin(a),.72*math.cos(a),0)).normalized(); p.rod(tuple(V((x,y,.02))-d*.17),tuple(V((x,y,.02))+d*.17),.03,"Blue1",.07,8)
    for i in range(3):
        u=(t+i/3)%1; x0,y0=(-.6,.1,.65)[i],(.2,-.4,.25)[i]
        if u<.6: v=u/.6; z=.75*math.sin(v*math.pi); x=x0+.6*(v-.5); c=math.cos(v*math.pi)*.75; p.push(Tr((x,y0,z))@Matrix.Rotation(-math.atan2(c*1.3,.6),4,"Y")); beasts.loft(p,[((q,0,0),a,a*1.5) for q,a in((-.2,.012),(-.1,.05),(.06,.075),(.2,.015))],"Steel3",9); p.slab([(0,0),(-.13,.11),(-.13,-.11)],(-.17,0,0),(1,0,0),(0,0,1),.02,"Blue3"); p.pop()
        else: p.ring((x0+.3,y0,.02),.1+.5*(u-.6),.02,"#ffffff",n=18,m=5)
def Oysters(p,st,T,r):
    p.ball((0,0,.004),(1.3,.85,.006),"Sand1",26); rg=random.Random(3)
    for i in range(11): x,y=rg.uniform(-.95,.95),rg.uniform(-.55,.55); p.ball((x,y,.04),(.17,.14,.06),"Stone",10); p.push(Tr((x-.06,y+.08,.07))@Matrix.Rotation(-.7,4,"X")); p.ball((0,0,.05),(.17,.13,.04),"Stone3",10); p.pop(); i%2 or p.ball((x+.02,y-.03,.12),.045,"#ffffff",8)
    a=st["t"]; p.ball((.3,.1,.16),.05+.03*math.sin(a*TAU),"#ffffff!",7)
ALL=dict(Ship0=Ship0,Ship1=Ship1,Ship2=Ship2,Ship3=Ship3,Ship4=Ship4,Ship5=Ship5,Ship6=Ship6,Fishing0=Fishing0,Fishing1=Fishing1,Fishing2=Fishing2,Fishing3=Fishing3,SeaWhale=Whale,SeaGlassRay=Ray,SeaShoal=Shoal,SeaOysters=Oysters)
