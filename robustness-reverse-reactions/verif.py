"""Controle de note.md. Partie 1 : reseau R(m,k), deficience, equations completes, fenetre, exposant m/k.
Partie 2 : question (1), etats stables loin de a* dans le reseau du theoreme 4.3 d'arXiv 2612.01996."""
import sympy as sp
from mpmath import mp, mpf, findroot, matrix, eig
mp.dps=50
def reseau(m,k):
    M=m+k; sp_=['A','B']+[f'Y{j}' for j in range(1,m+1)]+[f'C{j}' for j in range(1,M+1)]
    ix={s:i for i,s in enumerate(sp_)}
    def c(*l):
        v=[0]*len(sp_)
        for s in l: v[ix[s]]+=1
        return tuple(v)
    R=[(c('B'),c('A'),'irr'),(c('A','B'),c('B','B'),'irr')]
    R+=[(c('Y1',f'Y{j-1}'),c(f'Y{j}'),'rev') for j in range(2,m+1)]
    R+=[(c('Y1','B' if j==1 else f'C{j-1}'),c(f'C{j}'),'rev') for j in range(1,M+1)]
    return sp_,R
def deficience(R):
    cx=sorted({y for r in R for y in r[:2]}); par={y:y for y in cx}
    def f(y):
        while par[y]!=y: y=par[y]
        return y
    for r in R: par[f(r[0])]=f(r[1])
    l=len({f(y) for y in cx}); rg=sp.Matrix([[b-a for a,b in zip(*r[:2])] for r in R]).rank()
    e=sp.Matrix([[b-a for a,b in zip(*r[:2])] for r in R]+[[1]+[0]*(len(cx[0])-1)]).rank()
    return len(cx)-l-rg, max(sum(y) for y in cx), e>rg
def etat(m,k,eps,lam):
    M=m+k
    def b_de(y):  # T = a(b)+b S(y), croissant en b : bissection
        S=sum(y**j for j in range(M+1)); lo,hi=mpf(10)**-60,lam
        for _ in range(150):
            b=mp.sqrt(lo*hi)
            if b*(1+eps*b)/(eps+b)+b*S<lam: lo=b
            else: hi=b
        return mp.sqrt(lo*hi)
    lo,hi=mpf(10)**-3,(M+1)*lam
    for _ in range(150):
        y=mp.sqrt(lo*hi); b=b_de(y)
        if sum(j*y**j for j in range(1,m+1))+b*sum(j*y**j for j in range(1,M+1))<(M+1)*lam: lo=y
        else: hi=y
    b=b_de(y); return b*(1+eps*b)/(eps+b),b,y
def residu(m,k,eps,a,b,y):
    M=m+k; _,R=reseau(m,k); x=[a,b]+[y**j for j in range(1,m+1)]+[b*y**j for j in range(1,M+1)]
    d=[mpf(0)]*len(x); g=[mpf(0)]*len(x)
    mon=lambda c:mp.fprod(v**e for v,e in zip(x,c))
    for u,v,t in R:
        p,q=mon(u),(eps if t=='irr' else 1)*mon(v)
        for i in range(len(x)): d[i]+=(p-q)*(v[i]-u[i]); g[i]+=(p+q)*abs(v[i]-u[i])
    return max(abs(v)/h for v,h in zip(d,g))
delta=mpf(1)/10
for m,k in [(1,1),(1,2),(1,3),(2,1),(2,3),(3,2),(3,1)]:
    print('m,k =',m,k,'(deficience, molecularite max, ACR non triviale) :',deficience(reseau(m,k)[1]))
    L=[]
    for e in (6,12,18):
        eps=mpf(10)**-e; K=mpf(m)**(mpf(m+k)/k)*(delta/(1-delta))**(mpf(m)/k); th=K*eps**(-mpf(m)/k)
        lo,hi=th/9,th*9
        for _ in range(30):
            mid=mp.sqrt(lo*hi)
            if etat(m,k,eps,mid)[0]>=1-delta: lo=mid
            else: hi=mid
        L.append(lo); a,b,y=etat(m,k,eps,lo)
        print('   eps=1e-%d  fenetre/(K eps^(-m/k)) = %s   residu relatif %s'%(e,mp.nstr(lo/th,8),mp.nstr(residu(m,k,eps,a,b,y),2)))
    print('   exposant mesure',mp.nstr(mp.log(L[2]/L[1])/mp.log(mpf(10)**6),8),'attendu',mp.nstr(mpf(m)/k,8))
print('--- question (1)')
a,b,c,ep=sp.symbols('a b c e'); f=b**2*c*(1-a)+ep*(b**4-a*c**2); g=b-a**2
D=lambda h,v:sum(sp.diff(h,s)*w for s,w in zip((a,b,c),v)); v,w=(1,-2,1),(2,-1,0)
J=sp.Matrix([[D(f,v),D(f,w)],[D(g,v),D(g,w)]]); Tt=sp.symbols('T')
F=sp.expand(f.subs({b:a**2}).subs(c,(Tt-a-2*a**2)/3)); 
print('F\'=det/3 :',sp.simplify(sp.diff(F,a)-(J.det()/3).subs({b:a**2}).subs(c,(Tt-a-2*a**2)/3))==0)
for T in (4,10):
  for e in (3,6,12):
    p=sp.Poly(F.subs({Tt:T,ep:sp.Rational(1,10**e)})/a,a); 
    for r in sp.real_roots(p):
        ra=sp.N(r,40); rc=(T-ra-2*ra**2)/3
        if ra>0 and rc>0:
            Jn=J.subs({a:ra,b:ra**2,c:rc,ep:sp.Rational(1,10**e)}); print('T=%d eps=1e-%d a=%s trace=%s det=%s'%(T,e,sp.N(ra,8),sp.N(Jn.trace(),5),sp.N(Jn.det(),5)))
