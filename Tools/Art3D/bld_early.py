"""Stone, Bronze, Iron, Classical and Medieval ages."""
from kit import *
R={}
def B(f): R[f.__name__]=f; return f
def house(k,x,y,w,d,h,roof="gable",rh=.55,nw=2,door=.5,wall=None,m=None,kind=None,front=False,dk=None,floors=1,ww=.15,wh=.2,side=True,lit=None,dw=.26,dh=.42,ov=.12):
    """Walls, windows round a door, and a roof."""
    k.walls(x,y,w,d,h,wall); fh=h/floors
    for f in range(floors):
        xs=[x+w*(i+.5)/nw for i in range(nw)] if nw else []
        for q in xs:
            if door is not None and f==0 and abs(q-(x+w*door))<dw/2+ww/2+.05: continue
            k.win(q,y,f*fh+fh*.42,ww,min(wh,fh*.45),k.r.random()<.75 if lit is None else lit)
        side and k.winsd(x+w,y,d,f*fh+fh*.42,max(1,round(d/.6)),ww,min(wh,fh*.45),lit)
    door is not None and k.door(x+w*door,y,dw,min(dh,fh*.85),dk)
    if roof=="gable": k.gable(x,y,w,d,h,rh,m,kind,ov,wall,front)
    elif roof=="hip": k.hip(x,y,w,d,h,rh,m,kind,ov)
    elif roof=="flat":
        k.flat(x,y,w,d,h,m,min(rh,.13),WALL.get(wall) if wall else None)
        if w*d>1.1 and k.S[0] in("brick","concrete","synth","glass"): k.p.box((x+w*.78,y+d*.68,h+.08),(.26,.24,.16),"Stone3",.02); k.p.box((x+w*.3,y+d*.62,h+.04),(.34,.22,.06),"#8fc6dc",.01); k.p.box((x+w*.3,y+d*.62,h+.045),(.02,.22,.07),"Stone1",.004)
    elif roof=="crenel": k.flat(x,y,w,d,h,m,.08,WALL.get(wall) if wall else None,True)
    elif roof=="saw": k.saw(x,y,w,d,h,max(2,round(w/.6)),rh,m,wall)
    elif roof=="vault": k.vault(x,y,w,d,h,rh,m)
def rangeyard(k,house_,y=2.6,n=4,tg="target"):
    """A long shed at the back, targets before it and a firing line in front."""
    k.yard(); house_(k); [getattr(k,tg)(.4+(k.W-.8)*i/(n-1),y-.75) for i in range(n+(k.lv>2 and 0))]; k.fence(.25,.55,k.W-.35,.55,.2); k.rack(k.W-.75,.3,"spear" if tg=="dummy" else "gun" if k.S[0] in("brick","concrete","plaster") else "spear"); k.flag(.2,.3,1.0); k.lv>1 and k.crates(.45,.24,k.lv); k.lv>2 and (k.hay(1.5,.28,.6),k.barrel(1.85,.3)); k.lv>3 and k.banner(k.W/2,y,.78)
def stable(k,wall="wood",roof=None,kind=None,bay=4,beast="Horse",h=.62,col=None):
    """Open stalls under one long roof, a railed yard, an animal looking out."""
    k.yard(); x,y,w,d=.25,1.35,k.W-.6,.95; k.walls(x,y,w,d,h,wall); [ (k.p.box((x+w*(i+.5)/bay,y-.01,h*.43),(w/bay-.12,.04,h*.8),"#2a1d1c",.01),k.p.box((x+w*(i+.5)/bay,y-.04,h*.2),(w/bay-.12,.03,h*.36),"Wood",.006)) for i in range(bay)]; k.gable(x,y,w,d,h,.5,roof,kind); k.pen(.2,.3,k.W-.5,.85,h=.24); k.beast(beast,.85,.72,.42,8,col); k.lv>1 and k.hay(k.W-.6,.95,.8); k.lv>2 and k.beast(beast,1.75,.62,.4,170,col); k.lv>2 and k.barrel(k.W-.25,.25); k.lv>3 and k.banner(k.W/2-.05,y,h+.0); k.flag(k.W-.18,1.1,1.05)
def mine(k,ore,sup="Wood1",shaft=False):
    k.yard("Dirt"); k.mound(1.45,2.55,1.3,1.15,1.25,mx=-.1,sup=sup); k.cart(1.35,.95,ore,1.0); k.rocks(.5,.55,ore,5 if ore not in("Gold",) else 6); k.crates(2.45,.55,1+k.lv); k.flag(.28,1.0,1.0); k.lv>1 and (k.p.box((2.45,1.35,.3),(.36,.3,.6),"#17121a",.02),k.cart(2.35,.95,ore,.8)); k.lv>2 and k.crane(.62,1.05,1.0,.6,hook=ore)
def rows(k,x,y,w,d,n,f): [f(x+w*(i+.5)/n,y+d*(j+.5)/n) for i in range(n) for j in range(n)]
# ---------- Stone Age
@B
def Hut(k):
    k.yard(); c="#e6cfa0" if k.lv>1 else "Leather3"; k.cyl(1,1.35,0,.62,.5,c,.6); [k.p.rod((1+.62*math.cos(a),1.35+.62*math.sin(a),0),(1+.6*math.cos(a),1.35+.6*math.sin(a),.52),.03,"Wood1") for a in[i*TAU/12+.13 for i in range(12)]]; k.cone(1,1.35,.42,.85,1.0,"Thatch" if k.lv>1 else "Leather3","thatch"); [k.p.rod((1-q*.05,1.35,1.36),(1+q*.1,1.35,1.58),.025,"Wood1") for q in(-1,1)]; k.door(1,.75,.28,.4); k.pots(.3,.4,k.lv); k.lv>1 and k.logs(1.45,.35,3,.4); k.lv>2 and (k.crates(.28,.75,2),k.fence(.12,.2,.75,.12,.18))
@B
def Barracks(k):
    k.yard(); k.stakes(1.5,3.3,2.75,3.3,.75); house(k,.35,2.05,1.35,1.05,.6,"gable",.6,2,.5,"wood","Thatch","thatch"); k.stakes(2.75,3.2,2.75,2.0,.6); [k.dummy(1.95+.45*i,1.35) for i in range(2)]; k.rack(.3,.95,"spear",.5); k.fire(1.45,.75,0,.9); k.flag(.2,1.95,1.25); k.lv>1 and (k.dummy(2.55,.8),k.logs(.35,.25,4,.55)); k.lv>2 and k.tent(2.2,2.2,.75,.75,.6,"Leather3"); k.lv>3 and (k.crates(1.9,.25,3),k.flag(2.75,.4,1.1))
@B
def Campfire(k):
    k.yard(); k.fire(.95,.6,0,1.35+.12*k.lv); [k.p.ball((.95+.27*math.cos(a),.6+.24*math.sin(a),.03),.055,ramp("Stone")[i%4],7) for i,a in enumerate([j*TAU/11 for j in range(11)])]; k.logs(.2,.42,1,.4); k.p.rod((1.35,.35,.07),(1.6,.75,.07),.07,"Wood"); k.lv>1 and (k.p.rod((.3,.95,.07),(.75,1.08,.07),.07,"Wood"),k.pots(1.62,.3,2)); k.lv>2 and (k.fence(1.45,1.12,1.85,1.0,.35),[k.p.box((1.55+.12*i,1.09,.25),(.08,.02,.14),"Fur3",.01) for i in range(3)])
@B
def CulStoryCircle(k):
    k.yard(); k.fire(.95,1.1,0,1.2); [k.p.rod((.95+.62*math.cos(a)-.17*math.sin(a),1.1+.6*math.sin(a)+.17*math.cos(a),.07),(.95+.62*math.cos(a)+.17*math.sin(a),1.1+.6*math.sin(a)-.17*math.cos(a),.07),.075,"Wood") for a in(.6,1.9,3.1,4.2)]; k.p.box((1.45,2.1,.5),(.42,.16,1.0),"Stone3",.06); [k.p.box((1.45+x,2.0,z),(.1,.02,.05),c,.006) for x,z,c in((-.08,.75,"Red"),(.08,.6,"Red"),(-.05,.45,"Gold"),(.08,.35,"Red"))]; k.p.rod((.4,2.0,0),(.4,2.0,.95),.05,"Wood1"); k.p.ball((.4,2.0,1.0),.09,"Bone3",10); k.lv>1 and [k.man(.45+.3*i,1.75,"Red") for i in range(2)]; k.lv>2 and (k.flag(1.8,.8,1.0,"Red"),k.pots(.3,.35,3))
@B
def DisWell(k): k.yard(); k.pave(.45,.6,1.1,1.1); k.well(1,1.25,.36); k.pots(.4,.45,2); k.p.lathe([(.06,0),(.08,.14)],"Wood",(1.5,.55,0),n=12)
@B
def ForagerCamp(k):
    k.yard(); [k.bush(.35+.33*i,1.0,1.25,"Leaf","Berry") for i in range(3)]; k.tent(1.5,.65,.62,.5,.5,"Leather3"); [(k.p.lathe([(.07,0),(.1,.1)],"Straw",(.4+.24*i,.35,0),n=12),k.p.ball((.4+.24*i,.35,.1),(.08,.08,.04),"Berry",9)) for i in range(1+k.lv)]; k.lv>1 and k.bush(1.2,1.15,1.1,"Leaf","Berry"); k.lv>2 and (k.fence(.85,.62,1.25,.62,.36,n=1),[k.p.box((.92+.09*i,.6,.25),(.06,.02,.16),"Red1",.01) for i in range(4)])
@B
def FthShrine(k):
    k.yard("Grass"); k.pave(.6,.45,.8,1.5,"Stone"); k.p.rod((1,1.75,0),(1,1.75,1.3),.13,"Wood",.11); [ (k.p.ball((1+q*.05,1.62,z),.035,"#ffffff",7),k.p.box((1,1.62,z-.13),(.12,.05,.04),"Red",.01)) for z in(.6,1.05) for q in(-1,1)]; k.p.ball((1,1.75,1.36),(.2,.17,.12),"Roof",10); [k.p.box((1+q*.24,1.74,.95),(.3,.03,.12),"Gold",.01,Ry(-q*22)) for q in(-1,1)]; k.p.box((1,1.15,.16),(.55,.3,.09),"Stone3",.03); [k.p.box((1+q*.2,1.15,.06),(.1,.22,.12),"Stone",.02) for q in(-1,1)]; k.fire(1,1.15,.2,.5,logs=False); [k.p.path([(1,1.7,1.25),(1+q*.45,1.5,.95),(1+q*.85,1.35,1.0)],.008,"Linen") for q in(-1,1)]; [k.p.box((1+q*(.25+.17*i),1.6-.08*i,1.0-.02*i),(.08,.01,.1),("Red","Gold","Blue")[i%3],.002) for q in(-1,1) for i in range(4)]; [k.p.rod((1+q*.87,1.35,0),(1+q*.87,1.35,1.0),.025,"Wood1") for q in(-1,1)]; k.lv>1 and (k.bush(.35,.5,.9,"Leaf","#ffffff"),k.bush(1.65,.5,.9,"Leaf","Red")); k.lv>2 and [k.p.box((1+q*.6,.75,.2),(.14,.12,.4),"Stone3",.04) for q in(-1,1)]
