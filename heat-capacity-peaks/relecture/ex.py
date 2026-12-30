# comptage EXACT (Sturm/isolation via flint) : exposants entiers tres inegaux, coefficients rationnels tres etages
import random,time
from flint import fmpz_poly,fmpz,arb,ctx
from fractions import Fraction as Fr
random.seed(3)
def theta(p): # x d/dx
    return fmpz_poly([k*int(p[k]) for k in range(p.degree()+1)]) if p.degree()>=0 else p
def signchg(Q):
    # changements de signe sur x>0 : racines reelles >0 de multiplicite impaire
    while Q.degree()>0 and Q[0]==0: Q=fmpz_poly([int(Q[k]) for k in range(1,Q.degree()+1)])
    c,f=Q.factor_squarefree() if hasattr(Q,'factor_squarefree') else Q.factor()
    tot=0
    for g,m in f:
        if m%2: tot+=posroots(g)
    return tot
def posroots(g): # Sturm sur (0,inf) par suite de restes : pseudo-restes signes
    seq=[g,g.derivative()]
    while seq[-1].degree()>0:
        a,b=seq[-2],seq[-1];d=a.degree()-b.degree()+1
        lc=int(b.leading_coefficient());mul=lc**(d if d%2==0 else d+1)
        r=(a*fmpz(mul))%b if False else rem(a*fmpz(mul),b)
        if r.degree()<0:break
        c=r.content();seq.append(fmpz_poly([-int(x)//int(c) for x in r.coeffs()]))
    def v(s):
        s=[x for x in s if x];return sum((x>0)!=(y>0) for x,y in zip(s,s[1:]))
    return v([int(p[0]) for p in seq])-v([int(p.leading_coefficient()) for p in seq])
def rem(a,b):
    q,r=divmod(a,b);assert r.degree()<b.degree();return r
def N3(P):
    # P^3 k3 = P^2 T3 -3 P T1 T2 +2 T1^3
    a=theta(P);b=theta(a);c=theta(b);return P*P*c-3*P*a*b+2*a*a*a,a,b,c
def N4(P):
    _,a,b,c=N3(P);d=theta(c)
    k4=P*P*P*d-4*P*P*a*c-3*P*P*b*b+12*P*a*a*b-6*a*a*a*a
    k2=P*b-a*a;return k4,k2
# controle: racines connues
assert posroots(fmpz_poly([-6,11,-6,1]))==3 and posroots(fmpz_poly([1,0,1]))==0
H={};bad=0;bad4=0;t0=time.time();cnt=0;H4={}
while time.time()-t0<52:
    n=random.randint(2,8);top=random.choice([n,n,n+3,12,16]);top=max(top,n)
    ex=[0,top]+random.sample(range(1,top),n-1);ex.sort()
    ty=random.randrange(3);sc=random.choice([2,8,25])
    if ty==0: co=[2**random.randint(0,3*sc) for _ in ex]
    elif ty==1: co=[max(1,int(2**(sc*3-random.random()*6-sc*3*(2*e/top-1)**2))) for e in ex]
    else: co=[1 if e in(0,top) else random.randint(1,40) for e in ex];co[0]=co[-1]=random.randint(1,10**random.randint(0,6))
    c=[0]*(top+1)
    for e,x in zip(ex,co):c[e]=x
    P=fmpz_poly(c);Q=N3(P)[0];k=signchg(Q);H.setdefault(n,{}).setdefault(k,0);H[n][k]+=1
    if k>2*n-1:bad+=1;print("CONTRE-EX A",c,k)
    k4,k2=N4(P);S=2*k4*k2-3*Q*Q;S4=signchg(S);H4.setdefault(n,{}).setdefault(S4,0);H4[n][S4]+=1
    if S4>2*n-2:bad4+=1;print("CONTRE-EX conj4",c,S4)
    cnt+=1
print("n polynomes",cnt,"viol A",bad,"viol 4",bad4)
for n in sorted(H):print(n,"k3",dict(sorted(H[n].items())),"| S",dict(sorted(H4[n].items())))
