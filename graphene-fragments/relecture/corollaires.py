from formule_ref import pmin,types,A,coef,c
from math import log,pi,sqrt
import random
for _ in range(20000):   # identite d'aire du corollaire 2 (x6 pour rester entier : a -> tout type ferme)
    a0,a1,a2,a3=[random.randint(0,30) for _ in range(4)]; a4=a0+a1-a3; a5=a1+a2-a4
    if min(a4,a5)<0: continue
    a=(a0,a1,a2,a3,a4,a5); x,y,z=a0+a1,a1+a2,a2+a3; p=sum(a); d2=2*a0-(x+z-y)
    assert a5+a0==z and p==x+y+z and 2*p*p-12*A(a)==6*d2*d2+4*((x-y)**2+(y-z)**2+(z-x)**2) and (A(a)-p)%2==0
print("identite d'aire et parite A=p mod 2 : ok")
u=[N for N in range(1,1501) if c(N)==1]; print("c(N)=1 pour N<=1500 :",u, u==[6*s*s for s in range(1,16)])
for s in (1,2,4,8,12,16,20,24,30):
    N=6*s*s-4*s+2; p=pmin(N); assert p==6*s; v=c(N); k=(p*p//6-N)//2
    M=max(1,0); maj=2*pi*sqrt((p-1)/3)+3*log(p+1)
    assert log(v)<=maj; print("s",s,"N",N,"k",k,"log c/N^(1/4) = %.4f"%(log(v)/N**.25))
print("constante %.5f"%(2*pi*(2/3)**.25))