def hidehall(k,h=.6): house(k,.35,1.05,k.W-1.2,1.1,h,"gable",.65,2,.4,"wood","Leather","hide"); [k.p.path([(.35+(k.W-1.2)*.4,.98,h+.2),(.35+(k.W-1.2)*.4+q*.15,.93,h+.28),(.35+(k.W-1.2)*.4+q*.2,.93,h+.45)],.02,"Bone3",.006) for q in(-1,1)]
@B
def HuntingLodge(k): k.yard(); hidehall(k); k.fence(2.45,1.5,2.45,.75,.45,n=2); k.fence(2.45,.6,2.85,.6,.5,n=1); [k.p.box((2.53+.1*i,.58,.33),(.07,.025,.22),"Red1",.01) for i in range(3)]; k.target(2.55,1.75); k.fire(.5,.55); k.lv>1 and k.rack(1.2,.45); k.lv>2 and k.logs(1.75,.25,4,.5); k.lv>3 and k.flag(.2,.95,1.2)
@B
def LookoutPlatform(k): k.yard(x0=.3,x1=1.7,y0=.4); h=.95; [k.p.rod((1+q*.5,1.35+j*.42,0),(1+q*.4,1.35+j*.35,h),.05,"Wood1") for q in(-1,1) for j in(-1,1)]; [k.p.rod((1-q*.47,.95,.12),(1+q*.42,.97,h-.05),.025,"Wood") for q in(-1,1)]; [k.p.box((.52+.12*i,1.35,h),(.105,1.0,.05),ramp("Wood")[i%4],.006) for i in range(9)]; [k.p.rod((1+q*.47,1.35+j*.45,h),(1+q*.47,1.35+j*.45,h+.26),.028,"Wood1") for q in(-1,1) for j in(-1,1)]; [k.p.rod((.53,1.8,h+.2),(1.47,1.8,h+.2),.02,"Wood"),k.p.rod((.53,.9,h+.18),(1.47,.9,h+.18),.02,"Wood")]; [k.p.rod((1.38,.72,.12+.13*i),(1.6,.75,.12+.13*i),.014,"Wood3") for i in range(6)]; [k.p.rod((q,.6,0),(q,.86,h+.1),.02,"Wood1") for q in(1.39,1.59)]; k.op=(1,1.3,h+.03); k.lv>1 and k.rack(.25,.5,n=4); k.lv>2 and k.stakes(.3,.45,.3,1.9,.35); k.lv>3 and k.flag(.53,1.8,.9,z=h)
@B
def LumberCamp(k): k.yard(); k.logs(.25,.75,6,.75); k.walls(1.2,.75,.6,.4,.35,"wood"); k.gable(1.2,.75,.6,.4,.35,.25,"Wood","plank",.08); k.p.rod((.55,.35,0),(.55,.35,.16),.12,"Wood",n=12); k.p.rod((.55,.33,.17),(.7,.3,.4),.014,"Wood3"); k.p.box((.56,.33,.19),(.11,.03,.06),"Stone",.01); k.lv>1 and k.logs(.85,.22,3,.5); k.lv>2 and (k.logs(1.35,.25,3,.42),k.tree(.18,1.15,.9,"Pine",1))
@B
def Quarry(k):
    k.yard(); k.pit(.35,1.2,2.2,1.9,"Stone","Stone3"); [k.p.box((.65+.45*i,.7,.11),(.36,.26,.2),ramp("Stone")[i%4],.02) for i in range(3)]; k.crane(1.55,1.5,1.15,.75); k.logs(2.2,.3,2,.5); k.lv>1 and k.p.box((.9,.72,.31),(.36,.26,.2),"Stone3",.02); k.lv>2 and k.crane(2.4,2.4,1.0,-.6); k.man(1.1,1.75); k.rocks(2.5,.85,"Stone",6)
def shore(k,m=None,wd=1.0):
    """Stands on the bank: a working quay in front. The game adds piers and boats on the side the water is."""
    k.yard(m); f=k.S[0]; k.pave(.15,.12,k.W-.3,wd-.2,"Wood" if f in("hide","mud","stone","timber","wood") else "Stone",.035,.3 if f not in("hide","mud","stone","timber") else .16)
@B
def RiverFishingDock(k): shore(k,"Sand",.85); k.dock(1.2,.12,.6,1.05); k.cyl(.75,1.65,0,.42,.45,"Straw",.42); k.cone(.75,1.65,.4,.6,.65); k.door(.75,1.24,.22,.34); [k.p.rod((1.6+.35*i,1.75,0),(1.6+.35*i,1.75,.7),.02,"Wood1") for i in range(4)]; k.p.add([(1.6,1.74,.68),(2.65,1.74,.68),(2.6,1.72,.2),(1.65,1.72,.2)],[(3,2,1,0)],"Linen~"); [k.p.rod((1.6,1.73,.25+.09*i),(2.65,1.73,.25+.09*i),.005,"Linen1",n=4) for i in range(5)]; k.mach(MC.Canoe,2.35,.45,.34,8,1); k.lv>1 and (k.fence(.25,1.05,.85,1.05,.35,n=2),[k.p.ball((.35+.13*i,1.04,.26),(.03,.02,.07),"Chrome",7) for i in range(4)]); k.lv>2 and k.crates(2.3,1.15,3)
@B
def RiverRaftLanding(k): shore(k,"Sand",1.1); k.dock(1.05,.15,.85,1.5); k.mach(MC.ReedRaft,.55,.5,.4,0); k.tent(2.35,2.1,.8,.8,.75,"Leather3"); [k.p.rod((.3+.17*i,2.5,0),(.34+.17*i,2.6,.75+.08*(i%3)),.05,"Straw",.02) for i in range(6)]; k.logs(1.2,2.2,5,.7); k.lv>1 and k.mach(MC.ReedRaft,2.4,.5,.36,0); k.lv>2 and (k.p.rod((.55,.55,.1),(.55,.55,1.0),.02,"Wood"),k.p.add([(.55,.5,.95),(.95,.5,.55),(.55,.5,.3)],[(0,2,1)],"Leather3")); k.flag(2.8,1.6,1.1)
@B
def SeaFishWeir(k): k.yard("Sand",y0=1.35,x1=1.3); k.water(.55,.05,1.4,1.4); [k.p.rod((.5+.11*i,.55+.45*math.sin(i*.35)*.8+.2,0),(.5+.11*i,.55+.45*math.sin(i*.35)*.8+.2,.35),.018,"Wood") for i in range(13)]; [k.p.path([(.5+.11*i,.55+.45*math.sin(i*.35)*.8+.2,z) for i in range(13)],.012,"Straw1",n=5) for z in(.12,.2,.28)]; k.cyl(.65,1.95,0,.28,.35,"Straw"); k.cone(.65,1.95,.32,.42,.45); k.door(.65,1.67,.18,.26); k.lv>1 and k.pots(1.05,1.6,2,"Straw"); k.lv>2 and [k.p.rod((1.3+.1*i,.25,0),(1.3+.1*i,.25,.3),.016,"Wood") for i in range(6)]
@B
def SeaStiltHuts(k):
    k.water(.05,.05,1.9,2.45,rim) if 0 else k.water(.05,.05,1.9,2.45)
    for x,y in((.6,1.75),(1.4,1.2)): k.dock(x-.42,y-.45,.84,.85,.26); k.cyl(x,y,.27,.3,.4,"Straw" if k.lv<2 else "#e6cfa0"); k.cone(x,y,.62,.45,.55); k.door(x,y-.3,.2,.3,z=.28)
    k.dock(.35,.5,.18,.9,.2); k.dock(.85,1.5,.3,.18,.22); k.mach(MC.Canoe,.95,.4,.3,10,1); k.lv>2 and k.crate(1.7,.85,.14,.28)
@B
def StoneCircle(k):
    k.yard("Grass"); cx,cy=2,2.6; n=12
    for i in range(n): a=i*TAU/n; x,y=cx+1.55*math.cos(a),cy+1.75*math.sin(a); k.p.box((x,y,.5),(.34,.24,1.0),ramp("Stone")[i%4],.05,Rz(math.degrees(a)+90)); (i%3!=2) and k.p.box((cx+1.52*math.cos(a+TAU/n/2),cy+1.72*math.sin(a+TAU/n/2),1.07),(.98,.27,.17),ramp("Stone")[(i+1)%4],.04,Rz(math.degrees(a+TAU/n/2)+90))
    k.p.box((cx,cy,.14),(.8,.45,.28),"Stone3",.05); [k.p.box((cx+q*.55,cy+.75,.6),(.32,.25,1.2),"Stone",.05) for q in(-1,1)]; k.p.box((cx,cy+.75,1.28),(1.6,.3,.2),"Stone3",.05); k.fire(cx,cy,.28,1.2,logs=False); k.orb(cx,cy+.75,1.65,.14,"Glow","Gold",.04); [k.bush(cx+q*.9,cy-.6,.8,"Leaf","#ffffff") for q in(-1,1)]
@B
def ThrowingGround(k): k.yard(); k.tent(.6,1.4,.75,.8,.65,"Leather3"); [k.target(1.35+.42*i,1.7) for i in range(3)]; k.rack(.25,.45,n=4+k.lv); k.fence(1.2,.6,2.75,.6,.18); k.lv>1 and k.target(2.7,1.25); k.lv>2 and (k.fire(.9,.6),k.crates(2.4,.25,2)); k.lv>3 and k.flag(.2,1.3,1.1)
@B
def WildBeastPen(k): k.yard(); k.stakes(.15,2.35,2.75,2.35,.65); k.stakes(2.78,2.3,2.78,.9,.5); house(k,.3,1.45,.9,.75,.5,"gable",.5,0,.5,"wood","Leather","hide",side=False); k.pen(1.45,.8,1.15,1.1,h=.4,n=6); k.beast("Wolf",2.0,1.25,.5,10); k.p.ball((.55,.5,.03),(.12,.06,.04),"Bone3",8); k.fire(.95,.65); k.lv>1 and k.beast("Wolf",1.85,1.7,.42,190); k.lv>2 and k.crates(.3,.9,3); k.lv>3 and k.flag(2.75,.6,1.1)
@B
def WildHuntCamp(k): k.yard(); k.tent(.8,1.55,.85,.8,.75,"Leather3"); [k.p.rod((.8+q*.03,1.5,.7),(.8+q*.12,1.5,.95),.018,"Wood1") for q in(-1,1)]; k.fence(1.3,1.35,1.8,1.25,.5,n=1); [k.p.box((1.37+.1*i,1.3,.33),(.07,.02,.24),"Fur3" if i%2 else "Red1",.01) for i in range(4)]; k.fire(.9,.8); k.logs(.2,.3,2,.4); k.flag(1.75,.6,.95,"Red"); k.lv>1 and k.tent(1.5,1.8,.55,.5,.5,"Leather"); k.lv>2 and k.crates(1.3,.4,3); k.lv>3 and (k.walls(.2,1.0,.3,.3,.4,"wood"),k.smoke(.35,1.15,.5,.7))
# ---------- Bronze Age
def mud(k,x,y,w,d,h,**q): house(k,x,y,w,d,h,"flat",.13,**{**dict(ww=.12,wh=.15),**q}); [k.p.rod((x+w*(i+.5)/max(2,round(w/.25)),y-.1,h-.06),(x+w*(i+.5)/max(2,round(w/.25)),y+.05,h-.06),.025,"Wood1",n=7) for i in range(max(2,round(w/.25)))]
@B
def House(k):
    k.yard(); mud(k,.25,.95,1.35,1.2,.62,nw=3); m="#f2e3c4" if k.lv>1 else None; k.lv>1 and k.p.box((.92,.94,.35),(1.36,.012,.5),m,.004) if 0 else None; k.walls(.85,1.35,.75,.75,.5,"mud" if k.lv<2 else "plaster",.75,trim=False); k.flat(.85,1.35,.75,.75,1.25,None,.1); k.win(1.2,1.35,.92,.13,.17); k.awning(.3,.98,.5,.45,1.0,("Red","Linen3") if k.lv>1 else ("Linen","Linen3"),False); k.pots(.3,.55,2+k.lv); k.lv>2 and (k.walls(.3,1.6,.45,.5,.35,"plaster",.75,trim=False),k.flat(.3,1.6,.45,.5,1.1,None,.08),k.garden(1.35,.35,.4,.3)); [k.p.rod((.42+.09*0,.7,0),(.55,.98,.8),.015,"Wood"),k.p.rod((.55,.7,0),(.68,.98,.8),.015,"Wood")]; [k.p.rod((.44+.022*i,.73+.045*i,.12*(i+1)),(.57+.022*i,.73+.045*i,.12*(i+1)),.01,"Wood3") for i in range(6)]
