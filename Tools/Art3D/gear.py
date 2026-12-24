"""Every piece of kit in the game (GearLook) as 3D parts. Heads are built round (0,0,0), bodies round the spine, weapons up +z from the grip."""
from core import *
R=.178
def horn(p,a,b,c,r,m): p.path([a,b,c],r,m,.004)
def dome(p,m,r=.192,lo=.05,rim=None): p.ball((0,0,0),r,m,20,(lo,1)); p.ring((0,0,r*lo),r*math.sqrt(1-lo*lo),.013,rim or m)
def brim(p,m,z,r0,r1,dz=-.02,tilt=0,sq=(1,1)): p.lathe([(r0,z+.014),(r1,z+dz+.01),(r1,z+dz-.008),(r0,z-.008)],m,sq=sq,n=28)
def slit(p,m,z=.0,w=1.0,h=.02,r=.2): p.ring((0,0,z),r,h/2,m,arc=(-w,w),n=14)
def eyes(p,m,z=0,r=.03,x=.158):
    for y in(-.075,.055): p.ball((x,y,z),(.03,r*1.3,r*1.35),m,10)
def shell(p,m,r=.2,lo=-.85): p.ball((0,0,0),r,m,22,(lo,1))
def plume(p,m,l=.26,h=.16,n=15,x=0):
    for i in range(n):
        t=i/(n-1); a=rad(35+130*t); c=V((math.cos(a)*.19+x,0,math.sin(a)*.19)); d=V((math.cos(a)-.5,0,math.sin(a)+.05)).normalized(); p.rod(c,c+d*(h*(.75+.5*math.sin(t*3))),.024,m,.03,6)
def feather(p,a,d,l,m,tip=None):
    a,d=V(a),V(d).normalized(); b=a+d*l; s=V((0,1,0)); p.slab([(0,0),(.028,l*.3),(.03,l*.65),(0,l),(-.03,l*.65),(-.028,l*.3)],a,d.cross(s),d,.012,m)
    if tip: p.slab([(-.03,l*.62),(.03,l*.62),(0,l*1.02)],a,d.cross(s),d,.018,tip)
def star(p,c,r,m,ax=(0,1,0),ay=(0,0,1),k=5): p.star(c,r,r*.45,ax,ay,.02,m,k)
def crown(p,m,gem,r=.17,z=.08,h=.1,k=8):
    p.lathe([(r,z-.03),(r+.012,z),(r+.012,z+.03),(r,z+.04)],m,n=24)
    for i in range(k): a=i/k*TAU; c=(r*math.cos(a),r*math.sin(a),z+.03); p.rod(c,(c[0]*1.12,c[1]*1.12,z+.03+h),.03,m,.004,5); p.ball((c[0]*1.09,c[1]*1.09,z),.016,gem,8)
def hood(p,m,edge):
    p.ball((-.055,0,.005),(.2,.21,.215),m,22,(-.75,1)); p.rod((-.14,0,.12),(-.27,0,.05),.1,m,.02,12); p.ring((.05,0,-.0),.178,.026,edge,(1,0,.12),n=24); p.ball((.05,0,-.005),(.13,.165,.165),"Ink",18)
