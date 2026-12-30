"""Relecture, independant de verif.py. Reseau = objet type (memes champs que MINPS du depot Lean), champ calcule par formule.
A, B : note. C : signal pur (ni nourriture ni poison), n=3, m=2. D : n=2, m=1, chaque souche mange (A=1/2 pour la 2e).
Les z valent u^2 quand un exposant 1/2 apparait."""
from fractions import Fraction as F
import itertools, z3, time
class MIN:
    def __init__(s,phen,m,sup):              # phen: liste de listes de phenotypes
        s.phen=phen; s.m=m; s.k={}; s.A={}; s.prod=[]; s.sw=[]; s.poi=[]; s.sup=sup; s.dz=[F(1)]*m
        s.d={i:F(1) for h in phen for i in h}
        s.st={i:a for a,h in enumerate(phen) for i in h}
    def grow(s,i,k,A=None,d=1): assert i not in s.k; s.k[i]=F(k); s.A[i]=A or {}; s.d[i]=F(d)
    def valide(s):                           # regles du modele de l'article
        allp=[i for h in s.phen for i in h]
        assert len(set(allp))==len(allp) and all(s.phen) and set(s.k)==set(allp) and all(v>0 for v in s.k.values())
        assert all(v>0 for v in s.d.values()) and all(v>0 for v in s.dz)
        assert all(s.st[i]==s.st[j] and i!=j and c>0 for i,q,j,c in s.sw) and all(c>0 for *_,c in s.poi+s.prod)
        assert all(a>=0 for A in s.A.values() for a in A.values())
        assert len({(i,p) for i,p,*_ in s.prod})==len(s.prod)   # au plus une production par (i,p)
    def champ(s,y,z,mon,cst=lambda f:f):
        dy={i:-cst(s.d[i])*y[i] for i in y}; dz=[cst(s.sup[p])-cst(s.dz[p])*z[p] for p in range(s.m)]
        for i in y:
            f=cst(s.k[i])*y[i]*mon(s.A[i]); dy[i]=dy[i]+f
            for p,a in s.A[i].items(): dz[p]=dz[p]-cst(F(a))*f
        for i,p,A,c in s.prod:
            f=cst(c)*y[i]*mon(A); dz[p]=dz[p]+f
            for q,a in A.items(): dz[q]=dz[q]-cst(F(a))*f
        for i,q,j,c in s.sw: f=cst(c)*y[i]*z[q]; dy[i]=dy[i]-f; dy[j]=dy[j]+f; dz[q]=dz[q]-f
        for i,x,c in s.poi: f=cst(c)*y[i]*z[x]; dy[i]=dy[i]-f; dz[x]=dz[x]-f
        return dy,dz
def exAB(n,v,k=None):
    N=MIN([[f's{i}'] for i in range(1,n)]+[['a','b'] if v=='B' else ['a']],n-1,[F(1)]*(n-1))
    for i in range(1,n):
        N.grow(f's{i}',1,{i-1:1})
        if i<n-1: N.prod.append((f's{i}',i,{},F(1)))
    N.grow('a',n if k is None else k)
    for j in range(n-1):
        N.prod.append(('a',j,{},F(2 if j==0 else 1)))
        N.sw.append(('a',j,'b',F(1))) if v=='B' else N.poi.append(('a',j,F(1)))
    if v=='B': N.grow('b',F(1,2))
    return N
def exC():
    N=MIN([['a','b'],['e'],['c','d']],2,[F(1)]*2)   # p0 = signal seul ; p1 = nourriture (souche e) et signal
    N.grow('a',1,d=2); N.grow('b',F(3,2)); N.sw+=[('a',0,'b',F(1)),('b',1,'a',F(1))]; N.prod.append(('b',1,{},F(2)))
    N.grow('e',1,{1:1})
    N.grow('c',2); N.grow('d',F(1,2)); N.sw.append(('c',0,'d',F(1))); N.prod.append(('c',0,{},F(2)))
    return N
def exD():
    N=MIN([['s'],['t']],1,[F(1)]); N.grow('s',1,{0:1}); N.grow('t',3,{0:F(1,2)}); N.poi.append(('t',0,F(2))); N.prod.append(('t',0,{},F(5)))
    return N
def z3test(N,pres,mode='nd',tmo=20000):
    N.valide(); y={i:z3.Real('y'+i) for i in N.d}; u=[z3.Real(f'u{p}') for p in range(N.m)]
    half=any(F(a).denominator==2 for A in N.A.values() for a in A.values()); z=[x*x for x in u] if half else u
    def mon(A):
        r=z3.RealVal(1)
        for p,a in A.items():
            for _ in range(int(F(a)*(2 if half else 1))): r=r*u[p]
        return r
    dy,dz=N.champ(y,z,mon,lambda f:z3.Q(F(f).numerator,F(f).denominator)); S=z3.Solver(); S.set('timeout',tmo)
    S.add([x>=0 for x in list(y.values())+u]); S.add([v==0 if mode=='eq' else v>=0 for v in dy.values()]); S.add([v>=0 if mode=='nd+' else v==0 for v in dz])
    for a,h in enumerate(N.phen): S.add(sum(y[i] for i in h)>0 if a in pres else z3.And([y[i]==0 for i in h]))
    return str(S.check())
def bilan(nom,N,mode='nd'):
    t=time.time(); n=len(N.phen); mix=[p for r in range(1,n) for p in itertools.combinations(range(n),r)]
    from collections import Counter
    print(nom,mode,': complet',z3test(N,range(n),mode),'; mixtes',dict(Counter(z3test(N,p,mode) for p in mix)),f'({time.time()-t:.1f} s)',flush=True)
if __name__=='__main__':
    for v in 'AB':
        for n in range(2,41):
            N=exAB(n,v); N.valide(); y={i:F(1) for i in N.d}
            if v=='B': y['b']=F(2*(n-1))
            dy,dz=N.champ(y,[F(1)]*(n-1),lambda A:F(1)); assert not any(dy.values()) and not any(dz)
        print(v,'etat complet exact, n=2..40 OK')
        for n in (2,3,4,5): bilan(f'{v} n={n}',exAB(n,v))
        for n in (2,3): bilan(f'{v} n={n}',exAB(n,v),'eq'); bilan(f'{v} n={n} (zdot>=0)',exAB(n,v),'nd+')
        for n in (2,3,4): bilan(f'{v} n={n} k=n+.01',exAB(n,v,F(n)+F(1,100))); bilan(f'{v} n={n} k=n-.01',exAB(n,v,F(n)-F(1,100)))
        for n in range(2,41):   # etat mixte explicite pour k>n : souche n seule
            e=F(1,100); N=exAB(n,v,n+e); h=e/(1-e); y={i:F(0) for i in N.d}; y['a']=h
            z=[1+h/(1+h)]+[F(1)]*(n-2)
            if v=='B': y['b']=2*h*sum(z)
            dy,dz=N.champ(y,z,lambda A:F(1) if not A else z[list(A)[0]]); assert all(x>=0 for x in dy.values()) and not any(dz)
        print(v,'k=n+.01 : souche n seule non declinante, n=2..40 OK (etat explicite)')
    bilan('C',exC()); bilan('C',exC(),'eq'); bilan('D',exD()); bilan('D',exD(),'eq')
