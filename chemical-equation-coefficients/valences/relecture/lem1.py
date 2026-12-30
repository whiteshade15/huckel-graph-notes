# realisability: independent connected-multigraph search (all spanning-tree-connected loopless multigraphs) vs criterion
from itertools import combinations_with_replacement as cwr
from functools import lru_cache
# all achievable degree sequences by building connected multigraphs: start from trees (leaf adding), then add edges
def reach(N,D):
    base={(1,1)} 
    for n in range(3,N+1):
        nb=set()
        for d in base:
            for i in range(n-1):
                if d[i]<D: l=list(d); l[i]+=1; nb.add(tuple(sorted(l+[1])))
        base=nb
    seen=set(base); st=list(base)
    while st:
        d=st.pop()
        for i in range(N):
            for j in range(i):
                if d[i]<D and d[j]<D:
                    l=list(d); l[i]+=1; l[j]+=1; t=tuple(sorted(l))
                    if t not in seen: seen.add(t); st.append(t)
    return seen
tot=0
for N,D in ((2,30),(3,20),(4,12),(5,9),(6,7),(7,6),(8,4)):
    R=reach(N,D)
    C={d for d in cwr(range(1,D+1),N) if sum(d)%2==0 and 2*max(d)<=sum(d) and sum(d)>=2*(N-1)}
    print(N,D,len(C),R==C)
