"""python pack.py <kind: building|tile|unit> <rendered dir> <out dir> [names]: trims every frame, drops repeats and packs one sheet per thing.
Writes <name>.png and <name>.json: names[] and rects[] (x, y from the bottom, w, h, pivot x, pivot y; six numbers a frame), pivot = the point standing on the ground origin."""
import sys,os,json,hashlib; import numpy as np; from PIL import Image; from sheet import frames,layers
def trim(im,px,py):
    """-> cropped image and where the origin sits in it, from its bottom left."""
    bb=im.getchannel("A").point(lambda v:255 if v>5 else 0).getbbox()
    return (im.crop(bb),px-bb[0],py-(im.height-bb[3])) if bb else (None,0,0)
def pack(items,pad=2,cap=2048):
    """Shelves, tallest first; tries a few widths and keeps the smallest sheet."""
    o=sorted(range(len(items)),key=lambda i:(-items[i].height,-items[i].width)); best=None; mw=max(i.width for i in items)+pad*2
    for w in [q for q in(64,128,192,256,384,512,640,768,1024,1280,1536,1792,2048) if q>=mw] or [(mw+3)//4*4]:
        x=y=pad; rh=0; P={}
        for i in o:
            im=items[i]
            if x+im.width+pad>w: x=pad; y+=rh+pad; rh=0
            P[i]=(x,y); x+=im.width+pad; rh=max(rh,im.height)
        h=(y+rh+pad+3)//4*4; score=w*h*(1 if h<=cap else 4)*(1+.02*abs(np.log2(w/h)))
        if best is None or score<best[0]: best=(score,w,h,P)
    return best[1:]
def write(out,name,fr,ppu,extra):
    """fr: name -> (image, pivot x, pivot y) already trimmed (image None = nothing to draw)"""
    seen={}; items=[]; N=[]; idx=[]
    for k,(im,px,py) in fr.items():
        if im is None: N.append(k); idx.append((-1,0,0)); continue
        h=hashlib.md5(im.tobytes()+bytes(str(im.size),"ascii")).hexdigest()
        if h not in seen: seen[h]=len(items); items.append(im)
        N.append(k); idx.append((seen[h],px,py))
    if not items: items=[Image.new("RGBA",(4,4))]
    w,h,P=pack(items); S=Image.new("RGBA",(w,h)); [S.paste(im,P[i]) for i,im in enumerate(items)]; rects=[]
    for i,px,py in idx: rects+=[0,0,0,0,0,0] if i<0 else [P[i][0],h-P[i][1]-items[i].height,items[i].width,items[i].height,round(px,2),round(py,2)]
    os.makedirs(out,exist_ok=True); S.save(f"{out}/{name}.png"); json.dump(dict(ppu=ppu,w=w,h=h,names=N,rects=rects,**extra),open(f"{out}/{name}.json","w"),separators=(",",":")); return w*h
def building(d,out,n):
    I=json.load(open(f"{d}/{n}/info.json")); fr={}
    for pre,mode in(("S","still"),("M","move")):
        F,j=frames(f"{d}/{n}/{mode}")
        for k,im in F.items(): l,f=k[1:].split("F"); im=im.copy(); fr[f"S{l}" if mode=="still" else f"M{l}_{f}"]=trim(im,j["px"],j["py"])
    op=I.get("op"); return write(out,n,fr,96,dict(sx=I["size"][0],sy=I["size"][1],levels=max(I["levels"]),frames=I["frames"],hasOp=bool(op),opx=op[0] if op else 0,opy=op[1] if op else 0))
def tile(d,out,n):
    I=json.load(open(f"{d}/{n}/info.json")); F,j=frames(f"{d}/{n}/piece"); fr={}; T=96; H=j["ch"]; px,py=j["px"],j["py"]
    for k,im in F.items():
        c=I["crop"][int(k[1:])]; b=[round(px+c[0]*T) if c[0] is not None else 0,round(H-py-c[3]*T) if c[3] is not None else 0,round(px+c[1]*T) if c[1] is not None else j["cw"],round(H-py-c[2]*T) if c[2] is not None else H]
        im=im.crop(b); fr[k]=trim(im,px-b[0],py-(H-b[3]))
    return write(out,n,fr,96,dict(sx=1,sy=1,levels=1,frames=1,tile=True))
def unit(d,out,n):
    """Figures only: their shadows are cast for real in the game."""
    F,j=layers(f"{d}/{n}"); return write(out,n,{k:trim(im,j["px"],j["py"]) for k,(im,_) in F.items()},128,{k:v for k,v in j.items() if k not in("cw","ch","px","py","cells")})
if __name__=="__main__":
    from multiprocessing import Pool
    kind,d,out=sys.argv[1:4]; ns=sys.argv[4:] or sorted(n for n in os.listdir(d) if os.path.exists(f"{d}/{n}/"+("grid.json" if kind=="unit" else "info.json"))); fn=globals()[kind]
    with Pool(3) as p: a=p.starmap(fn,[(d,out,n) for n in ns],chunksize=4)
    print(kind,len(ns),"Mpx",round(sum(a)/1e6,1),"PNG MB",round(sum(os.path.getsize(f"{out}/{n}.png") for n in ns)/1e6,1))
