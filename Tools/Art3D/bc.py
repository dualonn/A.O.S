"""Picture compression the graphics card reads directly: BC7 (colour with alpha, 1 byte a pixel) and BC4 (one channel, half a byte).
BC7 uses only mode 6: one line of 16 shades through each 4x4 block, which suits smooth renders."""
import numpy as np
W=np.array([0,4,9,13,17,21,26,30,34,38,43,47,51,55,60,64],np.int32)
def blocks(a):
    h,w=a.shape[:2]; c=a.shape[2] if a.ndim==3 else 1; return a.reshape(h//4,4,w//4,4,c).transpose(0,2,1,3,4).reshape(-1,16,c)
def quant(e):
    """8-bit ends to 7 bits each and a shared lowest bit, whichever lowest bit fits better."""
    best=None
    for p in(0,1):
        q=np.clip(np.rint((e-p)/2),0,127).astype(np.int32); v=q*2+p; err=((v-e)**2).sum(1)
        if best is None: best=[q,v,np.zeros(len(e),np.int32),err]
        else: m=err<best[3]; best[0][m]=q[m]; best[1][m]=v[m]; best[2][m]=1
    return best[:3]
def indices(b,v0,v1):
    pal=(v0[:,None]*(64-W[None,:,None])+v1[:,None]*W[None,:,None]+32)>>6; d=((b[:,:,None,:].astype(np.int32)-pal[:,None])**2).sum(3); i=d.argmin(2); return i,np.take_along_axis(d,i[...,None],2).sum((1,2))
def bc7(img):
    out=[]; B=blocks(img)
    for k in range(0,len(B),16384): out.append(_bc7(B[k:k+16384]))
    return b"".join(out)
def _bc7(b):
    n=len(b); f=b.astype(np.float32); mean=f.mean(1); d=f-mean[:,None]; cov=np.einsum("nij,nik->njk",d,d); ax=cov[np.arange(n),cov.diagonal(0,1,2).argmax(1)]+1e-6
    for _ in range(6): ax=np.einsum("njk,nk->nj",cov,ax)+1e-9; ax/=np.linalg.norm(ax,axis=1,keepdims=True)+1e-12
    t=np.einsum("nij,nj->ni",d,ax); lo,hi=(np.clip(mean+ax*g(t,1)[:,None],0,255) for g in(np.min,np.max)); q0,v0,p0=quant(lo); q1,v1,p1=quant(hi); idx,err=indices(b,v0,v1)
    for _ in range(2):   # better ends for the shades chosen (least squares)
        w=W[idx]/64; a,c,e=((1-w)**2).sum(1),(w*(1-w)).sum(1),(w**2).sum(1); det=a*e-c*c; ok=det>1e-4; det[~ok]=1; x=np.einsum("ni,nij->nj",1-w,f); y=np.einsum("ni,nij->nj",w,f)
        r0,r1=quant(np.clip((x*e[:,None]-y*c[:,None])/det[:,None],0,255)),quant(np.clip((y*a[:,None]-x*c[:,None])/det[:,None],0,255)); j,er=indices(b,r0[1],r1[1]); m=ok&(er<err)
        for old,new in((q0,r0[0]),(p0,r0[2]),(q1,r1[0]),(p1,r1[2]),(idx,j),(err,er)): old[m]=new[m]
    s=idx[:,0]>7; q0[s],q1[s]=q1[s].copy(),q0[s].copy(); p0[s],p1[s]=p1[s].copy(),p0[s].copy(); idx[s]=15-idx[s]; lo=np.full(n,64,np.uint64); hi=np.zeros(n,np.uint64); at=7
    def put(v,bits):
        nonlocal at,lo,hi; v=v.astype(np.uint64)
        if at<64: lo|=v<<np.uint64(at); hi|=(v>>np.uint64(64-at)) if at+bits>64 else np.uint64(0)
        else: hi|=v<<np.uint64(at-64)
        at+=bits
    for c in range(4): put(q0[:,c],7); put(q1[:,c],7)
    put(p0,1); put(p1,1)
    for i in range(16): put(idx[:,i],4 if i else 3)
    return np.stack([lo,hi],1).tobytes()
def bc4(img,use):
    """`use`: which pixels matter; the rest don't stretch their block's range."""
    b=blocks(img)[...,0].astype(np.int32); u=blocks(use)[...,0]>0; hi=np.where(u,b,-1).max(1); lo=np.where(u,b,999).min(1); none=hi<0; hi[none]=lo[none]=128; same=hi==lo
    pal=np.stack([hi,lo]+[((7-k)*hi+k*lo)//7 for k in range(1,7)],1); i=np.abs(b[:,:,None]-pal[:,None]).argmin(2); i[same]=0; v=(hi|lo<<8).astype(np.uint64)
    for k in range(16): v|=i[:,k].astype(np.uint64)<<np.uint64(16+3*k)
    return v.tobytes()
def half(a): a=a.astype(np.float32); return np.rint((a[::2,::2]+a[1::2,::2]+a[::2,1::2]+a[1::2,1::2])/4).astype(np.uint8)
