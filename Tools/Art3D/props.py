"""Things that grow and lie on the land: trees and berry bushes for every biome, and outcrops of every ore.
blender -b --factory-startup -P props.py -- <outdir>      -> Tree<biome>_<v>.bytes, Bush<biome>.bytes, Ore<id>_<v>.bytes (format in export3d.py)
Kept light (about 100 triangles seen from the front): forests put thousands of them on screen."""
import sys,os,math,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *; from kit import ramp; from export3d import mesh,write
def R(m): return ramp(m)
def blob(p,c,r,m,n=7): p.ball(c,r,m,n)
def leafy(p,r,m,k=1,trunk="Wood1"):
    p.rod((0,0,0),(0,0,.42*k),.05*k,trunk,.035*k,5); q=R(m)
    for i in range(4): a=i*1.7+r.random(); blob(p,(.15*k*math.cos(a),.11*k*math.sin(a),(.46+.04*i)*k),(.17+.03*r.random())*k,q[i%3+(i%2)])
    blob(p,(0,0,.68*k),.19*k,q[min(3,len(q)-1)])
def pine(p,r,m,k=1,snow=False):
    p.rod((0,0,0),(0,0,.25*k),.045*k,"Wood1",None,5); q=R(m)
    for i,(w,z,h) in enumerate(((.27,.16,.34),(.21,.36,.32),(.14,.56,.32))): p.lathe([(w*k,z*k),(.01,(z+h)*k)],q[i%len(q)],n=8,smooth=False); snow and p.lathe([(w*.62*k,(z+h*.42)*k),(.005,(z+h+.015)*k)],"#eef4fa",n=8,smooth=False)
def cactus(p,r,k=1,arms=2):
    g=R("Green") if False else ["#4f8a45","#5f9c4f","#73ae5c"]; p.rod((0,0,0),(0,0,.52*k),.075*k,g[1],.06*k,7); blob(p,(0,0,.52*k),.062*k,g[2])
    for s,z in((-1,.2),(1,.28))[:arms]: p.rod((0,0,z*k),(s*.17*k,0,(z+.03)*k),.04*k,g[0],None,6); p.rod((s*.17*k,0,(z+.02)*k),(s*.17*k,0,(z+.2)*k),.042*k,g[1],.034*k,6); blob(p,(s*.17*k,0,(z+.2)*k),.036*k,g[2],6)
def dead(p,r,m="#3c3234",k=1):
    p.rod((0,0,0),(.02,0,.36*k),.055*k,m,.03*k,5)
    for a,z,l in((.4,.2,.24),(2.6,.27,.22),(1.2,.34,.24),(4.4,.3,.16)): p.rod((.01,0,z*k),(l*math.cos(a)*k,l*.6*math.sin(a)*k,(z+.2)*k),.024*k,m,.006,4)
def shard(p,x,y,h,w,m,lean=(0,0)): p.lathe([(w*.8,0),(w,h*.62),(.004,h)],m,(x,y,-.01),n=5,smooth=False)
def palm(p,r,k=1):
    p.path([(0,0,0),(.03,0,.25*k),(.09,0,.52*k)],.04*k,"Wood2",.028*k,5); q=R("Leaf")
    for i in range(7):
        a=i/7*TAU+.2; c,s=math.cos(a),math.sin(a); o=(.09,0,.53*k); m=(o[0]+.17*c*k,.17*s*k,o[2]+.07*k); e=(o[0]+.32*c*k,.32*s*k,o[2]-.07*k); w=.055*k
        p.add([o,(m[0]-s*w,m[1]+c*w,m[2]),e,(m[0]+s*w,m[1]-c*w,m[2])],[(0,3,2,1),(0,1,2,3)],q[i%3+1])
def shroom(p,x,y,h,w,m,spot="#fff2dc"):
    p.rod((x,y,0),(x,y,h),w*.24,"#e9dcc4",w*.18,6); p.lathe([(w,h-.02),(w*.86,h+w*.32),(w*.45,h+w*.6),(.01,h+w*.68)],m,(x,y,0),n=9)
    for a in(-1.9,-1.2,-.5): p.ball((x+w*.62*math.cos(a),y+w*.62*math.sin(a),h+w*.44),w*.13,spot,5)
def rocks(p,r,m,k=1,n=3):
    q=R(m)
    for i in range(n): x,y,s=((0,.03,.2),(-.19,-.07,.13),(.18,-.05,.14),(.03,-.16,.09))[i]; s*=k*r.uniform(.9,1.12); p.ball((x*k,y*k,s*.42),(s*1.12,s,s*.86),q[i%len(q)],6)
