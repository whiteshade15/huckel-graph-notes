# c*(N)=1 ssi N est le plus grand entier de perimetre minimal p(N) ; compare aussi aux familles des th. 6.3/6.4 d'arXiv 2109.05331
from th4 import tout,pmin
L={}
for N in range(1,761): L[pmin(N)]=N
A={n for n in L.values() if n<=600}; B={N for N in range(1,601) if tout(N)[2]==12}
f=lambda p:(p*p-{0:0,1:7,2:4,3:3,4:4,5:7}[p%6])//6
s=range(1,12); K={6*k*k-6*k+1 for k in s}|{6*k*k for k in s}|{6*k*k-4*k for k in s}|{6*k*k-8*k+2 for k in s if k>1}
print("equivalence N<=600:",A==B,"; Nmax(p) explicite:",all(L[p]==f(p) for p in L if 3<=p<=60),"; hors 6.3/6.4:",sorted(B-K)); print("hors familles = (p^2-7)/6, p impair non mult. de 3:",B-K=={f(p) for p in range(5,61) if p%6 in(1,5) and f(p)<=600})