@B
def AxeHall(k): k.yard(); house(k,.35,1.15,2.2,1.1,.6,"gable",.7,4,.5,"log","Thatch","thatch"); [k.p.box((1.45+q*.14,1.0,1.0),(.34,.03,.035),"Wood3",.005,Ry(q*45)) for q in(-1,1)]; [k.p.ball((1.45+q*.26,.99,1.12),(.07,.02,.09),"Bronze",10) for q in(-1,1)]; k.rack(.35,.45,"spear",.5,4); [k.p.rod((2.2+.3*i,.55,0),(2.2+.3*i,.55,.22),.09,"Wood",n=12) for i in range(2)]; k.fire(1.35,.55); k.lv>1 and k.logs(.95,.2,3,.4); k.lv>2 and k.dummy(2.7,.9); k.lv>3 and k.chim(2.1,1.9,.9,.5); k.flag(.2,1.0,1.2); k.flag(2.75,1.05,1.2)
@B
def BowyersRange(k): k.yard(); mud(k,.3,1.2,1.4,1.0,.6,nw=3); k.gable(.3,1.2,1.4,1.0,.72,.35,"Tile","tile"); [k.hay(2.1+.45*i,1.75,.9) for i in range(2)]; [k.target(2.1+.45*i,1.45,.95) for i in range(2)]; k.fence(1.9,.6,2.8,.6,.18); k.rack(.4,.55,"spear",.5); k.lv>1 and k.crates(1.2,.45,2); k.lv>2 and k.target(2.35,1.0,.9); k.lv>3 and k.flag(.2,1.1,1.1)
@B
def BronzeFoundry(k): k.yard(); mud(k,.3,1.15,1.35,1.1,.62,nw=0,door=.5,dk="fire",dw=.36); k.chim(.6,1.9,.6,.6,.12); k.lv>1 and k.chim(1.3,1.9,.6,.85,.12); [ (k.dome(2.1+.45*i,1.45+.1*i,0,.27,"#c89058",.4,fin=False),k.p.box((2.1+.45*i,1.2+.1*i,.1),(.16,.08,.18),"#ff7a1e!",.02),k.smoke(2.1+.45*i,1.45+.1*i,.4,.6)) for i in range(2)]; k.rocks(.45,.5,"Bronze",6); k.logs(1.0,.4,3,.5); [k.p.box((1.95+.16*i,.5,.05),(.12,.26,.07),"Bronze",.02) for i in range(1+k.lv)]; k.lv>2 and (k.crates(2.5,.4,2),k.flag(.2,1.05,1.15))
@B
def CharcoalKiln(k): k.yard(); c="#7d8a4a" if k.lv<3 else "#a2442f"; k.p.ball((.95,1.4,0),(.62,.58,.7),c,20,(0,1)); [k.p.ball((.95+.6*math.cos(a)*q,1.4+.56*math.sin(a)*q,.7*math.sqrt(1-q*q)),.06,ramp("Dirt" if k.lv<3 else "Roof")[i%4],6) for i,(a,q) in enumerate([(k.r.uniform(3.2,6.2),k.r.uniform(.4,.95)) for _ in range(14)])]; k.p.box((.95,.85,.14),(.26,.1,.26),"#ff7a1e!",.04); k.smoke(.95,1.4,.72,1.1); k.logs(1.3,.45,5,.5); k.rocks(.4,.5,"Coal",6); k.lv>1 and k.rocks(.45,.75,"Coal",6); k.lv>2 and k.crates(1.65,1.05,2)
@B
def ChariotYard(k): k.yard(); house(k,.3,1.5,1.1,.85,.6,"gable",.5,0,.5,"wood","Tile","tile",dk="dark",dw=.6,dh=.5); k.beast("Horse",2.45,1.35,.42,5); k.p.push(Tr(1.75,1.35)@Matrix.Scale(.55,4)); [MC.wheel(k.p,0,q*.36,.3,.3,dict(t=0,kind="Idle"),"Wood") for q in(-1,1)]; k.p.box((0,0,.42),(.7,.6,.06),"Wood",.01); k.p.box((.3,0,.66),(.05,.6,.45),"Blue",.02); [k.p.box((0,q*.3,.6),(.6,.04,.32),"Blue",.02) for q in(-1,1)]; k.p.rod((.3,0,.42),(1.0,0,.6),.03,"Wood"); k.p.pop(); k.pen(1.25,.25,1.5,.6,h=.2); [ (k.p.ring((.4+.1*i,.55,.2),.17,.02,"Wood",(.3,-1,.1),n=18)) for i in range(1+k.lv)]; k.flag(.2,1.35,1.15); k.lv>1 and k.flag(2.8,1.7,1.1); k.lv>2 and k.crates(.8,.35,3); k.lv>3 and k.beast("Horse",2.0,.55,.4,175,"DarkHorse")
@B
def Farm(k):
    k.yard("#8a5c36"); 
    for j in range(6): yy=.35+.5*j; k.p.box((1.2,yy,.04),(2.1,.2,.06),"#6b4428",.02); [k.p.rod((.2+.085*i,yy+k.r.uniform(-.05,.05),.05),(.2+.085*i+k.r.uniform(-.03,.03),yy,.27+k.r.uniform(-.04,.05)),.014,("#e2ae46","#f0c55a","#c9922f")[i%3],.024,5) for i in range(25)] if j!=2 or k.lv<2 else (k.p.box((1.2,yy,.05),(2.1,.14,.03),"Water",.01))
    k.fence(.08,3.75,2.9,3.75); k.fence(2.35,.12,2.35,2.4,.2); house(k,2.0,2.75,.75,.75,.5,"gable",.45,0,.5,"redwood","Tile","tile",dk="dark",dw=.36); k.hay(2.65,1.9,1.0); k.sacks(2.6,1.2,2+k.lv); k.lv>2 and k.dummy(1.2,1.6); k.lv>1 and k.barrel(2.65,.6)
@B
def GreatZiggurat(k):
    k.yard("Sand"); cx,cy=2.5,3.45; 
    for i in range(4): a=2.15-.45*i; b=2.4-.5*i; z=.62*i; k.slab(cx-a,cy-b,2*a,2*b,.62,("#cfa06a","#c4935c")[i%2],z,.03); k.bits(cx-a,cy-b,2*a,2*b,z,.6,"mud",7); [k.p.box((cx-a+2*a*(j+.5)/(9-i*2),cy-b-.02,z+.28),(.12,.06,.56),"#dcb27c",.01) for j in range(9-i*2)]; k.p.box((cx,cy,z+.6),(2*a+.05,2*b+.05,.06),"#e6c48c",.01)
    [k.p.box((cx,cy-2.42-.42+(.095*.88)*i+.0,(.0775*(i+1))/2),(.6,.09,.0775*(i+1)),"#ecd2a0",.004) for i in range(32)]; k.walls(cx-.42,cy-.4,.84,.75,.55,"plaster",2.48,trim=False); k.door(cx,cy-.4,.26,.38,"dark",2.48); k.hip(cx-.42,cy-.4,.84,.75,3.03,.3,"Tile","tile",.1); k.fire(cx-.62,cy-.55,2.48,.9); k.fire(cx+.62,cy-.55,2.48,.9); [k.flag(cx+q*1.95,cy-2.3,1.3) for q in(-1,1)]; [k.tree(cx+q*1.55,cy-1.95,.5) if 0 else k.bush(cx+q*1.6,cy-1.95+0,.0001) for q in(-1,1)]; [k.p.lathe([(.12,0),(.16,.1),(.1,.22)],"Bronze",(cx+q*.55,.5,0),n=14) for q in(-1,1)]
