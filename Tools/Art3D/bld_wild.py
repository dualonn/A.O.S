"""What stands in the wilds (raider camps, sites, natural wonders), and the arcane buildings drawn last. Levels are looks: camps go by age, wonders by kind."""
from kit import *
from bld_late import spire,hall,up,glowpool,stones,ring3,portal,floaters,beam,H,WALL
import machines as MC
R={}; INFO={}
def B(f): R[f.__name__]=f; return f
def wild(name,size,n=1,age="MedievalAge"): INFO[name]=dict(age=age,size=[size,size],ups=[""]*(n-1))
# ---------- the four arcane buildings ----------
@B
def SkyshipDock(k):
    k.yard("Stone1"); k.pave(.25,.25,2.5,1.0,"Stone3"); z=spire(k,.75,2.7,.42,2.0,None,"none",win=4,bands=4); k.cyl(.75,2.7,z,.55,.1,k.T); k.cone(.75,2.7,z+.1,.42,.6,k.S[2],"tile"); k.p.box((1.25,2.55,1.62),(1.0,.34,.07),"Wood",.01); [k.p.rod((.95+.4*i,2.4,1.65),(.95+.4*i,2.4,1.85),.018,k.T) for i in range(3)]; k.p.rod((.95,2.4,1.85),(1.75,2.4,1.85),.018,k.T); k.p.path([(.8,2.6,1.2),(1.3,2.55,1.4),(1.6,2.55,1.6)],.05,"Wood1")
    b=.05*k.w(1); k.a.push(Tr(1.95,2.15,1.55+b)@Rz(-14)); q=k.a; MC.beasts.loft(q,[((x,0,0),a,a*.62) for x,a in((-.85,.12),(-.6,.24),(.1,.28),(.6,.2),(.9,.03))],"Steel",14); q.box((-.1,0,.16),(1.1,.4,.05),"Wood3",.01); q.box((-.55,0,.28),(.3,.34,.2),k.S[0] and "Moonstone",.03); [q.ball((-.5+.3*i,-.27,.02),.035,"Mana3!",7) for i in range(4)]; [q.slab([(-.25,0),(.2,0),(-.05,.42),(-.32,.42)],(-.1,s*.24,.02),(1,0,0),(0,s*.95,.3),.03,"Mana") for s in(-1,1)]; q.rod((.1,0,.18),(.1,0,.85),.025,"Wood1"); q.add([(.1,-.3,.32),(.1,.3,.32),(.22,.26,.8),(.22,-.26,.8)],[(0,1,2,3)],"Blue"); q.ball((-.88,0,.0),.1,"Mana3!",10); k.a.pop()
    k.p.path([(1.4,2.45,1.62),(1.55,2.35,1.45),(1.7,2.25,1.5)],.014,"Linen1"); H(k,1.75,2.75,1.0,.8,.55,roof="hip",rh=.4,nw=2); k.crates(.4,.55,4); k.gems(2.55,.55,"Mana",6); [k.lamp(q,.35,.55) for q in(.2,2.8)]
    if k.lv>1: k.p.box((1.5,.85,.08),(1.2,.6,.1),"Steel",.02); [k.p.rod((1.0+.33*i,.85,.1),(1.0+.33*i,.85,.34),.05,"Steel3") for i in range(4)]
    if k.lv>2: [k.p.box((2.0+.0*i,.42+.16*i,.2+.0*i),(.5,.05,.34),"Mana!",.01) for i in range(2)]; k.crystal(.3,1.5,.5,.1,.4,"Mana",True)
@B
def SpellbladeHall(k):
    k.yard("Stone1"); hall(k,.3,1.3,2.4,.95,.8,"hip",nw=8,rh=.55); k.cyl(1.5,.78,0,.3,.1,"Stone3",.26); k.p.slab([(-.075,0),(.075,0),(.075,1.05),(0,1.28),(-.075,1.05)],(1.5,.78,.42),(1,0,0),(0,0,1),.035,"Steel3"); k.p.box((1.5,.755,.95),(.03,.012,.8),"Mana!",.002); k.p.box((1.5,.78,.42),(.42,.08,.07),k.T,.015); k.p.rod((1.5,.78,.1),(1.5,.78,.42),.04,"Leather1"); k.p.ball((1.5,.78,.12),.07,k.T,10)
    [k.a.box((1.5+.36*math.cos(a),.78+.3*math.sin(a),.75+.07*math.sin(a*2)),(.05,.03,.1),"Mana3!",.004) for a in[i*TAU/4+k.t*TAU/4 for i in range(4)]]; k.dummy(.55,.6,"Steel"); k.dummy(2.45,.6,"Steel"); k.rack(.95,.28,"sword",.4,4)
    k.lv>1 and (k.dummy(.85,.42,"Steel"),k.rack(1.9,.28,"sword",.4,4)); k.lv>2 and [k.p.rod((q,1.0,0),(q,1.0,.5),.11,"Steel",.08,12) for q in(.35,2.65)]; k.lv>2 and [k.p.ball((q,1.0,.58),.09,"Mana!",10) for q in(.35,2.65)]; k.lv>3 and [k.banner(q,1.27,.72,.2,.45,"Purple") for q in(.75,2.25)]