def head(p,k,s):
    T=s["team"]; C=s.get("crest") or T; sk=s["skinmat"]; W="#ffffff!" if not s["undead"] else "#ff4a3a!"
    e=lambda z=0: eyes(p,W,z)
    def face(z=0): p.ball((0,0,0),R,sk,20); e(z)
    def hair():
        rg=random.Random(4)
        for i in range(34):
            a=rg.uniform(0,TAU); r=rg.uniform(0,.14); c=V((r*math.cos(a)-.01,r*math.sin(a),.08+math.sqrt(max(0,.0225-r*r))*.55)); p.rod(c,(c.x*1.35-.05,c.y*1.4,c.z+rg.uniform(.05,.11)),.04,"Hair1",.003,5)
    def band(m):
        p.lathe([(R+.004,.0),(R+.012,.02),(R+.008,.07)],m,n=26)
        for y in(-.05,.03): p.path([(-.17,y,.04),(-.27,y*1.3,.06),(-.36,y*2.4,0),(-.43,y*3,-.03)],.02,m,.01)
    if k in("None","Bare"):
        face()
        if s["undead"]: p.box((.13,-.01,-.12),(.09,.14,.05),"Bone"); [p.box((.176,y,-.095),(.01,.016,.03),"Coal") for y in(-.05,-.015,.02)]
        elif s["raider"] and not s.get("skin"): hair()
    elif k=="Headband": face(-.025); hair(); band(T)
    elif k=="Feather": face(-.025); hair(); band(T); feather(p,(-.08,-.12,.08),(-.35,-.15,1),.27,"Bone",T); feather(p,(-.12,-.06,.08),(-.7,-.05,1),.22,"Bone2","Coal")
    elif k=="BearPelt":
        face(-.03); p.ball((-.02,0,.03),(.215,.21,.2),"Fur",20,(-.2,1)); p.ball((.13,0,.13),(.12,.09,.07),"Fur3",14); p.ball((.24,0,.14),.026,"Coal",8)
        for y in(-1,1): p.ball((-.03,y*.15,.2),(.035,.055,.06),"Fur1",10); p.ball((.13,y*.07,.19),.018,"Coal0",8); p.rod((.17,y*.06,.08),(.2,y*.06,.02),.014,"Bone",.002,5)
        p.tufts([((-.14*math.cos(a*.5)-.04,.19*math.sin(a),-.02),(-.6,math.sin(a)*.4,-1)) for a in [i*.42-1.6 for i in range(9)]],.14,.03,["Fur","Fur1"])
    elif k=="Cap": face(-.03); dome(p,"Leather",.194,.12); brim(p,"Leather1",.03,.17,.235); p.ball((0,0,.19),.02,T,8); p.ring((0,0,.035),.194,.014,T)
    elif k in("Hood","Cowl"): m=C if s.get("crest") or k=="Cowl" else "Leather1"; hood(p,m,m+"3" if m[-1].isalpha() else m); eyes(p,W,-.01,x=.165)
    elif k=="EclipseHood": hood(p,"Eclipse","Heliolite!"); eyes(p,"Heliolite!",-.01,x=.165); p.ring((0,0,.3),.09,.016,"Heliolite!",(1,0,.3)); p.ball((0,0,.3),.07,"Coal0",12)
    elif k=="RiftMask": hood(p,C,"Prism!"); p.ball((.13,0,-.01),(.07,.13,.15),"Riftstone",14); eyes(p,"Prism!",.01,.032,.2); [horn(p,(.02,y*.12,.17),(.0,y*.2,.28),(.06,y*.18,.38),.03,"Riftstone3") for y in(-1,1)]
    elif k=="DomeHelm": face(-.04); dome(p,"Bronze",.198,.02,"Bronze1"); p.box((.19,0,-.03),(.02,.03,.11),"Bronze"); plume(p,C,h=.09); [p.box((.09,y*.18,-.09),(.1,.02,.13),"Bronze") for y in(-1,1)]
    elif k=="ConeHelm": face(-.04); p.lathe([(.205,.0),(.2,.04),(.15,.15),(.06,.27),(.004,.34)],"Steel",n=24); p.ring((0,0,.015),.204,.015,"Gold"); p.box((.2,0,-.05),(.018,.032,.12),"Steel"); p.ball((0,0,.34),.02,"Gold",8)
    elif k in("CrestedHelm","PlumedHelm"):
        m="Bronze" if s.get("crest")=="Coal" else "Steel"; face(-.02); dome(p,m,.2,-.02,"Gold"); [p.box((.09,y*.182,-.08),(.12,.022,.17),m) for y in(-1,1)]; p.box((.198,0,-.03),(.02,.03,.12),m); p.lathe([(.17,-.1),(.22,-.16)],m,c=(-.04,0,0),n=20)
        plume(p,C,h=.17,n=19); p.path([(.16*math.cos(rad(a)),0,.21*math.sin(rad(a))) for a in range(30,165,15)],.016,"Gold")
        if k=="PlumedHelm": p.path([(-.12,0,.26),(-.3,0,.3),(-.42,0,.14),(-.44,0,-.02)],.06,C,.02)
    elif k=="GreatHelm": p.lathe([(.17,-.19),(.2,-.1),(.2,.1),(.165,.2),(.05,.215),(.004,.215)],"Steel",n=22); slit(p,"#0a0a12",.03,.75,.03,.196); p.box((.2,0,-.02),(.016,.026,.3),"Gold"); p.box((.196,0,.03),(.02,.2,.012),"Gold"); [p.ball((.185,-.03-.03*i,-.08-.03*j),.008,"Coal0",6) for i in range(3) for j in range(2)]; plume(p,C,h=.1) if s.get("crest") else p.ball((0,0,.225),.03,"Gold",8); eyes(p,"#cfe6ff!",.03,.014,.19)
    elif k=="KettleHat": face(-.045); dome(p,"Steel",.19,.1); brim(p,"Steel",.03,.17,.29,-.035); p.path([(.17*math.cos(rad(a)),0,.195*math.sin(rad(a))) for a in range(10,175,15)],.014,"Steel3"); p.path([(.08,-.17,.0),(.09,-.12,-.14),(.09,.12,-.14),(.08,.17,0)],.01,"Leather")
    elif k=="Morion": face(-.045); dome(p,"Steel",.19,.1); p.ring((0,0,.02),.23,.022,"Steel",sq=(1.3,1)); p.path([(.3,0,.09),(.24,0,.03)],.03,"Steel",.03); p.path([(-.3,0,.09),(-.24,0,.03)],.03,"Steel"); p.slab([(.2*math.cos(rad(a)),.3*math.sin(rad(a))) for a in range(0,181,15)],(0,0,.03),(1,0,0),(0,0,1),.022,"Steel3"); feather(p,(-.16,-.1,.06),(-.9,-.1,.6),.3,C)
    elif k=="Crown": face(-.03); crown(p,"Gold","Berry"); p.ball((0,0,.09),.15,C if s.get("cape") else T,14,(.2,1)); s["undead"] or p.tufts([((.1,y*.02,-.11),(.25,y*.07,-1)) for y in range(-5,6)],.12,.022,["Hair1","Hair"])
    elif k=="StarCrown": p.ball((0,0,0),R,"Cosmic",20); eyes(p,"#ffffff!"); crown(p,"Gold","Neon!",.175,.09,.15,7); [star(p,(.22*math.cos(a),.22*math.sin(a),.32),.035,"Stardust!",(0,1,0)) for a in(0,1.3,2.6,3.9,5.2)]
    elif k in("FeatheredCap",): face(-.04); p.ball((-.03,0,.09),(.22,.22,.1),T,20); p.ring((0,0,.05),.19,.025,"Coal"); feather(p,(-.08,-.16,.12),(-.9,-.2,.7),.38,C); feather(p,(-.1,-.1,.13),(-1,-.1,.35),.32,"Linen")
    elif k=="PlagueMask": p.ball((0,0,0),R+.006,"Leather0",18); p.path([(.14,0,-.02),(.27,0,-.05),(.36,0,-.13)],.07,"Bone",.008,12); [p.ring((.16,y,.03),.034,.012,"Brass",(1,0,0),n=14) for y in(-.075,.06)]; eyes(p,"Glow!",.03,.024,.16); brim(p,"Coal",.1,.15,.31,-.01); p.lathe([(.17,.1),(.16,.24),(.004,.25)],"Coal",n=22); p.ring((0,0,.13),.17,.016,C if s.get("crest") else "Leather")
    elif k in("Tricorne","TopHat","Fedora"):
        face(-.045)
        if k=="Tricorne": p.lathe([(.18,.05),(.17,.16),(.09,.2),(.004,.21)],"Coal",n=22); tri=lambda a:(.5+.5*math.cos(3*a))**1.3; n=42; rows=[[((r0+(r1-r0)*tri(a))*math.cos(a),(r0+(r1-r0)*tri(a))*math.sin(a),z0+(z1-z0)*(1-tri(a))) for a in[i*TAU/n for i in range(n)]] for r0,r1,z0,z1 in((.16,.16,.04,.04),(.215,.25,.045,.08),(.225,.33,.06,.2),(.21,.32,.075,.2),(.17,.2,.07,.09))]; p.tube(rows,"Coal",n,False); p.path(rows[2]+[rows[2][0]],.011,"Gold" if not s["raider"] else C); star(p,(.13,-.2,.13),.045,C,(1,.6,0))
        elif k=="TopHat": brim(p,"Coal",.05,.15,.27,.0); p.lathe([(.165,.05),(.17,.2),(.18,.34),(.004,.345)],"Coal",n=24); p.ring((0,0,.08),.168,.022,C if s.get("crest") else T)
        else: brim(p,"Coal1" if C=="Coal" else "Cloth",.05,.15,.27,-.02); p.lathe([(.17,.05),(.165,.16),(.1,.2),(.004,.17)],"Coal1" if C=="Coal" else "Cloth",n=22,sq=(1.05,.95)); p.ring((0,0,.075),.17,.02,T)
    elif k in("Shako","Bearskin","Busby"):
        face(-.045); h,r,m=(.26,.17,T+"1") if k=="Shako" else (.34,.2,"Coal") if k=="Bearskin" else (.24,.2,"Fur1")
        p.lathe([(r*.97,.03),(r*1.04,.1),(r,h*.8),(r*.8,h+.02),(.004,h+.04)] if k!="Shako" else [(.175,.03),(.172,.2),(.19,.28),(.004,.29)],m,n=24)
        if k=="Shako": p.box((.17,0,.03),(.12,.24,.014),"Coal"); p.ring((0,0,.27),.19,.012,"Gold"); star(p,(.182,0,.16),.06,"Gold"); p.rod((.17,0,.27),(.17,0,.42),.03,C,.02)
        else:
            rg=random.Random(2); pts=[]
            for i in range(130): a=rg.uniform(0,TAU); z=rg.uniform(.06,h); pts.append(((r*.98*math.cos(a),r*.98*math.sin(a),z),(math.cos(a)*.45,math.sin(a)*.45,-1)))
            p.tufts(pts,.07,.018,[m,m+"3" if m=="Coal" else "Fur"]); p.path([(.17,-.08,-.12),(.18,0,-.15),(.17,.08,-.12)],.01,"Gold"); p.rod((-.02,-.2,.1),(-.02,-.22,.36),.03,C,.02)
    elif k=="Goggles": face(-.05); dome(p,"Leather1",.192,.15); p.ring((0,0,.055),.19,.02,"Leather0"); [(p.rod((.15,y,.05),(.215,y,.055),.056,"Brass",.05,14),p.rod((.2,y,.054),(.222,y,.055),.04,"Neon!~",.04,12)) for y in(-.07,.07)]
    elif k=="BoilerHelm": p.lathe([(.2,-.18),(.215,-.05),(.21,.08),(.15,.18),(.06,.22),(.004,.22)],"Brass",n=22); slit(p,"Fire!",.02,.55,.04,.21); [p.ball((.215*math.cos(a),.215*math.sin(a),-.12),.016,"Brass3",6) for a in[i*TAU/12 for i in range(12)]]; p.rod((-.05,-.05,.17),(-.05,-.05,.36),.045,"Iron"); p.ring((-.05,-.05,.36),.05,.014,"Brass"); [p.box((.21,0,-.08-.03*i),(.03,.14,.012),"Iron") for i in range(3)]
    elif k=="SteelHelmet": face(-.05); m="Olive" if not s["raider"] else "Iron"; p.ball((0,0,.0),(.22,.215,.2),m,22,(.1,1)); brim(p,m,.03,.19,.265,-.03,sq=(1.05,1)); p.ring((0,0,.055),.215,.012,m+"1"); p.path([(.1,-.18,.0),(.11,-.1,-.14),(.11,.1,-.14),(.1,.18,0)],.01,"Leather")
    elif k=="BubbleHelmet": face(-.01); m="Chrome"; p.ring((0,0,-.17),.2,.035,m); p.rod((-.08,0,.19),(-.08,0,.34),.01,m); p.ball((-.08,0,.36),.03,C+"!",8); s["glass"]=(0,0,.01,.25); [p.rod((0,y*.2,-.02),(0,y*.27,-.02),.05,m,.04) for y in(-1,1)]
    elif k=="RobotHead": p.box((0,0,.0),(.34,.32,.31),"Chrome",.04); eyes(p,"Ray!" if not s["raider"] else "#ff4a3a!",.04,.045,.172); [p.box((.172,0,-.07-.03*i),(.012,.18,.013),"Iron") for i in range(3)]; p.rod((0,0,.15),(0,0,.3),.012,"Iron"); p.ball((0,0,.31),.035,"#ff5a3a!",10); [p.rod((0,y*.15,0),(0,y*.21,0),.06,"Iron") for y in(-1,1)]
    elif k=="TacHelmet": face(-.07); p.ball((-.01,0,.02),(.215,.21,.2),"Tactical",22,(-.05,1)); slit(p,"Neon!",.0,.85,.055,.195); p.box((-.02,-.2,-.02),(.1,.05,.12),"Tactical1"); p.path([(.05,-.2,-.06),(.17,-.13,-.12)],.01,"Coal"); p.box((.13,0,.17),(.07,.07,.045),"Tactical1"); p.box((-.05,-.1,.18),(.12,.05,.03),T)
    elif k=="SynthHead": p.ball((0,0,.01),(.19,.175,.205),"Synth",22); slit(p,"Neon!" if not s["raider"] else "#ff4a3a!",.03,.95,.04,.186); p.ring((0,0,-.13),.13,.02,"Iron"); [p.rod((-.01,y*.16,.02),(-.01,y*.2,.02),.055,"Synth1") for y in(-1,1)]; p.path([(.05,0,.21),(-.1,0,.18),(-.18,0,.06)],.012,T)
    elif k=="WizardHat": face(-.05); m=C; brim(p,m,.05,.14,.34,-.03); p.path([(0,0,.04),(-.01,0,.2),(-.05,0,.34),(-.15,0,.44),(-.27,0,.44)],.18,m,.01,16); p.ring((0,0,.075),.178,.022,"Gold"); star(p,(.17,-.06,.15),.045,"Glow!"); star(p,(.05,-.13,.27),.035,"Glow!",(1,0,0)); s["undead"] or p.tufts([((.12,y*.018,-.1),(.3,y*.03,-1)) for y in range(-6,7)],.24,.024,["Linen","Linen3"])
    elif k=="GolemHead": m=sk; p.box((0,0,.0),(.36,.36,.3),m,.07); p.box((.12,0,.09),(.16,.38,.09),m,.03); eyes(p,"Rune!",.0,.035,.18); p.box((-.05,.05,.17),(.2,.18,.07),m,.03); p.box((.05,-.182,-.02),(.1,.012,.014),"Rune!"); p.box((.02,-.182,.02),(.014,.012,.09),"Rune!"); m=="Rock" and [p.ball((-.08+.05*i,-.08+.05*i,.18),(.06,.06,.03),"Leaf",8) for i in range(3)]
    elif k=="RuneVisor": shell(p,"Moonstone"); slit(p,"Mana!",.02,.8,.03,.2); [horn(p,(0,y*.17,.08),(-.05,y*.27,.16),(-.02,y*.26,.32),.035,"Gold") for y in(-1,1)]; p.path([(.2*math.cos(rad(a)),0,.205*math.sin(rad(a))) for a in range(20,170,15)],.016,C+"!"); p.box((.19,0,-.09),(.05,.12,.1),"Moonstone1")
    elif k=="StarHelm": shell(p,"Astral"); slit(p,"#e8f4ff!",.02,.7,.03,.2); p.box((.198,0,-.04),(.014,.022,.13),"#e8f4ff!"); crown(p,"Gold","Neon!",.19,.07,.07,7); star(p,(.2,0,.15),.05,"Gold")
    elif k=="VoidHelm": shell(p,"Void"); slit(p,"#ff6af0!",.02,.7,.035,.2); [horn(p,(.02,y*.15,.12),(.02,y*.29,.2),(.1,y*.25,.38),.05,"Void0") for y in(-1,1)]; p.box((.18,0,-.1),(.07,.13,.12),"Void1"); star(p,(.2,0,.12),.035,"#ff6af0!",k=4)
    elif k=="SunHelm": shell(p,"Pearl"); slit(p,"Solar!",.02,.7,.03,.2); [p.rod((0,.2*math.sin(a),.2*math.cos(a)),(-.02,.34*math.sin(a),.34*math.cos(a)),.035,"Gold",.004,5) for a in[rad(x) for x in range(-90,91,22)]]; p.ring((0,0,0),.2,.02,"Gold",(1,0,0),arc=(0,TAU)); p.ball((.19,0,.12),.03,"Solar!",10)
    elif k=="HaloHead": p.ball((0,0,.01),(.18,.17,.2),"Synth",22); slit(p,"Solar!",.03,.8,.03,.18); p.ring((0,0,.29),.16,.018,"Solar!",(.15,0,1)); p.path([(.17,0,.1),(.08,0,.19),(-.08,0,.19),(-.17,0,.08)],.014,"Gold")
    elif k=="PhaseHelm": shell(p,"Phase"); slit(p,"#d8ffff!",.02,.9,.05,.198); p.path([(.12,0,.17),(-.06,0,.27),(-.27,0,.2)],.04,"Phase3",.005); [p.path([(.1,y*.17,.05),(-.08,y*.22,.1),(-.27,y*.2,.12)],.03,"Phase1",.004) for y in(-1,1)]
    elif k=="PrismHead": p.lathe([(.004,-.2),(.16,-.08),(.19,.08),(.004,.32)],"Riftstone",n=6,smooth=False); eyes(p,"#ffffff!",.0,.035,.155); [p.rod((-.05,y*.12,.12),(-.09,y*.2,.32),.05,"Riftstone3",.002,5) for y in(-1,1)]
    elif k=="GalaxyHelm": shell(p,"Cosmic"); slit(p,"#ffffff!",.02,.8,.032,.2); rg=random.Random(3); [p.ball((.2*math.cos(a)*math.cos(b),.2*math.sin(a)*math.cos(b),.2*math.sin(b)),.009,"Stardust!",6) for a,b in[(rg.uniform(0,TAU),rg.uniform(.1,1.4)) for _ in range(26)]]; p.ring((0,0,.05),.29,.018,"Aether!",(.25,-.2,1)); p.path([(.15,0,.14),(0,0,.25),(-.16,0,.2)],.02,"Gold")
    elif k=="HiveHead": p.ball((-.02,0,.02),(.21,.17,.18),"Hive",18); p.ball((.11,0,-.05),(.12,.1,.09),"Hive1",14); eyes(p,"Glow!",.05,.045,.14); [horn(p,(.2,y*.05,-.08),(.3,y*.09,-.1),(.33,y*.02,-.17),.025,"Bone") for y in(-1,1)]; [horn(p,(.08,y*.07,.15),(.18,y*.13,.33),(.3,y*.15,.34),.014,"Hive0") for y in(-1,1)]; [p.rod((-.1-.05*i,0,.17-.03*i),(-.2-.06*i,0,.26-.06*i),.03,"Hive3",.003,5) for i in range(3)]
    elif k=="GenesisHelm": shell(p,"Pearl"); slit(p,"Primordium!",.02,.75,.032,.2); [feather(p,(-.02,y*.18,.05),(-.7,y*.5,.6-.25*i),.3-.05*i,"Pearl3") for y in(-1,1) for i in range(3)]; p.ring((0,0,.09),.185,.016,"Gold"); p.ball((.195,0,.12),.035,"Primordium!",10)
    elif k=="ChronoHelm": shell(p,"Chrono"); p.rod((.1,0,.02),(.2,0,.02),.13,"Linen",.13,24); p.ring((.2,0,.02),.13,.018,"Gold",(1,0,0)); p.rod((.21,0,.02),(.21,0,.11),.011,"Coal"); p.rod((.21,0,.02),(.21,.06,.0),.011,"Coal"); p.ball((.21,0,.02),.018,"Rune!",8); [p.box((-.03+.21*math.cos(a),0,.21*math.sin(a)),(.05,.06,.05),"Chrono3") for a in[rad(x) for x in range(30,200,28)]]
    elif k=="UnmadeHead":
        p.ball((0,0,0),.17,"Coal0",16); rg=random.Random(9)
        for i in range(16): a,b=rg.uniform(0,TAU),rg.uniform(-.6,1.4); d=V((math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b))); p.box(d*rg.uniform(.17,.24),(.09,.09,.05),"Entropy" if i%3 else "Entropy1",.02,basis(d).to_4x4())
        eyes(p,"#ff3a3a!",.01,.035,.18); [p.box((.02+.03*i,-.17,.06-.05*i),(.07,.02,.012),"#ff3a3a!") for i in range(3)]
    else: face()