@B
def PplPotter(k): k.yard(); house(k,.25,1.35,.95,.9,.55,"gable",.45,1,.65,"mud","Thatch","thatch"); k.dome(1.5,1.55,0,.33,"#c06a40",.48,fin=False); k.p.box((1.5,1.24,.12),(.2,.08,.2),"#ff7a1e!",.03); k.smoke(1.5,1.55,.5,.7); k.pots(.3,.5,2+k.lv*2) if k.lv<3 else k.pots(.25,.45,8); k.a.push(Tr(1.45,.75,.16)); k.a.lathe([(.13,0),(.13,.04)],"Stone",n=16); k.a.lathe([(.04,.04),(.08+.015*k.w(1),.12),(.05,.2)],"Tile",n=14); k.a.pop(); k.p.rod((1.45,.75,0),(1.45,.75,.16),.05,"Wood1")
@B
def PplTabletHouse(k): k.yard(); mud(k,.25,1.05,1.45,1.2,.65,nw=3,dk="dark"); [ (k.p.box((.4+.25*i,.6,.17),(.17,.05,.26),"#d9a870",.02,Rx(-14)),[k.p.box((.4+.25*i,.57,.1+.05*j),(.1,.01,.012),"#7a4a2b",.001) for j in range(4)]) for i in range(2+k.lv)]; k.flag(1.8,1.0,1.2); k.lv>1 and (k.walls(.6,1.5,.8,.6,.4,"plaster",.75,trim=False),k.flat(.6,1.5,.8,.6,1.15,None,.1)); k.lv>2 and k.garden(1.3,.3,.45,.25)
@B
def PplWeaver(k): k.yard("Grass"); house(k,.95,1.35,.85,.9,.55,"gable",.45,1,.7,"wood","Thatch","thatch"); [k.p.rod((q,1.05,0),(q,1.05,.75),.03,"Wood") for q in(.2,.8)]; k.p.rod((.15,1.05,.73),(.85,1.05,.73),.03,"Wood"); [k.p.box((.5,1.03,.2+.07*i),(.5,.02,.062),("Red","Gold","Blue","Linen3")[i%4],.002) for i in range(7)]; [k.p.ball((.3+.2*i,.5,.06),.075,("Red","Blue","Gold","Purple","Green")[i],10) for i in range(2+k.lv)]; k.fence(1.2,.75,1.85,.75,.42,n=1); [k.p.box((1.3+.17*i,.74,.28),(.13,.015,.26),("Red","Gold","Purple")[i],.002) for i in range(3)]; k.lv>2 and k.beast("Deer",.45,1.75,.32,0,"Linen3")
@B
def RamShed(k): k.yard(); house(k,.95,2.35,1.75,1.15,.75,"gable",.6,0,.5,"wood","Thatch","thatch",dk="dark",dw=.9,dh=.62); k.mach(MC.Ram,1.35,1.1,.62,8); k.logs(.2,2.5,6,.6); k.flag(.75,2.25,1.35); k.lv>1 and (k.rocks(2.6,.9,"Bronze",5),k.crates(2.4,.4,3)); k.lv>2 and (k.crane(2.6,1.7,1.2,-.7),k.barrel(.3,2.2))
@B
def SeaBeacon(k): k.yard("Stone1",y0=.25); k.rocks(.45,.6,"Rock",7,1.3); k.rocks(1.55,.7,"Rock",7,1.3); k.cyl(1,1.45,0,.45,1.7,"Rock",.24); [k.p.box((1+math.cos(a)*(.46-.12*z),1.45+math.sin(a)*(.46-.12*z),z),(.16,.06,.09),ramp("Rock")[i%4],.02,Rz(math.degrees(a)+90)) for i,(a,z) in enumerate([(k.r.uniform(3.1,6.4),k.r.uniform(.1,1.55)) for _ in range(34)])]; k.door(1,.98,.24,.36,"dark"); k.p.lathe([(.12,1.68),(.28,1.9)],"Iron",(1,1.45,0),n=12); k.fire(1,1.45,1.85,1.5+.3*k.lv,logs=False); k.lv>1 and k.barrel(1.5,.35)
@B
def SeaSaltPans(k): k.yard("Sand"); [ (k.slab(.2+.95*i,.35+.98*j,.85,.88,.05,"#d8b27a"),k.p.box((.62+.95*i,.79+.98*j,.055),(.75,.78,.02),("#9fd4e8","#c8e6ee","#e8f2f2")[(i+j)%3],.004)) for i in range(2) for j in range(2)]; [k.p.lathe([(.15,0),(.004,.2)],"#ffffff",(2.4+.2*(i%2),.4+.3*i,0),n=12) for i in range(2+k.lv)]; house(k,2.15,1.7,.65,.6,.45,"gable",.4,0,.5,"wood","Thatch","thatch"); k.lv>1 and k.sacks(1.95,.25,4,"Linen"); k.man(1.1,1.25,"Cloth")
@B
def ShamansHut(k): k.yard(); k.cyl(1,1.4,0,.58,.42,"Leather",.58); [k.p.rod((1+.6*math.cos(a),1.4+.6*math.sin(a),0),(1+.6*math.cos(a),1.4+.6*math.sin(a),.44),.025,"Wood1") for a in[i*TAU/14 for i in range(14)]]; k.cone(1,1.4,.38,.8,.95,"Leather3","hide"); [k.p.path([(1+.78*math.cos(a),1.4+.78*math.sin(a),.4),(1,1.4,1.33)],.016,"Wood1") for a in[i*TAU/9 for i in range(9)]]; k.door(1,.82,.26,.34,"dark"); k.p.ball((1,.78,.55),(.07,.05,.08),"Bone3",10); [k.p.path([(1.05+q*.3,.75,.5),(1.05+q*.3,.74,.3)],.012,"Leaf") for q in(-1.5,-1,1,1.4)]; k.fire(.4,.55,0,.8,"Rune"); k.smoke(1,1.4,1.35,.6,"#cfeee6"); [ (k.p.rod((1.65,.6+.3*i,0),(1.65,.6+.3*i,.6),.018,"Wood1"),k.p.ball((1.65,.6+.3*i,.62),.05,"Bone3",8)) for i in range(k.lv)]; k.lv>2 and k.pots(.7,.3,3,"Green")
@B
def TradePost(k): k.yard(); mud(k,1.15,2.35,1.55,1.15,.7,nw=3); k.gable(1.15,2.35,1.55,1.15,.83,.35,"Thatch","thatch"); k.awning(.25,1.75,.85,.55,.62); k.p.box((.67,1.85,.2),(.75,.2,.4),"Wood",.01); k.pots(.4,1.8,1); [k.p.ball((.45+.13*i,1.83,.44),.045,("Red","Gold","Green","Red")[i],8) for i in range(4)]; k.sacks(.35,1.1,5); k.pots(1.2,1.4,4); k.beast("Ox",2.35,.85,.42,10); k.lv>1 and k.crates(1.45,.5,3); k.lv>2 and (house(k,.25,2.75,.75,.75,.5,"flat",.1,0,.5),k.crates(.5,.45,4)); k.flag(.2,2.6,1.2)
@B
def UtlCistern(k): k.yard(); k.slab(.3,.6,1.4,1.4,.3,"#e6cfa0",0,.04); k.bits(.3,.6,1.4,1.4,0,.3,"mud"); k.p.box((1,1.3,.31),(1.12,1.12,.02),"#8a6a44",.01); k.pool(1,1.3,.5,.48,rim=None,z=.325); k.pots(.4,.3,3); k.p.box((1,2.15,.45),(1.3,.12,.08),"Tile",.02); [k.p.rod((q,2.15,0),(q,2.15,.45),.03,"Wood") for q in(.4,1.6)]
@B
def WarriorLodge(k): k.yard(); house(k,.35,2.2,2.2,1.25,.65,"hip",.7,5,.5,"mud","Tile" if k.lv>1 else "Thatch","tile" if k.lv>1 else "thatch"); [ (k.p.rod((.7+.45*i,2.12,.0),(.7+.45*i,2.12,.62),.035,"Wood")) for i in range(5)]; k.pen(.35,.4,2.2,1.35,h=.22); [k.dummy(.8+.65*i,1.2) for i in range(min(3,1+k.lv))]; k.rack(.5,.55,"spear",.5); k.flag(1.45,.85,1.2); k.lv>2 and k.crates(2.3,.6,3); k.lv>3 and [k.banner(q,2.2,.62) for q in(.6,2.3)]; k.man(1.9,.7)
@B
def Watchtower(k):
    k.yard(x0=.25,x1=1.75,y0=.35); h=1.05; w=.42; [k.p.rod((1+q*(w+.08),1.35+j*(w+.03),0),(1+q*w,1.35+j*w*.85,h),.055,"Wood1") for q in(-1,1) for j in(-1,1)]; [k.p.rod((1-q*w,.92,.15),(1+q*w,.97,h-.1),.028,"Wood") for q in(-1,1)]; [k.p.rod((1.47,.95 if q<0 else 1.7,.15),(1.45,1.7 if q<0 else .97,h-.1),.028,"Wood") for q in(-1,1)]; k.slab(.44,.84,1.12,1.02,.07,"Wood",h); [k.p.box((.5+.125*i,1.35,h+.075),(.11,1.0,.02),ramp("Wood")[i%4],.004) for i in range(9)]; [k.p.box((.5+.125*i,.86,h+.17),(.1,.04,.24),ramp("Wood" if k.lv<4 else "Bronze")[i%4],.01) for i in range(9)]; [k.p.box((q,.95+.125*i,h+.17),(.04,.1,.24),ramp("Wood")[i%4],.01) for i in range(8) for q in(.46,1.54)]; [k.p.rod((.92+.16*q,.55,0),(.92+.16*q,.82,h+.1),.02,"Wood3") for q in(0,1)]; [k.p.rod((.92,.57+.03*i,.12*i+.08),(1.08,.57+.03*i,.12*i+.08),.013,"Wood3") for i in range(8)]; k.op=(1,1.3,h+.08); k.flag(1.52,1.8,.95,z=h); k.lv>1 and k.crates(.4,.55,2); k.lv>2 and k.rack(1.35,.5,n=4,w=.35)
# ---------- Iron Age
@B
def ArcheryRange(k): rangeyard(k,lambda k:(house(k,1.55,2.6,1.15,.9,.6,"gable",.5,2,.5,"wood","Tile","tile"),k.hay(.45,2.6),k.hay(.95,2.7),k.fence(.2,3.4,1.5,3.4,.4)),2.7,4)
@B
def CulBardsHall(k): k.yard(); house(k,.25,1.05,1.45,1.15,.6,"gable",.85,3,.5,"log","Thatch","thatch",dk=None,side=False); [k.p.path([(q,.95 if j<0 else 2.3,1.4),(q+(q-.97)*.12,.95 if j<0 else 2.3,1.6),(q+(q-.97)*.28,.95 if j<0 else 2.3,1.66)],.03,"Wood1",.01) for q in(.13,1.82) for j in(-1,)]; k.p.path([(.45,.62,.05),(.35,.62,.35),(.5,.62,.5),(.66,.62,.42)],.022,"Gold"); k.p.path([(.45,.62,.05),(.66,.62,.42)],.022,"Gold"); [k.p.rod((.47+.04*i,.62,.12+.07*i),(.47+.04*i,.62,.47),.004,"Linen3",n=4) for i in range(4)]; k.flag(1.82,.75,1.05,"Red"); k.lv>1 and (k.barrel(1.35,.6),k.barrel(1.55,.55)); k.lv>2 and (k.fire(1.0,.5),k.banner(.6,1.05,.58,m="Red"))
@B
def DisAshShelter(k): k.yard("Stone1"); k.mound(1,1.55,.85,.85,.7,mouth=False); k.p.box((1,.72,.24),(.6,.3,.48),"Stone",.03); k.p.box((1,.56,.2),(.32,.04,.36),"Wood",.01); k.p.box((1,.6,.5),(.75,.35,.09),"Stone3",.02); [k.p.box((.35,1.3,.7),(.12,.12,.3),"Stone",.02),k.smoke(1.55,1.9,.8,.6),k.p.box((1.55,1.9,.55),(.14,.14,.5),"Stone",.02)]; k.crates(.35,.45,2); k.barrel(1.65,.5)
@B
def FthTemple(k): k.yard("Sand"); k.temple(.35,1.2,1.3,1.05,.7,5); k.p.lathe([(.05,0),(.05,.2),(.14,.28)],"Bronze",(1,.5,0),n=14); k.fire(1,.5,.26,.8,logs=False); [k.flag(q,.75,1.0,"Purple") for q in((.2,1.8) if k.lv>1 else (.2,))]; k.lv>2 and [k.bush(q,.4,.8,"Leaf","#ffffff") for q in(.4,1.6)]
@B
def Garrison(k): 
    k.yard(); x,y,w,d,h=.35,1.4,2.3,2.1,.8; k.walls(x,y,w,d,h*.05,"castle"); k.pave(x+.2,y+.3,w-.4,d-.5,"Dirt",.05); [k.slab(*q,h,WALL["castle"]) for q in((x,y+d-.25,w,.25),(x,y,.25,d),(x+w-.25,y,.25,d),(x,y,w,.25))]; k.bits(x,y,w,d,0,h,"castle"); k.crenel(x,y,w,.25,h,WALL["castle"]); k.crenel(x,y+d-.25,w,.25,h,WALL["castle"]); [k.p.box((q,y+.3+.24*i,h+.06),(.12,.13,.13),WALL["castle"],.01) for q in(x+.06,x+w-.06) for i in range(7)]
    for q in(x+.05,x+w-.05): k.rtower(q,y+.1,.27,1.05,"castle"); 
    house(k,x+.55,y+1.05,1.2,.6,.55,"gable",.4,3,None,"stone","Thatch" if k.lv<3 else "Coal3","thatch" if k.lv<3 else "tile"); k.door(1.5,y-.02,.4,.52); k.banner(1.0,y,.7); k.banner(2.0,y,.7); [k.flag(q,y+.1,1.0,z=1.0) for q in(x+.05,x+w-.05)]; k.dummy(.8,.7); k.lv>1 and k.dummy(1.25,.6); k.lv>2 and k.rack(1.9,.6,"sword"); k.lv>3 and k.crates(2.4,.45,4)