@B
def SpireOfLights(k):
    k.yard("Stone1"); z=spire(k,1,1.55,.5,2.1,None,"none",win=7,bands=5,r2=.34); [k.p.ball((1+.41*math.cos(a),1.55+.41*math.sin(a),zz),.035,k.G,7) for i,zz in enumerate((.6,.95,1.3,1.65)) for a in[-2.7+.55*j+.2*i for j in range(5)]]
    k.p.lathe([(.34,z),(.52,z+.1),(.5,z+.16),(.3,z+.18)],k.T,(1,1.55,0),n=26); [k.p.rod((1+.44*math.cos(a),1.55+.44*math.sin(a),z+.13),(1+.24*math.cos(a),1.55+.24*math.sin(a),z+.5),.03,k.T,.008) for a in[i*TAU/6 for i in range(6)]]; k.crystal(1,1.55,z+.68,.18,.62,"Mana",True); k.a.ring((1,1.55,z+.66),.33,.018,"Mana3!",(.35*math.cos(k.t*TAU),.35*math.sin(k.t*TAU),1),n=30)
    for q in range(min(2,k.lv-1)): a=(-2.3,-.75)[q]; x,y=1+.62*math.cos(a),1.55+.55*math.sin(a); k.p.lathe([(.05,.75),(.2,.92),(.2,1.25)],WALL[k.S[0]],(x,y,0),n=16); k.cone(x,y,1.25,.25,.34,k.S[2],"tile"); k.p.box((x,y-.19,1.08),(.09,.03,.17),k.G,.01)
    k.garden(.2,.4,.45,.25); k.garden(1.35,.4,.45,.25); k.lamp(.3,.8,.45); k.lamp(1.7,.8,.45)
@B
def StarfallSpire(k):
    k.yard(x0=.2,x1=1.8,y0=.35); k.p.lathe([(.62,0),(.55,.18)],k.T,(1,1.45,0),n=8,smooth=False); z=spire(k,1,1.45,.4,1.45,None,"none",win=2,r2=.2); k.p.lathe([(.2,z),(.09,z+.5),(.012,z+1.15)],"Moonstone3",(1,1.45,0),n=18); [k.p.path([(1+.42*math.cos(a),1.45+.42*math.sin(a),.1),(1+.42*math.cos(a),1.45+.42*math.sin(a),.8),(1+.2*math.cos(a),1.45+.2*math.sin(a),1.2)],.045,k.T,.02) for a in(-2.6,-.55,.8,2.3)]
    a=k.t*TAU; x,y=1+.42*math.cos(a),1.45+.36*math.sin(a); k.a.star((x,y,z+.92),.15,.065,(1,0,0),(0,.35,.94),.07,"Glow3!"); k.a.path([(1+.42*math.cos(a-j*.16),1.45+.36*math.sin(a-j*.16),z+.92) for j in range(1,9)],.05,"Glow!",.004,6); k.p.ring((1,1.45,z+.35),.24,.02,k.G,n=26)
    k.gems(.4,.75,"Glow",5,.8); k.lv>1 and k.p.ring((1,1.45,z+.62),.32,.018,k.T,(.2,-.2,1),n=28); k.lv>2 and [k.p.ball((q,.62,.1),.1,"Rock",8) for q in(1.45,1.68)]; k.lv>2 and k.p.ball((1.56,.55,.13),.07,"Fire!",8)
