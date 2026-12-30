# python3 extremes.py 8 : all benzenoids with at most h hexagons; min / max bond order, min bond number at degree 2, max bond number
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
def graph(S):
    E=set()
    for H in S:
        v=hexv(H)
        for i in range(6):E.add(frozenset((v[i],v[(i+1)%6])))
    adj={}
    for e in E:
        x,y=e;adj.setdefault(x,[]).append(y);adj.setdefault(y,[]).append(x)
    # classe : sens du triplet
    def cl(t):
        s=sorted(x+y for x,y in t);return s[1]==s[2]
    A=[x for x in adj if cl(x)];Bb=[x for x in adj if not cl(x)]
    ib={y:i for i,y in enumerate(Bb)}
    B=np.zeros((len(A),len(Bb)))
    for i,x in enumerate(A):
        for y in adj[x]:B[i,ib[y]]=1
    return A,Bb,B
def info(S):
    A,Bb,B=graph(S)
    U,s,V=np.linalg.svd(B,full_matrices=False);r=(s>1e-8).sum()
    P=U[:,:r]@V[:r];kek=B.shape[0]==B.shape[1]==r
    M=np.where(B>0,P,np.nan);N=np.nansum(M,1);N2=np.nansum(M,0)
    d=B.sum(1);d2=B.sum(0)
    return kek,np.nanmin(M),np.nanmax(M),min(N[d==2].min() if (d==2).any() else 9,N2[d2==2].min() if (d2==2).any() else 9),max(N.max(),N2.max())
if __name__=='__main__':
    L={((0,0),)}
    for h in range(1,int(sys.argv[1])+1):
        if h>1:L={canon(S+((a+x,b+y),)) for S in L for a,b in S for x,y in N if (a+x,b+y) not in S}
        R=[(info(S),S) for S in L];K=[x for x in R if x[0][0]]
        for nm,Q in(('tous',R),('kek',K)):
            f=lambda i,g:g(Q,key=lambda x:x[0][i])
            print(h,nm,len(Q),*[(round(float(g(Q,key=lambda x:x[0][i])[0][i]),5)) for i,g in((1,min),(2,max),(3,min),(4,max))])
        if h>6:
            for i,g in((1,min),(2,max),(3,min)):print('   ',i,g(K,key=lambda x:x[0][i])[1])