@B
def HangingGardens(k):
    k.yard("Sand"); cx,cy=2.45,3.5; rg=random.Random(9)
    for i in range(4): a=2.1-.47*i; b=2.25-.5*i; z=.72*i; k.slab(cx-a,cy-b,2*a,2*b,.66,"#ecd8a8",z,.02); n=9-2*i; [ (k.p.box((cx-a+2*a*(j+.5)/n,cy-b-.012,z+.27),(2*a/n*.55,.05,.46),"#4a3428",.02),k.p.ball((cx-a+2*a*(j+.5)/n,cy-b-.012,z+.5),(2*a/n*.275,.03,.09),"#4a3428",10)) for j in range(n)]; k.p.box((cx,cy,z+.66),(2*a+.08,2*b+.08,.07),"#f6e8c4",.015); [k.bush(cx-a+.1+(2*a-.2)*rg.random(),cy-b+.1,rg.uniform(.7,1.15),"Leaf",rg.choice(("Berry","#ffffff","#f6c83c",None))) if 0 else (lambda bx,by,s_:[k.p.ball((bx+u*s_,by,z+.72+.05*s_),.1*s_,ramp("Leaf")[rg.randrange(4)],7) for u in(-.09,0,.09)]+[k.p.ball((bx+rg.uniform(-.12,.12),by-.07,z+.78),.028,rg.choice(("Berry","#ffffff","#f6c83c","Purple3")),6)])(cx-a+.1+(2*a-.2)*rg.random(),cy-b+.08+rg.uniform(0,.12),rg.uniform(.8,1.3)) for _ in range(int(a*8))]; [k.p.path([(q,cy-b-.03,z+.7),(q,cy-b-.06,z+.7-rg.uniform(.15,.42))],.03,"Leaf",.012,5) for q in[cx-a+2*a*rg.random() for _ in range(int(a*5))]]
    [k.p.push(Tr(cx+q,cy+w,2.86)) or k.tree(0,0,s_) or k.p.pop() for q,w,s_ in((0,.1,1.5),(-.42,0,.9),(.42,.05,.9))]; [k.p.push(Tr(cx+q,cy-1.35,1.44)) or k.tree(0,0,.75) or k.p.pop() for q in(-.95,.95)]
    for j in range(7): u=(j+k.t)/7; k.a.ball((cx+1.95,cy-1.8-.5*u*.6,.7+2.2*(1-u)*(1-u) if 0 else 2.8*(1-u)+.1),(.05,.03,.2),"#bfe8ff",8)
    k.p.box((cx+1.95,cy-1.7,1.4),(.12,.08,2.8),"Water",.01); k.pool(cx+1.95,cy-2.55,.45,.3); k.door(cx,cy-2.25,.4,.52,"dark")
@B
def IronMine(k): mine(k,"Iron")
@B
def PplBrewery(k): k.yard(); house(k,.25,1.1,1.45,1.1,.6,"gable",.6,3,.5,"stone","Thatch" if k.lv<2 else "Tile","thatch" if k.lv<2 else "tile"); k.chim(1.35,1.85,.8,.55); [k.barrel(.35+.24*i,.5,0,1.25) for i in range(2+k.lv)]; k.lv>1 and k.barrel(.47,.55,.26,1.2); k.lv>2 and (k.p.lathe([(.22,0),(.25,.3),(.2,.34)],"Bronze",(1.62,.6,0),n=16)); k.sacks(1.35,.32,2,"Straw")
@B
def RidingSchool(k): k.yard(); house(k,.3,1.4,1.5,.95,.6,"gable",.55,3,.5,"wood","Thatch","thatch"); k.pen(1.05,.25,1.75,.9,h=.24); k.a.push(Tr(1.95+.42*math.cos(-k.t*0),.68)); k.a.pop(); k.beast("Horse",1.85,.68,.42,6); k.target(2.6,1.5); k.hay(.5,.7,.9); k.flag(1.95,1.4,1.2); k.lv>1 and k.target(2.2,1.75); k.lv>2 and k.barrel(.35,.35); k.lv>3 and k.crates(.65,.3,3)
@B
def SlingerCamp(k): k.yard(); k.tent(.65,1.45,.75,.75,.65,"Linen"); k.tent(1.55,1.6,.75,.7,.65,"Blue"); [k.p.rod((2.25+.3*i,1.6,.0),(2.25+.3*i,1.6,.35),.02,"Wood1") for i in range(2)]; [k.pots(2.2+.3*i,1.6,1) for i in range(2)]; k.rocks(2.45,.5,"Stone",7,.8); k.fire(1.15,.7); k.lv>1 and k.crates(.4,.4,3); k.lv>2 and k.target(2.65,1.2); k.lv>3 and k.rocks(1.9,.35,"Stone",8,.8); k.flag(.22,1.2,1.15)
@B
def Smithy(k): k.yard(); house(k,.3,1.2,1.35,1.05,.6,"gable",.55,3,.35,"stone","Tile" if k.lv>1 else "Thatch","tile" if k.lv>1 else "thatch"); k.chim(1.3,1.9,.75,.7,.13,"#8a8386"); [k.p.rod((q,1.1,0),(q,1.1,.6),.03,"Wood1") for q in(1.85,2.7)]; k.cover((1.72,1.02,.58),(1.1,0,0),(0,.95,.35),"Wood","plank"); k.p.box((2.3,1.65,.25),(.5,.4,.5),"Stone",.03); k.p.box((2.3,1.44,.3),(.3,.05,.2),"#ff7a1e!",.02); k.p.rod((1.85,.65,0),(1.85,.65,.16),.09,"Wood",n=12); k.p.box((1.85,.65,.22),(.26,.11,.1),"Iron",.03); k.p.box((1.73,.65,.25),(.12,.07,.05),"Iron3",.02); k.barrel(2.3,.55); k.rack(.35,.55,"sword",.4,4); k.lv>1 and k.rocks(2.7,.45,"Coal",6); k.lv>2 and (k.chim(2.3,1.95,.6,.6,.1,"#8a8386"),k.crates(1.2,.35,2)); k.flag(.18,1.1,1.1); k.a.ball((1.85+.1*k.w(2),.6,.3+.1*abs(k.w(1))),.018,"#ffd84a!",6)
@B
def SpearGuardHall(k): k.yard(); house(k,.3,1.2,2.35,1.05,.62,"gable",.75,0,.5,"log","Wood","plank",side=False); [ (k.p.rod((.55+.37*i,1.13,.36),(.55+.37*i,1.09,.36),.14,("Red","Blue","Gold")[i%3],n=18),k.p.ball((.55+.37*i,1.08,.36),.045,"Iron3",9)) for i in range(6) if i not in(2,3)]; k.rack(.4,.5,"spear",.6,6); k.fence(1.3,.35,2.7,.35,.2); k.dummy(2.35,.75); k.lv>1 and k.dummy(1.85,.7); k.lv>2 and k.fire(1.35,.7); k.lv>3 and k.flag(.18,1.05,1.3); k.flag(2.82,1.1,1.25)
@B
def StoneHouse(k): k.yard(); house(k,.3,1.0,1.35,1.15,.65,"gable",.65,3,.5,"stone","Thatch" if k.lv<2 else "Coal3","thatch" if k.lv<2 else "tile"); k.chim(1.35,1.75,.85,.55,.11,"#8a8386"); k.barrel(.3,.6); k.lv>1 and k.logs(1.3,.4,3,.45); k.lv>2 and (k.fence(.12,.2,.75,.2,.2),k.garden(.2,.3,.45,.22),k.fence(1.2,.2,1.88,.2,.2))
def sqtower(k,m,h=.92,w=1.25,d=1.1,y=.95,top=None): x=1-w/2; k.yard(x0=x-.2,x1=x+w+.2,y0=.35); k.walls(x,y,w,d,h,m); k.p.box((1,y+d/2,h+.03),(w+.14,d+.14,.08),ramp(WALL[m])[1],.02); k.crenel(x-.07,y-.07,w+.14,d+.14,h+.07,WALL[m]); k.p.box((1,y+d/2,h+.075),(w-.1,d-.1,.02),k.S[1],.004); k.op=(1,y+d*.42,h+.09); return x,y,w,d,h
@B
def StoneTower(k): x,y,w,d,h=sqtower(k,"castle"); k.door(1,y,.26,.42); k.win(.62,y,.55,.07,.2); k.win(1.38,y,.55,.07,.2); k.flag(x-.02,y+.02,.7,z=h*.55); k.fire(1.55,y+.05,h+.1,.5,logs=False); k.lv>1 and k.crates(.35,.6,2); k.lv>2 and k.barrel(1.65,.6); k.lv>3 and [k.p.box((q,y-.06,.2),(.2,.18,.4),"Stone3",.05) for q in(x+.05,x+w-.05)]
# ---------- Classical Age
def villa(k,x,y,w,d,h,nw=4,**q): house(k,x,y,w,d,h,"hip",.45,nw,**q)
def colon(k,x,y,w,h,n,dp=.35): k.cols(x,y-dp,w,n,h*.9); k.cover((x-.08,y-dp-.1,h*.88),(w+.16,0,0),(0,dp+.12,.16),"Tile","tile")
@B
def ArcherAcademy(k): rangeyard(k,lambda k:(house(k,.3,2.75,2.35,.85,.62,"gable",.5,0,.5,"plaster","Tile","tile"),colon(k,.35,2.75,2.25,.62,8,.3)),2.45,4)
@B
def BallistaTower(k): x,y,w,d,h=sqtower(k,"castle",.92,1.35); k.door(1,y,.26,.42); k.flag(x+w+.05,y,.8,"Red",z=h*.5); k.lv>1 and k.crates(.32,.6,2); k.lv>2 and k.barrel(1.65,.55); k.lv>3 and k.banner(.6,y,.8)
@B
def CulAmphitheatre(k):
    k.yard("Sand"); cx,cy=1.45,1.45
    for i in range(5,0,-1):
        r=.42+.2*i; n=26; h=.13*i; vs=[(cx+rr*math.cos(math.pi*j/n)*1.0,cy+rr*math.sin(math.pi*j/n)*1.35,z) for j in range(n+1) for rr,z in((r,0),(r,h),(r-.2,h))]; k.p.add(vs,[(3*j,3*j+3,3*j+4,3*j+1) for j in range(n)]+[(3*j+1,3*j+4,3*j+5,3*j+2) for j in range(n)]+[(3*j+2,3*j+5,3*j+5,3*j+2) for j in range(0)],ramp("Marble")[(0,3)[i%2]]); [k.p.add([(cx+q*r,cy,0),(cx+q*(r-.2),cy,0),(cx+q*(r-.2),cy,h),(cx+q*r,cy,h)],[(0,1,2,3) if q<0 else (3,2,1,0)],"Marble") for q in(-1,1)]
    k.slab(cx-.75,cy-.55,1.5,.45,.12,"Wood",0); k.slab(cx-.7,cy-.72,1.4,.18,.12,"Marble"); k.cols(cx-.65,cy-.15,1.3,6,.5,.12); k.p.box((cx,cy-.15,.66),(1.45,.12,.08),"Marble3",.01); [k.p.ball((cx+q*.15,cy-.45,.3),(.09,.04,.12),c,12) for q,c in((-1,"#ffe39a"),(1,"#ffe39a"))]; [k.flag(q,1.0,1.1,"Purple") for q in(.25,2.7)]; k.lv>1 and [k.man(cx+.95*math.cos(a),cy+1.15*math.sin(a),c,z=.52) for a,c in((.6,"Red"),(1.2,"Blue"),(1.9,"Gold"))]; k.lv>2 and [k.p.lathe([(.05,0),(.05,.2),(.12,.28)],"Bronze",(q,.5,0),n=12) for q in(.5,2.4)]
