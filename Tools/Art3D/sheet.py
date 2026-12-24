"""python sheet.py <outdir> <png> <zoom> <frames> [units...]: contact sheet on grass, for checking."""
import sys,os,json; from PIL import Image,ImageFilter
def compose(a,b,strength=.36):
    """Colour over its own soft shadow."""
    im=Image.open(a).convert("RGBA")
    if not os.path.exists(b): return im
    m=Image.open(b).convert("RGBA").getchannel("A"); m=m.filter(ImageFilter.GaussianBlur(2.2)).point(lambda v:int(v*strength)); s=Image.merge("RGBA",(m.point(lambda v:14),m.point(lambda v:18),m.point(lambda v:30),m)); s.alpha_composite(im); return s
def shadow(b,size,k=3):
    """The ground shadow alone, softened and at a third of the size."""
    if not os.path.exists(b): return None
    m=Image.open(b).convert("RGBA").getchannel("A").filter(ImageFilter.GaussianBlur(2.6)); return m
def layers(p):
    """-> {name: (colour, shadow mask or None)}"""
    j=json.load(open(p+"/grid.json")); pg={}; out={}
    for k,(g,x,y) in j["cells"].items():
        if g not in pg: pg[g]=(Image.open(f"{p}/grid{g}.png").convert("RGBA"),shadow(f"{p}/shade{g}.png",None))
        b=(x,y,x+j["cw"],y+j["ch"]); out[k]=(pg[g][0].crop(b),pg[g][1].crop(b) if pg[g][1] else None)
    return out,j
def frames(p):
    j=json.load(open(p+"/grid.json")); pg={}; out={}
    for k,(g,x,y) in j["cells"].items():
        if g not in pg: pg[g]=compose(f"{p}/grid{g}.png",f"{p}/shade{g}.png")
        out[k]=pg[g].crop((x,y,x+j["cw"],y+j["ch"]))
    return out,j
def main():
    d,o,z,fr=sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4].split(","); us=sys.argv[5:] or sorted(os.listdir(d)); cells=[]
    for u in us:
        F=frames(f"{d}/{u}")[0]; fs=[F[f] for f in fr if f in F]
        if not fs: print("missing",u); continue
        bb=[f.getchannel("A").point(lambda v:255*(v>70)).getbbox() for f in fs]; b=(min(x[0] for x in bb),min(x[1] for x in bb),max(x[2] for x in bb),max(x[3] for x in bb)); W=(b[2]-b[0])*len(fs); im=Image.new("RGBA",(W,b[3]-b[1]))
        for i,f in enumerate(fs): im.paste(f.crop(b),(i*(b[2]-b[0]),0))
        cells.append(im.resize((int(im.width*z),int(im.height*z)),Image.LANCZOS))
    X=1900; x=y=rh=0; pos=[]
    for c in cells:
        if x+c.width>X: x=0; y+=rh+6; rh=0
        pos.append((x,y)); x+=c.width+10; rh=max(rh,c.height)
    S=Image.new("RGBA",(X,y+rh),(110,168,84,255))
    for c,p in zip(cells,pos): S.alpha_composite(c.crop((0,0,min(c.width,X),c.height)),p)
    S.convert("RGB").save(o); print(S.size)
if __name__=="__main__": main()
