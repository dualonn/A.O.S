"""How stickmen move. Hands are targets for the arms to reach, relative to the chest (x forward, y far side, z up from the shoulders).
A pose: hip(x,z) lean twist head cape feet{1 far,-1 near:(x,z,pitch)} hf far hand, hn near hand, wa weapon pitch (0 forward, 90 up), wy weapon yaw (+ far), fall, lift, two (near hand slides to this point along the weapon)."""
import math
sm=lambda t:max(0,min(1,t))**2*(3-2*max(0,min(1,t)))
STAND={1:(.12,.06,0),-1:(-.15,.06,0)}
STYLE={**{k:"slash" for k in "Club Sword ShortSword Axe Mace Sabre StarBlade SunBlade PhaseBlade EnergyBlade Runeblade Wrench Shovel Pick".split()},
 **{k:"heavy" for k in "Zweihander Halberd PistonHammer ClockHammer Worldblade SingularityBlade".split()},
 **{k:"thrust" for k in "Spear Pike Lance".split()},"Bow":"bow","Crossbow":"gun",
 **{k:"gun" for k in "Arquebus Rifle Musket BoltRifle MachineGun Tommygun RayRifle AssaultRifle PlasmaRifle ManaRifle".split()},
 **{k:"pistol" for k in "Pistol RayGun".split()},"Javelin":"javelin",**{k:"throw" for k in "Grenade Flask".split()},"Sling":"sling",
 **{k:"staff" for k in "RuneStaff AetherRod LeydenRod ManaStaff BeamStaff SunStaff GravityStaff CosmicStaff LoomStaff".split()},"Claw":"claw","None":"cast","Cannon":"cannon"}
REST={ # hf, hn, weapon pitch, yaw, two-hand grip
 "slash":((.2,.24,-.26),(.1,-.2,-.32),68,6,None),"heavy":((.24,.14,-.3),(.1,-.2,-.3),64,8,.24),"thrust":((.2,.24,-.2),(.1,-.2,-.32),86,2,None),
 "bow":((.02,.2,-.36),(.3,-.1,-.2),0,0,None),"gun":((.19,.1,-.24),(.34,-.06,-.2),32,20,.34),"pistol":((.24,.18,-.3),(-.02,-.2,-.36),20,0,None),
 "javelin":((.16,.24,-.16),(.1,-.2,-.32),72,4,None),"throw":((.2,.22,-.2),(-.02,-.2,-.36),70,0,None),"sling":((.14,.24,-.3),(.04,-.2,-.34),-80,0,None),
 "staff":((.24,.22,-.2),(.02,-.2,-.34),87,3,None),"claw":((.24,.2,-.22),(.26,-.2,-.24),10,8,None),"cast":((.06,.2,-.38),(.08,-.2,-.36),0,0,None),"cannon":((.24,.2,-.2),(.02,-.2,-.34),84,0,None)}
SHIELD_HAND=(.2,-.2,-.24)
def base(st,shield,p=None):
    hf,hn,wa,wy,two=REST[st]; d=dict(hip=(0,-.012),lean=1,twist=0,head=-1,cape=3,feet=dict(STAND),hf=hf,hn=SHIELD_HAND if shield else hn,wa=wa,wy=wy,two=None if shield else two,fall=0,lift=0,sh=1); d.update(p or {}); return d
def add(a,b,k=1): return tuple(x+y*k for x,y in zip(a,b))
def idle(st,shield,t):
    b=math.sin(t*math.tau); p=base(st,shield); p.update(hip=(0,-.014+.008*b),lean=1+.8*b,head=-1-b,cape=4+3*b); p["hf"]=add(p["hf"],(0,0,.012*b)); p["hn"]=add(p["hn"],(0,0,.01*b)); p["wa"]+=1.5*b; return p
