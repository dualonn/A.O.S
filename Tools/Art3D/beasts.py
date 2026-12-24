"""Animals: one adjustable body plan, rebuilt each frame so legs, neck and tail bend. Facing +x, feet at z=0."""
from core import *
from figure import reach
def loft(p,cs,mt,n=14):
    """cs: [((x,y,z), ry, rz)...] rings along a spine."""
    rs=[]; k=len(cs)
    for i,(c,a,b) in enumerate(cs):
        d=V(cs[min(i+1,k-1)][0])-V(cs[max(i-1,0)][0]); q=basis(d,(0,1,0)); rs.append([V(c)+q@V((a*math.cos(j/n*TAU),b*math.sin(j/n*TAU),0)) for j in range(n)])
    p.tube(rs,mt,n)
D=dict(l=1.0,h=.5,r=.24,n=.0,na=45,nl=.3,nr=.13,hl=.34,hr=.12,sn=.07,legs=4,lr=.05,tail=.4,ta=-40,tr=.04,col="Horse",bel=None,dk=None,eye="Coal0",hump=0,fly=0,ex=(),gait="trot")
S={ # sizes in model units
"Horse":dict(l=1.15,h=.78,r=.25,na=52,nl=.52,nr=.15,hl=.42,hr=.115,sn=.075,lr=.052,tail=.55,ta=-62,tr=.06,ex=("mane","ears","hoof")),
"Wolf":dict(l=1.0,h=.44,r=.2,na=22,nl=.28,nr=.15,hl=.36,hr=.13,sn=.05,lr=.045,tail=.5,ta=-32,tr=.075,col="Wolf",bel="Wolf3",eye="Glow!",ex=("ears","fur","fang")),
"Bear":dict(l=1.35,h=.5,r=.42,na=6,nl=.22,nr=.27,hl=.4,hr=.2,sn=.1,lr=.13,tail=.08,col="Fur",bel="Fur1",hump=.1,ex=("round","fur")),
"Ox":dict(l=1.15,h=.46,r=.34,na=4,nl=.2,nr=.24,hl=.4,hr=.18,sn=.1,lr=.08,tail=.45,ta=-65,tr=.03,col="Horse",bel="Horse1",hump=.05,ex=("ears","hoof")),
"Boar":dict(l=1.05,h=.34,r=.32,na=-6,nl=.16,nr=.23,hl=.42,hr=.18,sn=.09,lr=.07,tail=.22,ta=-20,tr=.02,col="Fur1",bel="Fur",ex=("ears","tusk","bristle")),
"Deer":dict(l=.8,h=.7,r=.19,na=66,nl=.42,nr=.09,hl=.28,hr=.085,sn=.045,lr=.034,tail=.12,ta=20,tr=.05,col="Fur3",bel="Linen3",ex=("ears","antler","spots","hoof")),
"WhiteStag":dict(l=1.25,h=1.1,r=.29,na=68,nl=.62,nr=.13,hl=.4,hr=.12,sn=.06,lr=.05,tail=.2,ta=15,tr=.07,col="Flower",bel="Marble3",eye="Glow!",ex=("ears","antlerG","hoof")),
"Antelope":dict(l=.82,h=.72,r=.2,na=62,nl=.4,nr=.09,hl=.28,hr=.085,sn=.045,lr=.034,tail=.2,ta=-60,tr=.03,col="Sand1",bel="Linen3",ex=("ears","horns","stripe","hoof")),
"Mammoth":dict(l=1.75,h=.8,r=.62,na=14,nl=.24,nr=.4,hl=.42,hr=.4,sn=.28,lr=.17,tail=.4,ta=-70,tr=.035,col="Fur",bel="Fur1",hump=.12,ex=("trunk","tusks","fur","flap")),
"AncientMammoth":dict(l=2.5,h=1.1,r=.88,na=14,nl=.34,nr=.56,hl=.58,hr=.56,sn=.4,lr=.24,tail=.55,ta=-70,tr=.05,col="Bone1",bel="Rock1",hump=.16,ex=("trunk","tusks","fur","flap","moss")),
"Elephant":dict(l=1.45,h=.75,r=.52,na=16,nl=.2,nr=.32,hl=.36,hr=.33,sn=.24,lr=.15,tail=.4,ta=-70,tr=.028,col="Elephant",bel="Elephant1",ex=("trunk","tusks","flap")),
"CraterHulk":dict(l=1.55,h=.6,r=.58,na=4,nl=.2,nr=.36,hl=.44,hr=.28,sn=.18,lr=.16,tail=.2,col="Rock",bel="Stone",hump=.16,eye="Glow!",ex=("spikesS","rocky")),
"CrystalBeast":dict(l=1.5,h=.5,r=.5,na=10,nl=.22,nr=.3,hl=.46,hr=.22,sn=.12,lr=.13,tail=.3,tr=.07,col="Moonstone",bel="Stone",hump=.1,eye="Mana!",ex=("spikesC","hornC")),
"Shardback":dict(l=2.4,h=.85,r=.85,na=12,nl=.36,nr=.48,hl=.7,hr=.34,sn=.2,lr=.24,tail=.5,tr=.12,col="Riftstone",bel="Rift1",hump=.18,eye="Mana!",ex=("spikesC","hornC")),
"CanopyStrider":dict(l=1.0,h=1.45,r=.28,na=70,nl=1.15,nr=.1,hl=.34,hr=.1,sn=.05,lr=.055,tail=.4,ta=-50,tr=.04,col="Reefskin",bel="Rune3",ex=("spots","knobs")),
"FrostStrider":dict(l=.95,h=.85,r=.24,na=48,nl=.42,nr=.12,hl=.34,hr=.1,sn=.05,lr=.05,tail=.15,legs=6,col="Frostskin",bel="Marble3",eye="Mana!",ex=("hornC","hoof")),
"DuneWyrm":dict(l=2.5,h=.14,r=.24,na=16,nl=.35,nr=.2,hl=.4,hr=.19,sn=.12,legs=6,lr=.06,tail=.8,ta=-6,tr=.16,col="Sandskin",bel="Sand3",ex=("spikesG","snake")),
"EmberHound":dict(l=1.05,h=.42,r=.2,na=24,nl=.26,nr=.15,hl=.38,hr=.13,sn=.055,lr=.05,tail=.5,ta=10,tr=.06,col="Ashskin",bel="Ashskin1",eye="Glow!",ex=("ears","flame","fang")),
"Griffin":dict(l=.95,h=.45,r=.24,na=46,nl=.34,nr=.16,hl=.26,hr=.14,sn=.05,lr=.05,tail=.6,ta=-10,tr=.03,col="Griffin",bel="Linen3",fly=1.0,ex=("wings","beak","whitehead","tuft")),
"StormGriffin":dict(l=1.3,h=.55,r=.33,na=46,nl=.45,nr=.21,hl=.34,hr=.18,sn=.06,lr=.065,tail=.8,ta=-10,tr=.04,col="Wyvern",bel="Marble3",fly=1.2,ex=("wings","beak","whitehead","tuft","storm")),
"IceLurker":dict(l=1.2,h=.34,r=.22,na=8,nl=.2,nr=.18,hl=.38,hr=.15,sn=.08,lr=.07,tail=.85,ta=-16,tr=.05,col="Flower",bel="Frostskin",eye="Mana!",ex=("round","stripeB","fang")),
"MagmaTortoise":dict(l=1.45,h=.3,r=.42,na=-4,nl=.34,nr=.15,hl=.34,hr=.16,sn=.1,lr=.13,tail=.3,tr=.08,col="Rock1",bel="Rock",eye="Glow!",ex=("shellM",)),
"Mossback":dict(l=1.0,h=.24,r=.28,na=6,nl=.26,nr=.12,hl=.3,hr=.13,sn=.08,lr=.09,tail=.2,tr=.06,col="Troll",bel="Bogskin",ex=("shellG",)),
"MireLurker":dict(l=1.6,h=.12,r=.2,na=-4,nl=.18,nr=.17,hl=.62,hr=.14,sn=.07,lr=.06,tail=1.3,ta=-4,tr=.14,col="Bogskin",bel="Straw3",eye="Glow!",ex=("bumps","fang","snake")),
"RazorRaptor":dict(l=.7,h=.55,r=.2,na=62,nl=.36,nr=.1,hl=.42,hr=.11,sn=.05,legs=2,lr=.06,tail=.9,ta=6,tr=.1,col="Leaf",bel="Sand2",eye="Glow!",ex=("crest","arms","fang")),
"SandSkitter":dict(l=.7,h=.24,r=.18,na=4,nl=.1,nr=.14,hl=.24,hr=.12,sn=.05,legs=6,lr=.03,tail=.5,ta=50,tr=.05,col="Sandskin",bel="Sand3",ex=("sting","plates")),
"ShellCrawler":dict(l=.6,h=.24,r=.24,na=0,nl=.1,nr=.14,hl=.2,hr=.12,sn=.08,legs=6,lr=.035,tail=0,col="Roof",bel="Linen3",ex=("claws","shellR")),
"ShardStalker":dict(l=1.05,h=.38,r=.2,na=14,nl=.24,nr=.15,hl=.38,hr=.13,sn=.05,lr=.05,tail=.6,ta=-20,tr=.05,col="Shardskin",bel="Riftstone3",eye="Mana!",ex=("spikesC","fang","ears")),
"Wyvern":dict(l=.85,h=.4,r=.22,na=44,nl=.55,nr=.12,hl=.4,hr=.11,sn=.05,legs=2,lr=.06,tail=1.0,ta=-6,tr=.1,col="Wyvern",bel="Straw3",eye="Glow!",fly=1.1,ex=("wingsB","hornsB","fang")),
"Drake":dict(l=1.3,h=.6,r=.36,na=44,nl=.62,nr=.18,hl=.5,hr=.15,sn=.08,legs=4,lr=.1,tail=1.35,ta=-22,tr=.17,col="Drake",bel="Straw3",eye="Glow!",ex=("wingsB","hornsB","fang","spikesD")),
}
SPECIAL={"PrismMoth","SkyWhale","StarWhale","SporeGrazer","Spider"}
def height(k): d={**D,**S[k]}; return d["h"]+d["r"]*1.9
def wing(p,x,z,s,m,m2,flap,feather,y0=.1):
    for q in(-1,1):
        a=rad(flap)*1.0; tip=lambda u,v: (x-.12*s-v*s*.75+.18*s*u,q*(y0+u*s*math.cos(a)*1.0),z+u*s*math.sin(a)*1.0+.12*s*math.sin(u*3)-(.12*v*s if u<.9 else 0))
        if feather:
            for i in range(9): u=.12+.88*i/8; b=tip(u*.55,.0); e=tip(u,.55+.55*(1-u)); d=V(e)-V(b); p.slab([(0,0),(.1*s,.25*d.length),(.1*s,.86*d.length),(0,d.length),(-.1*s,.86*d.length),(-.1*s,.15*d.length)],b,V((1,.2*q,.1)),d,.02,m if i%2 else m2)
            p.path([tip(0,0),tip(.3,-.05),tip(.62,.0)],.05*s,m,.03*s)
        else:
            n=6; top=[tip(i/n,-.05*math.sin(i/n*3)) for i in range(n+1)]; bot=[tip(i/n*.96,.9-.25*(i/n)-.16*abs(math.sin(i/n*math.pi*2.5))) for i in range(n+1)]; p.add(top+bot,[(i,i+1,n+2+i,n+1+i) for i in range(n)],m2,True); p.path(top,.035*s,m,.012*s); [p.path([top[2],bot[j]],.014*s,m,.004) for j in(1,3,5)]
