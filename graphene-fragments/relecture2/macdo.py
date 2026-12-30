# (1) Macdonald a trois parametres pour C~_n : parcours du graphe de Cayley, n=1..5, longueur <= L, monomes (u,t,t') suivis.
# (2) lemme D a r blocs (r=1,2,3,6), periode e>=1 ; (3) S_a simplifiee (n -> infini) ; (4) formule p^2/6-A
from itertools import product
from collections import Counter
from math import ceil
def bfs(n,L):
    N=2*n+1; lev={tuple(range(1,n+1)):(0,0,0)}; seen=dict(lev); out=Counter([(0,0,0)])
    for l in range(L):
        nx={}
        for w,m in lev.items():
            for g in range(n+1):
                v=list(w)
                if g==0: v[0]=-v[0]
                elif g==n: v[-1]=N-v[-1]
                else: v[g-1],v[g]=v[g],v[g-1]
                v=tuple(v); k=(m[0],m[1]+1,m[2]) if g==0 else (m[0],m[1],m[2]+1) if g==n else (m[0]+1,m[1],m[2])
                if v in seen and v not in nx: continue
                if v in nx: assert nx[v]==k; continue
                nx[v]=k
        for v,k in nx.items(): seen[v]=k; out[k]+=1
        lev=nx
    return out
def mul(a,b,L):
    r=Counter()
    for x,c in a.items():
        for y,d in b.items():
            z=(x[0]+y[0],x[1]+y[1],x[2]+y[2])
            if sum(z)<=L: r[z]+=c*d
    return r
def prodC(n,L):
    a=Counter({(0,0,0):1})
    for i in range(n):
        a=mul(a,{(0,0,0):1,(i,1,0):1},L); a=mul(a,{(0,0,0):1,(i,0,1):1},L); a=mul(a,{(j,0,0):1 for j in range(i+1)},L)
        a=mul(a,{(j*(n-1+i),j,j):1 for j in range(L//2+1)},L)
    return a
for n,L in((1,60),(2,30),(3,20),(4,16),(5,13)):
    A=bfs(n,L);B=prodC(n,L); print("C~",n,"L",L,"elements",sum(A.values()),"ok",A==+B,flush=True)
from th4 import lemD,Sa,S,poch,aire
def pr(wi,wj,r):  # i<j
    return -(-(wi-wj)//r) if wi>wj else (-(-(wj-wi)//r)-1 if wj>wi else 0)
def words(e,r,K):
    T={}; R=r*(K+3)
    def rec(w,inv):
        if inv>K: return
        if len(w)==e:
            s=sum(w)
            for c in range(-(s//e)-r-2,-(s//e)+r+3):
                if 0<=s+e*c<r:
                    a=[0]*r
                    for x in w:a[(x+c)%r]+=1
                    T.setdefault(tuple(a),[0]*(K+1))[inv]+=1
            return
        for v in range(-R,R+1):
            d=0
            for x in w:
                d+=pr(x,v,r)
                if inv+d>K: break
            else: rec(w+[v],inv+d)
    rec([0],0); return T
nt=0;bad=0
for r in(1,2,3,6):
    for e,K in((1,8),(2,14),(3,12),(4,9),(5,7)):
        for a,c in words(e,r,K).items():
            nt+=1; bad+= lemD(a,e)(K)!=c
print("lemme D a r blocs, e=1..5:",nt,"types, desaccords",bad)
bad=nt=0
for u1,u2,b,bp in product(range(6),range(6),range(6),range(6)):
    n=u1+u2+b//2+bp//2; K=2*n-1
    if K<0: continue
    m,mp=b//2,bp//2;t=3 if b%2 else 1;tp=3 if bp%2 else 1;a=S.one(K);M=K+2
    a=poch(a,M,False,2,2);a=poch(a,M,False,t+2*m,2,1);a=poch(a,M,False,tp+2*mp,2,1)
    for u in(u1,u2,m,mp):a=poch(a,u,True,2,2)
    nt+=1;bad+=a!=Sa([u1,u2],b,bp,K)
print("S_a = forme limite jusqu'a q^(2n-1):",nt,"cas, desaccords",bad)