# ---------- raider camps, by age ----------
def skull(k,x,y,z=0,s=1): k.p.ball((x,y,z+.06*s),(.06*s,.06*s,.055*s),"Bone3",10); k.p.box((x,y-.04*s,z+.02*s),(.06*s,.05*s,.04*s),"Bone",.008); [k.p.ball((x+q*.024*s,y-.052*s,z+.065*s),.016*s,"Coal0",6) for q in(-1,1)]
def pole(k,x,y,h=.9): k.p.rod((x,y,0),(x,y,h),.025,"Wood1"); skull(k,x,y,h-.02,1.2); k.flag(x,y,h*.85,"Red")
wild("WildCamp",3,6)
@B
def WildCamp(k):
    k.yard("#a98a5c",x0=.1,y0=.15,x1=2.9,y1=3.7,rim=False); a=k.lv
    if a<=3:
        k.fire(1.5,1.55,0,1.25); [k.logs(x,y,1,.5) for x,y in((.85,1.35),(1.75,1.0))]
    if a==1:
        [k.tent(x,y,.95,.85,.72,m) for x,y,m in((.25,2.3,"Leather3"),(1.75,2.45,"Leather"),(2.0,1.2,"Leather3"))]; [k.p.rod((.3+.05*i,.9,0),(.4-.05*i,.92,.75),.022,"Wood1") for i in(0,2)]; k.p.slab([(-.2,0),(.2,0),(.24,.4),(-.24,.4)],(.4,.88,.25),(1,0,0),(0,0,1),.02,"Fur"); k.rocks(2.6,.6); skull(k,1.15,.7); pole(k,.35,1.7)
    elif a==2:
        k.stakes(.2,3.6,2.85,3.6,.6); k.stakes(.2,2.0,.2,3.6,.6); k.stakes(2.85,2.0,2.85,3.6,.6); [k.tent(x,y,.9,.9,.7,m,st) for x,y,m,st in((.4,2.4,"Red1","Red"),(1.7,2.5,"Leather3",None))]; k.rack(2.1,1.25,"spear",.5,5); k.rack(.4,1.2,"sword",.4,4); pole(k,1.5,3.3,1.2); k.sacks(2.4,.65,5); k.pots(.5,.6,3); skull(k,1.45,.6)
    elif a==3:
        k.stakes(.2,3.6,2.85,3.6,.75); k.stakes(.2,1.6,.2,3.6,.75); k.stakes(2.85,1.6,2.85,3.6,.75); [k.tent(x,y,1.0,.95,.85,m,st) for x,y,m,st in((.4,2.4,"Red","Coal"),(1.65,2.5,"Coal1","Red"))]; k.p.rod((2.5,1.6,0),(2.5,1.6,1.15),.05,"Wood1"); [k.p.rod((2.5+q*.25,1.6+w*.22,0),(2.5+q*.16,1.6+w*.14,1.1),.035,"Wood") for q in(-1,1) for w in(-1,1)]; k.p.box((2.5,1.6,1.15),(.6,.55,.07),"Wood",.01); k.p.box((2.5,1.33,1.27),(.6,.04,.2),"Wood3",.01); k.man(2.5,1.6,"Red","Iron3",1.18); k.rack(.4,1.2,"sword",.45,5); pole(k,.35,.7,1.1); k.crates(1.9,.6,4); k.barrel(2.45,.6); skull(k,1.2,.55)
    elif a==4:
        [k.tent(x,y,1.0,.9,.75,m) for x,y,m in((.3,2.55,"Linen"),(1.7,2.65,"Linen1"))]; [k.sacks(x,y,6) for x,y in((.35,.75),(.75,.68),(2.1,.72),(2.5,.8))]; k.mach(MC.Bombard,1.45,1.3,.42,-60,1,"Red"); [k.barrel(2.45+.16*i,1.6+.08*(i%2)) for i in range(3)]; k.crates(.4,1.7,4); k.fire(1.5,2.25,0,.9); pole(k,2.75,2.3,1.2); k.stakes(.15,3.6,2.85,3.6,.55)
    elif a==5:
        k.walls(.3,2.4,1.1,.95,.5,"concrete"); k.flat(.3,2.4,1.1,.95,.5,"Olive"); k.p.box((.85,2.38,.34),(.7,.05,.1),"Coal0",.005); k.tent(1.75,2.5,1.0,.9,.6,"Olive"); [k.sacks(x,y,6,"Khaki") for x,y in((.3,.8),(.72,.72),(2.05,.75),(2.45,.85))]; k.mach(MC.Howitzer,1.5,1.45,.42,-70,1,"Red"); k.ant(1.2,3.1,.6,.9); [k.barrel(2.4+.17*i,1.65,0,1.05,"Red1") for i in range(3)]; k.crates(.45,1.6,4); k.fence(.1,3.65,2.9,3.65,.42,"Iron3",10,3,.012); pole(k,2.8,2.1,1.2)
    else:
        k.dome(.85,2.8,0,.6,"Tactical",.55,8,"#ff5a3a!"); k.p.box((.85,2.2,.2),(.34,.1,.4),"Coal0",.03); k.dome(2.15,2.75,0,.48,"Tactical1",.45,8,"#ff5a3a!"); k.mach(MC.Beacon,1.5,1.35,.5,0,1,"Red"); k.mach(MC.Skiff,2.35,1.25,.38,-30,1,"Red"); [k.p.rod((x,y,0),(x,y,.5),.04,"Iron1") for x,y in((.2,.6),(1.0,.45),(1.95,.45),(2.8,.6))]; [k.p.ball((x,y,.55),.06,"#ff5a3a!",9) for x,y in((.2,.6),(1.0,.45),(1.95,.45),(2.8,.6))]; k.crates(.4,1.55,4); pole(k,.3,2.05,1.2)
# ---------- sites ----------
def column(k,x,y,h,broken=True,m="Marble1"):
    k.p.box((x,y,.05),(.3,.3,.1),m,.02); k.p.rod((x,y,.1),(x,y,h),.1,"Marble",.09,14); k.p.box((x,y,h+.04),(.28,.28,.08),m,.02) if not broken else k.p.ball((x,y,h),(.095,.095,.05),"Marble3",8)
