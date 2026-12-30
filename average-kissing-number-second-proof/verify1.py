#!/usr/bin/env python3
"""Program 1: exact check (standard library) of every numerical fact used in the proof.
Numbers: a+b*sqrt5 (Fractions). alpha^2 = 5+2 sqrt5; vectors b=(.., alpha) and m=(alpha .., ..) are handled by
their inner products, which are functions of t=u.v only."""
from fractions import Fraction as F
import itertools
class Q:
    def __init__(s,a,b=0):s.a=F(a);s.b=F(b)
    def __add__(s,o):o=q(o);return Q(s.a+o.a,s.b+o.b)
    __radd__=__add__
    def __neg__(s):return Q(-s.a,-s.b)
    def __sub__(s,o):return s+(-q(o))
    def __rsub__(s,o):return q(o)-s
    def __mul__(s,o):o=q(o);return Q(s.a*o.a+5*s.b*o.b,s.a*o.b+s.b*o.a)
    __rmul__=__mul__
    def sgn(s):
        x,y=s.a,s.b
        if x>=0 and y>=0:return int(x>0 or y>0)
        if x<=0 and y<=0:return -1
        d=x*x-5*y*y;return (1 if d>0 else -1)*(1 if x>0 else -1)
    def __le__(s,o):return (s-o).sgn()<=0
    def __eq__(s,o):return (s-q(o)).sgn()==0
    def __hash__(s):return hash((s.a,s.b))
    def __float__(s):return float(s.a)+float(s.b)*5**.5
def q(x):return x if isinstance(x,Q) else Q(x)
h=F(1,2);tau=Q(h,h);ti=tau-1;al2=Q(5,2);assert al2==3+4*tau and tau*tau==tau+1
V=[]
for i in range(4):
    for s in (1,-1):v=[Q(0)]*4;v[i]=Q(s);V.append(tuple(v))
V+=[tuple(Q(F(x,2)) for x in s) for s in itertools.product((1,-1),repeat=4)]
T=list(V);par=lambda p:sum(p[i]>p[j] for i in range(4) for j in range(i))%2
for p in itertools.permutations(range(4)):
    if par(p):continue
    for s in itertools.product((1,-1),repeat=3):
        b=[tau*F(s[0],2),Q(F(s[1],2)),ti*F(s[2],2),Q(0)];V.append(tuple(b[p[i]] for i in range(4)))
assert len(set(V))==120 and len(T)==24
dot=lambda u,v:sum((x*y for x,y in zip(u,v)),Q(0))
U=[u for u in V if u not in set(T)];assert len(U)==96
bb=lambda t:4*tau*tau*t-al2              # <b(u),b(u')>
bm=lambda t:2*t-tau                      # <b(u),m_v>/alpha
mm=lambda t:(2+tau)*t-tau*tau            # <m_v,m_w>;   (alpha/tau)^2=2+tau
assert (2+tau)*tau*tau==al2 and mm(Q(1))==1 and bb(Q(1))==1
k=2-tau;K2=al2*k*k                       # <b(v),m_v>=alpha k = kappa
# z0(v)=b(v)-kappa m_v :
z0m=lambda t:bm(t)-k*mm(t)               # <z0(v),m_w>/alpha
z0b=lambda t:bb(t)-al2*k*bm(t)           # <z0(v),b(u)>
z0z=lambda t:bb(t)-2*al2*k*bm(t)+K2*mm(t)# <z0(v),z0(w)>
cos36=tau*h
TT={dot(v,w) for v in T for w in T if v!=w}
# (1) mirrors
assert all(mm(t)==-cos36 if t==h else mm(t)<=-1 for t in TT)
assert all(sum(dot(v,w)==h for w in T)==8 for v in T)
# (2) balls of the atom: in the chamber, disjoint, contacts
ad=lambda u,v:dot(u,v)==tau*h
for u in U:
    assert all(bm(dot(u,v))<=0 for v in T) and sum(bm(dot(u,v))==0 for v in T)==3
