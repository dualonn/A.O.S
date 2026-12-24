"""blender -b --factory-startup -P render_mounts.py -- <outdir> <all|names> [frames]   Riders, beasts, vehicles, siege engines, boats, wagons."""
import sys,os,time,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *; import figure,poses,beasts,machines as M
a=sys.argv[sys.argv.index("--")+1:]; out=a[0]; only=set(a[2].split(",")) if len(a)>2 else None; U=json.load(open(os.path.join(HERE,"units.json")))
SIEGE=dict(CoveredRam=(M.Ram,0),RaiderRam=(M.Ram,1),Onager=(M.Onager,0),RaiderOnager=(M.Onager,1),Trebuchet=(M.Trebuchet,0),RaiderTrebuchet=(M.Trebuchet,1),GreatBombard=(M.Bombard,0),RaiderBombard=(M.Bombard,1),SiegeHowitzer=(M.Howitzer,0),RaiderHowitzer=(M.Howitzer,1),SteamSiegeTank=(M.SiegeTank,0),RaiderSteamTank=(M.SiegeTank,1),SiegeMech=(M.SiegeMech,0),RaiderMech=(M.SiegeMech,1),MissileCarrier=(M.MissileTruck,0),RaiderMissileCarrier=(M.MissileTruck,1),OrbitalBeacon=(M.Beacon,0),RaiderBeacon=(M.Beacon,1),RealityBreaker=(M.Breaker,0),RaiderBreaker=(M.Breaker,1),RuneColossus=(M.Colossus,0),RaiderColossus=(M.Colossus,1))
BOAT=dict(RiverReedRaft=(M.ReedRaft,0),RiverRaiderCanoe=(M.Canoe,1),RiverWarGalley=(M.Galley,0),RiverLongship=(lambda p,s,T,r:M.Galley(p,s,T,r,1.0,True),0),RiverRaiderLongboat=(lambda p,s,T,r:M.Galley(p,s,T,r,.86,True),1),RiverGalleon=(M.Galleon,0),RiverIronclad=(M.Ironclad,0),RiverHoverBarge=(M.HoverBarge,0),RiverRaiderLaunch=(M.Launch,1),RiverRaiderSkiff=(M.Skiff,1))
BOAT.update(SeaPirateSloop=(M.Sloop,1),SeaPirateBrig=(M.Brig,1),SeaPirateCorsair=(M.Corsair,1),SeaPirateHoverRaider=(M.HoverRaider,1),SeaPirateVoidReaver=(M.VoidReaver,1),SeaSerpent=(M.Serpent,1),SeaVoidEel=(M.VoidEel,1),SeaKraken=(M.Kraken,1),SeaLeviathan=(M.Leviathan,1))
TRADE={"Trade"+k:(f,0) for k,f in dict(Horsecaravan=M.Horsecaravan,Oxwagon=M.Oxwagon,Wagontrain=M.Wagontrain,Steamtrain=M.Steamtrain,Maglevfreighter=M.Maglev,Hoverfreighter=M.Hoverfreighter).items()}
import sea_life; TRADE.update({k:(f,0) for k,f in sea_life.ALL.items()})
J={}
for d in U:
    if d["sprite"]:
        n=d["sprite"].split("/")[0]
        if d["mount"]!="None" or d["beast"]!="None": J.setdefault(n,d)
for k in(SIEGE,BOAT,TRADE):
    for n in k: J[n]=dict(kind="siege" if k is SIEGE else "boat" if k is BOAT else "trade",f=k[n][0],raider=k[n][1])
ATK=[-.45,-1,.3,1,.7,.3,0]; REC=[0,0,0,1,.7,.35,.1]; ARM=[0,0,.35,1,1,.6,.2]; DEAD=[.1,.3,.6,.85,1,1]
def state(kind,i): 
    st=dict(kind=kind,t={"Idle":i/4,"Walk":i/8}.get(kind,0),rec=0,atk=0,arm=0,dead=0,flash=0)
    if kind=="Attack": st.update(rec=REC[i],atk=ATK[i],arm=ARM[i],flash={3:1,4:.4}.get(i,0),t=i/7)
    if kind=="Death": st.update(dead=DEAD[i],t=.1)
    return st
TURN=False; YAW=24   # which way riders and beasts face; render_dirs.py turns it
def root(yaw): s=Matrix(); sh=math.tan(rad(20)); s[0][2]=-math.sin(AZ)*sh; s[1][2]=math.cos(AZ)*sh; return s@Matrix.Rotation(AZ-rad(yaw),4,"Z")
tmp=[]
def put(p,mx,mat_=None,shadow=True):
    o=p.build()
    if o:
        bake(o,mx); o.visible_shadow=shadow; tmp.append(o)
        if mat_: o.data.materials.clear(); o.data.materials.append(mat_)