def walk(st,shield,t):
    p=base(st,shield); feet={}
    for s,ph in((1,0),(-1,.5)):
        q=(t+ph)%1
        if q<.5: x,z,pt=.21-.84*q,.06,(-14*(1-q/.06) if q<.06 else max(0,(q-.38)/.12)*26)
        else: w=(q-.5)*2; x,z,pt=-.21+.42*sm(w),.06+.13*math.sin(math.pi*w),26-40*w
        feet[s]=(x-.01,z,pt)
    c=math.cos(t*math.tau); k=.35 if st in("gun","heavy","bow") else .6 if st in("thrust","staff","cannon") else 1
    p.update(hip=(0,-.035-.02*math.cos(2*t*math.tau)),lean=6,twist=-7*c,head=-5,cape=22+8*math.sin(2*t*math.tau+1),feet=feet)
    p["hf"]=add(p["hf"],(-.13*c*k,0,.02*k)); p["wa"]-=7*c*k; p["hn"]=add(p["hn"],((.04 if shield else .15*k)*c,0,.02)); return p
def mix(keys,f):
    i=max(0,min(int(f),len(keys)-2)); u=f-i; a,b=keys[i],keys[i+1]; o=dict(a)
    for k in a:
        x,y=a[k],b.get(k,a[k])
        if isinstance(x,tuple): o[k]=tuple(p+(q-p)*u for p,q in zip(x,y))
        elif isinstance(x,dict): o[k]={s:tuple(p+(q-p)*u for p,q in zip(x[s],y[s])) for s in x}
        elif x is None or y is None: o[k]=x if u<.5 else y
        else: o[k]=x+(y-x)*u
    return o
