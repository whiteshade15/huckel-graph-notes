# c(N) = somme sur les hexagones (a0..a5) de perimetre p(N) du coefficient de q^((A-N)/2) dans prod 1/(q;q)_{a_i}
import sys
from math import isqrt
from functools import lru_cache
def pmin(N):
    s=isqrt(6*N); s+=s*s<6*N                 # plafond de racine(6N)
    return s if (s-N)%2==0 else s+1          # plus petit entier >= racine(6N) de la parite de N
def hexagones(p):
    for x in range(p+1):                     # x=a0+a1=a3+a4, y=a1+a2=a4+a5
        for y in range(p+1-x):
            for a1 in range(min(x,y)+1):
                a4=p-(x+y)-(x+y)+a1*1+0      # Somme = (x+y-a1)+(x+y-a4) => a4 = 2(x+y)-a1-p
                a4=2*(x+y)-a1-p
                if 0<=a4<=min(x,y): yield (x-a1,a1,y-a1,x-a4,a4,y-a4)
def aire(a): return (a[0]+a[1]+a[2])**2-a[0]**2-a[2]**2-a[4]**2
@lru_cache(None)
def inv(a,K):
    r=[1]+[0]*K
    for j in range(1,min(a,K)+1):
        for k in range(j,K+1): r[k]+=r[k-j]
    return tuple(r)
@lru_cache(None)
def prod(a,K):
    r=[1]+[0]*K
    for x in a:
        f=inv(min(x,K),K); r=[sum(r[i]*f[k-i] for i in range(k+1)) for k in range(K+1)]
    return r[K]
@lru_cache(None)
def hexs(p): return [(aire(a),tuple(sorted(a))) for a in hexagones(p)]
def c(N):
    p=pmin(N); return sum(prod(a,(A-N)//2) for A,a in hexs(p) if A>=N)
if __name__=="__main__":
    M=int(sys.argv[1]) if len(sys.argv)>1 else 100
    print([c(n) for n in range(1,M+1)])
    if len(sys.argv)>2:
        t={}
        for l in open(sys.argv[2]):
            n,p,k=map(int,l.split())
            if n not in t or p<t[n][0]: t[n]=(p,k)
        bad=[(n,t[n],pmin(n),c(n)) for n in t if t[n]!=(pmin(n),c(n))]
        print("compares:",len(t),"N max",max(t),"desaccords:",bad)