wild("WildRuins",3,1)
@B
def WildRuins(k):
    k.pave(.35,.7,2.3,2.5,"Stone",n=.45); [column(k,x,y,h,b) for x,y,h,b in((.5,.85,.95,1),(1.15,.85,.35,1),(1.85,.85,1.15,0),(2.5,.85,1.15,0),(.5,1.9,.55,1),(2.5,1.9,.8,1))]; k.p.box((2.18,.85,1.28),(.95,.26,.15),"Marble1",.03)
    [k.p.box((.55+.34*i,3.15,h/2),(.33,.26,h),ramp("Stone")[i%4],.04) for i,h in enumerate((.9,1.05,.6,.35,.75,1.0))]; [k.p.box((.45,2.5+.3*i,h/2),(.24,.3,h),ramp("Stone")[i%4],.04) for i,h in enumerate((.5,.8))]; k.p.rod((.95,1.45,.1),(1.7,1.25,.1),.1,"Marble",.09,14); k.p.lathe([(.2,0),(.16,.1),(.13,.45),(.2,.5)],"Marble1",(1.5,2.4,0),n=12); k.p.box((1.5,2.4,.66),(.14,.12,.32),"Marble",.03); k.p.ball((1.5,2.4,.88),.075,"Marble3",10); k.p.path([(1.42,2.38,.75),(1.3,2.3,.68)],.03,"Marble",.02)
    [k.bush(x,y,.9) for x,y in((.3,1.4),(2.75,2.5),(1.1,3.4),(2.0,.4))]; [k.p.ball((x,y,z),(.1,.07,.05),"Leaf",7) for x,y,z in((.6,3.05,.85),(1.0,3.05,1.0),(2.25,3.05,.95),(2.5,.8,1.35),(1.9,.8,1.3))]; k.rocks(2.3,1.45,"Stone",7,1.2); k.pots(1.95,2.75,3)
wild("WildDungeon",3,1)
@B
def WildDungeon(k):
    k.mound(1.5,2.5,1.4,1.15,1.35,"Rock1","Rock0",False); k.p.box((1.5,1.45,.62),(1.5,.6,1.24),"Stone0",.06); k.p.box((1.5,1.13,.5),(.72,.06,1.0),"#0c0a12",.02); [k.p.rod((1.5+q*.5,1.05,0),(1.5+q*.5,1.05,1.12),.12,"Stone1",.1,12) for q in(-1,1)]; k.p.box((1.5,1.05,1.24),(1.5,.34,.2),"Stone1",.04); k.p.slab([(-.72,0),(.72,0),(0,.42)],(1.5,1.05,1.34),(1,0,0),(0,0,1),.26,"Stone0"); skull(k,1.5,.89,1.34,2.2)
    [k.p.box((1.5,.98-.17*i,.13-.045*i),(.8+.12*i,.17,.24-.09*i),ramp("Stone")[i%3],.02) for i in range(3)]; k.p.box((1.5,1.09,.12),(.6,.03,.2),"#3affa0!",.01)
    for q in(-1,1): k.p.rod((1.5+q*1.0,.75,0),(1.5+q*1.0,.75,.55),.05,"Iron1",.07); k.fire(1.5+q*1.0,.75,.55,.75,"Aether",False); k.p.box((1.5+q*1.15,1.5,.4),(.16,.2,.8),"Stone1",.04)
    [k.p.slab([(-.12,0),(.12,0),(.12,.3),(0,.4),(-.12,.3)],(x,y,0),(1,q,0),(0,0,1),.06,"Stone1") for x,y,q in((.35,.5,.2),(.75,.35,-.15),(2.65,.5,-.2))]; [skull(k,x,y) for x,y in((1.05,.3),(2.2,.35),(2.35,.45))]; k.p.rod((.35,1.2,0),(.3,1.2,.7),.05,"Wood1",.02); [k.p.rod((.32,1.2,.4+.1*i),(.32+q*.25,1.2,.62+.1*i),.025,"Wood1",.004,5) for i,q in enumerate((1,-1,.8))]