def wrap(p,m,z0=.74,z1=1.14,r0=.122,r1=.138,sq=(1,1.12)): p.lathe([(r0-.01,z0),(r0,z0+.02),(r0*1.02,(z0+z1)/2),(r1,z1-.05),(r1*.75,z1),(.055,z1+.03)],m,sq=sq,n=22)
def belt(p,m="Leather1",b="Gold",z=.79,r=.134): p.ring((0,0,z),r,.02,m,sq=(1,1.12)); p.box((r+.006,-.0,z),(.03,.06,.05),b)
def pads(p,m,r=.085,trim=None):
    for y in(-1,1):
        p.ball((0,y*.175,1.115),(r,r*.95,r*.9),m,16,(-.15,1))
        if trim: p.ring((0,y*.175,1.105),r,.011,trim)
def plates(p,m,edge,z=.75):
    for i in range(9): a=i/9*TAU; p.box((.165*math.cos(a),.185*math.sin(a),z-.07),(.02,.1,.15),m,.006,Matrix.Rotation(a,4,"Z")); p.box((.17*math.cos(a),.19*math.sin(a),z-.145),(.018,.1,.018),edge,.004,Matrix.Rotation(a,4,"Z"))
def cuirass(p,m,trim,z0=.76):
    p.lathe([(.12,z0),(.128,z0+.03),(.138,.93),(.17,1.04),(.156,1.12),(.09,1.17)],m,sq=(1,1.1),n=24); p.ring((0,0,1.165),.09,.014,trim); p.ring((0,0,z0+.015),.13,.014,trim,sq=(1,1.1))
