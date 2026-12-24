"""blender -b --factory-startup -P render_dirs.py -- <outdir> <names>
Soldiers and riders the way the old games did it: every frame rendered from eight sides, few frames, no blending.
Direction 0 faces right, then clockwise as seen on the map: 1 down-right, 2 down (to the viewer) ... 7 up-right.
Frames are named <dir>_<Kind><n>. Beside each colour page goes a depth page: how far behind (light) or in front of (dark) the feet each pixel
stands, -3..3 model units, with the backward lean the figures are drawn with taken out."""
import sys,os,time,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *; import figure,render_mounts as rm
a=sys.argv[sys.argv.index("--")+1:]; out=a[0]; U=json.load(open(os.path.join(HERE,"units.json"))); FOOT={}
YAWS=[14,45,84,135,166,225,264,315]; PX=round(figure.W_PER_M*96)
for d in U:
    n=(d["sprite"] or "").split("/")[0]
    if n and d["mount"]=="None" and d["beast"]=="None" and d["head"]!="?" and n not in rm.J: FOOT.setdefault(n,d)
# townsfolk, by age: tools in hand, no colours of war
for n,q in dict(VillagerA=dict(team="Leather",head="Bare",body="Jerkin",weapon="Shovel"),VillagerB=dict(team="Green",head="Cap",body="Doublet",weapon="Pick"),VillagerC=dict(team="Khaki",head="Cap",body="Jumpsuit",weapon="Wrench")).items():
    FOOT[n]={**FOOT["Legionary"],"shield":"None","cape":"","crest":"","shieldColor":"",**q}
LONG=dict.fromkeys(("SeaLeviathan","Wild_SkyWhale","SeaSerpent","SeaVoidEel","TradeSteamtrain","TradeMaglevfreighter","TradeHoverfreighter","Pikeman"),1.25)   # these need more room than their size says
_dm=None
def depthmat():
    global _dm
    if _dm: return _dm
    m=bpy.data.materials.new("depth"); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new; g=N("ShaderNodeNewGeometry"); at=N("ShaderNodeAttribute"); at.attribute_type="OBJECT"; at.attribute_name="back"
    s=math.sin(rad(20)); c=math.cos(rad(20)); dot=N("ShaderNodeVectorMath"); dot.operation="DOT_PRODUCT"; dot.inputs[1].default_value=(-math.sin(AZ)*c,math.cos(AZ)*c,-s); L(g.outputs["Position"],dot.inputs[0])
    k=N("ShaderNodeMath"); k.operation="MULTIPLY_ADD"; k.inputs[1].default_value=c; L(at.outputs["Fac"],k.inputs[0]); L(dot.outputs["Value"],k.inputs[2])
    q=N("ShaderNodeMath"); q.operation="MULTIPLY_ADD"; q.inputs[1].default_value=1/6; q.inputs[2].default_value=.5; q.use_clamp=True; L(k.outputs[0],q.inputs[0])
    e=N("ShaderNodeEmission"); L(q.outputs[0],e.inputs[0]); o=N("ShaderNodeOutputMaterial"); L(e.outputs[0],o.inputs[0]); _dm=m; return m
def depth(g,r):
    sc=bpy.context.scene; c=sc.cycles; vl=bpy.context.view_layer; keep=(c.samples,c.use_denoising,c.pixel_filter_type,sc.view_settings.view_transform)
    # soft glows would hide what's behind them
    hid=[o for o in g.items if any(m and m.name.startswith(("halo","bubble","trail")) for m in o.data.materials)]
    for o in hid: o.hide_render=True
    vl.material_override=depthmat(); c.samples=1; c.use_denoising=False; c.pixel_filter_type="BOX"; sc.view_settings.view_transform="Raw"; r.filepath=os.path.join(g.out,f"depth{g.page}.png"); bpy.ops.render.render(write_still=True)
    vl.material_override=None; c.samples,c.use_denoising,c.pixel_filter_type,sc.view_settings.view_transform=keep
    for o in hid: o.hide_render=False
def main():
    setup(24,turn=True)
    for n in a[1].split(","):
        t0=time.time(); foot=n in FOOT; d=FOOT[n] if foot else rm.J[n]; S=d.get("scale",1); w,h,ax,ay=(v*S*LONG.get(n,1) for v in((5.8,4.6,2.9,1.5) if foot else (9.0,7.6,5.3,3.4) if d.get("kind")=="trade" else (8.2,7.4,4.1,2.6))); od=os.path.join(out,n); g=Grid(od,w,h,PX,ax,ay,8*len(figure.FRAMES),maxmp=9); g.flat=None; g.depth=depth; fig=figure.Figure(d) if foot or d.get("mount","None") not in("None","Jet","Drone") else None
        for k,yaw in enumerate(YAWS):
            figure.LEAN=Matrix.Rotation(-rad(20),4,RT)@Matrix.Rotation(AZ-rad(yaw if foot else 38),4,"Z"); rm.YAW=yaw; rm.TURN=True
            for kind,i in figure.FRAMES:
                if d.get("kind")=="trade" and kind!="Walk": continue   # wagons only ever roll: the rest is filled in below
                if foot: figure.play(fig,kind,i)
                else: rm.draw(n,d,fig,kind,i)
                g.snap(f"{k}_{kind}{i}")
        if d.get("kind")=="trade": g.flush(); c=g.cells; g.cells={f"{k}_{kind}{i}":c[f"{k}_Walk{i%8}"] for k in range(8) for kind,i in figure.FRAMES}
        g.finish(dirs=8); rm.clear(); fig and fig.remove(); print("UNIT",n,round(time.time()-t0,1),flush=True)
if __name__=="__main__": main()
