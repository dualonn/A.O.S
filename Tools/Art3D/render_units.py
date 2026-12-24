"""blender -b --factory-startup -P render_units.py -- <outdir> <names or 'all'> [frames, e.g. Idle0,Attack3]
Renders each unit's frames to <outdir>/<Unit>/<Kind><n>.png with the feet at a known spot (meta.json)."""
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *; import figure,json
a=sys.argv[sys.argv.index("--")+1:]; out=a[0]; U=json.load(open(os.path.join(HERE,"units.json"))); only=set(a[2].split(",")) if len(a)>2 else None
seen={}
for d in U:
    if d["mount"]=="None" and d["beast"]=="None" and d["sprite"] and d["ppu"]>0:
        n=d["sprite"].split("/")[0]
        if n.startswith("River"): continue
        d["head"]!="?" and seen.setdefault(n,d)
names=list(seen) if a[1]=="all" else a[1].split(",")
setup(24)
for n in names:
    if a[1]=="all" and os.path.exists(os.path.join(out,n,"grid.json")): continue
    d=seen[n]; t0=time.time(); k=figure.W_PER_M*figure.PPT; S=d["scale"]; fig=figure.Figure(d); w,h,ax,ay=4.8*S,3.3*S,2.2*S,.62*S; od=os.path.join(out,n); g=Grid(od,w,h,k,ax,ay,len(only or figure.FRAMES))
    for kind,i in figure.FRAMES:
        if only and f"{kind}{i}" not in only: continue
        figure.play(fig,kind,i); g.snap(f"{kind}{i}")
    g.finish(); fig.remove(); print("UNIT",n,round(time.time()-t0,1),flush=True)
