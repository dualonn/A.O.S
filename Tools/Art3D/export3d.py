"""Real 3D models for the game, from the same descriptions the pictures were rendered from.
blender -b --factory-startup -P export3d.py -- <outdir> <building|tile|all> [names]
One .bytes file a thing (little endian):
  'A3D1', float sx, sy, int32 levels, frames, int32 hasOp, float opx, opy, opz, int32 meshes, then for each mesh:
  byte name length + ascii name, int32 vertices, opaque indices, glass indices, keys (poses, 1 = still); float3 low, float3 size of the box the positions fill;
  keys x vertices x 3 uint16 positions (8 keys: a closed loop, each blends into the next; 16: a start and an end for each of 8 steps, so nothing ever runs backwards to begin again); vertices x 3 int8 normals; vertices x 4 uint8 colours; indices uint16 (int32 past 65535 vertices).
Space: x right 1/tile, y back (1.305 = a tile), z up. Colour alpha: 0-127 how much it glows, 128-255 how metallic it is."""
import sys,os,json,struct,time,traceback; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from core import *; import core,kit,machines; machines.NOWAKE=True
VIEW=[np.array(v)/np.linalg.norm(v) for v in((0,-.643,.766),(.17,-.643,.766),(-.17,-.643,.766))]; _c={}
def colour(name):
    """-> (r,g,b,a), glass?"""
    if name in _c: return _c[name]
    n=name.rstrip("!~"); glow=name.endswith("!"); base=n.rstrip("0123456789"); me=0
    if n[0]=="#": hx=n[1:]
    else: r=PAL.get(base) or PAL["Cloth"]; i=int(n[len(base):]) if n!=base else 2; hx=r[min(i,len(r)-1)]; me=METAL.get(base,0)
    a=min(127,int(GLOW.get(base,2.2)/3*127)) if glow else 128+int(me*127) if me else 0
    _c[name]=((int(hx[:2],16),int(hx[2:4],16),int(hx[4:6],16),a),name.endswith("~")); return _c[name]
def soup(p,cull=True,keepback=False):
    """Triangles of a Part: corner positions, corner normals, colours, glass flag, and which part vertex each corner came from."""
    v=np.array(p.v,float).reshape(-1,3); T=[];S=[];C=[]
    for f,m,s in zip(p.f,p.m,p.sm):
        for i in range(1,len(f)-1): T.append((f[0],f[i],f[i+1])); S.append(s); C.append(m)
    T=np.array(T,int).reshape(-1,3); S=np.array(S,bool); C=np.array(C,int); return v,T,S,C
def facen(v,T): return np.cross(v[T[:,1]]-v[T[:,0]],v[T[:,2]]-v[T[:,0]])
def mesh(parts,cull):
    """parts: one Part a pose (same shape each time, else each pose is its own mesh). -> dict or None"""
    p=parts[0]
    if not p.f: return None
    v,T,S,C=soup(p); P=[v]+[np.array(q.v,float) for q in parts[1:]]; F=[facen(w,T) for w in P]; A=np.max([np.linalg.norm(f,axis=1) for f in F],0); ok=A>2e-7
    see=np.zeros(len(T),bool)
    for f in F:
        L=np.maximum(np.linalg.norm(f,axis=1),1e-12)
        for d in(VIEW if cull=="view" else [np.array((0,0,1.))]): see|=(f@d)/L>(-.03 if cull=="view" else -.9)
    glass=np.array([colour(m)[1] for m in p.mats]); ok&=see|glass[C]; T,S,C=T[ok],S[ok],C[ok]
    # which way each face looks: as in the first pose, but a piece shrunk away in that one is taken from the first pose that shows it
    G=np.stack([q[ok] for q in F]); a=np.linalg.norm(G,axis=2); f=G[np.where(a[0]<.05*a.max(0),np.argmax(a>.5*a.max(0),0),0),np.arange(a.shape[1])]
    if not len(T): return None
    # smooth normals are shared only between smooth faces that meet; the rest stay flat
    n=np.zeros((len(v),3)); [np.add.at(n,T[S][:,i],f[S]) for i in range(3)]; ln=np.linalg.norm(n,axis=1,keepdims=True); n=n/np.maximum(ln,1e-12); fl=f/np.maximum(np.linalg.norm(f,axis=1,keepdims=True),1e-12)
    N=np.where(S[:,None,None],n[T],np.repeat(fl[:,None,:],3,1)).reshape(-1,3); I=T.reshape(-1); col=np.array([colour(m)[0] for m in p.mats],np.uint8)[np.repeat(C,3)]; g=glass[C]
    Q=np.stack([w[I] for w in P]); lo=Q.min((0,1)); sz=np.maximum(Q.max((0,1))-lo,1e-4); q=np.round((Q-lo)/sz*65535).astype(np.uint16); N8=np.clip(np.round(N*127),-127,127).astype(np.int8)
    key=np.concatenate([q.transpose(1,0,2).reshape(len(I),-1).view(np.uint8).reshape(len(I),-1),N8.view(np.uint8),col],1); _,first,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); inv=inv.reshape(-1)
    o=np.argsort(first); rank=np.empty_like(o); rank[o]=np.arange(len(o)); first=first[o]; tri=rank[inv].reshape(-1,3)
    return dict(q=q[:,first],n=N8[first],c=col[first],o=tri[~g].reshape(-1),g=tri[g].reshape(-1),lo=lo,sz=sz)
