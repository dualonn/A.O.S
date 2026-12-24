"""python tilemap.py <dir> <png> [walls]: joins the pieces up the way the game does, to check the seams. Shadows go under everything and never add up."""
import sys,json; from PIL import Image,ImageDraw,ImageChops; from sheet import layers
D,O=sys.argv[1:3]; T=96; C={}; MG=2
def load(n):
    if n not in C: C[n]=(layers(f"{D}/{n}/piece"),json.load(open(f"{D}/{n}/info.json")))
    return C[n]
class Map:
    def __init__(s,w,h): s.w,s.h=(w+MG)*T,(h+MG)*T; s.im=Image.new("RGBA",(s.w,s.h),(0,0,0,0)); s.sh=Image.new("L",(s.w,s.h),0); s.bg=Image.new("RGBA",(s.w,s.h),(110,168,84,255))
    def put(s,n,i,x,y):
        (F,j),I=load(n); f,m=F[f"P{i}"]; c=I["crop"][I["pieces"].index(i)]; px,py=j["px"],j["py"]; H0=j["ch"]; ox,oy=round(x*T-px),round(s.h-y*T-H0+py)
        if m: q=Image.new("L",s.sh.size,0); q.paste(m,(ox,oy)); s.sh=ImageChops.lighter(s.sh,q)
        b=(round(px+c[0]*T) if c[0] is not None else 0,0 if c[3] is None else round(H0-py-c[3]*T),round(px+c[1]*T) if c[1] is not None else j["cw"],H0 if c[2] is None else round(H0-py-c[2]*T)); s.im.alpha_composite(f.crop(b),(ox+b[0],oy+b[1]))
    def done(s): o=s.bg.copy(); k=Image.new("RGBA",s.sh.size,(14,18,30,255)); k.putalpha(s.sh.point(lambda v:int(v*.36))); o.alpha_composite(k); o.alpha_composite(s.im); return o
def layout(kind,rows,extra=None):
    h=len(rows); w=max(map(len,rows)); M=Map(w,h); g={(x,h-1-r):ch for r,row in enumerate(rows) for x,ch in enumerate(row) if ch!=" "}; ok=lambda x,y:(x,y) in g
    for y in range(h-1,-1,-1):
        for x in range(w):
            if not ok(x,y): continue
            ch=g[x,y]; n,e,s,v=ok(x,y+1),ok(x+1,y),ok(x,y-1),ok(x-1,y); X,Y=x+MG/2,y+MG/2; m=n+2*e+4*s+8*v
            if extra:
                if ch in"Gg": M.put(extra,(0 if e or v or not(n or s) else 2)+(ch=="g"),X,Y); continue
                for b,dx,dy in((16,1,1),(32,1,-1),(64,-1,-1),(128,-1,1)):
                    if ok(x+dx,y+dy) and not ok(x+dx,y) and not ok(x,y+dy): m|=b
                M.put(kind,m,X,Y)
            elif kind.startswith("River"):
                ImageDraw.Draw(M.bg).rectangle([X*T,M.h-(Y+1)*T,(X+1)*T-1,M.h-Y*T-1],fill=(74,140,190,255)); M.put(kind,(2 if e and v else 1 if e else 3) if (e or v) and not(n or s) else (5 if n and s else 4 if n else 6) if (n or s) and not(e or v) else 0,X,Y)
            else: M.put(kind,m,X,Y)
    return M.done()
GATES=dict(Palisade="PalisadeGate",MudBrickWall="MudBrickGate",StoneWall="StoneGatehouse",FortifiedWall="FortifiedGatehouse",CastleWall="CastleGatehouse",BastionWall="BastionGate",StarFortWall="StarFortGate",IroncladWall="IroncladGate",ConcreteWall="ConcreteGate",ForceFieldWall="ForceFieldGate",HardLightWall="HardLightGate",RunewardWall="RunewardGate",StarwardWall="StarwardGate",SunwardWall="SunwardGate",PhaseWall="PhaseGate",CelestialWall="CelestialGate",PrimordialWall="PrimordialGate",SeaWall="PalisadeGate",SeaStormBarrier="ConcreteGate",DisLevee="PalisadeGate",DisFloodBarrier="ConcreteGate")
if __name__=="__main__":
    W=["###G###  ","#  #   # ","g  ##   #","#  # #  #","#  #  ## ","##G## #  ","  #   #  "]; ns=sys.argv[3:] or list(GATES)
    A=[layout(k,W,GATES[k]) if k in GATES else layout(k,["  # ","####","  # "] if k[:5]=="River" else ["  #   ","##### ","  #  #","  ####"]) for k in ns]; X=A[0].width*min(3,len(A)) if len(A)<7 else A[0].width*6
    x=y=rh=0; S=Image.new("RGBA",(X,A[0].height*(len(A)+1)),(90,140,70,255))
    for a in A:
        if x+a.width>X: x=0; y+=rh; rh=0
        S.paste(a,(x,y)); x+=a.width; rh=max(rh,a.height)
    S=S.crop((0,0,X,y+rh)); f=min(1,1950/X); S.resize((int(S.width*f),int(S.height*f)),Image.LANCZOS).convert("RGB").save(O)