def draw(p,k,st,col=None):
    """st: walk phase t, kind, atk (lunge 0..1), rear, dead 0..1."""
    if k in SPECIAL: return special(p,k,st)
    d={**D,**S[k]}
    if col: d["col"]=col
    t=st["t"]; kd=st["kind"]; m,bel=d["col"],d["bel"] or d["col"]+"1"; dk=d["dk"] or m+"1"; L,H,R0=d["l"],d["h"],d["r"]; ex=d["ex"]; w=kd=="Walk"; atk=st.get("atk",0); z0=H+R0*.85+(.02*math.sin(t*TAU*2) if w else .012*math.sin(t*TAU)); fl=d["fly"]; dx=.22*atk*L; sw=lambda x:(.1*math.sin(t*TAU-x*3) if "snake" in ex and w else 0)
    if fl: z0+=.05*math.sin(t*TAU)
    X=lambda u:(u-.5)*L+dx
    bz=lambda u: z0+d["hump"]*math.exp(-((u-.78)/.2)**2)
    loft(p,[((X(u),sw(X(u)),bz(u)),R0*a*.86,R0*a) for u,a in((-.05,.35),(.02,.72),(.15,.94),(.4,.92),(.7,1.0),(.92,.88),(1.03,.55))],m,18)
    loft(p,[((X(u),sw(X(u)),bz(u)-R0*.3),R0*a*.7,R0*a*.76) for u,a in((.1,.5),(.25,.92),(.7,.96),(.95,.5))],bel,14)
    # neck, head
    na=rad(d["na"]+(-26*atk if atk>0 else -40*atk)+(4*math.sin(t*TAU*2) if w else 2*math.sin(t*TAU))); b=V((X(.93),sw(X(.93)),bz(.93)+R0*.25)); hd=b+V((math.cos(na),0,math.sin(na)))*d["nl"]; loft(p,[(tuple(b-V((.12*L,0,.1*R0))),d["nr"]*1.5,d["nr"]*1.7),(tuple(b.lerp(hd,.45)),d["nr"]*1.1,d["nr"]*1.2),(tuple(hd),d["nr"]*.9,d["nr"]*.95)],m,12)
    ha=rad(-14 if d["na"]>30 else -8)+rad(12*atk); hx=V((math.cos(ha),0,math.sin(ha))); hu=V((-math.sin(ha),0,math.cos(ha))); HR,HL,SN=d["hr"],d["hl"],d["sn"]; hd=hd+hx*HR*.2; at=lambda u,y,v: tuple(hd+hx*(HL*u)+V((0,y,0))+hu*v)
    loft(p,[(at(-.25,0,0),HR*.7,HR*.7),(at(.05,0,.0),HR,HR),(at(.4,0,-HR*.12),HR*.8,HR*.78),(at(.8,0,-HR*.3),SN*1.05,SN),(at(1.0,0,-HR*.35),SN*.7,SN*.7)],m if "whitehead" not in ex else "Flower",14)
    if "beak" not in ex and "trunk" not in ex: p.ball(at(1.0,0,-HR*.25),SN*.5,"Coal0",8)
    for q in(-1,1): p.ball(at(.3,q*HR*.78,HR*.38),min(.055,HR*.22) if HR>.15 else .034,d["eye"],8)
    # legs
    nl=d["legs"]; pairs=nl//2; xs={1:(.45,),2:(.14,.84),3:(.1,.48,.86)}[pairs]
    for i,u in enumerate(xs):
        for q in(-1,1):
            ph=(t+(0 if (i+(q>0))%2 else .5)+(.08*i))%1; hip=V((X(u),q*R0*.62+sw(X(u)),z0-R0*.25)); g=0; fx=0
            if fl: fz=z0-R0*.25-H*.75; fx=(-.12 if u<.5 else .1)*L; fx+=.03*math.sin(t*TAU+i)
            else:
                st_=.2*(H+.25) if w else 0; fz=.0
                if w: fx=st_*(1-4*ph) if ph<.5 else st_*(-1+4*(ph-.5)); fz=.22*H*math.sin((ph-.5)*TAU) if ph>.5 else 0
                if atk<0 and u>.6: fz=-atk*.35*H; fx=.12*L
                if atk>0 and u>.6: fx=.12*L
            f=V((X(u)+fx,q*R0*(.66 if nl<6 or k=="FrostStrider" else 1.5),max(0,fz)+d["lr"]*.8)); a=(hip-V((0,0,d["lr"]))-f).length; l1=l2=max(a*.52,(H+R0*.6)*.51); pole=(-1 if u<.5 else 1,0,.1) if nl<6 or k=="FrostStrider" else (0,q,1.2)
            kn,ft=reach(hip,f,l1,l2,pole); p.path([hip,tuple(V(hip).lerp(kn,.5)),kn],d["lr"]*2.1 if nl<6 else d["lr"]*1.3,m,d["lr"]*1.1,9); p.path([kn,ft],d["lr"]*1.1,dk if "hoof" in ex or q>0 else m,d["lr"]*.85,9); p.ball(kn,d["lr"]*1.1,m,8); p.ball(tuple(V(ft)+V((d["lr"]*.5,0,-d["lr"]*.2))),(d["lr"]*1.6,d["lr"]*1.2,d["lr"]*.8),"Coal" if "hoof" in ex else dk,10)
    # tail
    if d["tail"]:
        ta=rad(d["ta"]+10*math.sin(t*TAU)+18*max(0,atk)); r0=V((X(-.02),sw(X(0)),z0+R0*.25)); n=5; ps=[r0+V((-math.cos(ta*(.4+.6*i/n)),.12*math.sin(t*TAU-i*.8)*(i/n),math.sin(ta*(.4+.6*i/n))))*d["tail"]*(i/n) for i in range(n+1)]; p.path(ps,d["tr"],"Coal" if k=="Horse" else m,d["tr"]*.35,10)
        if "tuft" in ex: p.ball(ps[-1],.07,"Fur1",8)
        if "sting" in ex: p.rod(ps[-1],tuple(V(ps[-1])+V((.14,0,.06))),.045,"Coal",.003,6)
    rg=random.Random(3); top=lambda u,y=0: (X(u),y,bz(u)+R0*.92)
    if "ears" in ex: [p.rod(at(-.02,q*HR*.55,HR*.7),at(-.12,q*HR*.8,HR*1.7),HR*.34,m,.004,6) for q in(-1,1)]
    if "round" in ex: [p.ball(at(-.02,q*HR*.7,HR*.8),HR*.32,dk,8) for q in(-1,1)]
    if "mane" in ex: [p.rod(tuple(b.lerp(hd,i/9)+V((-.06,0,.11))),tuple(b.lerp(hd,i/9)+V((-.22,-.05,.05))),.04,"Coal",.004,5) for i in range(11)]
    if "fur" in ex:
        pts=[]
        for _ in range(300): u=rg.uniform(0,1); a=rg.uniform(-.4,math.pi+.4); pts.append(((X(u),R0*.86*math.cos(a),bz(u)+R0*.95*math.sin(a)),(-.75,math.cos(a)*.3,math.sin(a)*.12-.55)))
        p.tufts(pts,R0*.36,min(.034,R0*.075),[m,dk,m+"3" if m[-1].isalpha() else m])
    if "bristle" in ex: p.tufts([(top(u/14),(-.3,0,1)) for u in range(2,15)],.17,.04,["Coal","Coal1"])
    if "fang" in ex: [p.rod(at(.85,q*SN*.7,-HR*.45),at(.87,q*SN*.7,-HR*.95),.018,"Bone3",.002,5) for q in(-1,1)]
    if "tusk" in ex: [p.path([at(.75,q*SN*1.0,-HR*.4),at(.9,q*SN*1.9,-HR*.3),at(.88,q*SN*1.9,HR*.15)],.025,"Bone3",.004) for q in(-1,1)]
    if "trunk" in ex:
        z=at(.8,0,-HR*.25); tw=.12*math.sin(t*TAU); ps=[V(z),V(z)+V((.2*HL+.1*atk,0,-HR*.7)),V(z)+V((.15*HL+tw*.5+.3*atk,0,-HR*1.6)),V(z)+V((.45*HL+tw+.5*atk,0,-HR*(2.15-1.2*max(0,atk))))]; p.path(ps,HR*.36,m,HR*.13,10)
        L2=1 if k=="Elephant" else 1.5; [p.path([at(.72,q*HR*.5,-HR*.4),at(1.0,q*HR*.75,-HR*1.05),at(1.0+.35*L2,q*HR*.6,-HR*.95),at(1.0+.5*L2,q*HR*.4,-HR*.35)],HR*.13,"Bone3",.006) for q in(-1,1)]
    if "flap" in ex: [p.ball(at(-.1,q*(HR*1.0),HR*.05),(HR*.5,HR*.12,HR*.75),m if q<0 else dk,14) for q in(-1,1)]
    if "antler" in ex or "antlerG" in ex:
        g="Gold" if "antlerG" in ex else "Bone"; s=1.45 if g=="Gold" else 1
        for q in(-1,1): ps=[V(at(-.05,q*HR*.4,HR*.8))+V((-.1*s*u,q*.16*s*u,.34*s*u-.06*u*u)) for u in(0,.4,.8,1.15)]; p.path(ps,.022*s,g,.008); [p.rod(ps[i],ps[i]+V((.13*s,q*.03,.12*s)),.015*s,g,.003,5) for i in(1,2,3)]
    if "horns" in ex: [p.path([at(-.05,q*HR*.45,HR*.8),at(-.25,q*HR*.8,HR*2.6),at(-.1,q*HR*.9,HR*4.2)],.024,"Coal",.004) for q in(-1,1)]
    if "hornsB" in ex: [p.path([at(-.1,q*HR*.5,HR*.7),at(-.45,q*HR*.9,HR*1.5),at(-.75,q*HR*.8,HR*2.2)],.036,"Bone3",.004) for q in(-1,1)]
    if "knobs" in ex: [(p.rod(at(-.1,q*HR*.5,HR*.8),at(-.15,q*HR*.6,HR*2),.018,m),p.ball(at(-.15,q*HR*.6,HR*2.1),.034,"Gold",8)) for q in(-1,1)]
    if "hornC" in ex: p.rod(at(.15,0,HR*.7),at(.4,0,HR*2.9),HR*.28,"Mana!",.004,5)
    for key,mm in(("spikesC","Mana!"),("spikesS","Stone1"),("spikesG","Heliolite"),("spikesD","Bone1")):
        if key in ex:
            for i in range(8): u=.08+.84*i/7; s=R0*(.75 if key=="spikesC" else .5)*(.6+.6*math.sin(u*3.1)); [p.rod(top(u,y*R0*.3-.0),tuple(V(top(u,y*R0*.45))+V((-.25*s,y*s*.3,s))),s*.24,mm if i%2 or key!="spikesC" else "Neon!",.004,5) for y in((-1,1) if key in("spikesC","spikesS") else (0,))]
    if "flame" in ex: [p.rod(top(.1+.1*i),tuple(V(top(.1+.1*i))+V((-.12,.02*math.sin(i*2+t*9),.2+.07*math.sin(i*1.7+t*TAU*2)))),.06,"Fire!" if i%2 else "Glow!",.003,6) for i in range(9)]; p.rod(ps[-1] if d["tail"] else top(0),tuple(V(ps[-1])+V((-.1,0,.16))),.06,"Fire!",.003,6)
    if "spots" in ex: [p.ball((X(u),-R0*.86*math.cos(a)*.98,bz(u)+R0*.95*math.sin(a)),.028,"Flower" if k!="CanopyStrider" else "Rune3",6) for u,a in[(.12+.11*i,.25+.35*(i%3)) for i in range(8)]]
    if "stripe" in ex or "stripeB" in ex: [p.path([(X(.2+.12*i),-R0*.9*math.cos(a),bz(.2+.12*i)+R0*1.0*math.sin(a)) for a in(.1,.7,1.3)],.02,"Coal1" if "stripe" in ex else "Frostskin1") for i in range(5)]
    if "moss" in ex: [p.ball(top(rg.uniform(.1,.9),rg.uniform(-.3,.3)*R0),(.2,.18,.07),"Leaf",8) for _ in range(9)]
    if "rocky" in ex: [p.box((X(rg.uniform(.05,.95)),-R0*.75,bz(.5)+R0*rg.uniform(-.1,.6)),(.22,.12,.2),"Stone",.05) for _ in range(8)]
    if "shellM" in ex or "shellG" in ex or "shellR" in ex:
        c={"shellM":"Rock0","shellG":"Leaf","shellR":"Tile"}["shellM" if "shellM" in ex else "shellG" if "shellG" in ex else "shellR"]; p.ball((X(.46),0,z0),(L*.56,R0*1.35,R0*1.5),c,20,(-.05,1)); p.ring((X(.46),0,z0),1,.045,dk,sq=(L*.56,R0*1.35),n=30)
        for i in range(11): a=i*2.4; r=.12+.06*i; r=min(r,.8); xx,yy=r*math.cos(a),r*math.sin(a); zz=math.sqrt(max(0,1-r*r)); q=(X(.46)+L*.56*xx,R0*1.35*yy,z0+R0*1.5*zz); c=="Rock0" and p.ball(q,(.11,.09,.05),"Fire!",7); c=="Leaf" and p.ball(q,(.12,.12,.07),"Grass3",8); c=="Tile" and p.rod(q,(q[0]*1.1,q[1]*1.25,q[2]+.07),.03,"Bone",.003,5)
    if "bumps" in ex: [p.rod(top(.04*i,y*R0*.35),tuple(V(top(.04*i,y*R0*.4))+V((-.03,0,.07))),.035,dk,.004,5) for i in range(26) for y in(-1,1)]
    if "plates" in ex: [p.ring((X(.12+.2*i),0,z0),R0*.95,.03,"Tile",(1,0,0)) for i in range(5)]
    if "crest" in ex: p.slab([(-.22,0),(.2,0),(.14,.16),(-.02,.24),(-.18,.14)],(X(.45),0,z0+R0*.85),(1,0,0),(0,0,1),.04,"Berry")
    if "arms" in ex: [p.path([(X(.9),q*R0*.6,z0-.02),(X(1.05),q*R0*.7,z0-.16),(X(1.22),q*R0*.6,z0-.1)],.035,m,.016) for q in(-1,1)]
    if "claws" in ex: [(p.path([(X(1.0),q*.16,z0-.05),(X(1.2),q*.32,z0-.02),(X(1.45),q*.24,z0+.02)],.04,"Roof"),p.ball((X(1.5),q*.22,z0+.03),(.14,.08,.09),"Roof3",10)) for q in(-1,1)]
    if "beak" in ex: p.path([at(.7,0,-HR*.15),at(1.05,0,-HR*.2),at(1.2,0,-HR*.75)],SN*1.5,"Gold" if "storm" not in ex else "Mana",.006,10); [p.rod(at(-.1,q*HR*.4,HR*.7),at(-.35,q*HR*.6,HR*1.6),.03,"Flower",.003,5) for q in(-1,1)]
    fp=35+38*math.sin(t*TAU*(1 if kd!="Idle" else 1)) if fl else (38 if k=="Drake" else 60)
    if st.get("dead",0)>.5: fp=8
    if "wings" in ex: wing(p,X(.72),z0+R0*.6,L*1.15,m,"Straw3" if "storm" not in ex else "Frostskin",fp,True,R0*.5)
    if "wingsB" in ex: wing(p,X(.75),z0+R0*.6,L*(1.35 if fl else .95),m,"Straw" if k=="Wyvern" else "Fire1",fp,False,R0*.5)
    if st.get("barding"):
        T=st["barding"]; loft(p,[((X(u),0,bz(u)-.05),R0*a*.98,R0*a*1.18) for u,a in((-.03,.75),(.15,1.0),(.6,1.0),(.95,.95),(1.04,.7))],T,20); [p.box((X(.05+.1*i),q*R0*.96,z0-R0*1.0),(.1,.03,.3),T if i%2 else "Gold",.01) for i in range(10) for q in(-1,1)]; loft(p,[(at(.0,0,.04),HR*1.05,HR*1.0),(at(.5,0,.02),HR*.9,HR*.8),(at(.85,0,-.02),SN*1.2,SN*1.1)],"Steel",12); p.rod(at(.2,0,HR*.9),at(.3,0,HR*2.2),.03,"Gold",.003,6)
    if st.get("saddle"): T=st["saddle"]; loft(p,[((X(u),0,bz(u)+.015),R0*a*.9,R0*a*1.02) for u,a in((.3,1.0),(.34,1.03),(.62,1.05),(.66,1.02))],T,20); p.ball((X(.48),0,bz(.48)+R0*.95),(.17,.13,.06),"Leather",12); p.path([at(.75,-SN,0),at(.2,-HR*1.05,-.02),(X(.62),-.12,bz(.6)+R0+.1)],.011,"Leather0")
    if st.get("collar"): p.ring(tuple(b.lerp(hd,.55)),d["nr"]*1.12,.03,st["collar"],tuple(hd-b))