def write(path,sx,sy,lv,fr,op,M):
    b=[b"A3D1",struct.pack("<ffiiifff",sx,sy,lv,fr,int(bool(op)),*(op or(0,0,0))),struct.pack("<i",len(M))]; tris=0
    for name,m in M: 
        nv=m["q"].shape[1]; it=np.uint16 if nv<65536 else np.int32; b+=[bytes([len(name)]),name.encode(),struct.pack("<iiii6f",nv,len(m["o"]),len(m["g"]),len(m["q"]),*m["lo"],*m["sz"]),m["q"].astype("<u2").tobytes(),m["n"].tobytes(),m["c"].tobytes(),m["o"].astype(it).tobytes(),m["g"].astype(it).tobytes()]; tris=max(tris,(len(m["o"])+len(m["g"]))//3)
    open(path,"wb").write(b"".join(b)); return tris
def pieces(p):
    """Which separate piece each vertex of a Part belongs to."""
    up=list(range(len(p.v)))
    def top(i):
        while up[i]!=i: up[i]=up[up[i]]; i=up[i]
        return i
    for f in p.f:
        a=top(f[0])
        for i in f[1:]: up[top(i)]=a
    return np.unique([top(i) for i in range(len(up))],return_inverse=True)[1]
def forward(A,B,name=""):
    """A[f], B[f]: the moving parts at the start and just before the end of step f. Pieces that jump back to begin again
    (sparks, bubbles, carts) go on forwards instead, and shrink away and grow back where nothing takes their place."""
    F=len(A); S=np.array([np.array(p.v,float).reshape(-1,3) for p in A]); E=np.array([np.array(p.v,float).reshape(-1,3) for p in B]); c=pieces(A[0]); n=c.max()+1; cnt=np.bincount(c,minlength=n)
    mid=lambda q:np.stack([np.bincount(c,q[:,i],n)/cnt for i in range(3)],1); ms=np.array([mid(q) for q in S]); me=np.array([mid(q) for q in E]); d=me-ms; L=np.linalg.norm(d,axis=2)
    size=np.zeros(n); np.maximum.at(size,c,np.linalg.norm(S[0]-ms[0][c],axis=1)); size=np.maximum(size,[0]*n)
    for f in range(F): z=np.zeros(n); np.maximum.at(z,c,np.linalg.norm(S[f]-ms[f][c],axis=1)); size=np.maximum(size,z)
    usual=np.median(L,0); way=np.median(d,0); back=(L>3.5*usual+.02)&((d*way).sum(2)<0)
    step=E-S
    for f in range(F):
        for k in np.nonzero(back[f])[0]:
            g=next((f-j)%F for j in range(1,F+1) if j==F or not back[(f-j)%F,k]); v=c==k; E[f][v]=S[f][v]+step[g][v]; me[f,k]=ms[f,k]+d[g,k]
    stuck=0
    for f in range(F):
        h=(f+1)%F; gap=np.linalg.norm(ms[h]-me[f],axis=1); go=np.nonzero(gap>.03)[0]
        if not len(go): continue
        stops=np.linalg.norm(me[f][go][:,None]-ms[h][None],axis=2).min(1); starts=np.linalg.norm(ms[h][go][:,None]-me[f][None],axis=2).min(1)   # another piece takes over where this one stops, or came to where this one starts: a turning wheel, a rising puff
        for k,q,w in zip(go,stops,starts):
            v=c==k; ok=size[k]<max(.16,gap[k]*.6)
            if q>=.025:
                if ok: E[f][v]=me[f,k]
                else: stuck+=1
            if w>=.025 and ok: S[h][v]=ms[h,k]
    far=0   # the end against the beginning, whichever piece is where: a wheel whose spokes don't land on each other shows here
    from mathutils.kdtree import KDTree
    t=KDTree(len(S[0])); [t.insert(q,i) for i,q in enumerate(S[0])]; t.balance(); live=lambda q:np.bincount(c,np.linalg.norm(q-np.stack([np.bincount(c,q[:,i],n)/cnt for i in range(3)],1)[c],axis=1),n)/cnt>.004
    u=KDTree(len(S[0])); [u.insert(q,i) for i,q in enumerate(E[F-1])]; u.balance()
    a,b=E[F-1][live(E[F-1])[c]],S[0][live(S[0])[c]]; far=max(np.mean([t.find(q)[2]>.03 for q in a]) if len(a) else 0,np.mean([u.find(q)[2]>.03 for q in b]) if len(b) else 0)
    if far>.03: print("POPS",name,round(float(far),2))
    if stuck: print("JUMPS",name,stuck)
    if not np.abs(np.roll(S,-1,0)-E).max()>.012: return A
    out=[]
    for f in range(F):
        for p,q in((A[f],S[f]),(B[f],E[f])): p.v=[tuple(x) for x in q]; out.append(p)
    return out
def same(ps): return all(len(q.v)==len(ps[0].v) and q.f==ps[0].f and [q.mats[i] for i in q.m]==[ps[0].mats[i] for i in ps[0].m] for q in ps)
def building(R,I,n,out,SEA):
    W,D=I["size"]; N=len(I["ups"])+1; F=8; M=[]; op=None
    for l in range(1,N+1):
        ks=[]
        for f in range(F): k=kit.K(W,D,I["age"],l,f/F,seed=len(n)*7+ord(n[1]),sea=SEA(n)); R[n](k); ks.append(k)
        op=op or ks[0].op; m=mesh([ks[0].p],"view"); m and M.append((f"S{l}",m)); A=[k.a for k in ks]; B=[]
        if A[0].f and same(A):
            for f in range(F): k=kit.K(W,D,I["age"],l,(f+1)/F-1e-4,seed=len(n)*7+ord(n[1]),sea=SEA(n)); R[n](k); B.append(k.a)
            if same(A+B): A=forward(A,B,f"{n} {l}")
            else: print("CHANGES SHAPE",n,l)
        if not A[0].f: continue
        if same(A):
            m=mesh(A,"view"); m and M.append((f"M{l}",m))
        else:
            for f,a in enumerate(A): m=mesh([a],"view"); m and M.append((f"M{l}_{f}",m))
    return write(f"{out}/{n}.bytes",W,D,N,F,op,M)
def main():
    a=sys.argv[sys.argv.index("--")+1:]; out=a[0]; os.makedirs(out,exist_ok=True); INFO=json.load(open(os.path.join(HERE,"buildings.json"))); t0=time.time(); bad=[]; st=[]
    if a[1] in("building","all"):
        import bld_early,bld_mid,bld_late,bld_wild; R={**bld_early.R,**bld_mid.R,**bld_late.R,**bld_wild.R}; INFO.update(bld_wild.INFO); OPEN=("SeaFishPens","SeaKelpFarm","SeaPlanktonLattice","SeaOilRig","SeaTidalGenerator","SeaStiltHuts","SeaPierHouses","SeaFloatingHomes","SeaDome"); SEA=lambda n:"open" if n in OPEN else "shore" if n[:3]=="Sea" or n[:5]=="River" else ""
        sel=a[2] if len(a)>2 else ""; names=[n for n in R if not sel or n in sel.split(",") or (("/" in sel) and list(R).index(n)%int(sel.split("/")[1])==int(sel.split("/")[0]))]
        for n in names:
            try: st.append((building(R,INFO[n],n,out,SEA),n))
            except Exception: bad.append(n); traceback.print_exc()
    if a[1] in("tile","all"):
        import tiles as t; t.EXT=0; AG=list(t.AGE); gates=[n for n in INFO if "Gate" in n and INFO[n]["size"]==[1,1]]
        def go(n,fn): M=[]; [M.append((k,mesh([p],c))) for k,p,c in fn()]; st.append((write(f"{out}/{n}.bytes",1,1,1,1,None,[q for q in M if q[1]]),n))
        for n,s in t.WALLS.items():
            def fn(s=s):
                p=Part("r"); t.run(p,s,0,1); yield "run",p,"up"
                p=Part("j"); t.joint(p,s,[]); yield "joint",p,"up"
            go(n,fn); 
        json.dump({n:dict(joint={0:.2,19:0}.get(s,t.THICK[s]+.07),height=t.PH[s]) for n,s in t.WALLS.items()},open(f"{out}/walls.json","w"))
        def multi(f,N):
            for i in range(N): p=Part("t"); f(p,i); yield f"P{i}",p,"view"
        for n in gates: go(n,lambda:multi(lambda p,i:t.gate(p,AG.index(INFO[n]["age"]),i),4))
        for n,s in t.ROADS.items(): go(n,lambda:multi(lambda p,i:t.road(p,s,i),16))
        go("UtlAqueduct",lambda:multi(t.aqueduct,16)); [go(n,lambda:multi(lambda p,i:t.bridge(p,s,i),9)) for n,s in t.BRIDGES.items()]
    st.sort(); sz=sum(os.path.getsize(f"{out}/{n}.bytes") for _,n in st); print("EXPORT",len(st),"MB",round(sz/1e6,1),"median tris",st[len(st)//2] if st else 0,"top",st[-8:],"s",round(time.time()-t0)); print("BAD",bad)
if __name__=="__main__": main()
