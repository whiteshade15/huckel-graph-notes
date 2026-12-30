# controle.py : second programme, independant de alpha.c.  Arbres par networkx, eta par la
# definition (distances), alpha(T) par dichotomie en mpmath (50 chiffres).
# Usage : python3 controle.py nmax      (nmax <= 15 conseille)
import sys, networkx as nx
from mpmath import mp, mpf
from collections import Counter
mp.dps=50
def hist(T):
    n=T.number_of_nodes(); D=dict(nx.all_pairs_shortest_path_length(T)); h=Counter(); V=list(T)
    for i,u in enumerate(V):
        for v in V[i+1:]:
            a=sum(1 for w in V if D[u][w]<D[v][w]); b=sum(1 for w in V if D[v][w]<D[u][w]); h[abs(a-b)]+=1
    h.pop(0,None); return h
def alpha(h,n):
    F=lambda a: sum(c*(mpf(e)/(n-2))**a for e,c in h.items())
    lo,hi=mpf(0.5),mpf(300)
    if F(hi)>=n-1: return None
    for _ in range(120):
        m=(lo+hi)/2
        if F(m)>n-1: lo=m
        else: hi=m
    return hi
for n in range(4,int(sys.argv[1])+1):
    res=[]; cnt=0
    for T in nx.nonisomorphic_trees(n):
        cnt+=1
        if max(d for _,d in T.degree())==n-1: continue
        a=alpha(hist(T),n)
        if a is not None: res.append((a,sorted((d for _,d in T.degree()),reverse=True),nx.diameter(T)))
    res.sort(key=lambda r:r[0])
    print(n,"arbres",cnt,"alpha_n = %s"%mp.nstr(res[0][0],15),"degres",res[0][1][:4],"diametre",res[0][2],
          "ecart au 2e : %s"%mp.nstr(res[1][0]-res[0][0],6) if len(res)>1 else "")