def body(p,k,s):
    """Returns how the rest is dressed: sleeve/fore (arms), thigh/shin/foot (legs), skirt (material, hem height, trim)."""
    T=s["team"]; C=s.get("crest") or T; o=dict(sleeve=None,fore=None,thigh=None,shin=None,foot="Leather",skirt=None); sk=s["skinmat"]
    robe=C if s.get("crest") else T
    if k=="None": wrap(p,T); belt(p); o.update(skirt=(T,.56,T+"1"),sleeve=T); p.ring((0,0,1.15),.075,.014,T+"3"); [p.ball((.153,-.0,1.05-.07*i),.011,"Bone",6) for i in range(3)]
    elif k=="Bare":
        p.lathe([(.075,.7),(.085,.85),(.11,1.02),(.1,1.12),(.05,1.18)],sk,n=16)
        if s["undead"]: [p.ring((0,0,.88+.06*i),.1+.008*i,.014,"Bone",sq=(1,1.15)) for i in range(4)]; p.rod((-.09,0,.7),(-.09,0,1.15),.025,"Bone3"); o.update(foot=None)
        else: p.path([(.1,.13,1.12),(.13,0,.95),(.09,-.14,.8)],.022,"Leather"); p.box((.135,0,.95),(.03,.06,.06),"Bronze")
        belt(p,"Leather1","Bone",.74,.12); o.update(skirt=("Cloth" if s["undead"] else "Leather" if s.get("skin")=="Troll" else T,.5,"Leather3"),shin=None if s["undead"] else "Leather3")
    elif k=="HideVest":
        wrap(p,"Fur"); rg=random.Random(1); p.tufts([((.148*math.cos(a),.166*math.sin(a),z),(math.cos(a)*.25,math.sin(a)*.25,-1)) for a,z in[(rg.uniform(0,TAU),rg.uniform(.82,1.13)) for _ in range(110)]],.08,.016,["Fur","Fur3","Fur1"]); p.tufts([((.09*math.cos(a),.13*math.sin(a),1.15),(math.cos(a),math.sin(a),-.1)) for a in[rg.uniform(0,TAU) for _ in range(40)]],.1,.024,["Bone","Bone2"]); belt(p,"Leather1","Bone"); p.path([(.13,.14,1.1),(.16,0,.96),(.12,-.16,.82)],.022,T); o.update(skirt=("Leather",.54,T),shin="Leather3")
    elif k in("Jerkin",): wrap(p,"Leather3" if s["raider"] else "Linen"); [p.path([(.152,-.03,1.08-.07*i),(.158,.03,1.05-.07*i)],.008,"Leather0") for i in range(4)]; belt(p); pads(p,"Leather",.075); p.ball((.04,-.19,.74),(.055,.04,.06),"Leather",10); o.update(skirt=(T,.58,T+"1"),sleeve=T,shin="Leather1")
    elif k=="Doublet":
        wrap(p,T); [p.path([(.156*math.cos(a),.175*math.sin(a),1.1),(.15*math.cos(a),.168*math.sin(a),.8)],.014,C if s.get("crest") else "Linen") for a in[i*TAU/14 for i in range(14)]]; belt(p); p.lathe([(.08,1.15),(.15,1.19),(.08,1.21)],"Linen3",n=26,wave=lambda a,j:(.02*math.sin(a*11) if j==1 else 0,.012*math.cos(a*11))); [p.ball((0,y*.18,1.1),(.09,.085,.09),T if y<0 else C,14) for y in(-1,1)]; o.update(skirt=(C,.6,T),sleeve=T,shin="Linen",thigh=T)
    elif k in("Scale","Mail"):
        m="Bronze" if k=="Scale" else "Iron3"; wrap(p,m); 
        for j in range(6):
            z=.8+.055*j; [p.ball((.153*math.cos(a),.172*math.sin(a),z),(.02,.034,.03) if k=="Scale" else (.012,.018,.012),m+("3" if (i+j)%2 else "") if k=="Scale" else "Steel",6) for i,a in enumerate([(i+.5*(j%2))*TAU/(15 if k=="Scale" else 22) for i in range(15 if k=="Scale" else 22)])]
        belt(p); pads(p,m,.085,"Gold"); o.update(skirt=(T,.52,"Gold"),sleeve=m,shin="Bronze" if k=="Scale" else "Leather1",fore="Leather")
    elif k in("Plate","Cuirass"):
        m="Bronze" if s.get("crest")=="Coal" else "Steel"; cuirass(p,m,"Gold"); pads(p,m,.09,"Gold"); belt(p)
        if k=="Plate": plates(p,"Leather" if not s["raider"] else m,"Gold"); [p.box((.165,y,1.0),(.02,.07,.05),m+"3",.01) for y in(-.04,.04)]; p.ball((.17,0,1.06),.022,"Gold",8)
        else: p.path([(.17,.1,1.12),(.19,0,1.0),(.15,-.13,.84)],.02,T)
        o.update(skirt=(T,.52 if k=="Plate" else .6,"Gold"),sleeve=T,shin=m,fore=m)
    elif k=="Surcoat": wrap(p,T); p.ring((0,0,1.15),.09,.025,"Iron3"); pads(p,"Steel",.08); belt(p); p.box((.158,0,.98),(.014,.045,.22),"Gold",.003); p.box((.158,0,1.01),(.014,.17,.045),"Gold",.003); o.update(skirt=(T,.42,"Gold"),sleeve="Iron3",shin="Steel",fore="Steel")
    elif k in("Robe","Spellweave"):
        wrap(p,robe); trim="Gold" if k=="Spellweave" else robe+"3"; p.ring((0,0,.8),.152,.02,"Linen",sq=(1,1.1)); p.path([(.155,.05,.8),(.17,.06,.66),(.2,.05,.54)],.013,"Linen"); p.lathe([(.16,1.08),(.13,1.16),(.07,1.18)],trim,sq=(1,1.2),n=22); p.path([(.157,0,1.1),(.155,0,.82)],.016,trim)
        if k=="Spellweave": gl={"Arcane":"Mana!","Astral":"Neon!","Solar":"Solar!","Phase":"Phase!","Cosmic":"Stardust!","Pearl":"Prism!","Chrono":"Rune!"}.get(C,"Glow!"); star(p,(.17,0,1.0),.05,gl); [p.ball((.15*math.cos(a),.17*math.sin(a),.88),.012,gl,6) for a in[i*TAU/10 for i in range(10)]]; pads(p,trim,.07)
        o.update(skirt=(robe,.12,trim),sleeve=robe,fore=robe,wide=True)
    elif k in("Greatcoat","TrenchCoat"):
        m=T if k=="Greatcoat" and not s["raider"] else "Coal" if C=="Coal" else "Leather1" if k=="Greatcoat" else "Khaki"; wrap(p,m); belt(p,"Leather0" if k=="TrenchCoat" else "Linen3"); p.lathe([(.16,1.1),(.12,1.17),(.08,1.17)],C if k=="Greatcoat" else m+"1",sq=(1,1.15),n=20)
        [p.ball((.156,y,1.06-.075*i),.014,"Gold",6) for y in(-.045,.045) for i in range(4)]
        if k=="Greatcoat": p.path([(.12,.15,1.13),(.17,0,.98),(.12,-.16,.8)],.022,"Linen3"); p.path([(.12,-.15,1.13),(.17,0,.98),(.12,.16,.8)],.022,"Linen3"); [p.lathe([(.075,0),(.085,-.02),(.07,-.05)],"Gold",c=(0,y*.17,1.14),n=14) for y in(-1,1)]
        o.update(skirt=(m,.34,m+"1"),sleeve=m,fore=m if k=="TrenchCoat" else C,shin="Coal",foot="Coal",split=True)
    elif k=="Fatigues": m="Olive" if not s["raider"] else "Khaki1"; wrap(p,m); belt(p,"Leather1","Brass"); [p.box((.155*math.cos(a),.17*math.sin(a),.8),(.05,.06,.07),"Leather",.01,Matrix.Rotation(a,4,"Z")) for a in(-1,-.55,.55,1)]; p.box((-.17,0,.98),(.12,.24,.26),m+"1",.03); p.rod((-.18,-.14,1.13),(-.18,.14,1.13),.045,"Khaki"); p.box((.04,-.16,1.07),(.07,.03,.06),T); p.path([(.1,-.12,1.14),(.15,-.1,.95),(.13,-.12,.8)],.014,"Leather1"); o.update(skirt=(m,.62,m+"1"),sleeve=m,fore=None,thigh=m,shin="Khaki1",foot="Leather1")
    elif k=="BrassPlate": cuirass(p,"Brass","Iron"); pads(p,"Brass",.1,"Iron"); p.rod((.15,0,.98),(.185,0,.98),.07,"Iron",.065,18); p.rod((.18,0,.98),(.192,0,.98),.05,"Fire!",.05,16); [p.rod((-.13,y,.85),(-.15,y,1.32),.035,"Iron") for y in(-.08,.08)]; [p.ring((-.15,y,1.32),.036,.012,"Brass3") for y in(-.08,.08)]; [p.ball((.155*math.cos(a),.172*math.sin(a),.82),.012,"Brass3",6) for a in[i*TAU/14 for i in range(14)]]; belt(p,"Iron","Brass"); o.update(skirt=(T,.6,"Brass"),sleeve="Iron",fore="Brass",shin="Brass",foot="Iron",thigh="Iron")
    elif k=="Jumpsuit": wrap(p,T); cuirass_=p.lathe([(.15,1.0),(.178,1.05),(.15,1.13),(.09,1.17)],"Chrome",sq=(1,1.1),n=22); belt(p,"Chrome",C+"!"); star(p,(.17,0,.93),.05,"Gold"); pads(p,"Chrome",.075); p.box((-.17,0,.98),(.11,.2,.26),"Chrome",.04); [p.rod((-.17,y,.8),(-.17,y,1.16),.045,C) for y in(-.07,.07)]; o.update(sleeve=T,fore="Linen",thigh=T,shin="Linen",foot="Chrome",skirt=(T,.64,"Chrome"))
    elif k=="ChromePlate": p.box((0,0,.96),(.3,.4,.36),"Chrome",.05); [p.ball((.155,-.08+.08*i,1.04),.018,("#ff5a3a!","Glow!","Ray!")[i],8) for i in range(3)]; p.box((.155,0,.92),(.014,.22,.08),"Iron",.01); p.lathe([(.1,.7),(.12,.78)],"Iron",n=16); pads(p,"Chrome",.1,"Iron"); p.box((.155,0,.92),(.02,.16,.03),T); o.update(sleeve="Iron",fore="Chrome",thigh="Iron",shin="Chrome",foot="Chrome")
    elif k=="TacVest": wrap(p,"Tactical1"); p.box((.02,0,.98),(.3,.34,.3),"Tactical",.035); [p.box((.18,-.1+.1*i,.9),(.045,.075,.1),"Tactical1",.01) for i in range(3)]; p.box((.175,0,1.07),(.014,.14,.02),"Neon!"); belt(p,"Coal","Tactical3"); pads(p,"Tactical",.08); p.box((-.17,0,1.0),(.08,.22,.26),"Tactical1",.02); p.box((0,-.215,1.12),(.07,.012,.05),T); o.update(sleeve="Tactical1",fore="Tactical",thigh="Tactical1",shin="Tactical",foot="Coal",skirt=(T,.66,"Tactical"))
    elif k=="SynthBody": cuirass(p,"Synth","Neon!"); pads(p,"Synth",.085); p.lathe([(.09,.68),(.1,.76)],"Iron",n=16); p.rod((.16,0,1.02),(.186,0,1.02),.04,"Neon!",.035,14); [p.path([(.16,y,.98),(.155,y*1.8,.82)],.009,"Neon!") for y in(-.05,.05)]; o.update(sleeve="Iron",fore="Synth",thigh="Iron",shin="Synth",foot="Synth1",skirt=(T,.6,"Synth"))
    elif k=="GolemBody":
        m=sk; p.box((0,0,.99),(.36,.46,.34),m,.08); p.box((0,0,.76),(.25,.3,.16),m,.05); [p.box((0,y*.26,1.13),(.24,.2,.2),m,.06) for y in(-1,1)]; [p.box((.182,a,b),(.012,c,d),"Rune!",.002) for a,b,c,d in((0,1.02,.016,.16),(0,1.02,.12,.016),(-.05,.95,.016,.08),(.05,1.08,.016,.07))]; p.ring((.182,0,1.02),.09,.01,"Rune!",(1,0,0)); m=="Rock" and [p.ball((-.04+.06*i,-.28+.01*i,1.23),(.07,.06,.03),"Leaf",8) for i in range(3)]; belt(p,T,"Gold",.75,.17); o.update(sleeve=m,fore=m,thigh=m,shin=m,foot=m,big=True,skirt=(T,.55,"Gold"))
    elif k in ARMOUR:
        m,trim,gl=ARMOUR[k]; cuirass(p,m,trim); pads(p,m,.1,trim); belt(p,m+"1",trim); plates(p,m,trim)
        if k=="PrismBody": [p.rod((-.02,y*.17,1.12),(-.06,y*.33,1.32),.07,"Riftstone3",.003,5) for y in(-1,1)]; [p.box((.17,0,.86+.07*i),(.012,.1-.02*i,.012),gl) for i in range(4)]
        elif k=="HiveCarapace": [p.ring((0,0,.8+.075*i),.155+.008*i,.024,"Hive3" if i%2 else "Hive1",sq=(1,1.1)) for i in range(5)]; [p.rod((-.13,0,.86+.1*i),(-.27,0,.94+.1*i),.04,"Hive0",.003,5) for i in range(3)]
        elif k=="ChronoPlate": p.rod((.15,0,1.0),(.19,0,1.0),.1,"Linen",.1,22); p.ring((.19,0,1.0),.1,.018,"Gold",(1,0,0)); p.rod((.2,0,1.0),(.2,.0,1.07),.01,"Coal"); p.rod((.2,0,1),(.2,.05,.98),.01,"Coal"); [p.ring((-.16,0,1.0),.13,.02,"Chrono1",(1,0,0)),*[p.box((-.16,.15*math.sin(a),1+.15*math.cos(a)),(.03,.04,.04),"Chrono1") for a in[i*TAU/10 for i in range(10)]]]
        elif k=="UnmadeBody": rg=random.Random(5); [p.box((.19*math.cos(a),.21*math.sin(a),z),(.1,.1,.05),"Entropy1",.02,Matrix.Rotation(a,4,"Z")) for a,z in[(rg.uniform(0,TAU),rg.uniform(.76,1.25)) for _ in range(16)]]; [p.box((.165,-.08+.05*i,.9+.05*i),(.02,.07,.014),gl) for i in range(4)]
        else:
            p.ball((.175,0,1.03),.036,gl,12); [p.path([(.17,y*.03,1.01),(.165,y*.1,.93),(.15,y*.11,.82)],.009,gl) for y in(-1,1)]
            if k in("SolarPlate","GenesisPlate"): [p.rod((-.02,y*.2,1.17),(-.1,y*.36,1.3),.04,trim,.003,5) for y in(-1,1)]
            if k=="VoidPlate": [p.rod((0,y*.2,1.16),(.0,y*.32,1.34),.045,"Void0",.003,5) for y in(-1,1)]
            if k=="CelestialPlate": [p.ball((.17*math.cos(a),.19*math.sin(a),.84+.05*(i%4)),.008,"Stardust!",6) for i,a in enumerate([i*TAU/18 for i in range(18)])]
        o.update(sleeve=m+"1",fore=m,shin=m,foot=m+"1",thigh=None if k!="HiveCarapace" else m,skirt=None if k in("HiveCarapace","PrismBody","UnmadeBody") and s["raider"] and s["scale"]>2 else (T,.54,trim))
    if s["necklace"]: [p.rod((.165*math.cos(a),.185*math.sin(a),1.12),(.205*math.cos(a),.22*math.sin(a),1.05),.014,"Bone",.001,5) for a in[-1.2+i*.3 for i in range(9)]]
    if s["medic"]: p.box((.02,-.2,.74),(.2,.09,.16),"Leather",.02); p.box((.02,-.25,.75),(.09,.012,.03),"#e02a30",.002); p.box((.02,-.25,.75),(.03,.012,.09),"#e02a30",.002); p.path([(.03,-.18,.82),(.14,-.05,1.0),(.08,.15,1.13)],.016,"Leather1"); o["armband"]=True
    if s["weapon"] in("Bow",): p.push(Matrix.Translation((-.17,.06,.98))@Matrix.Rotation(rad(-22),4,"X")); p.rod((0,0,-.2),(0,0,.14),.055,"Leather",.065); [p.rod((.025*math.cos(a),.025*math.sin(a),0),(.035*math.cos(a),.035*math.sin(a),.27),.007,"Wood3") for a in range(5)]; [p.box((.035*math.cos(a),.035*math.sin(a),.25),(.03,.008,.06),T if a%2 else "Linen3",.002) for a in range(5)]; p.pop()
    tr=s.get("trinket","None")
    if tr=="Horn": p.path([(.1,-.18,.72),(.0,-.24,.68),(-.1,-.22,.76)],.014,"Bone",.05)
    elif tr=="Amulet": p.path([(.1,.1,1.15),(.17,0,1.02),(.1,-.1,1.15)],.008,"Gold"); p.ball((.175,0,1.01),.032,"Rune!",10)
    elif tr=="Charm": p.path([(.1,.1,1.15),(.165,0,1.05),(.1,-.1,1.15)],.008,"Leather"); [p.rod((.17,y,1.05),(.18,y,.98),.014,"Bone",.002,5) for y in(-.03,0,.03)]
    elif tr=="Wreath": p.ring((0,0,1.16),.13,.025,"Leaf")
    return o
