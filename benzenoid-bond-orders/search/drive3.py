import numpy as np,subprocess,sys,time
from scipy.optimize import linprog
from multiprocessing import Pool
K=int(sys.argv[1]);low=sys.argv[2]=='low';T=float(sys.argv[3]);TMAX=float(sys.argv[4]);fn=f"pool_{K}_{sys.argv[2]}_{T}"
g=np.unique(np.concatenate([3*np.cos(np.linspace(0,np.pi,301)),np.linspace(-.5,.5,81),[0]]))
fine=np.unique(np.concatenate([3*np.cos(np.linspace(0,np.pi,6001)),np.linspace(-.5,.5,4001),[0]]))
sg=np.where(g>0,1.,-1.);
if not low: sg=-np.where(g>=0,1.,-1.); sf=-np.where(fine>=0,1.,-1.)
else: sf=np.where(fine>0,1.,-1.)
tgt=T if low else -T
sc=3.0**np.arange(K+1)
V=np.vander(g/3,K+1,increasing=True).T;VF=np.vander(fine/3,K+1,increasing=True)
def solve(line):
    w=line.split();a=np.array(w[2:2+2*(K+1)],float)/2;L=a[::2]/sc;U=a[1::2]/sc
    r=linprog(sg,A_ub=np.vstack([V[1:],-V[1:]]),b_ub=np.concatenate([U[1:],-L[1:]]),A_eq=V[:1],b_eq=[1],bounds=(0,None),method='highs')
    if not r.success: return (9,None)
    y=r.ineqlin.marginals;c=np.concatenate([[r.eqlin.marginals[0]],y[:K]-y[K:]])
    viol=(VF@c-sf).max();c[0]-=max(viol,0)+2e-6
    val=(c*np.where(c>0,L,U)).sum()
    return val-tgt,c/sc-np.eye(K+1)[0]*tgt
fn+='_b';NP=int(sys.argv[5]) if len(sys.argv)>5 else 2
def check(F):
    n=max(1,len(F)//NP+1);ps=[]
    for i in range(0,len(F),n):
        p=subprocess.Popen(['./bb2',str(K),fn,'-1','0','1',fn+f'.h{i//n}'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True)
        ps.append((p,'\n'.join(F[i:i+n])))
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(NP) as ex: o=list(ex.map(lambda q:q[0].communicate(q[1])[0],ps))
    return [l for x in o for l in x.splitlines()]
import random,pickle,os
if __name__=='__main__':
    t0=time.time();open(fn,'a').close();F=['-'];it=0
    if os.path.exists(fn+'.pk'): F=pickle.load(open(fn+'.pk','rb'))
    with Pool(NP) as P:
        while F and time.time()-t0<TMAX:
            it+=1;F_=F;S=check(F);random.shuffle(S);n=len(S);T1,rest=S[:400],[]; extra=[l for l in S[400:] if l[0]=='1']; spl=[l.split()[-1] for l in S[400:] if l[0]=='0']
            R=P.map(solve,T1,chunksize=10);good=[];new=[];bad=[]
            for (v,c),l in zip(R,T1):
                if c is None or v>1e-6 :
                    if c is not None: good.append((v,c))
                    if c is None: new.append(l.split()[-1])  # LP infaisable numeriquement : on subdivise
                elif l[0]=='1': bad.append((v,l))
                else: new.append(l.split()[-1])
            if bad: print('ECHEC',fn,'pire',min(bad)[0],len(bad),min(bad)[1].split()[-1]);break
            # les bons noeuds sont revérifies par la reserve au tour suivant
            good.sort(key=lambda t:-t[0]);keep=good[::max(1,len(good)//40)]
            with open(fn,'a') as f:
                for v,c in keep: f.write(' '.join('%.17g'%x for x in c)+'\n')
            ch=[('' if s=='-' else s)+q for s in new for q in '12']
            leafbad=[s for s in ch if False]
            F=ch+[('' if s=='-' else s)+q for s in spl for q in '12']+[l.split()[-1] for l in extra]+[l.split()[-1] for (v,c),l in zip(R,T1) if c is not None and v>1e-6]
            if it%5==0 or not F: print(it,'non elagues',n,'LP ok',len(good),'/',len(T1),'prof',min((len(s) for s in F),default=0),max((len(s) for s in F),default=0),'reserve',sum(1 for _ in open(fn)),round(time.time()-t0),flush=True)
            pickle.dump(F,open(fn+'.pk','wb'))
    print('PREUVE' if not F else 'NON FINI',fn)