def clear():
    for o in tmp:
        me=o.data; bpy.data.objects.remove(o)
        if me.users==0: bpy.data.meshes.remove(me)
    tmp.clear()
def shot(mz,st,W,glow,big=1,up=False,quiet=False):
    fl=st["flash"]
    if not fl: return
    col=glow or "Fire"; t=V((mz[0],0,mz[1])); d=V((.86,0,.5)) if up else V((1,0,0)); k=(1 if fl==1 else .5)*big
    if not quiet:
        p=Part("f"); q=basis(d)
        for i in range(8): g=i/8*TAU; p.rod(t,t+(d*(.25+.13*(i%2))+q@V((math.cos(g),math.sin(g),0))*.16)*k,.045*k,col+"3!",.002,5)
        p.rod(t,t+d*.55*k,.075*k,col+"!",.003,8); put(p,W,shadow=False)
    p=Part("h"); p.ball(t+d*.15*k,.34*k,"#ffffff",18); put(p,W,figure.halo(col,2),False)
def burn(st,W,z=.6):
    dd=st["dead"]
    if dd<.3: return
    p=Part("s"); rg=random.Random(5); [p.ball((rg.uniform(-.5,.4),rg.uniform(-.25,.25),z+rg.uniform(.1,1.1)*dd),rg.uniform(.12,.28)*dd,"Coal1",10) for _ in range(9)]; put(p,W,figure.halo("Coal",.25),False); p=Part("fi"); [p.rod((x,y,z-.1),(x-.06,y,z+rg.uniform(.25,.55)*dd),.09*dd,"Fire!" if i%2 else "Glow!",.004,6) for i,(x,y) in enumerate([(rg.uniform(-.5,.45),rg.uniform(-.25,.2)) for _ in range(7)])]; put(p,W,shadow=False)
def ride(st_,sh,kind,i,vehicle,stand):
    p=poses.attack(st_,sh,i) if kind=="Attack" else poses.idle(st_,sh,i/4 if kind=="Idle" else i/8*2); p=dict(p); b=.03*math.sin(i/8*TAU*2) if kind=="Walk" and not vehicle else 0; p["lean"]=p["lean"]*.55; p["hip"]=(0,b-.01)
    if stand: p["feet"]={1:(.1,.06,0),-1:(-.13,.06,0)}
    elif vehicle: p["feet"]={1:(.1,.1,0),-1:(.0,.1,0)}
    else: p["feet"]={1:(.16,.22,-8),-1:(.12,.22,-8)}; p["wide"]=.3
    if kind=="Walk": p["cape"]=20
    return p
