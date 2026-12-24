"""python pack_dirs.py <rendered dir> <out dir> [names]: packs what render_dirs.py made. Writes <name>.unit:
int w, h, pixels per tile, frames, directions, sizes; per frame (all of direction 0 first) six floats: x, y from the top, w, h, pivot x, pivot y from the bottom left;
then the colour (premultiplied, BC7) at each size, halving, and the depth (BC4, full size only; 128 = level with the feet, one step = 6/255 model units)."""
import sys,os,json,struct,hashlib; import numpy as np; from PIL import Image; from pack import pack,trim; import bc
def unit(d,out,n):
    j=json.load(open(f"{d}/{n}/grid.json")); P=1+max(c[0] for c in j["cells"].values()); cut=0; C=[Image.open(f"{d}/{n}/grid{i}.png").convert("RGBA") for i in range(P)]; D=[Image.open(f"{d}/{n}/depth{i}.png").convert("RGBA") for i in range(P)]; seen={}; items=[]; deep=[]; idx=[]
    for g,x,y in j["cells"].values():
        b=(x,y,x+j["cw"],y+j["ch"]); c=C[g].crop(b); bb=c.getchannel("A").point(lambda v:255 if v>5 else 0).getbbox(); cut+=bb[0]<1 or bb[1]<1 or bb[2]>=j["cw"] or bb[3]>=j["ch"]; im=c.crop(bb); h=hashlib.md5(im.tobytes()+str(im.size).encode()).hexdigest()
        if h not in seen: seen[h]=len(items); items.append(im); deep.append(D[g].crop(b).crop(bb))
        idx.append((seen[h],j["px"]-bb[0],j["py"]-(j["ch"]-bb[3])))
    w,h,at=pack(items,cap=4096); w,h=(w+63)//64*64,(h+63)//64*64; S=np.zeros((h,w,4),np.uint8); Z=np.full((h,w),128,np.uint8)
    for i,im in enumerate(items):
        x,y=at[i]; a=np.asarray(im).astype(np.float32); al=a[...,3:]/255; S[y:y+im.height,x:x+im.width]=np.concatenate([a[...,:3]*al,a[...,3:]],2).round(); z=np.asarray(deep[i]); z_=z[...,0].copy(); no=z[...,3]<250
        # the soft rim has no depth of its own: borrow from the nearest solid pixel beside it
        for _ in range(3):
            if not no.any(): break
            for dy,dx in((0,1),(0,-1),(1,0),(-1,0)): q=np.roll(z_,(dy,dx),(0,1)); m=no&~np.roll(no,(dy,dx),(0,1)); z_[m]=q[m]; no=no&~m
        z_[no]=128; Z[y:y+im.height,x:x+im.width]=z_
    R=[v for i,px,py in idx for v in(at[i][0],at[i][1],items[i].width,items[i].height,px,py)]; os.makedirs(out,exist_ok=True)
    small=[S]
    for _ in range(4): small.append(bc.half(small[-1]))
    open(f"{out}/{n}.unit","wb").write(struct.pack("<6i",w,h,96,len(idx),j["dirs"],len(small))+np.array(R,np.float32).tobytes()+b"".join(map(bc.bc7,small))+bc.bc4(Z,S[...,3])); print(n,w,h,len(items),flush=True); cut and print("CUT",n,cut,"pictures reach the edge of their space",flush=True)
if __name__=="__main__":
    from multiprocessing import Pool
    d,out=sys.argv[1:3]; ns=sys.argv[3:] or sorted(n for n in os.listdir(d) if os.path.exists(f"{d}/{n}/grid.json"))
    with Pool(3) as p: p.starmap(unit,[(d,out,n) for n in ns],chunksize=1)