wild("WildLair",3,1)
@B
def WildLair(k):
    k.p.ball((1.5,2.35,0),(1.35,1.1,1.15),"Rock1",18,(0,1)); rg=random.Random(2); [k.p.ball((1.5+1.3*c*math.cos(a),2.35+1.05*c*math.sin(a),1.05*math.sqrt(1-c*c)),(rg.uniform(.18,.34),.24,rg.uniform(.15,.28)),ramp("Rock")[rg.randrange(4)],7) for c,a in[(rg.uniform(.1,.97),rg.uniform(-3.4,.3)) for _ in range(44)]]
    k.p.ball((1.5,1.22,.06),(.5,.24,.62),"#120d10",16,(0,1)); [k.p.rod((1.5+x,1.02,.62-abs(x)*.55),(1.5+x,1.0,.4-abs(x)*.55),.045,"Bone",.004,6) for x in(-.3,-.15,0,.15,.3)]; [k.p.ball((1.5+q*.11,.97,.26),(.045,.02,.03),"Glow!",8) for q in(-1,1)]
    [k.p.path([(x,y,0),(x+.02,y-.04,.3),(x+.18,y-.1,.45)],.03,"Bone3",.006,6) for x,y in((.35,.8),(.55,.75),(.75,.7))]; [(k.p.rod((x-.14,y,.04),(x+.14,y+.06*q,.04),.02,"Bone3"),[k.p.ball((x+w*.14,y+(.06*q if w>0 else 0),.04),.034,"Bone3",7) for w in(-1,1)]) for x,y,q in((1.2,.55,1),(2.0,.45,-1),(2.35,.75,1),(1.65,.3,1))]; skull(k,2.15,.6,0,1.9); skull(k,.95,.42,0,1.4)
    k.p.ring((2.5,1.2,.05),.24,.07,"Straw1",n=18); [k.p.ball((2.42+.13*i,1.2+.05*(i%2),.12),(.07,.07,.09),"Sand3",10) for i in range(3)]; k.tree(.3,3.3,.95,"Pine",1); k.tree(2.75,3.2,.85,"Pine",1); k.bush(2.8,2.0)
wild("WildShrine",2,1)
@B
def WildShrine(k):
    [k.cyl(1,1.3,.07*i,.85-.14*i,.08,ramp("Marble")[1+i%2]) for i in range(3)]; [k.p.rod((1+.55*math.cos(a),1.3+.5*math.sin(a),.2),(1+.55*math.cos(a),1.3+.5*math.sin(a),.95+.15*(i%2)),.06,"Marble3",.05,12) for i,a in enumerate((-2.7,-.45,.7,2.4))]; k.p.lathe([(.2,.21),(.12,.3),(.1,.6),(.22,.7)],"Gold",(1,1.3,0),n=18); k.orb(1,1.3,.95,.16,"Glow",k.T,.04); beam(k,1,1.3,.95,1.1,.03,"Glow"); [k.a.ball((1+.35*math.cos(i*2.1),1.3+.3*math.sin(i*2.1),.35+1.0*((k.t+i/5)%1)),.025,"Glow3!",6) for i in range(5)]
    [k.p.ball((x,y,.05),.05,c,7) for x,y,c in((.2,.6,"Flower"),(.3,.5,"Red3"),(1.7,.55,"Flower"),(1.8,.7,"Purple3"),(.15,1.9,"Red3"),(1.85,1.9,"Flower"))]; k.bush(.18,.75,.6); k.bush(1.82,.85,.6)
wild("WildCache",1,1)
@B
def WildCache(k):
    k.p.ball((.5,.62,0),(.44,.34,.06),"Dirt",14,(0,1)); k.p.box((.5,.62,.17),(.5,.32,.24),"Wood",.02); k.p.push(Tr(.5,.78,.29)@Rx(-38)); k.p.rod((-.25,-.16,0),(.25,-.16,0),.16,"Wood3",n=16); [k.p.ring((q,-.16,0),.163,.02,"Gold",(1,0,0),n=20) for q in(-.18,.18)]; k.p.pop(); [k.p.box((.5+q*.2,.455,.17),(.05,.02,.25),"Gold",.004) for q in(-1,1)]; k.p.box((.5,.45,.2),(.08,.03,.09),"Gold3",.01); [k.p.ball((.32+.045*(i%9),.53+.05*(i%4),.3+.012*(i%3)),.04,"Gold3" if i%3 else "Gold",7) for i in range(18)]; k.p.ball((.6,.55,.34),.045,"Mana!",7); [k.p.ball((x,y,.05),(.035,.035,.015),"Gold3",8) for x,y in((.25,.33),(.45,.28),(.72,.35))]
    k.a.star((.42,.5,.42),.05*(.6+.4*k.w(1)),.012,(1,0,0),(0,.4,.9),.01,"#ffffff!",4); k.p.rod((.9,.75,0),(.9,.75,.55),.02,"Wood1"); k.p.slab([(-.12,0),(.12,0),(.17,.06),(.12,.12),(-.12,.12)],(.9,.73,.4),(1,0,0),(0,0,1),.03,"Wood3")
wild("WildLoreStone",1,1)
@B
def WildLoreStone(k):
    k.p.ball((.5,.65,0),(.42,.34,.09),"Grass1",14,(0,1)); k.p.slab([(-.24,0),(.25,0),(.23,.75),(.1,1.05),(-.1,1.0),(-.23,.7)],(.5,.65,.0),(1,0,.02),(0,.08,1),.2,"Stone1"); [k.a.box((.5+q*.1,.545+.08*z,z),(.055,.02,.075+.004*k.w(1)),"Rune3!",.003,Ry(35*q+20*i)) for i,z in enumerate((.25,.42,.59,.76)) for q in(-1,1)]; k.p.ring((.5,.62,.9),.07,.013,"Rune!",(0,-1,.08),n=20,m=5); k.rocks(.25,.35,"Stone",3,.6); k.p.ball((.68,.62,.8),(.08,.1,.05),"Leaf",7); k.gems(.8,.4,"Rune",3,.45)
