# X_S<0 : existe-t-il des etats STABLES, voire uniques, avec tous les s_j=1 ?
import numpy as np, itertools, time
from outils import *
from scipy.integrate import solve_ivp
rg=np.random.default_rng(3)
def stab(a,b,F,B,th):
    J=(b-a).T@((a*F[:,None]-b*B[:,None])/th[None,:]); ev=np.linalg.eigvals(J); i=np.argmin(abs(ev)); ev=np.delete(ev,i); return ev.real.max()/abs(ev).max()
def test(nom,a,b,N=60000):
    a=np.array(a,float); b=np.array(b,float); sg=sigma(a,b); m,n=a.shape; Sm=np.ones((1,n)); best=None; ni=ns=0
    for _ in range(N):
        th=np.exp(rg.uniform(-6,0,n)); be=np.exp(rg.uniform(-6,3,m)); th/=th.sum()
        X,XS,cd=controle(a,b,sg,Sm,th,be)
        if XS[0]<-.05 and cd<1e8:
            e=stab(a,b,sg*(1+be),sg*be,th)
            if e<-1e-6:
                ns+=1
                if best is None or XS[0]<best[0]: best=(XS[0],X,th,be,e)
            else: ni+=1
    print(nom,"| X_S<0 instables",ni,"stables",ns,"| meilleur",best and [np.round(best[0],3),np.round(best[1],3),np.round(best[2],5),np.round(best[3],4)]); return best
b1=test('CO+O2',[[1,0,0],[2,0,0],[0,1,1]],[[0,1,0],[0,0,2],[2,0,0]],20000)
# tirage de mecanismes a 3 especes, ordre <=3, s=1
comp={w:[c for c in itertools.product(range(4),repeat=3) if sum(c)==w] for w in(1,2,3)}
t0=time.time(); trouv=0
while time.time()-t0<45 and trouv<6:
    a=[];b=[]
    for i in range(3):
        w=comp[int(rg.integers(1,4))]; i1,i2=rg.choice(len(w),2,replace=False); a.append(w[i1]); b.append(w[i2])
    a=np.array(a,float);b=np.array(b,float); sg=sigma(a,b)
    if sg is None or (sg<=0).any(): continue
    Sm=np.ones((1,3))
    for _ in range(150):
        th=np.exp(rg.uniform(-5,0,3)); th/=th.sum(); be=np.exp(rg.uniform(-5,2,3)); X,XS,cd=controle(a,b,sg,Sm,th,be)
        if XS[0]<-.05 and cd<1e6 and stab(a,b,sg*(1+be),sg*be,th)<-1e-4:
            lf,lb=etat(a,b,sg,th,be); S=Sm@th; ss=[]
            for _ in range(300):
                try: v,rh,g=newton(a,b,sg,Sm,S,lf,lb,np.log(rg.dirichlet(np.ones(3)*.3)+1e-9),rg.normal(0,4),it=150)
                except Exception: continue
                if g<1e-9 and not any(abs(rh-x)<1e-5 for x in ss): ss.append(rh)
            r2=[newton(a,b,sg,Sm,S*f,lf,lb,np.log(th),0.)[1] for f in(.99,1.01)]
            print("STABLE a=",a.astype(int).tolist(),"b=",b.astype(int).tolist(),"sigma",sg,"X",X.round(3),"X_S",XS.round(3),"theta",th.round(4),"beta",be.round(4),"etats stationnaires trouves",len(ss),"| ln r(.99S), ln r(1.01S) =",np.round(r2,5)); trouv+=1; break