for v in T:
    f=[u for u in U if ad(u,v)];assert len(f)==12 and all(bm(dot(u,v))==0 for u in f)
    assert sum(ad(x,y) for x,y in itertools.combinations(f,2))==30
for v,w in itertools.combinations(T,2):
    c=[u for u in U if ad(u,v) and ad(u,w)]
    if dot(v,w)==h:assert len(c)==3 and all(ad(x,y) for x,y in itertools.combinations(c,2))
assert sum(ad(x,y) for x,y in itertools.combinations(U,2))==432
for x,y in itertools.combinations(V,2):
    t=bb(dot(x,y));assert t<=-1 and (t==-1)==ad(x,y)
for u in U:                               # stabiliser of a ball: three mirrors, pairwise at angle pi/5
    n=[v for v in T if ad(u,v)];assert len(n)==3 and all(dot(v,w)==h for v,w in itertools.combinations(n,2))
for x,y in itertools.combinations(U,2):   # stabiliser of a contact: at most two mirrors
    if ad(x,y):assert sum(ad(x,v) and ad(y,v) for v in T)<=2
# (2b) same wall: heights of the four steps u,w,u,w starting at z0(w), v.w=1/2
d=-z0m(h);c1=2*d;c2=2*(c1*cos36)
c3=-2*(-d+c1-c2*cos36);c4=-2*(-1*(c1*cos36)+c2-c3*cos36)
assert c1==2*d and c2==4*d*cos36 and c3==4*d*cos36 and c4==2*d   # coefficients 2,4cos,4cos,2 (times eta)
SAME=al2*d*min(c1+c3,c2+c4,key=float);assert Q(0)<=c3 and Q(0)<=c4
# (3) a nonzero <b(u),m_v> satisfies 2*<b,m>^2>=2
for t in {dot(u,v) for u in U for v in T}:
    assert bm(t)==0 or Q(1)<=al2*bm(t)*bm(t)
# (4) kappa>=1, z0 in the chamber on the wall v only; step size
assert Q(1)<=K2 and z0m(Q(1))==0
delta=min((-z0m(t) for t in TT),key=float);assert Q(0)<=delta and not delta==0
assert delta==d                          # eta = alpha*delta is attained at v.w=1/2
drop=2*al2*delta*delta                   # 2*(alpha delta)^2
# (5) cap against atom balls
assert all(z0b(dot(v,u))<=-1 for v in T for u in U)
# (6) cap against cap
zmax=max([z0z(t) for t in TT|{Q(1)}],key=float)
assert zmax-K2<=-1                        # walls with <m,m'> <= -1
assert zmax-drop+K2*cos36<=-1             # walls that cross
assert zmax-SAME+K2<=-1                   # two caps on one wall
# (6b) three pairwise adjacent mirrors: Gram determinant 1-3c^2-2c^3 < 0 (c=cos36), so they generate an infinite group
assert (1-3*cos36*cos36-2*cos36*cos36*cos36).sgn()<0
# (6c) no covering, p0=(0,0,0,0,1): <p0,m_v>=-tau, <p0,b>=-alpha, <p0,z(v)>=alpha*(k*tau-1)
assert (-tau).sgn()<0 and (k*tau-1).sgn()<0
print('same wall bound %.6f'%float(zmax-SAME+K2))
print('delta*alpha=%.6f drop=%.6f zmax=%.6f'%(float(delta)*float(al2)**.5,float(drop),float(zmax)))
print('crossing case bound %.6f, ultraparallel %.6f'%(float(zmax-drop+K2*cos36),float(zmax-K2)))
# (7) counts and limit
s=[1,10,60];[s.append(6*s[-1]-s[-2]) for _ in range(12)]
for n in range(12):
    sg=sum(s[:n+1]);a=2*sg+s[n+1]-2;N=106*a-11*sg+14;E=666*a-51*sg+54
    assert N==201*sg+106*s[n+1]-198 and E==1281*sg+666*s[n+1]-1278
    if n<8:print(n,a,N,E,'%.9f'%(2*E/N))
print('limit %.12f'%((1028802-7680*2**.5)/80681));print('ALL EXACT CHECKS PASSED')