@B
def DisSeismoscope(k): k.yard("Sand"); k.slab(.35,.7,1.3,1.3,.12,"Stone3"); [k.p.rod((q,j,0),(q,j,.95),.05,"Red") for q in(.45,1.55) for j in(.8,1.9)]; k.hip(.35,.7,1.3,1.3,.92,.45,"Tile","tile",.15); k.p.lathe([(.12,0),(.3,.15),(.33,.32),(.18,.5),(.22,.6),(.004,.68)],"Bronze",(1,1.3,.12),n=22); [k.p.path([(1+.3*math.cos(a),1.3+.3*math.sin(a),.52),(1+.4*math.cos(a),1.3+.4*math.sin(a),.46)],.03,"Gold",.02) for a in[i*TAU/8 for i in range(8)]]; k.lv>1 and k.lamp(.25,.45,.5,"Glow!"); k.lv>2 and [k.bush(q,.4,.7) for q in(.5,1.6)]
@B
def ElephantPen(k): k.yard(); house(k,.3,1.65,2.35,.75,.85,"gable",.4,0,None,"wood","Tile","tile",side=False); [k.p.box((.7+.78*i,1.63,.38),(.6,.04,.74),"#2a1d1c",.02) for i in range(3)]; k.beast("Elephant",1.45,.9,.42,8); k.pen(.2,.3,2.55,1.1,h=.32,r=.035); k.flag(2.85,1.5,1.4); k.lv>1 and k.hay(.55,.65); k.lv>2 and k.hay(2.4,.6); k.lv>3 and k.banner(.35,1.62,.85)
@B
def GoldMine(k): mine(k,"Gold")
@B
def GreatLibrary(k): k.yard("Sand"); [k.slab(.4-.0+.1*i,1.3+.12*i,4.2-.2*i,4.6-.2*i,.1,ramp("Marble")[(0,3)[i%2]],.1*i) for i in range(4)]; k.temple(1.05,2.1,2.9,2.7,1.15,10,.4,ph=.75,roof="Tile"); [k.temple(q,2.9,.95,1.5,.7,4,.4,ph=.3) for q in(.45,3.6)] if 0 else None; [ (k.p.box((2.5+q*1.75,1.35,.3),(.3,.3,.6),"Marble",.03),k.p.rod((2.5+q*1.75,1.35,.6),(2.5+q*1.75,1.35,1.0),.1,"Marble3",.07),k.p.ball((2.5+q*1.75,1.35,1.1),.09,"Marble3",12)) for q in(-1,1)]; k.fire(1.75,1.1,0,.8); k.fire(3.25,1.1,0,.8); [k.flag(q,1.0,1.6) for q in(.35,4.6)]; [k.tree(q,.65,.9,"Pine",1) for q in(.9,4.05)]
@B
def Insula(k):
    k.yard(); f=3; house(k,.35,1.0,1.3,1.2,1.45,"hip",.4,4,.5,"plaster",floors=f,ww=.14,wh=.18); [k.p.box((1,.98,z),(1.36,.05,.05),"Tile",.01) for z in(.5,.97)]; k.awning(.35,.62,.45,.38,.36,("Red","Linen3")); k.lv>1 and (k.p.box((1.3,.9,.72),(.4,.18,.04),"Wood",.01),k.bush(1.3,.86,.0001)); k.lv>1 and [k.p.ball((1.2+.1*i,.86,.78),.05,("Leaf","Berry","Leaf")[i],7) for i in range(3)]; k.lv>2 and (k.awning(1.2,.62,.45,.38,.36,("Blue","Linen3")),k.pots(.35,.35,4))
@B
def LegionFort(k): k.yard(); x,y,w,d,h=.4,1.15,2.15,1.2,.62; k.walls(x,y,w,d,h,"castle"); k.crenel(x,y,w,d,h,WALL["castle"]); k.p.box((x+w/2,y+d/2,h+.01),(w-.15,d-.15,.03),"Dirt",.01); house(k,x+.6,y+.55,.95,.5,.9,"gable",.3,3,None,"plaster","Tile","tile"); [ (k.walls(q-.27,y-.08,.54,.55,.95,"castle"),k.hip(q-.27,y-.08,.54,.55,.95,.35,"Tile","tile",.08),k.win(q,y-.08,.6,.1,.2)) for q in(x+.1,x+w-.1)]; k.door(1.47,y,.42,.5); k.banner(1.1,y,.6,m="Red"); k.banner(1.85,y,.6,m="Red"); k.flag(x+w-.1,y+.2,.75,"Red",z=1.2); k.rack(.4,.5,"spear",.5); k.lv>1 and k.dummy(1.3,.65); k.lv>2 and k.dummy(1.7,.6); k.lv>3 and k.crates(2.3,.5,4)
def bank(k,m="marble",roof=None,sym="Gold",flags="Blue",**q): k.yard(); z=k.temple(.3,1.05,1.4,1.2,.75,6,wall=m,roof=roof,**q); k.p.rod((1,.8,1.08),(1,.76,1.08),.1,sym,n=20); k.flag(.2,.7,1.1,flags); k.lv>1 and k.crates(1.55,.4,2); k.lv>2 and (k.p.box((.5,.45,.09),(.26,.18,.16),"Wood",.03),[k.p.ball((.42+.05*i,.42+.03*(i%2),.19),.035,"Gold",8) for i in range(5)])
@B
def Mint(k): bank(k,roof="Tile")
@B
def PplAcademy(k): k.yard("Grass"); k.temple(.35,1.1,1.3,1.15,.75,5,wall="marble",roof="Marble3"); [k.flag(q,.75,1.15) for q in(.2,1.8)]; k.pave(.8,.1,.4,.7,"Marble"); k.lv>1 and [k.tree(q,.45,.7,"Pine",1) for q in(.35,1.65)]; k.lv>2 and k.man(.75,.35,"Linen3")
@B
def RiverGalleyDock(k): shore(k,None,1.05); house(k,1.55,2.35,1.15,1.05,.62,"hip",.5,3,.5,"stone","Tile","tile"); k.awning(.3,2.1,.95,.6,.62); k.crates(.45,2.15,3); k.dock(.15,.5,1.0,.95); k.mach(MC.Galley,1.85,.55,.42,5); k.crane(2.7,1.35,1.2,-.6); k.lv>1 and k.pots(1.3,1.6,3); k.lv>2 and k.barrel(.3,1.7); k.lv>3 and k.banner(2.1,2.33,.62); k.flag(2.82,2.2,1.4)
@B
def SeaFishPens(k): k.water(.04,.04,2.92,2.5); [k.dock(.15+.92*i,.35,.1,1.2) for i in range(4)]; [k.dock(.15,q,2.85,.1) for q in(.35,1.5)]; [k.a.ball((.55+.92*i+.2*math.cos(k.t*TAU+j*2+i),.98+.22*math.sin(k.t*TAU+j*2+i),.035),(.07,.03,.01),"Chrome",7) for i in range(3) for j in range(3)]; k.dock(1.0,1.65,1.1,.8); house(k,1.15,1.8,.8,.6,.5,"hip",.35,2,.5,"plaster","Tile","tile"); k.lv>1 and k.crates(2.25,1.55,2); k.lv>2 and k.dock(2.2,1.6,.6,.6)
def lighthouse(k,m="#f2ede2",stripe=None,h=2.5,house_=True):
    k.yard("Stone1",y0=.25); k.rocks(.4,.55,"Rock",7,1.2); k.rocks(1.7,.8,"Rock",5); cx,cy=1.1,1.65; k.cyl(cx,cy,0,.36,h,m,.22); stripe and [k.cyl(cx,cy,h*(i*2+1)/7,.36-.14*(i*2+1)/7+.004,h/7,stripe,.36-.14*(i*2+2)/7+.004) for i in range(3)]; k.cyl(cx,cy,h,.3,.06,"Iron"); k.p.ring((cx,cy,h+.2),.28,.012,"Iron"); [k.p.rod((cx+.28*math.cos(a),cy+.28*math.sin(a),h),(cx+.28*math.cos(a),cy+.28*math.sin(a),h+.2),.01,"Iron",n=5) for a in[i*TAU/10 for i in range(10)]]; k.cyl(cx,cy,h+.06,.16,.28,"#ffe08a!"); k.cone(cx,cy,h+.34,.24,.25,"Red" if stripe else "Tile","tin"); [k.p.box((cx,cy-.36+.03*i,.5+.7*i),(.09,.06,.16),"#5a3a28",.01) for i in range(3)]; k.door(cx,cy-.35,.22,.36); house_ and house(k,.25,1.05,.6,.6,.42,"gable",.35,1,None,"plaster","Tile","tile"); a=k.t*TAU; k.a.push(Tr(cx,cy,h+.2)@Rz(k.t*360)); [k.a.rod((q*.17,0,0),(q*1.0,0,0),.03,"#fff0b0!",.12) for q in(-1,1)] if 0 else None; k.a.pop(); k.lv>1 and k.barrel(1.55,.45); k.lv>2 and k.crates(.35,.4,3)