def ore(p,r,o,v):
    k=1.0+.12*v; I=dict(Stone=("Stone",None),CopperOre=("Rock","#d9773a"),IronOre=("Rock","#a8553c"),GoldOre=("Rock","Gold2"),Runestone=("Stone","Rune2!"),Saltpetre=("Stone","#f4efe2"),Quicksilver=("Rock","#cfdce8"),Coal=("Rock","#231f24"),Aether=("Rock","Aether2!"),Oil=("Rock","#17131f"),Uranium=("Rock","#86f05a!"),Silicon=("Stone","#d3ecff"),Manastone=("Rock","Mana2!"),Starmetal=("Rock","Starmetal2"),Heliolite=("Rock","Heliolite2!"),Riftstone=("Rock","Riftstone2!"),Stardust=("Stone","Stardust2!"),Primordium=("Rock","Primordium2!"))[o]
    if o=="Oil": p.add([(.3*math.cos(a)*(1+.12*math.sin(3*a+v)),.2*math.sin(a)-.05,.012) for a in[i/14*TAU for i in range(14)]],[tuple(range(14))],"#17131f"); rocks(p,r,"Rock",.6,3); return
    rocks(p,r,I[0],k,4 if o=="Stone" else 3)
    if not I[1]: return
    if o in("Aether","Manastone","Silicon","Heliolite","Riftstone","Stardust","Primordium","Uranium","Runestone"):
        for i in range(4): shard(p,(-.16,.02,.15,.07)[i],(-.1,.0,-.08,-.17)[i],(.24,.4,.28,.17)[i]*k*r.uniform(.85,1.1),(.045,.06,.05,.04)[i],I[1])
    else:
        for i in range(7): a=r.uniform(-2.8,-.3); x,y=.17*math.cos(a)+r.uniform(-.06,.06),.13*math.sin(a); p.ball((x,y,r.uniform(.06,.17)),r.uniform(.028,.045),I[1],5)
def bush(p,r,leaf,fruit):
    q=R(leaf) if leaf[0]!="#" else [leaf]*4
    for i,(a,b,s) in enumerate(((0,0,.17),(-.15,-.03,.13),(.15,-.03,.13))): p.ball((a,b,.09),s,q[i%len(q)],7)
    for _ in range(8): a=r.uniform(-2.9,-.2); p.ball((.2*math.cos(a),.13*math.sin(a),r.uniform(.07,.2)),.027,fruit,5)
G={}
for v in range(3): G[f"Tree0_{v}"]=lambda p,r,v=v:leafy(p,r,"Leaf",(1.05,.9,1.2)[v]) if v<2 else pine(p,r,"Pine",1.1)
G.update(Tree1_0=lambda p,r:cactus(p,r),Tree1_1=lambda p,r:cactus(p,r,.75,1),Tree2_0=lambda p,r:pine(p,r,"Pine",1.1,True),Tree2_1=lambda p,r:pine(p,r,"Pine",.85,True),
 Tree3_0=lambda p,r:leafy(p,r,"Olive",1.1,"#3f3a2c"),Tree3_1=lambda p,r:dead(p,r,"#4c4636",1.15),Tree4_0=lambda p,r:dead(p,r,"#2f282b",1.2),Tree4_1=lambda p,r:(rocks(p,r,"Coal",.9,3),p.ball((.02,-.12,.05),.05,"Fire2!",5)),
 Tree5_0=lambda p,r:[shard(p,x,y,h,w,"Aether2") for x,y,h,w in((0,.03,.8,.1),(-.16,-.04,.48,.075),(.15,-.05,.56,.075))],Tree5_1=lambda p,r:[shard(p,x,y,h,w,"Mana2") for x,y,h,w in((.04,.03,.62,.09),(-.12,-.05,.7,.075),(.17,-.07,.32,.06))],
 Tree6_0=lambda p,r:rocks(p,r,"Stone",1.0,3),Tree6_1=lambda p,r:rocks(p,r,"Rock",1.15,4),Tree7_0=lambda p,r:palm(p,r,1.25),Tree7_1=lambda p,r:leafy(p,r,"Green",1.3),
 Tree8_0=lambda p,r:(shroom(p,0,.02,.5,.25,"#b8456e"),shroom(p,.2,-.1,.2,.12,"#d86a8e")),Tree8_1=lambda p,r:(shroom(p,0,.02,.34,.22,"#6f58b8"),shroom(p,-.19,-.08,.2,.13,"#8f78d8")))
for b,(l,f) in enumerate((("Leaf","Berry2"),("#8a9a54","#e2a03c"),("Pine","#7aa8f0"),("Olive","#c65ad0"),("#54443f","Fire2"),("#8c74c8","#8af0ff"),("Rock","#cfd6e6"),("Green","#f0c83c"),("#7c5aa0","#ffb0d8"))): G[f"Bush{b}"]=lambda p,r,l=l,f=f:bush(p,r,l,f)
for o in "Stone CopperOre IronOre GoldOre Runestone Saltpetre Quicksilver Coal Aether Oil Uranium Silicon Manastone Starmetal Heliolite Riftstone Stardust Primordium".split():
    for v in range(2): G[f"Ore{o}_{v}"]=lambda p,r,o=o,v=v:ore(p,r,o,v)
if __name__=="__main__":
    out=sys.argv[sys.argv.index("--")+1]; os.makedirs(out,exist_ok=True); st=[]
    for n,f in G.items(): p=Part(n); f(p,random.Random(n)); st.append((write(f"{out}/{n}.bytes",1,1,1,1,None,[("S1",mesh([p],"view"))]),n))
    st.sort(); print("PROPS",len(st),"median",st[len(st)//2],"top",st[-5:])