wild("WildVein",3,1)
@B
def WildVein(k):
    k.p.ball((1.5,2.3,0),(1.3,1.0,.95),"Rock",18,(0,1)); rg=random.Random(8); [k.p.ball((1.5+1.25*c*math.cos(a),2.3+.95*c*math.sin(a),.88*math.sqrt(1-c*c)),(rg.uniform(.16,.32),.22,rg.uniform(.14,.26)),ramp("Rock")[rg.randrange(4)],7) for c,a in[(rg.uniform(.1,.98),rg.uniform(-3.4,.3)) for _ in range(42)]]; [k.p.rod((x,y,z),(x+dx,y-.08,z+.3),.075,"Glow!" if i%3==0 else "Gold3",.004,6) for i,(x,y,z,dx) in enumerate(((.7,1.55,.3,-.08),(.95,1.4,.35,.05),(1.35,1.3,.45,-.04),(1.6,1.28,.3,.1),(1.95,1.38,.5,.04),(2.25,1.6,.3,.12),(1.5,1.7,.78,.02),(1.1,1.85,.8,-.06),(1.95,1.9,.8,.08)))]
    k.cart(.6,.7,"Gold",1.2); k.rocks(2.3,.75,"Gold",7,1.2); k.p.rod((1.45,.6,.03),(1.8,.7,.03),.02,"Wood3"); k.p.path([(1.72,.8,.04),(1.8,.7,.05),(1.92,.62,.04)],.022,"Iron3",.008); skull(k,1.1,.45)