def special(p,k,st):
    t=st["t"]; atk=st.get("atk",0); b=math.sin(t*TAU)
    if k=="PrismMoth":
        z=1.15+.06*b; p.ball((0,0,z),(.2,.1,.1),"Linen",14); p.ball((.22,0,z+.03),.1,"Linen3",12); [p.ball((.29,q*.05,z+.06),.028,"Coal0",8) for q in(-1,1)]; [p.path([(.27,q*.03,z+.12),(.36,q*.1,z+.26),(.45,q*.16,z+.28)],.012,"Coal",.02) for q in(-1,1)]; a=rad(48+34*math.sin(t*TAU*2))
        for q in(-1,1):
            for j,(ln,x0,c) in enumerate(((.75,.06,("Berry3","Glow","Mana","Prism")),(.5,-.12,("Mana","Prism","Glow","Aether")))):
                for i in range(4): u0,u1=i/4,(i+1)/4; w0,w1=(.1+.3*math.sin(u0*2.6+.3))*ln*1.4,(.1+.3*math.sin(u1*2.6+.3))*ln*1.4; P=lambda u,v:(x0+v-(.15*j)*u+.1*u,q*(.05+u*ln*math.cos(a)),z+.05+u*ln*math.sin(a)); p.add([P(u0,-w0),P(u0,w0),P(u1,w1),P(u1,-w1)],[(0,1,2,3)],c[i]+("!" if i==3 else ""))
        return
    if k=="SkyWhale" or k=="StarWhale":
        S_=1 if k=="SkyWhale" else .52; z=1.55*S_+.7; c,bel=("Whale","Marble3") if k=="SkyWhale" else (st.get("whale","Whale"),"Frostskin"); dy=lambda x:.1*S_*math.sin(t*TAU+x*1.6)
        loft(p,[((x*S_,0,z+dy(x)),a*S_*1.05,a*S_) for x,a in((-2.4,.08),(-1.9,.2),(-1.1,.52),(-.2,.86),(.7,.95),(1.4,.78),(1.85,.4),(1.95,.15))],c,22); loft(p,[((x*S_,0,z-.24*S_+dy(x)),a*S_*.9,a*S_*.78) for x,a in((-.9,.4),(-.1,.85),(.8,.95),(1.45,.76),(1.84,.36))],bel,20)
        tz=z+dy(-2.4); [p.ball((-2.65*S_,q*.42*S_,tz+.05*S_),(.26*S_,.46*S_,.06*S_),c,12) for q in(-1,1)]; [p.ball((.5*S_,q*1.05*S_,z-.3*S_+.12*S_*b),(.3*S_,.55*S_,.07*S_),c+"1",12) for q in(-1,1)]; [p.ball((1.35*S_,q*.68*S_,z+.08*S_),.07*S_+.01,"Glow!" if k!="SkyWhale" else "#ffffff!",8) for q in(-1,1)]
        rg=random.Random(1); [p.ball((x*S_,-math.cos(a)*r*S_*1.03,z+math.sin(a)*r*S_*1.0+dy(x)),.035*S_+.006,"Stardust!" if k!="SkyWhale" else "Frostskin3",6) for x,a,r in[(rg.uniform(-.9,1.1),rg.uniform(.35,1.4),.84) for _ in range(20)]]; return
    if k=="SporeGrazer":
        z=.9+.02*b; w=st["kind"]=="Walk"; [p.path([(x*.16,y*.14,z),(x*.2+(.08*math.sin(t*TAU+x*2+y) if w else 0),y*.18,.4),(x*.2+(.16*math.sin(t*TAU+x*2+y) if w else 0),y*.2,.03)],.07,"Purple1",.09) for x in(-1,1) for y in(-1,1)]; p.lathe([(.12,.75),(.2,.9),(.25,1.0)],"Purple0",n=18); p.ball((0,0,1.0),(.42,.42,.4+.02*b),"Purple",22,(-.1,1)); p.ring((0,0,.99),.4,.03,"Purple3")
        for i in range(12): a=i*2.4; r=.13+.062*i; r=min(r,.9); p.ball((.42*r*math.cos(a),.42*r*math.sin(a),1.0+.4*math.sqrt(1-r*r)),(.06,.06,.03),"Glow!" if i%3 else "Berry3!",8)
        [p.ball((.2,q*.08,.88),.035,"#ffffff!",8) for q in(-1,1)]; [p.ball((.3*math.sin(i*2.1+t*TAU),.3*math.cos(i*1.7),1.5+.14*i+.05*math.sin(t*TAU+i)),.03,"Aether!",6) for i in range(5)]; return
    s=1.0; m=st.get("spider","Coal"); w=st["kind"]=="Walk"; z=.42+.02*b+.1*abs(atk); dx=.2*atk; p.ball((-.42+dx,0,z+.12),(.42,.34,.32),m,18); p.ball((.1+dx,0,z),(.24,.2,.17),m,14); p.ball((.33+dx,0,z),(.13,.12,.11),m,12); p.slab([(-.07,-.09),(.07,-.09),(0,.0),(.07,.09),(-.07,.09),(0,0)],(-.42+dx,0,z+.445),(1,0,0),(0,1,0),.02,"#e8303a!"); [p.ball((.43+dx,q*y,z+h),.024,"#ff4a3a!",6) for q in(-1,1) for y,h in((.03,.06),(.07,.03),(.03,.0))]; [p.path([(.42+dx,q*.05,z-.05),(.5+dx,q*.06,z-.12),(.47+dx,q*.03,z-.22)],.03,"Bone",.003) for q in(-1,1)]
    p.tufts([((-.42+dx+.4*math.cos(a)*math.cos(e),.33*math.sin(a)*math.cos(e),z+.12+.3*math.sin(e)),(math.cos(a),math.sin(a),.6)) for a,e in[(i*2.4,.2+.09*(i%9)) for i in range(36)]],.08,.014,[m+"3",m+"1"])
    for i in range(4):
        for q in(-1,1):
            u=(.22,.1,-.02,-.12)[i]; ph=(t+.25*i+(.5 if q>0 else 0))%1; fx=(.5,.2,-.16,-.55)[i]+(.13*math.cos(ph*TAU) if w else 0); fz=(.14*max(0,math.sin(ph*TAU)) if w else 0)+(max(0,-atk)*.7+.25*max(0,atk) if i==0 else 0); a=V((u+dx,q*.14,z)); f=V((fx+u+(dx if i==0 else 0),q*(.62 if i in(1,2) else .5),fz)); mid=a.lerp(f,.42)+V((0,q*.06,.42)); p.path([a,mid,f],.042,m,.012,8); p.ball(mid,.045,m+"3",8)