ARMOUR={"RunePlate":("Moonstone","Gold","Mana!"),"StarPlate":("Astral","Gold","Neon!"),"VoidPlate":("Void","Void3","#ff6af0!"),"SolarPlate":("Pearl","Gold","Solar!"),"PhasePlate":("Phase","Chrome","#d8ffff!"),"CelestialPlate":("Cosmic","Gold","Stardust!"),"GenesisPlate":("Pearl","Gold","Primordium!"),"ChronoPlate":("Chrono","Gold","Rune!"),"HiveCarapace":("Hive","Hive3","Glow!"),"UnmadeBody":("Entropy","Entropy0","#ff3a3a!"),"PrismBody":("Riftstone","Riftstone3","Prism!")}
def blade(p,l,w,m,z0=.09,th=.022,tip=.14): p.slab([(-w/2,0),(w/2,0),(w*.42,l-tip),(0,l),(-w*.42,l-tip)],(0,0,z0),(1,0,0),(0,0,1),th,m)
def hilt(p,g="Gold",gw=.2,wrap_="Leather1"): p.rod((0,0,-.09),(0,0,.08),.019,wrap_); p.box((0,0,.085),(gw,.04,.03),g,.008); p.ball((0,0,-.1),.03,g,10)
GLOWBLADE={"StarBlade":("#f0f8ff!","Astral","Neon"),"SunBlade":("Heliolite!","Gold","Solar"),"PhaseBlade":("#c8fff8!","Phase","Phase"),"EnergyBlade":("Neon!","Chrome","Neon"),"Runeblade":("#e8f0ff!","Gold","Mana"),"SingularityBlade":("Coal0","Aether","Aether"),"Worldblade":("Primordium!","Gold","Prism")}
MUZZLE={}
def gun(p,l,stock,metal,r=.022,muzzle=None,z=0):
    """A long gun: the grip hand is at 0, the barrel runs +z, the stock runs back."""
    p.box((0,0,.1),(.055,.045,.32),stock,.012); p.slab([(-.02,0),(.03,0),(.075,-.24),(-.03,-.24)],(0,0,-.03),(-1,0,0),(0,0,1),.042,stock); p.rod((.02,0,.05),(.02,0,l),r,metal); p.box((.0,-.02,.03),(.05,.04,.1),metal,.008); p.path([(-.035,0,.03),(-.06,0,.06),(-.035,0,.1)],.006,metal)
    p.top=l