@B
def SeaLighthouse(k): lighthouse(k)
@B
def SeaPearlDivers(k): k.yard("Sand",y0=1.3,x1=1.35); k.water(.6,.05,1.35,1.35); k.cyl(.6,1.95,0,.32,.4,"Straw"); k.cone(.6,1.95,.36,.47,.5); k.door(.6,1.63,.2,.3); k.dock(.75,.35,1.1,.55); [ (k.p.ball((.95+.22*i,.6,.17),(.08,.06,.04),"Pearl",10),k.p.ball((.95+.22*i,.57,.2),.03,"#ffffff",8)) for i in range(1+k.lv)]; k.lv>1 and k.pots(.25,1.5,2,"Straw"); k.lv>2 and k.man(1.6,.6,"Red",z=.13)
@B
def SeaWharf(k): shore(k,None,1.05); house(k,.4,2.1,1.6,1.15,.65,"gable",.6,3,.5,"wood","Tile","tile"); k.dock(.5,.25,.9,1.35); k.mach(MC.Launch if 0 else MC.Galley,2.15,.5,.36,5); k.crates(2.3,1.7,3); k.barrel(2.3,2.3); k.lv>1 and k.crane(2.6,1.4,1.1,-.6); k.lv>2 and k.crates(2.3,2.75,4); k.flag(.25,1.9,1.3)
@B
def SiegeWorkshop(k): k.yard(); house(k,1.1,2.4,1.6,1.1,.72,"gable",.55,0,.5,"plaster","Tile","tile",dk="dark",dw=.8,dh=.6); k.mach(MC.Onager,1.15,1.15,.62,12); k.flag(.9,2.3,1.3); k.logs(.2,2.6,5,.6); k.rocks(2.5,1.0,"Stone",6); k.lv>1 and k.crates(2.4,.45,3); k.lv>2 and (k.crane(2.65,1.7,1.2,-.7),k.barrel(.3,2.2))
@B
def SkirmisherCamp(k): k.yard(); k.tent(.65,1.45,.75,.75,.65,"Linen","Red"); k.tent(1.55,1.6,.75,.7,.65,"Blue","Gold"); k.rack(2.05,1.4,"spear",.6,6); k.target(2.55,.9); k.fire(1.15,.7); k.lv>1 and k.crates(.4,.4,3); k.lv>2 and k.fence(1.6,.35,2.8,.35,.22); k.lv>3 and k.pots(.8,.3,3); k.flag(.22,1.2,1.15)
@B
def Stables(k): stable(k,"wood","Tile","tile")
@B
def TradeCaravanserai(k): k.yard("Sand"); house(k,.35,2.55,2.25,1.0,.95,"gable",.45,5,None,"plaster","Tile","tile",floors=2); [k.slab(*q,.5,WALL["plaster"]) for q in((.25,1.1,.2,1.5),(2.55,1.1,.2,1.5),(.25,1.0,.95,.2),(1.8,1.0,.95,.2))]; [k.p.box((q,1.1,.53),(1.0,.26,.06),"Tile",.02) for q in(.72,2.28)]; k.p.box((1.5,1.1,.38),(.62,.3,.76),"Stone3",.03); k.p.box((1.5,.94,.27),(.36,.05,.5),"#2a1d1c",.02); k.p.box((1.5,1.1,.79),(.72,.36,.08),"Tile",.02); k.beast("Horse",.95,1.75,.36,10); k.well(2.0,1.8,.2,roof=False); k.awning(.35,.55,.6,.4,.4,("Blue","Linen3")); k.lv>1 and k.crates(2.0,.45,4); k.lv>2 and (k.sacks(.5,.4,4),k.beast("Horse",1.35,2.0,.34,170)); [k.flag(q,2.45,1.5) for q in(.25,2.7)]
@B
def UtlFountain(k): k.yard("Stone1"); k.pave(.2,.2,1.6,2.1,"Marble"); k.temple(.55,1.6,.9,.55,.65,4,wall="marble",roof="Marble3",steps=1); k.pool(1,.95,.55,.45,rim="Marble3",z=.12); k.p.ring((1,.95,.06),1,.07,"Marble",sq=(.56,.46)); k.p.rod((1,.95,.1),(1,.95,.45),.06,"Marble3"); k.p.lathe([(.04,0),(.2,.06)],"Marble3",(1,.95,.42),n=18); [k.a.path([(1,.95,.5),(1+.12*math.cos(a),.95+.1*math.sin(a),.72+.03*k.w(2,j*.1)),(1+.28*math.cos(a),.95+.24*math.sin(a),.45),(1+.36*math.cos(a),.95+.3*math.sin(a),.14)],.018,"#d8f2ff",.012,5) for j,a in enumerate([i*TAU/8 for i in range(8)])]; k.lv>1 and [k.bush(q,.4,.8,"Leaf","Berry") for q in(.35,1.65)]
@B
def Valetudinarium(k): k.yard("Sand"); house(k,.3,1.3,2.3,1.0,.62,"hip",.5,0,.5,"plaster","Tile","tile"); colon(k,.4,1.3,2.1,.6,8,.28); k.p.box((1.45,1.02,.95),(.24,.03,.24),"Linen3",.01); k.p.box((1.45,1.0,.95),(.05,.03,.18),"Red",.002); k.p.box((1.45,1.0,.95),(.18,.03,.05),"Red",.002); k.garden(.3,.35,.7,.35); k.p.box((2.1,.5,.14),(.5,.26,.05),"Linen3",.01); [k.p.rod((q,.5,0),(q,.5,.13),.02,"Wood1") for q in(1.92,2.28)]; k.lv>1 and k.pots(1.2,.4,3); k.lv>2 and k.garden(1.9,.75,.6,.2); k.flag(2.8,1.0,1.1,"Red")
# ---------- Medieval Age
@B
def ArmsHall(k): k.yard(); k.walls(.35,1.25,.95,1.0,1.35,"castle"); k.flat(.35,1.25,.95,1.0,1.35,"Stone1",.06,WALL["castle"],True); k.win(.6,1.25,.85,.1,.24); k.win(1.05,1.25,.85,.1,.24); k.door(.82,1.25,.28,.46); house(k,1.3,1.45,1.35,.8,.6,"gable",.5,3,None,"castle","Coal3","tile"); k.banner(1.65,1.45,.62,m="Red") if 0 else None; k.rack(1.5,.75,"sword",.5); k.dummy(2.4,.8); k.flag(.8,1.8,.8,z=1.4); k.flag(2.8,1.4,1.3); k.lv>1 and k.crates(.35,.6,3); k.lv>2 and k.dummy(2.7,.55); k.lv>3 and [k.banner(q,1.25,1.25) for q in(.47,1.18)]
@B
def CastleTower(k): x,y,w,d,h=sqtower(k,"castle",.92,1.4,1.15); [k.rtower(q,y+.02,.17,h+.22,"castle",win=0) for q in(x,x+w)]; k.door(1,y,.28,.45); k.win(.65,y,.55,.08,.22); k.win(1.35,y,.55,.08,.22); k.flag(1.62,y+d,.95,z=h); k.lv>1 and k.crates(.3,.45,2); k.lv>2 and k.fire(1.7,.45,0,.7); k.lv>3 and k.banner(1,y,.86,.2,.34)
@B
def CrossbowRange(k): rangeyard(k,lambda k:(house(k,.3,2.65,2.35,.95,.7,"gable",.6,5,None,"wood","Tile","tile"),[k.p.box((.55+.37*i,2.2,.18),(.24,.05,.34),"Blue",.02) for i in range(6)] and None),2.35,4)
@B
def DisFireWatch(k): k.yard(); k.walls(.35,1.35,.6,.6,2.0,"wood"); k.hip(.35,1.35,.6,.6,2.3,.4,"Tile","tile",.1); [k.p.rod((q,j,2.0),(q,j,2.3),.03,"Wood1") for q in(.4,.9) for j in(1.4,1.9)]; k.p.lathe([(.09,0),(.06,.12),(.02,.15)],"Bronze",(.65,1.5,2.08),n=14); house(k,1.0,1.25,.75,.75,.48,"gable",.4,2,.5,"timber","Tile","tile"); [k.p.box((.65,1.31,.3+.22*i),(.22,.03,.03),"Wood3",.004) for i in range(8)]; [k.p.lathe([(.05,0),(.07,.12)],"Wood",(1.2+.18*i,.75,0),n=10) for i in range(3)]; k.flag(1.0,1.15,1.1,"Red"); k.barrel(.35,.8,0,1.2)
def cathedral(k,x,y,w,d,h,th,wall="castle",roof="Coal3",cross="Gold",glass=("Red","Blue","Gold")):
    k.walls(x,y,w,d,h,wall); k.gable(x,y,w,d,h,h*.75,roof,"tile",.08,wall,True); [ (k.walls(q-.27,y-.12,.54,.54,th,wall),k.hip(q-.27,y-.12,.54,.54,th,th*.42,roof,"tile",.05),k.win(q,y-.12,th*.62,.13,.3)) for q in(x+.1,x+w-.1)]; cx=x+w/2; k.p.rod((cx,y,h*.95),(cx,y-.05,h*.95),w*.14,"Stone3",n=24); [k.p.slab([(0,0),(w*.115*math.cos(i*TAU/8),w*.115*math.sin(i*TAU/8)),(w*.115*math.cos((i+1)*TAU/8),w*.115*math.sin((i+1)*TAU/8))],(cx,y-.06,h*.95),(1,0,0),(0,0,1),.02,glass[i%len(glass)]+"3!" if 0 else {"Red":"#e8483a!","Blue":"#4a86f0!","Gold":"#ffd050!"}.get(glass[i%len(glass)],glass[i%len(glass)])) for i in range(8)]; k.door(cx,y,.34,.5); [k.win(x+w,y+d*(i+.7)/4,h*.3,.13,h*.45,True,side=True) for i in range(3)]; [k.p.box((x+w+.06,y+d*(i+.2)/4,h*.4),(.16,.1,h*.8),"Stone",.03) for i in range(4)]
    k.p.rod((cx,y,h*1.75),(cx,y,h*1.75+.3),.02,cross); k.p.rod((cx-.08,y,h*1.75+.2),(cx+.08,y,h*1.75+.2),.02,cross)
