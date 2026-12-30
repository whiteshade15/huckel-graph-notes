import numpy as np
class Elim:
    """min exact de sum a_v x_v + sum b_e [x_u==x_v] par elimination de variables (entiers)"""
    def __init__(s,n,edges):
        s.n=n; s.edges=edges; adj=[set() for _ in range(n)]
        for u,v in edges: adj[u].add(v);adj[v].add(u)
        s.order=[];s.nbr=[];left=set(range(n)); s.width=0
        while left:
            def fill(v):
                a=adj[v]; return (sum(1 for x in a for y in a if x<y and y not in adj[x]),len(a))
            v=min(left,key=lambda x:(fill(x),x)); a=sorted(adj[v]); s.order.append(v); s.nbr.append(a); s.width=max(s.width,len(a))
            for x in a: adj[x]|=set(a)-{x}; adj[x].discard(v)
            left.discard(v)
        s.pos={v:i for i,v in enumerate(s.order)}
    def solve(s,a,b,back=1,rng=None):
        F=[[] for _ in range(s.n)]  # facteurs : (vars, tableau) ranges au premier elimine
        for (u,v),w in zip(s.edges,b):
            if w: F[min(s.pos[u],s.pos[v])].append(((u,v),np.array([[w,0],[0,w]],dtype=np.int64)))
        tabs=[]; const=0
        for i,v in enumerate(s.order):
            nb=s.nbr[i]; vs=[v]+nb; ax={x:k for k,x in enumerate(vs)}
            t=np.zeros((2,)*len(vs),dtype=np.int64); t[1]+=a[v]
            for fv,ft in F[i]:
                perm=sorted(range(len(fv)),key=lambda k:ax[fv[k]]); ft2=np.transpose(ft,perm); sh=[1]*len(vs)
                for k in perm: sh[ax[fv[k]]]=2
                t+=ft2.reshape(sh)
            F[i]=None; tabs.append(t); m=t.min(axis=0)
            if nb: F[min(s.pos[x] for x in nb)].append((tuple(nb),m))
            else: const+=int(m)
        sols=[]
        for _ in range(back):
            x=[0]*s.n
            for i in range(s.n-1,-1,-1):
                v=s.order[i]; q=tabs[i][(slice(None),)+tuple(x[y] for y in s.nbr[i])]
                x[v]= int(q[1]<q[0]) if q[0]!=q[1] else (int(rng.integers(2)) if rng is not None else 0)
            sols.append(x)
        return const,sols