def staff(p,l,m="Wood"): p.rod((0,0,-.62),(0,0,l),.022,m); p.ball((0,0,-.62),.028,"Gold",8); p.box((0,0,.02),(.055,.055,.14),"Leather1",.015)
def weapon(p,k,s):
    T=s["team"]; p.top=.7; p.glowc=None; big=s["scale"]>=1.3
    if k=="Club":
        p.rod((0,0,-.1),(0,0,.62),.032,"Wood",.092); p.ball((0,0,.62),.092,"Wood",14); p.ball((0,0,-.1),.038,"Wood1",8); [p.ring((0,0,-.03+.035*i),.036,.011,"Leather3") for i in range(4)]; p.top=.7
        for t,a in((.42,0),(.42,2.1),(.42,4.2),(.53,1),(.53,3.1),(.53,5.2),(.62,.2),(.62,2.4),(.62,4.4)): p.rod((.06*math.cos(a),.06*math.sin(a),t),(.16*math.cos(a),.16*math.sin(a),t+.02),.024,"Stone3",.002,5)
    elif k in("Sword","ShortSword","Sabre"):
        l={"Sword":.64,"ShortSword":.48,"Sabre":.62}[k]; hilt(p)
        if k=="Sabre": p.slab([(-.02,0),(.03,0),(.05,.3),(.02,.5),(-.05,.62),(-.03,.45),(0,.28)],(0,0,.09),(1,0,0),(0,0,1),.018,"Steel3"); p.path([(.05,0,.08),(.075,0,0),(.03,0,-.09)],.01,"Gold")
        else: blade(p,l,.075 if k=="Sword" else .09,"Steel3"); p.box((0,0,.09+l*.4),(.014,.028,l*.7),"Steel",.003)
        p.top=.09+l
    elif k=="Axe": p.rod((0,0,-.16),(0,0,.6),.022,"Wood"); p.slab([(.0,-.05),(.09,-.03),(.19,-.13),(.21,0),(.19,.15),(.09,.05),(.0,.06)],(0,0,.5),(1,0,0),(0,0,1),.035,"Steel"); p.slab([(.17,-.12),(.2,-.13),(.225,0),(.2,.15),(.17,.13)],(0,0,.5),(1,0,0),(0,0,1),.018,"Steel3"); p.rod((-.02,0,.5),(-.1,0,.5),.03,"Steel",.004,6); p.ring((0,0,.4),.026,.011,T); p.top=.62
    elif k in("Spear","Pike","Javelin"):
        l={"Spear":.85,"Pike":1.35,"Javelin":.62}[k]; b={"Spear":-.55,"Pike":-.6,"Javelin":-.42}[k]; p.rod((0,0,b),(0,0,l),.017 if k!="Javelin" else .013,"Wood"); m="Stone3" if s["head"] in("Headband","Feather") else "Steel3" if s["head"]!="DomeHelm" else "Bronze3"; p.slab([(-.02,0),(.02,0),(.05,.07),(0,.24),(-.05,.07)],(0,0,l-.02),(1,0,0),(0,0,1),.024,m); [p.ring((0,0,l-.02-.025*i),.021,.009,"Leather3") for i in range(3)]; p.top=l+.2
        if k!="Javelin": p.slab([(0,0),(-.17,-.03),(-.12,-.07),(-.18,-.12),(0,-.09)],(0,0,l-.09),(1,0,0),(0,0,1),.01,T)
    elif k=="Lance": p.rod((0,0,-.35),(0,0,1.25),.035,"Wood",.014); p.lathe([(.03,.1),(.1,.05),(.03,.14)],"Steel",n=16); p.rod((0,0,1.22),(0,0,1.4),.028,"Steel3",.002,6); p.slab([(0,0),(-.24,-.05),(-.17,-.1),(-.24,-.16),(0,-.13)],(0,0,1.16),(1,0,0),(0,0,1),.01,T); p.top=1.38; [p.ring((0,0,.25+.14*i),.032-.002*i,.009,T) for i in range(6)]
    elif k=="Mace": p.rod((0,0,-.12),(0,0,.46),.021,"Wood1" if s.get("skin") else "Iron"); p.ball((0,0,.52),.07,"Steel" if not s.get("skin") else "Rock",12); [p.slab([(.04,-.07),(.12,-.03),(.12,.05),(.04,.09)],(0,0,.52),(math.cos(a),math.sin(a),0),(0,0,1),.022,"Steel3") for a in[i*TAU/7 for i in range(7)]]; p.rod((0,0,.58),(0,0,.68),.022,"Steel3",.003,6); p.top=.65
    elif k=="Halberd": p.rod((0,0,-.5),(0,0,.95),.02,"Wood"); p.slab([(0,-.08),(.1,-.04),(.21,-.12),(.23,.03),(.19,.16),(.09,.05),(0,.08)],(0,0,.82),(1,0,0),(0,0,1),.024,"Steel3"); p.slab([(0,-.04),(-.14,-.05),(-.05,.05),(0,.05)],(0,0,.82),(1,0,0),(0,0,1),.024,"Steel"); p.rod((0,0,.92),(0,0,1.2),.028,"Steel3",.002,5); p.rod((0,0,.7),(0,0,.62),.045,T,.02); p.top=1.1
    elif k=="Zweihander": hilt(p,"Gold",.3); p.rod((0,0,-.26),(0,0,-.05),.02,"Leather1"); p.ball((0,0,-.27),.035,"Gold",8); blade(p,.95,.09,"Steel3",.1); [p.rod((0,0,.24),(x*.07,0,.28),.02,"Steel",.004,5) for x in(-1,1)]; p.box((0,0,.45),(.02,.028,.6),"Steel",.003); p.top=1.05
    elif k in GLOWBLADE:
        g,h,gl=GLOWBLADE[k]; l={"Worldblade":.95,"SingularityBlade":.92}.get(k,.72); w=.1 if l>.8 else .078; hilt(p,h,.22); p.rod((0,0,-.2),(0,0,-.05),.02,h+"1") if l>.8 else 0; blade(p,l,w,g,.1); p.glowc=gl; p.top=.1+l; p.ball((0,0,.09),.036,gl+"!",10)
        if k=="Runeblade": blade(p,l*.98,w*1.25,"Steel3",.095,.014); [p.box((0,0,.2+.1*i),(.03,.03,.04),"Mana!",.004) for i in range(5)]
        elif k=="SingularityBlade": blade(p,l*1.04,w*1.5,"Aether!",.09,.012); [p.ball((.0,0,.2+.17*i),.02,"#ffffff!",6) for i in range(4)]
        elif k=="Worldblade": blade(p,l*1.03,w*1.45,"Pearl",.09,.014); [p.ball((0,0,.22+.16*i),.026,c,8) for i,c in enumerate(("Leaf!","Neon!","Solar!","Prism!"))]
        elif k in("StarBlade","SunBlade","PhaseBlade"): [p.rod((x*.07,0,.09),(x*.15,0,.17),.02,h+"3",.003,5) for x in(-1,1)]
    elif k in("PistonHammer","ClockHammer"):
        b=k=="PistonHammer"; p.rod((0,0,-.35),(0,0,.6),.026,"Iron" if b else "Wood"); m="Brass" if b else "Chrono"; p.rod((-.18,0,.62),(.18,0,.62),.12,m,.12,16); [p.ring((x,0,.62),.12,.018,"Iron" if b else "Gold",(1,0,0)) for x in(-.18,-.06,.06,.18)]; p.top=.66
        if b: p.rod((-.18,0,.62),(-.28,0,.62),.06,"Iron"); p.rod((.18,0,.62),(.22,0,.62),.08,"Fire!",.07)
        else: p.rod((0,-.13,.62),(0,-.15,.62),.09,"Linen",.09,18); p.rod((0,-.16,.62),(0,-.16,.69),.01,"Coal"); p.rod((0,-.16,.62),(.05,-.16,.62),.01,"Coal"); p.glowc="Rune"
    elif k=="Wrench": p.rod((0,0,-.12),(0,0,.42),.026,"Iron3"); p.slab([(-.05,0),(.05,0),(.11,.1),(.09,.2),(.04,.2),(.045,.11),(-.045,.11),(-.04,.2),(-.09,.2),(-.11,.1)],(0,0,.4),(1,0,0),(0,0,1),.045,"Steel"); p.top=.58
    elif k=="Shovel": p.rod((0,0,-.3),(0,0,.45),.02,"Wood"); p.slab([(-.08,0),(.08,0),(.09,.16),(0,.27),(-.09,.16)],(0,0,.42),(1,0,0),(0,0,1),.022,"Steel"); p.box((0,0,-.31),(.12,.03,.03),"Wood1"); p.top=.68
    elif k=="Pick": p.rod((0,0,-.2),(0,0,.5),.022,"Wood"); p.path([(-.25,0,.4),(-.1,0,.49),(0,0,.51),(.1,0,.49),(.25,0,.4)],.026,"Steel",.026); p.rod((.24,0,.41),(.31,0,.33),.026,"Steel3",.002,5); p.rod((-.24,0,.41),(-.31,0,.33),.026,"Steel3",.002,5); p.top=.55
    elif k=="Claw": m="Chrome" if s.get("skin")=="Chrome" else "Bone" if s.get("skin")=="Hive" else "Entropy3" if s.get("skin")=="Entropy" else "Steel"; [p.path([(0,y,.0),(.05,y*1.5,.12),(.0,y*1.3,.25)],.026,m,.003,6) for y in(-.05,0,.05)]; p.ball((0,0,.01),.06,m,10); p.top=.24
    elif k=="Arquebus": gun(p,.82,"Wood","Iron",.027); p.rod((.02,0,.78),(.02,0,.84),.036,"Iron3",.04); p.ball((-.04,0,.06),.012,"Fire!",6)
    elif k in("Musket","Rifle","BoltRifle"): l={"Musket":.92,"Rifle":.86,"BoltRifle":.8}[k]; gun(p,l,"Wood" if k!="BoltRifle" else "Wood1","Steel" if k!="BoltRifle" else "Iron",.018); p.box((.01,0,.4),(.04,.036,.5),"Wood" if k!="BoltRifle" else "Wood1",.01); [p.ring((.01,0,.3+.16*i),.028,.007,"Brass") for i in range(3)]; p.slab([(-.012,0),(.012,0),(0,.24)],(-.012,0,l),(1,0,0),(0,0,1),.01,"Steel3") if s["cls_bayonet"] else 0; k=="BoltRifle" and p.rod((.0,-.02,.04),(-.01,-.08,.03),.012,"Steel3")
    elif k=="MachineGun": gun(p,.78,"Wood1","Iron",.04); p.rod((.02,0,.3),(.02,0,.66),.05,"Iron1",.05,12); [p.ring((.02,0,.32+.06*i),.052,.009,"Iron3") for i in range(6)]; p.box((-.09,-.01,.1),(.13,.09,.1),"Olive",.02); [p.ball((-.02,-.05-.02*i,.1-.02*i),.014,"Brass3",6) for i in range(4)]; [p.rod((0,0,.62),(-.16,y*.09,.56),.01,"Iron") for y in(-1,1)]
    elif k=="Tommygun": gun(p,.55,"Wood1","Iron",.022); p.rod((-.09,-.035,.12),(-.09,.035,.12),.085,"Iron1",.085,16); p.box((-.03,0,.3),(.04,.036,.12),"Wood1",.012); [p.ring((.02,0,.4+.03*i),.026,.007,"Iron3") for i in range(4)]
    elif k=="Pistol": p.path([(-.05,0,-.05),(0,0,0),(.0,0,.06)],.024,"Wood",.024); p.rod((.012,0,.0),(.012,0,.3),.02,"Iron3"); p.box((-.01,0,.13),(.03,.03,.2),"Wood",.01); p.ball((-.055,0,-.055),.026,"Brass",8); p.top=.3
    elif k=="RayGun": p.path([(-.06,0,-.05),(0,0,0)],.026,"Coal"); p.ball((.02,0,.07),(.055,.05,.09),T,12); p.rod((.02,0,.12),(.02,0,.3),.016,"Chrome"); [p.ring((.02,0,.16+.045*i),.045-.007*i,.01,"Chrome3") for i in range(3)]; p.ball((.02,0,.31),.03,"Ray!",10); p.top=.33; p.glowc="Ray"
    elif k in("RayRifle","PlasmaRifle","ManaRifle","AssaultRifle"):
        m,g,l={"RayRifle":("Chrome","Ray",.66),"PlasmaRifle":("Synth","Plasma" if "Plasma" in PAL else "Neon",.64),"ManaRifle":("Gold","Mana",.72),"AssaultRifle":("Tactical",None,.6)}[k]; gun(p,l,"Tactical1" if m in("Tactical","Synth") else "Wood1" if m=="Gold" else "Linen",m,.024); p.box((.03,0,.14),(.07,.055,.3),m,.02); p.glowc=g
        if k=="AssaultRifle": p.slab([(0,0),(.05,.02),(.02,-.14),(-.03,-.13)],(-.05,0,.16),(0,0,1),(1,0,0),.03,"Coal"); p.rod((.085,0,.1),(.085,0,.22),.022,"Coal"); p.rod((.02,0,.56),(.02,0,.66),.03,"Coal")
        else: [p.ring((.02,0,.38+.07*i),.045-.006*i,.013,m+"3") for i in range(3)]; p.rod((.075,0,.05),(.075,0,.26),.025,g+"!"); p.ball((.02,0,l),.036,g+"!",10)
    elif k=="Crossbow": p.box((0,0,.14),(.05,.045,.5),"Wood",.012); p.slab([(-.02,0),(.03,0),(.06,-.2),(-.03,-.2)],(0,0,-.08),(-1,0,0),(0,0,1),.04,"Wood"); p.path([(0,-.27,.24),(0,-.16,.35),(0,0,.38),(0,.16,.35),(0,.27,.24)],.019,"Steel"); p.path([(.03,-.27,.24),(.03,0,.1),(.03,.27,.24)],.006,"Linen3"); p.rod((.035,0,.1),(.035,0,.5),.009,"Wood3"); p.rod((.035,0,.48),(.035,0,.56),.018,"Steel3",.002,5); p.path([(0,-.03,.38),(0,-.03,.46),(0,.03,.46),(0,.03,.38)],.009,"Iron"); p.top=.5
    elif k=="Grenade": p.ball((0,0,.06),.062,"Iron1" if s["head"]=="Bearskin" else "Olive",12); p.rod((0,0,.11),(0,0,.15),.022,"Brass"); p.path([(0,0,.15),(.02,0,.19),(.05,0,.2)],.007,"Linen"); p.ball((.055,0,.2),.02,"Fire!",8); p.top=.1
    elif k=="Flask": g=s.get("crest") or "Fire"; g="Green" if g=="Green" else "Fire"; p.ball((0,0,.07),.07,("Ray!" if g=="Green" else "Fire!"),14); p.rod((0,0,.12),(0,0,.2),.026,"Linen3"); p.ring((0,0,.2),.03,.01,"Linen"); p.ball((0,0,.22),.024,"Wood",8); p.top=.1; p.glowc="Ray" if g=="Green" else "Fire"
    elif k=="Sling": p.path([(0,0,0),(.01,.0,.12),(0,0,.24)],.009,"Leather3"); p.path([(.03,0,0),(.05,0,.12),(.02,0,.25)],.007,"Leather3"); p.ball((.01,0,.27),.05,"Leather",10); p.ball((.01,0,.285),.045,"Stone3" if s.get("skin")!="Shardskin" else "Aether!",10); p.top=.28
    elif k=="Bow": pass   # drawn each frame, bending with the string
    elif k in STAFF:
        m,g=STAFF[k]; staff(p,.62,m); c=(0,0,.74); p.top=.74; p.glowc=g
        if k in("RuneStaff","ManaStaff"): p.path([(0,0,.6),(-.08,0,.7),(-.05,0,.84),(.05,0,.88),(.1,0,.8)],.022,m,.012); p.ball(c,.06,g+"!",14); [p.ball((.0,-.024,-.2+.2*i),.014,g+"!",6) for i in range(4)]
        elif k in("AetherRod","LeydenRod"): [p.ring((0,0,.5+.05*i),.05-.004*i,.013,"Brass" if k=="AetherRod" else "Bronze") for i in range(5)]; p.rod((0,0,.6),(0,0,.72),.05,"Linen3~",.05); p.ball(c,.07,g+"!" if k=="AetherRod" else "Brass",14); p.path([(0,0,.8),(.06,.02,.86),(.0,-.02,.92),(.05,0,.98)],.01,"#dff0ff!",.003)
        elif k=="BeamStaff": p.slab([(-.03,0),(.03,0),(.1,.14),(.05,.26),(.04,.14),(-.04,.14),(-.05,.26),(-.1,.14)],(0,0,.6),(1,0,0),(0,0,1),.03,m+"3"); p.ball((0,0,.82),.05,g+"!",12); p.top=.84
        elif k=="SunStaff": p.ball(c,.075,g+"!",14); [p.rod((.08*math.sin(a),0,.74+.08*math.cos(a)),(.17*math.sin(a),0,.74+.17*math.cos(a)),.024,"Gold",.002,5) for a in[i*TAU/10 for i in range(10)]]
        elif k=="GravityStaff": p.ball(c,.06,"Coal0",12); p.ring(c,.12,.013,g+"!",(.3,.2,1)); p.ring(c,.15,.01,"Chrome",(1,.1,.3))
        elif k=="CosmicStaff": p.ball(c,.075,"Cosmic",14); p.ring(c,.14,.016,g+"!",(.4,-.3,1)); [p.ball((.08*math.cos(i*2),.08*math.sin(i*2.4),.74+.06*math.sin(i*3)),.014,"#ffffff!",6) for i in range(7)]
        else: p.ring(c,.12,.018,"Gold",(0,1,0)); [p.path([(-.11*math.cos(a),0,.74+.11*math.sin(a)),(.11*math.cos(a),0,.74-.11*math.sin(a))],.006,q) for a,q in((0,"Prism!"),(.6,"Neon!"),(1.2,"Solar!"),(1.8,"Aether!"),(2.4,"Leaf!"))]; p.ball(c,.03,"#ffffff!",8)
    elif k=="Cannon": p.rod((0,0,-.5),(0,0,.5),.016,"Wood"); p.rod((0,0,.48),(0,0,.58),.045,"Linen",.045); p.top=.55