@B
def FthCathedral(k): k.yard("Stone1"); cathedral(k,.6,1.35,1.75,2.2,.95,1.7); k.pave(1.2,.15,.55,1.1); [k.flag(q,.8,1.1) for q in(.25,2.75)]; k.lv>1 and [k.tree(q,.6,.7) for q in(.45,2.5)]; k.lv>2 and [k.lamp(q,.5,.5) for q in(1.05,1.9)]
@B
def GrandCathedral(k): k.yard("Stone1"); cathedral(k,1.0,2.0,3.0,4.0,1.75,3.2); k.walls(.45,3.6,4.1,1.1,1.6,"castle"); k.gable(.45,3.6,4.1,1.1,1.6,.9,"Coal3","tile"); k.wins(.45,3.6,.55,.5,1,.18,.7,True); k.walls(2.2,3.85,.6,.6,3.6,"castle"); k.hip(2.2,3.85,.6,.6,3.6,1.6,"Coal3","tile",.05); k.p.ball((2.5,4.15,5.25),.07,"Gold",10); k.pave(1.9,.2,1.2,1.7); [k.tree(q,.9,1.1) for q in(.6,4.4)]; [k.lamp(q,1.0,.7) for q in(1.7,3.3)]; [k.flag(q,1.5,1.5) for q in(.45,4.55)]
@B
def Guildhall(k): k.yard(); k.walls(.3,1.1,1.4,1.1,.5,"castle"); [k.p.box((.42+.29*i,1.08,.2),(.18,.04,.36),"#33241f",.03) for i in range(5)]; k.walls(.25,1.05,1.5,1.2,.55,"timber",.5); k.wins(.25,1.05,1.5,.72,4,.14,.2,True); k.winsd(1.75,1.05,1.2,.72,2); k.hip(.25,1.05,1.5,1.2,1.05,.6,"Coal3","tile"); k.walls(.85,1.5,.3,.3,.4,"timber",1.5); k.hip(.85,1.5,.3,.3,1.9,.35,"Coal3","tile",.05); k.p.ball((1,1.03,1.1),.08,"Gold",12); k.flag(.2,.8,1.1); k.lv>1 and k.crates(1.5,.6,3); k.lv>2 and (k.awning(.3,.55,.6,.42,.42),k.banner(1.0,1.05,1.0))
@B
def KnightsHall(k): stable(k,"castle","Coal3","tile",3); k.walls(.2,1.5,.5,.65,1.05,"castle"); k.flat(.2,1.5,.5,.65,1.05,"Stone1",.05,WALL["castle"],True); k.rack(1.2,1.15,"spear",.4,3)
@B
def Monastery(k): k.yard(); house(k,.95,1.4,1.75,.95,.62,"gable",.55,5,.5,"stone","Coal3","tile"); k.rtower(.6,1.7,.33,1.25,"stone","cone","Coal3",.65); [k.p.box((1.15+.27*i,1.37,.2),(.17,.04,.36),"#33241f",.03) for i in range(0)]; k.garden(1.2,.45,.6,.4,("Purple3","#ffffff","Green")); k.garden(2.0,.45,.6,.4); k.fence(1.05,.3,2.75,.3,.18); k.lv>1 and k.well(.6,.75,.18); k.lv>2 and k.barrel(2.75,.95); k.flag(2.85,1.2,1.1,"#ffffff")
@B
def PikeYard(k): k.yard(); house(k,.35,1.4,1.35,.95,.72,"gable",.6,4,.5,"timber","Tile","tile"); k.stakes(1.85,2.2,2.8,2.2,.85,r=.035); k.stakes(2.82,2.15,2.82,1.2,.7,r=.035); k.rack(1.95,1.5,"spear",.6,6); [k.dummy(1.9+.42*i,.85) for i in range(2)]; k.flag(.2,1.2,1.15); k.lv>1 and k.dummy(2.7,.6); k.lv>2 and k.crates(.4,.5,3); k.lv>3 and k.banner(1.02,1.38,1.2)
@B
def PplScriptorium(k): k.yard(); house(k,.3,1.05,1.4,1.15,.75,"hip",.6,3,.5,"stone","Coal3","tile",wh=.26); k.p.box((1,1.15,1.05),(.3,.3,.35),"#f0deb0",.01); k.win(1,1.0,.95,.14,.18,True); k.gable(.84,.98,.32,.4,1.22,.2,"Coal3","tile",.05); k.p.box((.5,.55,.24),(.32,.2,.04),"Wood",.01,Rx(-28)); k.p.box((.5,.53,.27),(.24,.15,.02),"Linen3",.004,Rx(-28)); k.p.rod((.5,.58,0),(.5,.58,.22),.03,"Wood1"); k.flag(1.82,.9,1.1,"Red"); k.lv>1 and [k.p.box((1.3+.02*i,.5,.04+.06*i),(.22,.16,.055),("Red","Blue","Green","Purple")[i],.01) for i in range(4)]; k.lv>2 and k.garden(1.0,.25,.6,.2)
@B
def PplUniversity(k): k.yard("Grass"); house(k,.35,2.0,1.9,1.3,.8,"gable",.65,6,.5,"stone","Coal3","tile",wh=.32); [k.p.box((.55+.3*i,1.96,.2),(.18,.04,.34),"#e8e2d8",.03) for i in range(0)]; k.walls(2.1,2.0,.6,.6,1.7,"stone"); k.hip(2.1,2.0,.6,.6,1.7,.6,"Coal3","tile",.06); k.p.rod((2.4,1.99,1.4),(2.4,1.95,1.4),.17,"Linen3",n=22); k.p.rod((2.4,1.94,1.4),(2.4,1.94,1.53),.012,"Ink",n=4); k.p.rod((2.4,1.94,1.4),(2.49,1.94,1.4),.012,"Ink",n=4); k.pave(1.1,.15,.4,1.75); [k.tree(q,j,.8) for q,j in((.5,1.1),(2.45,1.15))]; k.lv>1 and [k.garden(q,.5,.6,.3) for q in(.35,1.7)]; k.lv>2 and [k.lamp(q,.9,.5) for q in(.95,1.65)]; k.flag(2.8,1.6,1.2,"Purple")
@B
def RiverFishery(k): shore(k,None,.85); house(k,.4,1.35,1.2,.95,.6,"gable",.55,3,.5,"timber","Tile","tile"); k.dock(1.7,.15,.6,1.1); k.fence(1.85,1.75,2.75,1.75,.5,n=2); [k.p.ball((1.95+.12*i,1.73,.38),(.03,.02,.08),"Chrome",7) for i in range(7)]; k.crates(2.45,1.1,2); k.mach(MC.Canoe,.9,.42,.34,6,0); k.chim(1.3,2.0,.85,.4); k.lv>1 and k.barrel(.3,1.0); k.lv>2 and k.crates(2.4,2.1,3)
@B
def RiverLongshipYard(k): shore(k,None,1.0); house(k,1.15,2.55,1.55,.95,.65,"gable",.7,3,.4,"log","Thatch","thatch"); k.mach(MC.Galley,1.5,1.5,.5,4) if 0 else k.mach(lambda p,s,T,r:MC.Galley(p,s,T,r,1.0,True),1.45,.5,.44,4); k.logs(.25,2.5,6,.65); k.fence(.3,1.7,1.0,1.7,.4,n=2); [k.p.rod((.4+.18*i,1.66,.28),(.4+.18*i,1.62,.28),.09,("Red","Blue","Gold")[i%3],n=14) for i in range(3+(k.lv>2))]; k.lv>1 and k.crates(2.4,1.6,3); k.lv>2 and k.barrel(1.7,1.5); k.lv>3 and k.banner(1.4,2.52,.6); k.flag(.95,2.4,1.4)
@B
def RuneQuarry(k): k.yard("Stone1"); k.pit(.3,1.3,2.3,1.9,"Stone1","Rune!"); [ (k.p.box((.55+.42*i,.7,.32),(.3,.15,.64),"Coal1",.03),[k.p.box((.55+.42*i+x,.615,.2+z),(.02,.02,.14),"Rune!",.002,Ry(r_)) for x,z,r_ in((-.05,.1,0),(.02,.16,35),(.05,.24,-30))]) for i in range(1+k.lv)]; k.crane(1.75,1.7,1.25,.7,hook="Coal1"); k.flag(2.8,1.0,1.1); k.gems(2.4,.5,"Rune",5)
@B
def RuneShrine(k): k.yard("Grass"); k.slab(.4,.7,1.2,1.2,.08,"Stone"); [ (k.p.box((1+.55*math.cos(a),1.35+.6*math.sin(a),.45+.15*(i%2)),(.26,.16,.9+.3*(i%2)),"Coal1",.03,Rz(math.degrees(a)+90)),k.p.box((1+.55*math.cos(a)+(0),1.35+.6*math.sin(a)-.09,.6),(.03,.03,.32),"Rune!",.004)) for i,a in enumerate((.35,1.57,2.8))]; k.p.box((1,1.0,.17),(.6,.32,.18),"Stone3",.03); k.p.box((1,1.0,.265),(.42,.18,.01),"Rune!",.002); k.crystal(1,1.35,.75+.1*k.lv,.13,.42,"Rune",True); k.lv>1 and k.gems(.4,.45,"Rune",5); k.lv>2 and k.gems(1.6,.45,"Rune",5)
@B
def SeaCogHarbour(k): shore(k,"Stone1",1.05); house(k,.4,2.1,1.2,1.05,.7,"gable",.6,3,.5,"timber","Tile","tile"); k.dock(.9,.4,.6,1.2); k.mach(MC.Galley,2.15,.5,.38,4); k.crane(2.35,1.9,1.4,-.6); k.crates(1.8,1.4,3); k.lv>1 and k.barrel(1.9,2.2); k.lv>2 and k.crates(2.5,2.5,4); k.flag(.25,1.9,1.4)
@B
def SeaPierHouses(k): k.water(.04,.04,2.92,3.7); k.dock(.15,1.0,2.65,.6,.22); [ (k.dock(.15+.92*i,1.6,.82,1.15,.22),k.p.push(Tr(0,0,.24)),house(k,.22+.92*i,1.85,.68,.8,.55,"gable",.5,1,.5 if 0 else .3,("timber","wood","timber")[i],("Tile","Coal3","Tile")[i],"tile",front=True,ov=.07,side=i==2),k.p.pop()) for i in range(3)]; k.mach(MC.Canoe,.8,.5,.34,6); k.lv>1 and k.crates(1.5,1.2,2); k.lv>2 and k.barrel(2.5,1.2,.24)
@B
def SeaWhalingStation(k): shore(k,"Stone1",.85); house(k,1.55,1.4,1.1,.95,.7,"gable",.55,2,.35,"wood","Tile","tile"); k.walls(.3,1.3,1.0,.5,.4,"wood"); [ (k.p.lathe([(.16,0),(.2,.2)],"Iron",(.5+.45*i,1.05,0),n=16),k.p.ball((.5+.45*i,1.05,.2),(.17,.17,.02),"Linen",12),k.smoke(.5+.45*i,1.05,.25,.5)) for i in range(2)]; k.p.path([(2.7,1.1,0),(2.62,1.1,.5),(2.5,1.1,.85)],.03,"Bone3"); k.p.path([(2.3,1.1,0),(2.38,1.1,.5),(2.5,1.1,.85)],.03,"Bone3"); k.dock(1.4,.15,.6,.95); k.lv>1 and k.barrel(.3,.95); k.lv>2 and k.crates(2.1,1.0,2); k.mach(MC.Canoe,.7,.42,.32,5)
@B
def SiegeYard(k): k.yard(); house(k,1.2,2.6,1.5,.95,.75,"gable",.6,0,.5,"wood","Tile","tile",dk="dark",dw=.8,dh=.62); k.mach(MC.Trebuchet,1.15,1.25,.66,12); k.flag(1.0,2.5,1.4); k.rocks(2.5,1.1,"Stone",7); k.logs(.2,2.9,6,.6); k.lv>1 and k.crates(2.35,.45,3); k.lv>2 and (k.crane(2.7,1.8,1.3,-.7),k.barrel(.3,2.5))
@B
def Steelworks(k): k.yard(); house(k,.35,1.9,1.5,1.2,.75,"gable",.6,0,.5,"stone","Coal3","tile",dk="fire",dw=.42,dh=.5); k.walls(.4,2.4,.45,.45,1.7,"stone"); k.smoke(.62,2.62,1.8,1.3); k.chim(1.6,2.7,.9,.9,.13,"#8a8386"); k.water(1.95,.35,.9,1.3); k.wheel(2.3,1.75,.55,.52,"Wood",10,paddles=True); k.p.box((2.3,2.0,.4),(.6,.3,.8),"Stone",.03); k.rocks(.5,.65,"Coal",7); [k.p.box((1.1+.17*i,.8,.05),(.12,.34,.07),"Steel",.02) for i in range(2+k.lv)]; k.lv>2 and k.crates(.4,1.2,3); k.flag(.2,1.7,1.3)
@B
def Townhouse(k): k.yard(); [ (k.walls(x,1.0,.68,1.15,.48,"stone"),k.walls(x-.02,.95,.72,1.25,.6,"timber",.48),k.gable(x-.02,.95,.72,1.25,1.08,.55,m,"tile",.07,"timber",True),k.wins(x,.95,.68,.68,2,.13,.2,True),k.win(x+.34,.95,1.2,.13,.18),k.door(x+(.2 if i else .48),1.0,.22,.38),k.win(x+(.48 if i else .18),1.0,.18,.12,.16)) for i,(x,m) in enumerate(((.28,"Tile"),(1.03,"Tile" if k.lv<2 else "Roof")))]; k.winsd(1.73,1.0,1.1,.68,2); k.chim(1.5,1.8,1.3,.4,.08); k.lv>1 and k.barrel(.25,.55); k.lv>2 and (k.garden(.7,.4,.6,.2),k.lamp(1.8,.5,.55))
@B
def WildMenagerie(k): k.yard("Stone1"); house(k,.75,2.2,1.45,1.15,.8,"hip",.45,4,.5,"stone","Coal3","tile"); k.dome(1.47,2.75,1.2,.34,"Gold",.4,8); [k.banner(q,2.2,.75,m="Purple") for q in(.95,2.0)]; k.pave(1.2,.2,.55,1.9); [ (k.slab(q,.5,.75,.75,.06,"Stone"),[k.p.rod((q+.05+.65*i/7,.52,0),(q+.05+.65*i/7,.52,.6),.014,"Iron") for i in range(8)],[k.p.rod((q+.7,.52+.7*i/6,0),(q+.7,.52+.7*i/6,.6),.014,"Iron") for i in range(7)],k.p.box((q+.375,.87,.62),(.8,.8,.04),"Iron",.01)) for q in(.2,2.0)]; k.beast("Bear",.58,.85,.3,10); k.beast("WhiteStag",2.35,.85,.28,10); k.lv>1 and [k.tree(q,1.75,.7) for q in(.4,2.65)]; k.lv>2 and [k.lamp(q,1.45,.55) for q in(1.1,1.85)]; k.lv>3 and k.flag(1.47,3.0,1.2,z=.9)
@B
def WildRanch(k): k.yard("Grass"); house(k,.6,2.35,1.55,1.05,.65,"hip",.6,3,.5,"wood","Wood","plank"); [k.p.path([(1.37,2.25,1.0),(1.37+q*.16,2.2,1.08),(1.37+q*.2,2.2,1.28)],.022,"Bone3",.006) for q in(-1,1)]; k.pen(.2,.3,2.55,1.65,h=.26); k.beast("Deer",.85,.85,.4,5); k.beast("Deer",1.75,1.3,.38,170); k.p.box((1.55,.5,.07),(.5,.16,.1),"Water",.02); k.hay(2.45,1.5,.8); k.lv>1 and k.beast("Horse",2.2,.8,.38,12); k.lv>2 and k.hay(.5,1.6,.8); k.lv>3 and k.beast("Deer",1.25,.65,.36,0); k.flag(2.6,2.3,1.2,"Gold")
