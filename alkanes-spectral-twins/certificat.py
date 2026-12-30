"""Certificat exact (entiers) pour la paire d'alkyles a 16 carbones. python3 certificat.py  (~10 s, 4 coeurs)
Racine = premier atome ; une liaison libre a la racine (comptee dans son degre)."""
from multiprocessing import Pool
R1="C(C(CCC(CC)CC)CCC)CC(C)C"; R2="C(CC(CCC(C)C)CCC)C(CC)CC"
def parse(s):
    par=[];st=[];prev=-1
    for ch in s:
        if ch=='C': par.append(prev);prev=len(par)-1
        elif ch=='(': st.append(prev)
        else: prev=st.pop()
    return par
def full(par):
    n=len(par);deg=[1]+[1]*(n-1)
    for i in range(1,n): deg[par[i]]+=1
    p=list(par)
    for i in range(n): p+= [i]*(4-deg[i])
    return p
def data(par):
    n=len(par);D=[[0]*n for _ in range(n)];deg=[1]*n
    for i in range(1,n):
        deg[par[i]]+=1
        for j in range(i): D[i][j]=D[j][i]=D[par[i]][j]+1
    return n,D,deg,D[0]
def bareiss(M):
    M=[r[:] for r in M];n=len(M);s=1;q=1
    for k in range(n-1):
        if M[k][k]==0:
            for r in range(k+1,n):
                if M[r][k]: M[k],M[r]=M[r],M[k];s=-s;break
            else: return 0
        p=M[k][k];Mk=M[k]
        for i in range(k+1,n):
            f=M[i][k];Mi=M[i]
            M[i]=[0]*(k+1)+[(Mi[j]*p-f*Mk[j])//q for j in range(k+1,n)]
        q=p
    return s*M[-1][-1]
# (I) det(xI+yDeg-A) et mineur sans racine, polynomes exacts en x,y
def add(a,b,c=1):
    r=dict(a)
    for k,v in b.items():
        r[k]=r.get(k,0)+c*v
        if not r[k]: del r[k]
    return r
def mul(a,b):
    r={}
    for (i,j),v in a.items():
        for (k,l),w in b.items(): r[i+k,j+l]=r.get((i+k,j+l),0)+v*w
    return {k:v for k,v in r.items() if v}
def PQ(par):
    n,_,deg,_=data(par);ch=[[] for _ in par]
    for i in range(1,n): ch[par[i]].append(i)
    def f(v):
        pq=[f(c) for c in ch[v]];Q={(0,0):1}
        for p,_ in pq: Q=mul(Q,p)
        P=mul({(1,0):1,(0,1):deg[v]},Q)
        for i,(p,q) in enumerate(pq):
            t=q
            for j,(p2,_) in enumerate(pq):
                if j!=i: t=mul(t,p2)
            P=add(P,t,-1)
        return P,Q
    return f(0)
# (II) M=diag+D ; det M et det bordes par (1,1),(1,a),(a,a)
def four(args):
    par,s,t=args;n,D,deg,a=data(par);out=[]
    M=[[D[i][j] if i!=j else (t if deg[i]>1 or n==16 else s) for j in range(n)] for i in range(n)]
    out.append(bareiss(M));one=[1]*n
    for u,v in((one,one),(one,a),(a,a)): out.append(bareiss([M[i]+[u[i]] for i in range(n)]+[v+[0]]))
    return out
def hist(par):
    n,D,_,a=data(par);return sorted(a),sorted(D[i][j] for i in range(n) for j in range(i))
if __name__=="__main__":
    a,b=parse(R1),parse(R2);A,B=full(a),full(b)
    print("tailles",len(a),len(b),len(A),len(B))
    print("(I) squelette P,Q egaux :",PQ(a)==PQ(b)); print("(I) avec H P,Q egaux :",PQ(A)==PQ(B))
    print("(W) histogrammes de distances squelette, avec H :",hist(a)==hist(b),hist(A)==hist(B))
    with Pool(4) as p:
        g=[(0,t) for t in range(17)]
        print("(II) D squelette, 17 points :",p.map(four,[(a,s,t) for s,t in g])==p.map(four,[(b,s,t) for s,t in g]))
        # degre <=33 en s (H), <=16 en t (C)
        g=[(s,t) for s in range(34) for t in range(17)]
        print("(II) D avec H, grille 34x17 :",p.map(four,[(A,s,t) for s,t in g],8)==p.map(four,[(B,s,t) for s,t in g],8))
        # controle negatif : autre paire
        c=parse("C(C(CCC(CC)CC)CCC)CCC(C)");print("controle negatif (doit etre False) :",PQ(a)==PQ(c),four((a,0,3))==four((c,0,3)))
