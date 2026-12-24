"""blender -b --factory-startup -P render_buildings.py -- <outdir> <all|Age|names> [levels e.g. 1,3 | -] [still]"""
import sys,os,json,time,importlib,traceback; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *; import kit
a=sys.argv[sys.argv.index("--")+1:]; out=a[0]; INFO=json.load(open(os.path.join(HERE,"buildings.json"))); R={}
for m in("bld_early","bld_mid","bld_late","bld_civic"):
    if os.path.exists(os.path.join(HERE,m+".py")): R.update(importlib.import_module(m).R)
sel=a[1].split(","); names=[n for n in R if (sel==["all"] or n in sel or INFO[n]["age"] in sel)]
if sel==["all"] or sel[0].endswith("Age"): names=[n for n in names if not os.path.exists(os.path.join(out,n,"info.json"))]
lvs=[int(q) for q in a[2].split(",")] if len(a)>2 and a[2]!="-" else None; still=len(a)>3; PX=96; F=8; SH=.13
def world(D): s=Matrix(); s[0][1]=SH; s[0][3]=-SH*D/2; return Matrix.Rotation(AZ,4,"Z")@s
import machines; machines.NOWAKE=True
OPEN=("SeaFishPens","SeaKelpFarm","SeaPlanktonLattice","SeaOilRig","SeaTidalGenerator","SeaStiltHuts","SeaPierHouses","SeaFloatingHomes","SeaDome")
def SEA(n): return "open" if n in OPEN else "shore" if n[:3]=="Sea" or n[:5]=="River" else ""
bad=[]; setup(24,False)
for n in names:
    I=INFO[n]; W,D=I["size"]; t0=time.time(); N=len(I["ups"])+1; L=lvs or list(range(1,N+1)); L=sorted({min(l,N) for l in L})
    try:
        ks={}; zt=0
        for l in L:
            for f in(range(1) if still else range(F)):
                k=kit.K(W,D,I["age"],l,f/F,seed=len(n)*7+ord(n[1]),sea=SEA(n)); R[n](k); ks[l,f]=k
        zt=max(v[1]*math.sin(EL)+v[2]*math.cos(EL) for k in ks.values() for v in k.p.v+k.a.v); xr=max(v[0]+SH*(v[1]-D/1.532) for k in ks.values() for v in k.p.v); mw=world(D/.766); objs=[]
        w=max(W,xr)+.35+.9; h=zt+.55
        def shade_scale(z): return .46*min(1,1.9/max(z,.1))
        for mode in(("still",) if still else ("still","move")):
            g=Grid(os.path.join(out,n,mode),w,h,PX,.35,.3,len(L)*(1 if mode=="still" else F),9); g.flat=(shade_scale(zt),.35*min(1,1.9/zt)) if mode=="still" else None; mesh={l:ks[l,0].p.build() for l in L}
            for o in mesh.values(): bake(o,mw); o.hide_render=True; o.is_holdout=mode=="move"
            for l in L:
                mesh[l].hide_render=False
                for f in(range(1) if mode=="still" else range(F)):
                    m=ks[l,f].a.build() if mode=="move" or still else None
                    if m: bake(m,mw)
                    g.snap(f"L{l}F{f}")
                    if m: objs.append(m); m.hide_render=True
                mesh[l].hide_render=True
            g.finish()
            for o in list(mesh.values())+objs: d=o.data; bpy.data.objects.remove(o); d.users==0 and bpy.data.meshes.remove(d)
            objs=[]
        op=ks[L[0],0].op; json.dump(dict(size=[W,D],levels=L,frames=F,op=[op[0]+SH*(op[1]-D/1.532),op[1]*math.sin(EL)+op[2]*math.cos(EL)] if op else None),open(os.path.join(out,n,"info.json"),"w")); print("BLD",n,round(time.time()-t0,1),flush=True)
    except Exception: bad.append(n); print("FAIL",n); traceback.print_exc()
print("BAD",bad)
