# maj.py : controle numerique du theoreme 5 (majoration directe).
# Pour L = log2(n-2) de 16 a 30 et les deux parites de n, calcule exactement (somme sur toutes
# les paires, formules du double balai equilibre) F_T(alpha)-(n-1) avec alpha = sqrt(L)+4 et
# k = entier de meme parite que n dans [kappa, kappa+2[.  Sortie attendue : tout negatif.
# Les formules de |eta| sont d'abord comparees a la definition sur de petits doubles balais.
import math, numpy as np
from itertools import combinations
def brute(a,k):
    n=2*a+k; adj=[[] for _ in range(n)]
    for i in range(1,k): adj[i].append(i-1); adj[i-1].append(i)
    for i in range(k,n):
        e=0 if i-k<a else k-1; adj[i].append(e); adj[e].append(i)
    D=[]
    for s in range(n):
        d=[-1]*n; d[s]=0; q=[s]
        for u in q:
            for w in adj[u]:
                if d[w]<0: d[w]=d[u]+1; q.append(w)
        D.append(d)
    h={}
    for u,v in combinations(range(n),2):
        e=abs(sum(1 for w in range(n) if D[u][w]<D[v][w])-sum(1 for w in range(n) if D[v][w]<D[u][w]))
        h[e]=h.get(e,0)+1
    h.pop(0,None); return h
def formule(a,k):
    n=2*a+k; h={}
    def add(e,c):
        if e>0 and c>0: h[e]=h.get(e,0)+c
    add(n-2,2*a); add(a+k-2,2*a)
    for j in range(3,k+1): add(k+1-j,2*a)
    for i in range(1,k+1):
        for j in range(i+1,k+1): add(abs(k+1-i-j),1)
    return h
bad=0
for a in range(1,6):
    for k in range(3,9):
        if brute(a,k)!=formule(a,k): bad+=1
print("formules contre definition : %d desaccord sur 30"%bad)
def Fdiff(n,k,al):
    a=(n-k)//2; N=n-2
    e=np.arange(1,k-1,dtype=np.float64)                      # k+1-j pour j=3..k : valeurs 1..k-2
    t3=2*a*np.sum((e/N)**al)
    m=np.arange(3,2*k,dtype=np.float64)                      # i+j
    cnt=np.minimum((m-1)//2, k-np.ceil((m+1)/2)+0)           # nombre de (i<j) avec i+j=m
    cnt=np.where(m<=k+1,(m-1)//2,(2*k-m+1)//2)
    t4=np.sum(cnt*(np.abs(k+1-m)/N)**al)
    assert abs(cnt.sum()-k*(k-1)/2)<0.5
    return 2*a*((a+k-2)/N)**al+t3+t4-(k-1)
worst=-1e300
for L in range(16,31):
    for N in (2**L,2**L+1):
        n=N+2; LL=math.log2(N); al=math.sqrt(LL)+4; kap=2**(3-al)*N
        k=math.ceil(kap)
        if (k-n)%2: k+=1
        assert kap<=k<kap+2
        d=Fdiff(n,k,al); worst=max(worst,d/(k-1))
        print("L=%d n=%d alpha=%.4f k=%d  F-(n-1)=%.3f  soit %.4f*(k-1)"%(L,n,al,k,d,d/(k-1)))
print("pire rapport (F-(n-1))/(k-1) :",worst,"(negatif attendu)")