# ---------- natural wonders ----------
def cliff(k,x,y,w,d,h,m="Rock",n=7,seed=4): rg=random.Random(seed); [k.p.box((x+w*(i+.5)/n,y+d*(j+.5)/2+rg.uniform(-.06,.06),h*q/2),(w/n*1.12,d/2*1.15,h*q),ramp(m)[rg.randrange(4)],.03,Rz(rg.uniform(-9,9))) for i in range(n) for j in(1,0) for q in[(rg.uniform(.82,1.0) if j else rg.uniform(.45,.8))]]
wild("WildWonder",4,8)
@B
def WildWonder(k):
    a=k.lv; W,D=4,k.D
    if a==1:
        cliff(k,.2,3.0,1.25,1.9,2.1); cliff(k,2.55,3.0,1.25,1.9,2.2,seed=9); cliff(k,1.3,3.9,1.4,1.0,1.85,n=4,seed=5); k.p.ball((2,4.3,1.9),(.75,.5,.05),"Water",18); k.pool(2,1.9,1.5,1.0,"Water","Rock3",z=.05); k.p.add([(1.45,3.75,1.92),(2.55,3.75,1.92),(2.62,3.5,1.5),(1.38,3.5,1.5),(2.7,3.0,.05),(1.3,3.0,.05)],[(3,2,1,0),(5,4,2,3)],"Water3",True)
        [k.a.box((1.45+.18*i,3.62-.6*u,1.72*(1-u)+.08),(.05,.04,.34),"#ffffff!",.01) for i in range(7) for u in[((k.t+i*.37)%1)]]; [k.p.ball((1.35+.22*i,2.92,.1),(.2,.16,.13),"#ffffff",9) for i in range(7)]; [k.a.ball((1.4+.3*i,2.75,.12+.4*((k.t+i/5)%1)),.09,"Water3~",7) for i in range(5)]; k.tree(.45,1.3,1.1,"Pine",1); k.tree(3.6,1.4,1.2,"Pine",1); k.rocks(.6,2.3,"Rock",6,1.4); k.rocks(3.4,2.2,"Rock",6,1.4)
    elif a==2:
        k.p.ball((2,2.6,0),(1.5,1.2,.28),"Rock1",18,(0,1)); rg=random.Random(6); k.p.rod((2,2.7,0),(2.08,2.7,3.1),.46,"Mana",.02,6); k.p.rod((2,2.62,0),(2.05,2.62,2.6),.36,"Mana3!",.01,6); [k.p.rod((2+.55*math.cos(q),2.6+.45*math.sin(q),.05),(2+(1.0+.25*(i%2))*math.cos(q),2.6+.85*math.sin(q),.7+.75*((i*37%10)/10)),.17,("Mana","Prism","Mana3")[i%3]+("!" if i%2 else ""),.01,6) for i,q in enumerate([j*TAU/10+.2 for j in range(10)])]; floaters(k,2,2.6,1.9,1.05,5,"Mana3",.08); k.gems(.6,1.2,"Mana",6,1.2); k.gems(3.4,1.1,"Prism",6,1.2); k.gems(.5,3.9,"Mana",5,1.2)
    elif a==3:
        k.p.lathe([(.75,0),(.42,.35),(.34,.9),(.4,1.5)],"Wood1",(2,2.7,0),n=14); [k.p.path([(2+.35*math.cos(q),2.7+.35*math.sin(q),.4),(2+.8*math.cos(q),2.7+.7*math.sin(q),.12),(2+1.35*math.cos(q+.15),2.7+1.15*math.sin(q+.15),.02)],.15,"Wood1",.03) for q in[j*TAU/8+.2 for j in range(8)]]; [k.p.path([(2,2.7,1.35),(2+.55*math.cos(q),2.7+.5*math.sin(q),1.85),(2+1.0*math.cos(q),2.7+.9*math.sin(q),2.15)],.14,"Wood",.05) for q in[j*TAU/6 for j in range(6)]]
        rg=random.Random(3); [k.p.ball((2+r*math.cos(q),2.7+r*.9*math.sin(q),2.75-.32*r*r+rg.uniform(-.1,.15)),rg.uniform(.34,.52),ramp("Leaf")[rg.randrange(4)],10) for r,q in[(rg.uniform(.0,1.45),rg.uniform(0,TAU)) for _ in range(46)]]; [k.p.ball((2+1.4*math.cos(q),2.55+1.1*math.sin(q)*.8,2.1+.5*math.sin(q*3)),.06,"Glow!",7) for q in[-2.9+.28*j for j in range(10)]]; [k.a.ball((1.1+.32*i,1.5+.1*(i%3),2.0-1.9*((k.t+i*.29)%1)),(.04,.03,.02),"Leaf3",6) for i in range(7)]; k.p.ball((2,2.27,.55),(.14,.06,.22),"#1c120c",12); [k.p.ball((x,y,.05),.06,c,7) for x,y,c in((.7,1.0,"Flower"),(1.2,.8,"Purple3"),(2.7,.8,"Flower"),(3.3,1.1,"Red3"))]
    elif a==4:
        k.p.lathe([(1.85,0),(1.45,.5),(1.05,1.05),(.85,1.25),(.7,1.1)],"Rock1",(2,2.7,0),n=20,sq=(1,.92),caps=False); k.p.ball((2,2.7,1.08),(.76,.7,.05),"Fire!",22); rg=random.Random(7); [k.p.ball((2+r*math.cos(q),2.7+r*.92*math.sin(q),z),(.2,.18,.15),ramp("Rock")[rg.randrange(3)],7) for r,z,q in[(1.85-(1.0*u),1.25*u,rg.uniform(-3.1,0)) for u in[rg.uniform(.02,.9) for _ in range(30)]]]
        [k.p.path([(2+.8*math.cos(q),2.7+.75*math.sin(q),1.24),(2+1.12*math.cos(q+.1),2.7+1.05*math.sin(q+.1),.95),(2+1.45*math.cos(q-.05),2.7+1.35*math.sin(q-.05),.52),(2+1.9*math.cos(q+.08),2.7+1.75*math.sin(q+.08),.05)],.1,"Fire!",.13) for q in(-2.2,-1.35,-.6)]; k.smoke(2,2.8,1.25,2.6,"#6a5a5c"); [k.a.ball((1.6+.2*i,2.6,1.2+.9*((k.t+i/5)%1)),.045,"Fire3!",6) for i in range(5)]; k.rocks(.5,.9,"Rock1",7,1.6); k.rocks(3.4,.8,"Rock1",7,1.6)
    elif a==5:
        pts=[(.55,2.6,0),(.6,2.6,.9),(.95,2.6,1.75),(1.6,2.6,2.25),(2.4,2.6,2.25),(3.05,2.6,1.75),(3.4,2.6,.9),(3.45,2.6,0)]; rg=random.Random(5)
        for i in range(len(pts)-1):
            p,q=V(pts[i]),V(pts[i+1])
            for j in range(3): c=p.lerp(q,(j+.5)/3); k.p.ball(tuple(c+V((rg.uniform(-.05,.05),rg.uniform(-.08,.08),0))),(rg.uniform(.34,.42),rg.uniform(.36,.46),rg.uniform(.32,.4)),ramp("Sand" if (i+j)%4==0 else "Dirt")[rg.randrange(1,4)],8)
        [k.p.ball((x,2.6,0),(.62,.6,.4),"Dirt",12,(0,1)) for x in(.55,3.45)]; [k.p.ball((x,y,z),(.2,.16,.07),"Leaf",7) for x,y,z in((1.5,2.45,2.62),(2.1,2.5,2.66),(2.7,2.45,2.45))]; [k.p.path([(x,2.25,2.05),(x+.03,2.22,1.8),(x-.02,2.22,1.55)],.025,"Leaf3",.008,5) for x in(1.4,1.75,2.3)]; k.a.push(Tr(2+.3*k.w(1),2.4,1.2+.08*k.w(1,.25))); k.a.path([(-.18,0,.08),(0,0,0),(.18,0,.08)],.018,"Linen3"); k.a.pop(); k.rocks(1.6,1.6,"Dirt",6,1.3); k.rocks(2.7,1.3,"Sand",5,1.1); k.bush(.6,1.4,1.3); k.bush(3.3,1.5,1.3)
    elif a==6:
        for i,(x,y,rx,h) in enumerate(((1.1,3.7,1.1,.85),(2.8,3.9,1.15,1.05),(2.0,2.9,1.5,.8),(.95,2.0,1.0,.5),(3.0,1.9,1.05,.6),(1.9,1.2,1.2,.35))): k.p.ball((x,y,0),(rx,.75,h),"Sand" if i%2 else "Sand3",22,(0,1)); [k.p.path([(x-rx*.7+rx*1.4*u,y-.75*math.sqrt(max(0,1-w*w))*(.98-.2*abs(u-.5)),h*w*(1-1.2*(u-.5)**2)) for u in[j/8 for j in range(9)]],.014,"Sand1",.014,4) for w in(.25,.45,.65)]
        for x,y,h in((1.5,2.35,1.1),(2.0,2.2,1.5),(2.5,2.4,.95)): k.p.rod((x,y,0),(x+.05,y,h),.13,"Roof3",.07,9); k.p.ring((x+.03,y-.1,h*.72),.06,.02,"Roof1",(0,-1,0),n=14); k.a.ring((x+.03,y-.14,h*.72),.08+.3*((k.t+x)%1),.0005+.02*math.sin(math.pi*((k.t+x)%1)),"Glow3!",(0,-1,.3),n=22,m=5)
        k.p.path([(3.4,1.0,0),(3.4,1.0,.45)],.07,"Leaf",.06); k.p.path([(3.4,1.0,.2),(3.58,1.0,.24),(3.6,1.0,.42)],.045,"Leaf",.04); skull(k,.7,1.0,0,1.8)
    elif a==7:
        k.p.ball((2,2.6,0),(1.95,1.85,.1),"Grass3",26,(0,1)); k.pool(2,2.5,1.6,1.35,"Water1","Stone3",z=.11); [k.p.path([(.75+.3*i,2.0+.3*j+.12*math.sin(i*1.3+j),.135) for i in range(9)],.05,("Aether3!","Mana3!","Purple3!")[j],.02,5) for j in range(3)]
        for j,(m,y) in enumerate((("Aether3",3.7),("Mana3",3.95),("Purple3",4.2))): L=[(.4+.32*i,y+.12*math.sin(i*.9+j+k.t*TAU)) for i in range(11)]; k.a.add([(x,yy,1.3+.15*j+.5*z+.12*math.sin(x*2+j+k.t*TAU)) for x,yy in L for z in(0,1.5)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(10)],m+"~",True)
        [k.tree(x,y,1.0,"Pine",1) for x,y in((.35,3.6),(3.65,3.5),(.3,1.3),(3.7,1.4))]; k.rocks(1.0,.8,"Stone",6,1.2); k.rocks(3.0,.75,"Stone",5,1.0); [k.a.ball((1+.4*i,2.0+.25*(i%3),.2+.6*((k.t+i/6)%1)),.03,"#ffffff!",6) for i in range(6)]
    else:
        E=[(.4,3.9),(1.0,3.35),(1.35,2.9),(1.9,2.65),(2.35,2.1),(2.95,1.75),(3.6,1.1)]; k.p.path([(x,y,-.33) for x,y in E],.42,"#1a1016",.36,12); k.p.path([(x,y,.06) for x,y in E],.09,"Rift3!",.04,6); rg=random.Random(9)
        for i in range(len(E)-1):
            for j in range(3):
                for q in(-1,1): u=(j+.5)/3; x=E[i][0]+(E[i+1][0]-E[i][0])*u; y=E[i][1]+(E[i+1][1]-E[i][1])*u; h=rg.uniform(.25,.75); k.p.box((x+q*.3,y+q*.45,h/2),(.34,.3,h),ramp("Rock")[rg.randrange(4)],.07,Rz(rg.uniform(-30,30)))
        for i in range(7): u=(k.t+i/7)%1; x,y=E[i%6]; k.a.ball((x+.1,y+.1,.3+1.5*u),(.05*(1.2-u),.05*(1.2-u),.09*(1.2-u)),"Rift3!",6)
        [k.a.ball((x,y,1.25+.1*k.w(1,o)),(s,s*.8,s*.7),"Rock",7) for x,y,s,o in((1.3,3.3,.2,0),(2.2,2.7,.26,.3),(3.0,2.1,.17,.6))]; k.gems(.7,1.8,"Rift",6,1.3); k.gems(3.3,3.0,"Rift",6,1.3)