RIDE={"Horse":1,"Elephant":1,"Griffin":1,"Drake":1,"StarWhale":1}
def draw(n,d,fig,kind,i):
    st=state(kind,i); clear(); k=d.get("kind"); dead=st["dead"]; S=1
    if k:
        T="Red" if d["raider"] else "Blue"; W=root(YAW if TURN else 16 if k!="siege" else 24); p=Part(n)
        if k=="trade": S=.8; W=W@Matrix.Scale(S,4)
        if dead: W=W@Matrix.Translation((0,0,-.28*dead if k=="boat" else 0))@Matrix.Rotation(rad((14 if k=="boat" else 9)*dead),4,"X")@Matrix.Rotation(rad(-5*dead),4,"Y")
        r=d["f"](p,st,T,d["raider"]) or {}; put(p,W); mz=r.get("muzzle"); mz and shot(mz,st,W,r.get("glow"),r.get("big",1),r.get("up"),r.get("quiet")); dead and burn(st,W); return
    S=d["scale"]; W=root(YAW)@Matrix.Scale(S,4); T=d["team"]; mt=d["mount"]; raider=d["raider"] or T=="Red"
    if d["beast"]!="None":
        b=n.replace("Wild_","").replace("Tamed_","").replace("QuestSpiritWolf","Wolf"); col={"QuestSpiritWolf":"Moonstone"}.get(n); 
        if b in("GiantSpider","QuestBroodMother"): st["spider"]=T; b="Spider"
        if n.startswith("Tamed_"): st["collar"]=T
        Wb=W
        if dead: h=beasts.height(b) if b in beasts.S else 1; w=.5*h; Wb=W@Matrix.Translation((0,0,.0))@Matrix.Rotation(rad(-84*dead),4,"X")@Matrix.Translation((0,-.0,0)); Wb=W@Matrix.Translation((0,-.35*h*dead,.22*h*dead))@Matrix.Rotation(rad(-82*dead),4,"X"); 
        if dead and b in beasts.S and beasts.S[b].get("fly"): Wb=W@Matrix.Translation((0,0,-beasts.S[b]["fly"]*0-.3*dead))@Matrix.Rotation(rad(-60*dead),4,"X")
        p=Part(b); beasts.draw(p,b,st,col); put(p,Wb); return
    p=Part(mt); side=0; veh=True; stand=False; r={}
    if mt in RIDE:
        veh=False; kk=mt; col=None; x=0
        if mt=="Horse": st["saddle"]=T; col=d["coat"]; x=-.03; zz=beasts.height("Horse")*.985; 
        if mt=="Horse" and d["barding"]: st["barding"]=T
        if mt=="Elephant": kk="Mammoth" if d["coat"]=="Fur" else "Elephant"; st["saddle"]=T; zz=beasts.height(kk)+.02; x=-.1
        if mt=="Griffin": kk="Wyvern" if d["coat"]=="Wyvern" else "Griffin"; st["saddle"]=T; h0=beasts.S[kk]; zz=h0["h"]+h0["r"]*1.7+h0["fly"]+.05*math.sin(st["t"]*TAU); x=-.12
        if mt=="Drake": st["saddle"]=T; zz=beasts.height("Drake"); x=0
        if mt=="StarWhale": zz=1.7; x=.1; st["whale"]="Rift" if raider else "Whale"
        st2=dict(st,atk=st["atk"]*(.25 if mt!="Drake" else .5)); st2["kind"]="Idle" if kind=="Attack" else kind
        Wm=W
        if dead: fly=.0 if mt in("Horse","Elephant","Drake") else 1.0; Wm=W@Matrix.Translation((.1,-.4*zz*dead*(1-fly),(.2*zz*(1-fly)-.55*fly)*dead))@Matrix.Rotation(rad(-82*dead*(1-fly*.5)),4,"X")
        beasts.draw(p,kk,st2,col); 
        if mt=="Elephant" and not dead: p.box((x-.1,0,zz-.02),(.75,.6,.08),"Wood",.02); [p.box((x-.1,q*.3,zz+.12),(.75,.04,.24),T,.02) for q in(-1,1)]; zz+=.16
        put(p,Wm); r=dict(seat=(x,zz-.1),rider=1); hip=True
    elif mt=="Cannon": r=M.FieldGun(p,st,T,"Bronze" if n!="Howitzer" else "Iron"); put(p,W@Matrix.Translation((.2,0,0))); r["seat"]=(-.55,0); r["foot"]=True
    elif mt in("Jetpack","SolarWings","HaloWings"): r=dict(seat=(0,1.05+M.bob(st)),stand=True,wear=mt)
    else:
        f={"ArmouredCar":M.ArmouredCar,"Crawler":M.Crawler,"Drill":M.Drill,"Walker":M.Walker,"Jet":M.Jet,"FoldCruiser":M.Cruiser,"Ark":M.Ark,"SolarBarque":M.Barque,"SeedShip":M.SeedShip,"Comet":M.Comet}.get(mt)
        if f: r=f(p,st,T)
        elif mt=="Tank": r=M.Tank(p,st,T)
        elif mt in("HoverTank","HoverCar"): r=M.HoverHull(p,st,T,mt=="HoverTank")
        elif mt in("Airship","Biplane","Drone"): r=getattr(M,mt)(p,st,T,raider)
        elif mt in("Skybike","Starship"): r=M.StarHull(p,st,T,mt=="Starship",raider)
        elif mt=="HoverThrone": r=M.Throne(p,st,T,raider)
        elif mt=="SunOrb": r=M.SunOrb(p,st,T,raider)
        elif mt=="GravityPyramid": r=M.Pyramid(p,st,T,raider)
        elif mt=="GateRing": r=M.GateRing(p,st,T,raider)
        elif mt=="Planetoid": r=M.Planet(p,st,T,raider)
        elif mt=="Chariot": r=M.Chariot(p,st,T,d["coat"])
        Wm=W
        if dead: air=1 if r.get("seat",(0,0))[1]>.7 or mt in("Jet","Drone") else 0; W=W@Matrix.Translation((0,0,-.75*dead*air))@Matrix.Rotation(rad(12*dead),4,"X")@Matrix.Rotation(rad(-8*dead),4,"Y")
        put(p,W); dead and mt!="Chariot" and burn(st,W,.7)
        if r.get("muzzle"): shot(r["muzzle"],st,W,r.get("glow"),1.1)
    if not fig or "seat" not in r: 
        if mt=="Cannon" and fig: pass
        else: return
    if mt=="Cannon" and r.get("muzzle"): shot((r["muzzle"][0]+.2,r["muzzle"][1]),st,W,None,1.2)
    sx,sz=r["seat"]; k_=r.get("rider",1); foot=r.get("foot"); sd=r.get("stand",False)
    if not veh: off=sz-.6; 
    elif foot: off=0
    elif sd: off=sz
    else: off=sz-.34*k_
    R=W@Matrix.Translation((sx,r.get("y",0),off)); fig.root=R@LEANI
    fig.size=k_
    if dead and (not veh or mt in("Chariot","Jetpack","SolarWings","HaloWings","Comet","Planetoid","Cannon")):
        q=dead if not foot else 0; fig.root=(root(YAW)@Matrix.Scale(S,4))@Matrix.Translation((sx-.55*dead*(not foot),-.15*dead,off*(1-min(1,dead*1.1))))@LEANI; fig.pose(poses.death(fig.style,fig.shield,i),fx=False); return
    if foot and kind!="Attack": pz=poses.idle(fig.style,fig.shield,i/4) if kind=="Idle" else poses.walk(fig.style,fig.shield,i/8)
    elif foot: pz=poses.attack(fig.style,fig.shield,i); pz=dict(pz,flash=0)
    else: pz=ride(fig.style,fig.shield,kind if kind!="Death" else "Idle",i if kind!="Death" else 0,veh,sd)
    if r.get("muzzle") and not foot: pz=ride(fig.style,fig.shield,"Idle",0,veh,sd); pz["glow"]=0; pz["flash"]=0
    if r.get("wear") and kind!="Death": pz["feet"]={1:(.06,.0,20),-1:(-.12,.03,30)}; pz["lean"]=pz["lean"]+(14 if kind=="Walk" else 4)
    fig.pose(pz,phase=st["t"],trail=(max(1.6,i-1.5),i) if kind=="Attack" and i in(3,4) and fig.style in("slash","heavy") and not r.get("muzzle") else None)
    if r.get("wear") and kind!="Death":
        w=Part("wear"); w.push(fig.m["body"]); fl=math.sin(st["t"]*TAU)
        if mt=="Jetpack": [(w.lathe([(.05,.78),(.075,.84),(.075,1.12),(.03,1.2)],"Chrome",c=(-.19,q*.085,0),n=14),w.rod((-.19,q*.085,.78),(-.24,q*.09,.42+.05*fl),.055,"Fire!",.004,8)) for q in(-1,1)]; w.box((-.15,0,1.0),(.06,.2,.2),T,.02)
        elif mt=="SolarWings": c={"SunHelm":("Gold","Solar!"),"HiveHead":("Hive3","Glow!"),"EclipseHood":("Eclipse3","Heliolite!")}.get(d["head"],("Gold","Solar!")); beasts.wing(w,-.12,1.05,.95,c[0],c[1],28+22*fl,d["head"]!="HiveHead",.06)
        else: c=("Pearl3","Gold") if d["head"]!="UnmadeHead" else("Entropy1","#ff3a3a!"); [beasts.wing(w,-.12,1.05-.12*j,.95-.25*j,c[0],c[1],(34-24*j)+20*fl,True,.06) for j in(0,1)]; w.ring((0,0,1.72),.17,.02,"Solar!" if d["head"]!="UnmadeHead" else "#ff3a3a!")
        w.pop(); put(w,fig.W)
