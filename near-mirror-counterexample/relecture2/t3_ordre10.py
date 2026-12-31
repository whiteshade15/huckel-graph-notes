# Partie D : construction directe depuis le reseau triangulaire (L = k*rac(3)), sans supposer l'existence d'une cage.
# On batit P (demi-sphere nord), son image miroir, les 5 quadrilateres et les 32 choix de signes ; on teste degres, IPR, ordre 10, symetries.
import sys; sys.dont_write_bytecode=True
from cartes import *
import cmath, itertools
from math import pi,sqrt
w=cmath.exp(1j*pi/3); u=cmath.exp(1j*pi/6); cr=lambda a,b:(a.conjugate()*b).imag; e=1e-7
def base(k):
    L=k*sqrt(3); z=1j+L*w*w; nx=u+L*w; e0=u+cmath.exp(-1j*pi/6)/2
    key=lambda p:(round(p.real*1000),round(p.imag*1000))
    # points du secteur [NO_0, NO_1[ vus de N=z, dans la region etoilee
    pts=[]; M=6*k+8
    for a in range(-M,M+1):
        for b in range(-M,M+1):
            p=a*u+b*1j
            if abs(p-z)<e: continue
            if cr(0-z,p-z)>-e and cr(p-z,nx-z)>e and (cr(u-z,p-z)<-e and cr(u,p)>-e or cr(u-z,p-z)>-e and cr(w,p-e0)>-e): pts.append(p)
    P={key(p):i for i,p in enumerate(pts)}; nom={'N':0}
    for s in range(5):
        for i in range(len(pts)): nom[(s,i)]=len(nom)
    def loc(s,p):
        if abs(p-z)<e: return 'N'
        while cr(0-z,p-z)<-e or cr(p-z,nx-z)<=e:
            if cr(p-z,nx-z)<=e and cr(0-z,p-z)>-e: p=z+(p-z)/w; s+=1
            else: p=z+(p-z)*w; s-=1
        q=P.get(key(p)); return None if q is None else (s%5,q)
    sur=lambda p: cr(u-z,p-z)>-e and abs(cr(w,p-e0))<e     # sur E
    pres=lambda p: cr(u-z,p-z)>-e and abs(cr(w,p-e0)-.5)<e or abs(p)<e
    adj={}
    TR=set()
    dirs=[u*w**j for j in range(6)]
    for s in range(5):
        for i,p in enumerate(pts):
            for j in range(6):
                q,r=loc(s,p+dirs[j]),loc(s,p+dirs[(j+1)%6])
                if q and r: TR.add(frozenset((q,r,(s,i))))
    E=[(s,i) for s in range(5) for i,p in enumerate(pts) if sur(p)]
    mu=lambda x: x if x in E else ('S',x)
    T=[tuple(t) for t in TR]+[tuple(mu(x) for x in t) for t in TR]
    # triangles a cheval sur E : sommet v sur E, base a--mu(a) a distance 1/2 de E
    for s in range(5):
        for i,p in enumerate(pts):
            if (s,i) in E:
                for d in dirs:
                    q=loc(s,p+d)
                    if q and abs(cr(w,d)-.5)<e: T.append(((s,i),q,('S',q)))
    NO=[loc(s,0j) for s in range(5)]; NE=[loc(s,u) for s in range(5)]
    return T,NO,NE,len(E)
def cage(k,sg,b):
    T,NO,NE,_=b; T=list(T)
    for s in range(5):
        a,c,d,f=NO[s],NE[s],('S',NE[s]),('S',NO[s])
        T+= [(a,c,d),(a,d,f)] if sg[s] else [(a,c,f),(c,d,f)]
    V={}
    for x in T:
        for v in x: V.setdefault(v,len(V))
    return rot_from_triangles([tuple(V[v] for v in x) for x in T])
for k in range(1,int(sys.argv[1])+1):
    b=base(k); vus={}
    for sg in itertools.product((0,1),repeat=5):
        R=cage(k,sg,b); n=2*len(R)-4; assert n==30*(k+1)**2-10,n
        assert 5<=min(map(len,R)) and max(map(len,R))<=6 or len(set(sg))==1
        if len(set(sg))==1: continue
        a,o=analyse(R); assert a>1
        o10=sorted({(x['M'],x['r'],x['connexe'],x['disjointes'],x['ordre'],x['sens']) for _,x in o if x['ordre']>2})
        vus.setdefault((sum(sg),isole(R),a,tuple(o10)),[]).append(sg)
    print('k',k,'n',n,'signes constants exclus ; toujours |Aut|>1')
    for q,l in sorted(vus.items()): print('   nb de +',q[0],'IPR',q[1],'|Aut|',q[2],'ordres>2',q[3],'choix',len(l))
