# decroissance du nombre de changements de signe de k3 le long du flot
import numpy as np
rng=np.random.default_rng(7)
def cnt(l,la):
    n=len(l);g=[]
    z=np.array([-14,-9,-6,-4.5,-3.5,-2.7,-2,-1.5,-1,-.6,-.3,0,.3,.6,1,1.5,2,2.7,3.5,4.5,6,9,14])
    z=np.concatenate([z+k*.05 for k in range(3)])
    for i in range(n):
        for j in range(i):
            d=l[i]-l[j];g.append((la[j]-la[i])/d+z/d)
    g=np.sort(np.concatenate(g))
    e=np.outer(g,l)+la;im=e.argmax(1);p=np.exp(e-e.max(1)[:,None]);p/=p.sum(1)[:,None]
    d=l[None,:]-l[im][:,None]
    M=[(p*d**k).sum(1) for k in range(4)]
    k3=M[3]-3*M[1]*M[2]+2*M[1]**3;sc=(p*abs(d)**3).sum(1)
    ok=(sc>1e-280)&(abs(k3)>1e-9*sc);s=np.sign(k3[ok]);return int((s[1:]!=s[:-1]).sum())
tot=bad=0;drops={};runs=0;exact_odd=0;init={}
import time;t0=time.time()
while time.time()-t0<50:
    n=int(rng.integers(2,8));ty=rng.integers(3)
    if ty==0:l=np.arange(n+1.)
    elif ty==1:l=np.concatenate([[0],np.cumsum(np.exp(-rng.uniform(0,6)*rng.random(n)))])
    else:l=np.concatenate([[0],np.cumsum(rng.random(n)+.01)])
    l=l*n/l[-1]
    a=rng.normal(size=n+1)*np.exp(rng.uniform(-1,4))
    S=np.exp(rng.uniform(0,5));ss=np.sort(np.concatenate([np.linspace(-S,S,40)]))
    c=[cnt(l,a+l*l*s) for s in ss]
    big=cnt(l,a-l*l*2e4*max(1,1/np.diff(l).min()**2)) if np.diff(l).min()>.05 else None
    if big is not None: init[big-(2*n-1)]=init.get(big-(2*n-1),0)+1
    runs+=1
    for x,y in zip(c,c[1:]):
        tot+=1;drops[x-y]=drops.get(x-y,0)+1
        if y>x: bad+=1; print("INCR",n,l.tolist(),a.tolist(),x,y) if bad<4 else None
print("runs",runs,"steps",tot,"increases",bad,"drops",drops,"etat initial (compte-(2n-1))",init)
