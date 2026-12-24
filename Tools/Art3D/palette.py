"""Writes palette.json: every colour ramp of PixelPalette.cs, so 3D art keeps the game's colours."""
import re,json,os
H=os.path.dirname(os.path.abspath(__file__)); s=open(os.path.join(H,"../../Assets/Scripts/Art/PixelPalette.cs"),encoding="utf-8-sig").read()
d={m[1]:re.findall(r'H\("(\w{6})"\)',m[2]) for m in re.finditer(r"Color32\[\] (\w+) = \{([^}]*)\}",s)}
json.dump(d,open(os.path.join(H,"palette.json"),"w"),indent=0); print(len(d),"ramps:",{k:v[2] for k,v in d.items() if len(v)>2})
