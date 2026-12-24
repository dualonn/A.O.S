import sys,os; from sheet import frames; from PIL import Image,ImageDraw
d,o,z,lv=sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4].split(","); us=sys.argv[5].split(",") if len(sys.argv)>5 else sorted(os.listdir(d)); W=1900; im=Image.new("RGBA",(W,6000),(110,168,84,255)); D=ImageDraw.Draw(im); x=y=h=0
for u in us:
    if not os.path.exists(f"{d}/{u}/still/grid.json"): continue
    F,_=frames(f"{d}/{u}/still"); M=frames(f"{d}/{u}/move")[0] if os.path.exists(f"{d}/{u}/move/grid.json") else {}
    for l in lv:
        k=f"L{l}F0"
        if k not in F: continue
        s=F[k]; k in M and s.alpha_composite(M[k]); s=s.resize((int(s.width*z),int(s.height*z)),Image.LANCZOS)
        if x+s.width>W: x=0; y+=h; h=0
        im.alpha_composite(s,(x,y)); D.text((x+8,y+s.height-11),u+l,fill=(0,0,0)); x+=int(s.width-.7*96*z*.6); h=max(h,s.height)
im.crop((0,0,W,y+h)).convert("RGB").save(o); print(W,y+h)
