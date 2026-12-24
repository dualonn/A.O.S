"""Reads every unit prefab's figure (team, gear, mount...) and its sprite folder into units.json."""
import re,os,json,glob,collections
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); A=os.path.join(R,"Assets")
def enum(path,name):
    s=open(os.path.join(A,path),encoding="utf-8-sig").read(); b=s[s.index("enum "+name):]; b=b[b.index("{")+1:b.index("}")]; return [x.strip() for x in re.sub(r"//.*","",b).split(",") if x.strip()]
GEAR=enum("Scripts/Data/ItemTemplate.cs","GearLook"); MOUNT=enum("Scripts/Art/PixelFigure.cs","MountKind"); BEAST=enum("Scripts/Art/PixelFigure.cs","Beast")
guid={}
for m in glob.glob(os.path.join(A,"Art/Generated/Units/**/*.png.meta"),recursive=True): guid[re.search(r"guid: (\w+)",open(m).read())[1]]=os.path.relpath(m[:-5],os.path.join(A,"Art/Generated/Units")).replace("\\","/")
out=[]
for f in glob.glob(os.path.join(A,"**/*.prefab"),recursive=True):
    s=open(f,encoding="utf-8").read()
    if "\n  figure:" not in s: continue
    for blk in s.split("--- !u!"):
        if "\n  figure:" not in blk: continue
        g=blk[blk.index("\n  figure:")+10:]; d=dict(re.findall(r"\n    (\w+): ?(.*)",re.split(r"\n  \w",g)[0]))
        for k in("head","body","weapon","shield","trinket"): d[k]=GEAR[int(d.get(k,0))]
        d["mount"]=MOUNT[int(d.get("mount",0))]; d["beast"]=BEAST[int(d.get("beast",0))]
        for k in("raider","necklace","warpaint","undead","medic","barding"): d[k]=d.get(k)=="1"
        i=re.search(r"\n  idle: .*guid: (\w+)",blk); p=re.search(r"pixelsPerUnit: ([\d.]+)",blk); d.update(prefab=os.path.basename(f)[:-7],sprite=guid.get(i[1]) if i else None,ppu=float(p[1]) if p else 32,scale=float(d.get("scale",1)))
        sc=re.search(r"m_LocalScale: \{x: ([\d.]+)",s); d["prefabScale"]=float(sc[1]) if sc else 1
        out.append(d)
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"units.json"),"w"),indent=1)
print(len(out),"figures;",sum(1 for d in out if d["sprite"]),"with sprites")
for k in("head","body","weapon","shield","trinket","mount","beast","team","crest","shieldColor","cape","coat","skin"): print(k,dict(collections.Counter(d.get(k) for d in out).most_common()))
on=[d for d in out if d["mount"]=="None" and d["beast"]=="None"]; print("on foot",len(on))
have={d["sprite"].split("/")[0] for d in out if d["sprite"]}; al={x for x in os.listdir(os.path.join(A,"Art/Generated/Units")) if os.path.isdir(os.path.join(A,"Art/Generated/Units",x))}
print("unit folders not from a figure:",len(al-have),sorted(al-have))