N_ATTACK=7; HIT=3    # seven frames, the blow lands on frame 3
STEP={1:(.33,.06,0),-1:(-.17,.06,16)}; BACK={1:(.14,.1,-6),-1:(-.17,.06,0)}
def attack_keys(st,shield):
    B=lambda **k: base(st,shield,k); r=B()
    if st=="slash": return [B(hf=(-.1,.3,.14),wa=112,lean=-5,twist=10,hip=(-.03,-.02),cape=4),B(hf=(-.2,.26,.22),wa=165,lean=-10,twist=20,hip=(-.05,-.03),feet=BACK,cape=0),B(hf=(.12,.26,.3),wa=80,lean=2,twist=2,hip=(.05,-.03),feet={1:(.28,.11,0),-1:(-.17,.06,6)},cape=24),B(hf=(.36,.12,-.18),wa=-28,lean=15,twist=-18,hip=(.12,-.06),feet=STEP,cape=36),B(hf=(.26,.02,-.42),wa=-70,lean=18,twist=-24,hip=(.12,-.07),feet=STEP,cape=24),B(hf=(.24,.12,-.36),wa=-20,lean=11,twist=-12,hip=(.09,-.05),feet={1:(.28,.06,0),-1:(-.17,.06,8)},cape=10),B(hf=(.2,.2,-.3),wa=36,lean=4,twist=-4,hip=(.03,-.02),feet={1:(.18,.08,0),-1:(-.16,.06,0)})]
    if st=="heavy": return [B(hf=(.02,.2,.02),wa=105,lean=-4,twist=10),B(hf=(-.12,.18,.26),wa=150,lean=-13,twist=18,hip=(-.05,-.03),feet=BACK,cape=0),B(hf=(.1,.16,.36),wa=95,lean=-1,twist=4,hip=(.05,-.02),feet={1:(.28,.11,0),-1:(-.17,.06,6)},cape=26),B(hf=(.36,.08,-.2),wa=-24,lean=21,twist=-14,hip=(.13,-.08),feet=STEP,cape=38),B(hf=(.3,.04,-.4),wa=-50,lean=25,twist=-20,hip=(.13,-.1),feet=STEP,cape=24),B(hf=(.28,.1,-.36),wa=-8,lean=15,twist=-10,hip=(.09,-.06),feet=STEP,cape=10),B(hf=(.25,.13,-.32),wa=44,lean=5,hip=(.03,-.02),feet={1:(.18,.08,0),-1:(-.16,.06,0)})]
    if st=="thrust": return [B(hf=(.04,.24,-.16),wa=42,lean=0,twist=8),B(hf=(-.2,.24,-.1),wa=20,wy=16,lean=-6,twist=20,hip=(-.05,-.03),feet=BACK,cape=2),B(hf=(.06,.2,-.08),wa=20,wy=20,lean=6,twist=2,hip=(.06,-.04),feet={1:(.3,.1,0),-1:(-.17,.06,6)},cape=26),B(hf=(.42,.1,-.12),wa=20,wy=22,lean=17,twist=-20,hip=(.15,-.08),feet=STEP,cape=36),B(hf=(.38,.12,-.14),wa=19,wy=22,lean=15,twist=-18,hip=(.14,-.08),feet=STEP,cape=22),B(hf=(.18,.2,-.16),wa=32,wy=14,lean=8,twist=-6,hip=(.08,-.05),feet={1:(.27,.06,0),-1:(-.17,.06,8)}),B(hf=(.2,.23,-.19),wa=60,lean=3,hip=(.03,-.02),feet={1:(.18,.08,0),-1:(-.16,.06,0)})]
    if st=="bow":   # near hand holds the bow out, far hand draws the string
        A=dict(hn=(.42,-.1,.02),feet={1:(.2,.06,0),-1:(-.17,.06,0)}); return [B(hf=(.28,.0,-.06),hn=(.36,-.1,-.08),lean=0),B(hf=(.16,.05,.0),draw=.4,**A,lean=-1),B(hf=(.0,.1,.03),draw=1,**A,lean=-4,twist=6),B(hf=(-.1,.16,.02),draw=0,loose=1,**A,lean=-2,twist=8,cape=14),B(hf=(-.08,.18,-.02),draw=0,**A,lean=-1,twist=6),B(hf=(-.02,.2,-.24),hn=(.38,-.1,-.08),lean=0),B()]
    if st in("gun","pistol"):
        if st=="gun": aim=dict(hf=(.2,.05,-.05),wa=11,wy=22,feet={1:(.2,.06,0),-1:(-.18,.06,0)}); kick=dict(aim,hf=(.13,.06,-.03),wa=19); mid=dict(aim,hf=(.2,.08,-.15),wa=22)
        else: aim=dict(hf=(.42,.12,-.02),wa=11,wy=20,feet={1:(.2,.06,0),-1:(-.18,.06,0)}); kick=dict(aim,hf=(.34,.1,.06),wa=26); mid=dict(aim,hf=(.34,.14,-.16),wa=10)
        return [B(**mid),B(**aim,lean=3,head=2),B(**aim,lean=4,head=3),B(**aim,lean=3,head=3,flash=1),B(**kick,lean=-4,head=0,cape=12,flash=.4),B(**mid,lean=0),B()]
    if st=="javelin": return [B(hf=(-.06,.28,.12),wa=30,lean=-5,twist=10),B(hf=(-.24,.26,.2),wa=22,wy=14,lean=-13,twist=24,hip=(-.05,-.03),feet=BACK,cape=0),B(hf=(.1,.24,.3),wa=18,wy=14,lean=4,twist=2,hip=(.05,-.03),feet={1:(.28,.1,0),-1:(-.17,.06,6)},cape=26),B(hf=(.4,.1,.06),wa=-8,lean=16,twist=-18,hip=(.12,-.06),feet=STEP,cape=36,gone=1),B(hf=(.3,.02,-.3),lean=18,twist=-22,hip=(.12,-.07),feet=STEP,gone=1,cape=20),B(hf=(.16,.14,-.36),lean=9,twist=-8,hip=(.07,-.04),feet={1:(.26,.06,0),-1:(-.17,.06,8)},gone=1),B(hf=(.12,.22,-.3),gone=1,lean=3)]
    if st=="throw": k=attack_keys("javelin",shield); return [dict(x,wa=70+40*(i<2)) for i,x in enumerate(k)]
    if st=="sling": return [B(hf=(.0,.26,.2),wa=170,lean=-2,twist=6),B(hf=(-.06,.24,.3),wa=60,lean=-6,twist=14),B(hf=(-.12,.24,.3),wa=200,lean=-8,twist=20,hip=(-.03,-.03),feet=BACK),B(hf=(.38,.12,.08),wa=6,lean=13,twist=-16,hip=(.1,-.05),feet=STEP,cape=34,gone=1),B(hf=(.28,.04,-.28),wa=-40,lean=15,twist=-20,hip=(.1,-.06),feet=STEP,gone=1),B(hf=(.18,.16,-.32),wa=-70,lean=7,hip=(.05,-.04),feet={1:(.24,.06,0),-1:(-.17,.06,8)},gone=1),B()]
    if st=="staff": return [B(hf=(.16,.24,-.02),wa=92,hn=(.04,-.22,-.1),lean=-3,glow=.3),B(hf=(.1,.22,.12),wa=98,hn=(.02,-.26,.1),lean=-9,head=-6,hip=(-.03,-.01),glow=.7,cape=10),B(hf=(.14,.22,.16),wa=88,hn=(.1,-.24,.16),lean=-6,glow=1,cape=20),B(hf=(.38,.14,-.02),wa=48,hn=(.34,-.18,.02),lean=11,twist=-6,hip=(.08,-.04),feet={1:(.27,.06,0),-1:(-.17,.06,8)},glow=1.6,cape=32),B(hf=(.36,.14,-.06),wa=52,hn=(.32,-.18,-.04),lean=10,hip=(.08,-.04),feet={1:(.27,.06,0),-1:(-.17,.06,8)},glow=1,cape=20),B(hf=(.3,.18,-.14),wa=72,hn=(.16,-.2,-.22),lean=5,glow=.4),B()]
    if st=="claw": return [B(hf=(-.04,.26,.0),wa=50,lean=-4,twist=14),B(hf=(-.16,.26,.12),wa=90,lean=-9,twist=26,hip=(-.04,-.03),feet=BACK),B(hf=(.14,.22,.16),wa=30,lean=4,twist=4,hip=(.05,-.03),feet={1:(.28,.1,0),-1:(-.17,.06,6)}),B(hf=(.42,.04,-.1),wa=-20,lean=16,twist=-22,hip=(.13,-.06),feet=STEP,cape=34),B(hf=(.32,-.04,-.32),wa=-50,lean=17,twist=-26,hip=(.12,-.07),feet=STEP),B(hf=(.26,.1,-.3),wa=-10,lean=9,twist=-10,hip=(.07,-.04),feet={1:(.26,.06,0),-1:(-.17,.06,8)}),B()]
    if st=="cannon": return [B(),B(hf=(.3,.2,-.1),wa=60),B(hf=(.38,.18,-.14),wa=24,lean=6),B(hf=(.38,.18,-.16),wa=14,lean=7,flash=1),B(hf=(.2,.24,-.02),wa=60,lean=-7,hn=(.06,-.24,.12)),B(hf=(.22,.22,-.12),wa=74,lean=-3),B()]
    # cast / heal: both hands gather light and give it
    return [B(hf=(.18,.16,-.22),hn=(.2,-.16,-.22),lean=3,glow=.3),B(hf=(.18,.12,-.02),hn=(.2,-.12,-.02),lean=-3,head=-5,glow=.7),B(hf=(.16,.16,.16),hn=(.18,-.16,.16),lean=-7,head=-9,glow=1.1,cape=10),B(hf=(.4,.14,.02),hn=(.42,-.14,.02),lean=8,hip=(.05,-.02),feet={1:(.22,.06,0),-1:(-.17,.06,4)},glow=1.6,cape=24),B(hf=(.38,.15,-.04),hn=(.4,-.15,-.04),lean=7,hip=(.05,-.02),feet={1:(.22,.06,0),-1:(-.17,.06,4)},glow=1),B(hf=(.2,.18,-.24),hn=(.22,-.18,-.22),lean=3,glow=.3),B()]
def attack(st,shield,f):
    ks=attack_keys(st,shield); return mix(ks,f) if f!=int(f) else ks[int(f)]
N_DEATH=6
def death(st,shield,i):
    p=base(st,shield); k=i/5; F=[(7,0,0),(20,-.06,.0),(44,-.1,.03),(72,-.05,.07),(91,0,.13),(88,0,.12)][i]
    p.update(fall=F[0],lift=F[2],hip=(0,F[1]),lean=-6+8*k,head=-14+22*k,cape=3,feet={1:(.16+.06*k,.08+.12*math.sin(k*3.1),-10*k),-1:(-.15+.16*k,.06+.02*k,0)},two=None)
    p["hf"]=[(.14,.28,.0),(-.02,.34,.12),(-.12,.38,.14),(-.16,.4,.1),(-.2,.38,.12),(-.2,.38,.1)][i]; p["hn"]=[(.24,-.24,-.1),(.26,-.3,.08),(.16,-.36,.12),(.0,-.4,.0),(-.04,-.4,-.1),(-.02,-.4,-.12)][i]; p["wa"]=[80,110,130,150,172,176][i]; p["wy"]=[4,8,14,20,26,26][i]; return p
