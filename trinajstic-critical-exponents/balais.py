# balais.py : meilleur double balai D(a,k,b) (chemin de k sommets, a et b feuilles aux bouts)
# pour l'exposant critique alpha(T) : F_T(alpha) = n-1.  Usage : python3 balais.py nmin nmax
import sys, math
from collections import Counter
def hist(a,k,b):
    n=a+k+b; h=Counter()
    h[n-2]+=a+b                      # aretes pendantes
    h[abs(a-b)]+=a*b                 # feuille A - feuille B
    for (x,y) in ((a,b),(b,a)):      # feuille du cote x, sommet du chemin a distance j
        if k>=2: h[n-x-2]+=x
        for j in range(3,k+1): h[abs(k+y-x-j+1)]+=x
    for i in range(1,k+1):
        for j in range(i+1,k+1): h[abs(k+b-a-(i+j)+1)]+=1
    h.pop(0,None); return h
def alpha(h,n):
    F=lambda al: sum(c*(e/(n-2))**al for e,c in h.items())
    if F(400.0)>=n-1: return float('inf')
    lo,hi=0.5,400.0
    for _ in range(100):
        m=(lo+hi)/2
        if F(m)>n-1: lo=m
        else: hi=m
    return hi
def best(n):
    r=(float('inf'),)
    for k in range(2,n-1):
        for a in range(1,(n-k)//2+1):
            b=n-k-a; al=alpha(hist(a,k,b),n)
            if al<r[0]: r=(al,a,k,b)
    return r
if __name__=="__main__":
    for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
        al,a,k,b=best(n); print(n,"%.12f"%al,"D(%d,%d,%d)"%(a,k,b),"alpha/sqrt(log2 n)=%.4f"%(al/math.sqrt(math.log2(n))))