LEANI=(figure.LEAN).inverted()@Matrix.Identity(4)   # riders use the mount's own shear, not their own lean
def main():
    names=[n for n in J if not os.path.exists(os.path.join(out,n,"grid.json"))] if a[1]=="all" else a[1].split(",")
    setup(24)
    for n in names:
        d=J[n]; t0=time.time(); S=d.get("scale",1); K=figure.W_PER_M*figure.PPT; big={"trade":(9.6,3.6,5.2),"boat":(5.6,4.4,2.6)}.get(d.get("kind")); w,h,ax=big or ((6.4,5.0,2.9) if "SkyWhale" not in n else (8,5,4)); ay=1.0; w,h,ax,ay=[v*S for v in(w,h,ax,ay)]; od=os.path.join(out,n); g=Grid(od,w,h,K,ax,ay,len(only or figure.FRAMES)); fig=None
        if d.get("mount","None") not in("None","Jet","Drone"): st_=dict(d); st_["weapon"]={"Cannon":"None" if d["mount"]!="Cannon" else "Cannon","Grenade":"Grenade"}.get(d["weapon"],d["weapon"]); fig=figure.Figure(st_)
        for kind,i in figure.FRAMES:
            if (only and f"{kind}{i}" not in only) or (d.get("kind")=="trade" and kind in("Attack","Death")): continue
            draw(n,d,fig,kind,i); g.snap(f"{kind}{i}")
        g.finish(boat=d.get("kind")=="boat"); clear(); fig and fig.remove(); print("UNIT",n,round(time.time()-t0,1),flush=True)
if __name__=="__main__": main()
