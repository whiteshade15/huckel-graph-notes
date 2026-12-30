# chaque inegalite de 5.2, en rationnels exacts, h par definition
from fractions import Fraction as F
from math import isqrt
import sys
def h(m):
    s=isqrt(4*m); return s if s*s==4*m else s+1
bad=0; marg={}
def ck(name,c,a,info=None):
    global bad
    if not c:
        bad+=1; print("ECHEC",name,a,info)
A=int(sys.argv[1])
for a in range(3,A+1):
    n=a**3+1; T=3*a*a+2; H=[0]+[h(x) for x in range(1,a*a+1)]
    # p<=(a-1)^2 : 2n/sqrt p decroissante, test exact (p+2n/sqrt p > T <=> 4n^2 > p (T-p)^2)
    for p in range(1,(a-1)**2+1): ck("p<=(a-1)^2",4*n*n>p*(T-p)**2,a,p)
    ck("val",(a-1)**2+F(2*n,a-1)==3*a*a+3+F(4,a-1),a)
    for i in range(1,a-1):
        p=a*a-a-i
        c1=F(2*a-1,p)>=F(2,a-1)
        rho=F(2,a-1) if c1 else F(2*a-1,p)
        for x in range(1,p+1): ck("ratio i",F(H[x],x)>=rho,a,(i,x))
        ck("som i",p+n*rho>T,a,i)
        if c1: ck("egal i",p+n*rho==3*a*a+a+2-i+F(4,a-1),a)
        else: ck("chaine i",F(n*(2*a-1),p)>(2*a*a+a+1)*(1+F(i,a*a-a))>2*a*a+a+1+2*i,a)
    p=a*a-a
    ck("id p=a2-a",F(n*(2*a-1),p)==2*a*a+a+1+F(3*a-1,p),a)
    g=lambda x:H[x]-F((2*a-1)*x,p); th=1-F(3*a-1,p)
    ck("g>=0",all(g(x)>=0 for x in range(1,p+1)),a)
    mn=min(g(x) for x in range(1,(a-1)**2+1)); ck("g>th",mn>th,a)
    ends=[2-F(2*a-1,p),F(a-1,a),3-2*F(2*a-1,p),F(2*(a-1),a)]
    ck("ends",ends==[g(1),g((a-1)**2),g(2),g((a-2)*(a-1))],a); ck("minends",mn==min(ends),a)
    for x in range((a-1)**2+1,p+1): ck("forme g",g(x)==F((2*a-1)*(p-x),p),a)
    ck("couches",-(-n//p)==a+2 and n==(a+1)*p+a+1,a); ck(">=5/3",F((2*a-1)*(a*a-2*a-1),p)>=F(5,3)>th,a)
    for j in range(2,a):
        p=a*a-j; rho=min(F(2*a,p),F(2*a-1,a*a-a))
        for x in range(1,p+1): ck("ratio j",F(H[x],x)>=rho,a,(j,x))
        ck("som j",p+n*rho>T,a,j)
        ck("det j",p+F(2*a*n,p)>3*a*a+j and p+n*F(2*a-1,a*a-a)>3*a*a+a+1-j>=T,a,j)
    p=a*a-1
    g=lambda x:H[x]-F(2*a*x,p); th=1-F(2,a-1)
    ck("id p=a2-1",F(2*a*n,p)==2*a*a+2+F(2,a-1),a)
    ck("g>=0b",all(g(x)>=0 for x in range(1,p+1)),a)
    mn=min(g(x) for x in range(1,a*a-a+1)); ck("g>thb",mn>th,a)
    ends=[2-F(2*a,p),F(2*(a-1),a+1),3-F(4*a,p),F(a-1,a+1)]
    ck("endsb",ends==[g(1),g((a-1)**2),g(2),g(a*a-a)] and mn==min(ends),a)
    ck("couches b",-(-n//p)==a+1 and (a+1)*p-n==(a-2)*(a+1),a); ck(">=3",F(2*a*(a-2),a-1)>=3>th,a)
print("a=3..%d echecs=%d"%(A,bad))
