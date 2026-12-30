# Formule du theoreme 1, ecrite d'apres l'enonce seul.
from math import isqrt
def pmin(N):
    p=isqrt(6*N-1)+1
    return p if (p-N)%2==0 else p+1
def A(a): return (a[0]+a[1]+a[2])**2-a[0]**2-a[2]**2-a[4]**2
def types(p):
    for a0 in range(p+1):
        for a1 in range(p+1-a0):
            for a2 in range(p+1-a0-a1):
                for a3 in range(min(a0+a1,p-a0-a1-a2)+1):
                    a4=a0+a1-a3; a5=a1+a2-a4
                    if a5>=0 and a0+a1+a2+a3+a4+a5==p: yield (a0,a1,a2,a3,a4,a5)
def coef(a,k):
    s=[1]+[0]*k
    for m in a:
        for j in range(1,min(m,k)+1):
            for i in range(j,k+1): s[i]+=s[i-j]
    return s[k]
_T={}
def c(N):
    p=pmin(N)
    if p not in _T: _T[p]=[(a,A(a)) for a in types(p)]
    r=0
    for a,ar in _T[p]:
        if ar>=N:
            assert (ar-N)%2==0; r+=coef(tuple(sorted(a)),(ar-N)//2)
    return r
if __name__=="__main__":
    import sys
    for N in range(1,int(sys.argv[1])+1): print(N,pmin(N),c(N))
