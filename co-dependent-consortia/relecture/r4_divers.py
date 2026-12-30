"""(a) lemme K et formule de la trace, K reductible compris ; (b) suspects de r2 repris le long du chemin de preuve ; (c) variante zdot>=0 pour C, D."""
import numpy as np, glob, pickle, sys
g=np.random.default_rng(5); up=-9; tr=0; nr=0; conv=-9
def expm(A):
    s=max(0,int(np.ceil(np.log2(np.abs(A).sum(0).max()+1e-9)))+4); B=A/2**s; X=np.eye(len(A)); t=X
    for k in range(1,20): t=t@B/k; X=X+t
    for _ in range(s): X=X@X
    return X
L=lambda M: np.linalg.eigvals(M).real.max()
for it in range(40000):
    h=int(g.integers(2,7)); K=g.exponential(size=(h,h))*(g.random((h,h))<g.choice([.1,.2,.4,.8])); np.fill_diagonal(K,0); K-=np.diag(K.sum(0))
    red=np.any(np.linalg.matrix_power(np.eye(h)+(K>0),h)==0); nr+=red
    d1,d2=[np.diag(np.round(g.normal(size=h)*2,1 if it%2 else 6)) for _ in 'ab']
    up=max(up,np.diff([L(d1+t*K) for t in (0,.1,.3,1,2,5,20)]).max()); conv=max(conv,L((d1+d2)/2+K)-(L(d1+K)+L(d2+K))/2)
    if it<3000: M=d1+K; l=L(M); tr=max(tr,abs(np.log(np.trace(expm(200*(M-l*np.eye(h)))))/200))
print(f'lemme K : 40000 tirages dont {nr} reductibles ; hausse max {up:.1e} ; defaut de convexite max {conv:.1e} ; ecart trace (t=200) max {tr:.1e} (attendu <= log 6/200 = {np.log(6)/200:.1e})')
from r1_exemples import *
for nom,N in (('C',exC()),('D',exD())): bilan(nom+' (zdot>=0)',N,'nd+')
src=open('r2_hasard.py').read()
for f in sorted(glob.glob('sus*_[1-4].pkl')):
    sys.argv=['r2',f.split('sus')[1][0],'0','0']; exec(src); ok=no=0
    for nom,S,D,z0 in pickle.load(open(f,'rb')):
        F=[any(s['A'][:,p].any() for s in S) for p in range(m)]; R=np.array([any(s['x'][:,p].any() or s['q'][:,:,p].any() for s in S) for p in range(m)]); Q=[any(s['q'][:,:,p].any() for s in S) for p in range(m)]
        d=[np.eye(m)[p] for p in range(m) if not R[p]]+[-np.eye(m)[p] for p in range(m) if not F[p] and not Q[p]]+([-z0*R] if R.any() and not (np.array(F)&R).any() else [])+([z0] if min(s['A'].sum(1).min() for s in S)>=1 else [])
        r=all(mixte(S,z0,D,z0+np.array([[1e-2],[1e-3],[1e-4],[1e-5],[1e-6],[1e-7]])*x).any() for x in d) and len(d)>0; ok+=r; no+=not r
    print(f.split('/')[-1],'suspects elimines',ok,'; resistent',no)
