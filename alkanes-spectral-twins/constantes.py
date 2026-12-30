"""rho (alkyles) et rho_B (alkyles sans R1 ni R2), calcul en decimal, 40 chiffres."""
from decimal import Decimal as D,getcontext
getcontext().prec=40
N=140
def series(b):
    r=[0]*(N+1);r[0]=1
    # x h3 : coefficients exacts
    for n in range(1,N+1):
        m=n-1
        c2=[sum(r[i]*r[k-i] for i in range(k+1)) for k in range(m,m+1)]
        c3=0
        for i in range(m+1): c3+=r[i]*sq(r,m-i)
        s=c3+3*sum(r[i]*r[(m-i)//2] for i in range(m+1) if (m-i)%2==0)+(2*r[m//3] if m%3==0 else 0)
        assert s%6==0; r[n]=s//6-(b if n==16 else 0)
    return r
SQ={}
def sq(r,k):
    key=(id(r),k)
    if key not in SQ: SQ[key]=sum(r[i]*r[k-i] for i in range(k+1))
    return SQ[key]
keep=[]
def rho(b):
    r=series(b);keep.append(r)
    ev=lambda x:sum(D(c)*x**i for i,c in enumerate(r))
    # R = 1+x(R^3+3R a+2c)/6 - b x^16 , racine double
    def disc(x):
        a=ev(x*x);c=ev(x**3)
        # g(R)=1-b x^16+x c/3 + (x a/2-1)R + x R^3/6 ; minimum en R*
        Rm=((1-x*a/2)*2/x).sqrt(); return 1-b*x**16+x*c/3+(x*a/2-1)*Rm+x*Rm**3/6
    lo,hi=D("0.3"),D("0.4")
    for _ in range(120):
        m=(lo+hi)/2
        if disc(m)<0: lo=m
        else: hi=m
    return lo,r
p,r=rho(0);q,s=rho(2)
print(r[:12]);print("rho",p,"1/rho",1/p);print("rho_B",q);x=(q/p).ln();print("taux par carbone",x,"  1/taux",1/x)
