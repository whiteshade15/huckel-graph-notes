"""Controle exact (graine 1). S = somme de rapports Q_j/P_j, P_j a coefficients entiers > 0, x = e^t.
Compte les racines distinctes x > 0 (Sturm, sympy) des numerateurs de S', S'', S''' et de (S' + A x + B/x)'
(ce dernier avec signaux f_ji = c_j i). Bornes : N-1, 2N-1, 3N-1, 2N+1, N = somme des n_j."""
import random, sympy as sp
from collections import Counter
x=sp.symbols('x'); random.seed(1)
P_=lambda c:sp.Poly(c[::-1],x,domain='ZZ')
X=P_([0,1]); th=lambda p:X*p.diff(x)
def poids(n,s): # 2^(-s i^2) bruite, remis en entiers
    e=[-s*i*i+random.randint(0,3*n*s)+random.randint(-2,2) for i in range(n+1)]; m=min(e)
    return [random.randint(1,9)*2**(v-m) for v in e]
def nb(p):
    if p.is_zero: return 0
    while p.eval(0)==0: p=p.quo(X)
    return p.count_roots(0,None)
def cas(ns,buf):
    N=sum(ns); D=P_([1]); Q=P_([0])
    for n in ns:
        s=random.choice([0,1,2,3]); a=poids(n,s)
        sh=random.choice([0,0,2,5,9]); a=[c*2**(sh*i) for i,c in enumerate(a)]
        c=random.randint(1,30)
        f=[c*i for i in range(n+1)] if buf else [random.randint(-50,50) for _ in a]
        p=P_(a); q=P_([u*v for u,v in zip(f,a)]); Q=Q*p+q*D; D=D*p
    dD=th(D); R1=th(Q)*D-Q*dD
    if buf:
        k=random.choice([1,8,64,4096,2**20]); A,B=random.randint(1,9),random.randint(1,9)
        # k (x R1) + (A x^2+B) D^2  sur  x D^2 ; derivee
        num=(X*R1)*P_([k])+P_([B,0,A])*D*D
        return nb(th(num)*D-num*(D+dD*P_([2]))),2*N+1
    R2=th(R1)*D-R1*dD*P_([2]); R3=th(R2)*D-R2*dD*P_([3])
    return (nb(R1),N-1),(nb(R2),2*N-1),(nb(R3),3*N-1)
for ns in [(2,),(3,),(4,),(5,),(1,1),(1,2),(2,2),(1,1,2),(2,3)]:
    N=sum(ns); t=100 if N<5 else 40; m=[0,0,0]; w=0
    for _ in range(t):
        for i,(u,b) in enumerate(cas(ns,False)):
            assert u<=b,(ns,i,u,b); m[i]=max(m[i],u)
        u,b=cas(ns,True); assert u<=b,(ns,'eau',u,b); w=max(w,u)
    print(ns,'essais',t,"| max S',S'',S''' :",m,'bornes',[N-1,2*N-1,3*N-1],'| avec eau :',w,'borne',2*N+1,flush=True)
print('OK')
