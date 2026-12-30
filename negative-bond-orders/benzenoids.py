import numpy as np,sys
# geometrie : centres en coordonnees axiales, sommets = triplets de centres adjacents
N=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
def hexv(h):
    c=[(h[0]+a,h[1]+b) for a,b in N]
    return [frozenset((h,c[i],c[(i+1)%6])) for i in range(6)]
def canon(S):
    out=[]
    for refl in (0,1):
        T=[(b,a) if refl else (a,b) for a,b in S]
        for _ in range(6):
            T=[(-b,a+b) for a,b in T];m=min(T);out.append(tuple(sorted((a-m[0],b-m[1]) for a,b in T)))
    return min(out)
L={((0,0),)}
glob=9
for h in range(1,int(sys.argv[1])+1):
    if h>1:
        L={canon(S+((a+x,b+y),)) for S in L for a,b in S for x,y in N if (a+x,b+y) not in S}
    mn=[];k=0
    for S in L:
        E=set();V={}
        for H in S:
            v=hexv(H)
            for i in range(6): E.add(frozenset((v[i],v[(i+1)%6])))
        col={}
        adj={}
        for e in E:
            x,y=e;adj.setdefault(x,[]).append(y);adj.setdefault(y,[]).append(x)
        s=next(iter(adj));col[s]=0;st=[s]
        for x in st:
            for y in adj[x]:
                if y not in col: col[y]=1-col[x];st.append(y)
        A=[x for x in adj if col[x]==0];Bb=[x for x in adj if col[x]]
        ia={x:i for i,x in enumerate(A)};ib={x:i for i,x in enumerate(Bb)}
        B=np.zeros((len(A),len(Bb)))
        for x in A:
            for y in adj[x]:B[ia[x],ib[y]]=1
        U,sv,V=np.linalg.svd(B,full_matrices=False);r=(sv>1e-8).sum()
        P=np.where(B>0,U[:,:r]@V[:r],9);kek=len(A)==len(Bb)==r
        k+=kek;mn.append((round(P.min(),5),kek,S))
    print(h,len(L),k,min(mn),min((x for x in mn if x[1]),default=None),flush=True)