STAFF={"RuneStaff":("Wood","Rune"),"ManaStaff":("Purple","Mana"),"AetherRod":("Brass","Aether"),"LeydenRod":("Wood","Neon"),"BeamStaff":("Astral","Neon"),"SunStaff":("Gold","Solar"),"GravityStaff":("Phase","Phase"),"CosmicStaff":("Cosmic","Aether"),"LoomStaff":("Pearl","Prism")}
def shield(p,k,s):
    """Faces -y (towards us), centred on the grip."""
    T=s["team"]; c=s.get("shieldColor") or T; n=(0,-1,0)
    if k in("RoundShield","WickerShield"):
        r=.23; M=Matrix.Rotation(rad(90),4,"X"); p.push(M); f=c if k=="RoundShield" else "Straw"; p.lathe([(.004,.06),(.1,.055),(.19,.03),(r,.0),(r,-.02),(.004,-.02)],f,n=28); p.ring((0,0,.0),r,.02,"Gold" if k=="RoundShield" else "Wood1"); p.ball((0,0,.055),(.06,.06,.045),"Gold" if k=="RoundShield" else "Leather",12)
        if k=="WickerShield": [p.ring((0,0,.045-.012*i),.07+.05*i,.012,"Thatch1" if i%2 else "Thatch3") for i in range(4)]; [p.rod((.05*math.cos(a),.05*math.sin(a),.062),(.22*math.cos(a),.22*math.sin(a),.015),.01,"Thatch1") for a in[i*TAU/10 for i in range(10)]]
        else: [p.rod((.05*math.cos(a),.05*math.sin(a),.06),(.21*math.cos(a),.21*math.sin(a),.02),.012,"Gold" if i%2 else T+"3") for i,a in enumerate([i*TAU/8 for i in range(8)])]
        p.pop(); return
    P={"HideShield":[(-.17,.26),(0,.31),(.17,.26),(.2,0),(.16,-.28),(0,-.33),(-.16,-.28),(-.2,0)],"OvalShield":[(.19*math.sin(a),.32*math.cos(a)) for a in[i*TAU/20 for i in range(20)]],"TowerShield":[(-.19,.3),(.19,.3),(.2,0),(.19,-.32),(-.19,-.32),(-.2,0)],"KiteShield":[(-.2,.22),(-.1,.27),(.1,.27),(.2,.22),(.18,-.05),(0,-.4),(-.18,-.05)]}[k]
    big=[(x*1.09,y*1.07) for x,y in P]; f={"HideShield":"Leather"}.get(k,c); e={"HideShield":"Wood1","OvalShield":"Bronze" if c=="Leather" else "Gold"}.get(k,"Gold"); ax,ay=(1,0,0),(0,0,1); p.slab(big,(0,.012,0),ax,ay,.03,e); p.slab(P,(0,-.012,0),ax,ay,.034,f)
    if k=="HideShield": [p.path([(x,-.035,.2*h),(x+.03,-.035,.2*h-.08)],.012,"Bone") for x in(-.1,0,.08) for h in(1,-.2,-1)]; p.path([(-.12,-.032,.12),(0,-.035,.2),(.12,-.032,.12)],.016,T)
    elif k=="KiteShield": p.slab([(-.025,.26),(.025,.26),(.02,-.36),(-.02,-.36)],(0,-.034,0),ax,ay,.012,"Gold"); p.slab([(-.19,.08),(.19,.08),(.19,.03),(-.19,.03)],(0,-.034,0),ax,ay,.012,"Gold"); star(p,(0,-.045,.055),.065,"Gold3",(1,0,0))
    else: p.ball((0,-.035,0),(.055,.035,.07),"Gold",12); [p.slab([(-.01,0),(.01,0),(.035,.17),(0,.22),(-.035,.17)],(0,-.034,0),(math.cos(a),0,-math.sin(a)),(math.sin(a),0,math.cos(a)),.01,"Gold") for a in((0,math.pi) if k=="OvalShield" else(.5,-.5,math.pi+.5,math.pi-.5))]
