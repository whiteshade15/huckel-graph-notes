# python3 verify.py : controle des enonces de note.md (numpy, networkx, mpmath ; quelques secondes)
import numpy as np, networkx as nx, mpmath as mp, ast
def polaire(B):
    U,s,V=np.linalg.svd(B); return U@V,s
def biadj(g6):
    g=nx.from_graph6_bytes(g6.encode());a,b=map(sorted,nx.bipartite.sets(g));return g,nx.to_numpy_array(g)[np.ix_(a,b)]
# famille : K_{D,D} moins D-1 aretes d'un couplage
for D in range(3,61):
    B=np.ones((D,D))-np.diag([0]+[1]*(D-1)); P,s=polaire(B)
    assert abs(P[0,0]+(D-3)/np.sqrt((D-1)**2+4))<1e-12 and P[0,0]>-1+2/D and s[-1]>1e-3
print("famille : p = -(D-3)/sqrt((D-1)^2+4) verifie pour D = 3..60")
# borne N_u >= d/D et p >= -1+2/D, bipartis et non bipartis au hasard (signe de A)
rng=np.random.default_rng(1);m=9
for _ in range(20000):
    n=int(rng.integers(3,12));A=np.triu(rng.random((n,n))<rng.random(),1).astype(float);A+=A.T;D=A.sum(0).max()
    if D==0: continue
    w,V=np.linalg.eigh(A);S=V@np.diag(np.where(abs(w)<1e-9,0,np.sign(w)))@V.T
    N=(S*A).sum(1);assert (N>=A.sum(1)/D-1e-9).all();m=min(m,(S[A>0]+1-2/D).min());assert m>-1e-9
print("borne : 20000 graphes au hasard, marge minimale %.4f"%m)
# molecule a 10 atomes, 50 chiffres
mp.mp.dps=50
for g6 in ("I?BD?pW[?","J?AB?r_F?k?","K??E@aKq@gK_"):
    g,B=biadj(g6);
    A=mp.matrix(nx.to_numpy_array(g).tolist());E,Q=mp.eigsy(A);n=len(g)
    d=min(((sum(Q[u,k]*Q[v,k]*(mp.sign(E[k]) if abs(E[k])>1e-20 else 0) for k in range(n))),u,v) for u,v in g.edges())
    print(g6,n,"atomes, p =",mp.nstr(d[0],15),"liaison",d[1:],"degres",[g.degree(i) for i in d[1:]],"plan",nx.check_planarity(g)[0],sorted(g.edges()) if n==10 else "")
    if n==10: print("  cycles passant par la liaison :",sorted(len(p) for p in nx.all_simple_paths(g,d[1],d[2]) if len(p)>2), " valeurs propres > 0 :",[mp.nstr(e,6) for e in E if e>0])
# plus fortes valeurs trouvees par recuit, degre <= 3 : composante de annealing-14.txt (24 atomes)
L=ast.literal_eval(open("annealing-14.txt").read().split(" ",2)[2]);G=nx.Graph([(i,100+j) for i,j in L])
g=G.subgraph(max(nx.connected_components(G),key=len));a=sorted(x for x in g if x<100);b=sorted(x for x in g if x>=100)
B=nx.to_numpy_array(g,nodelist=a+b)[:len(a),len(a):];P,s=polaire(B);assert max(dict(g.degree()).values())==3
print(len(g),"atomes, connexe : p =",round(P[B>0].min(),6)," plus petite valeur singuliere",round(s[-1],4))
P,s=polaire(biadj("G?zTf_")[1]);B=biadj("G?zTf_")[1];print("8 atomes, degre 4 : p =",P[B>0].min(),"=-1/sqrt(13)")
# 32 atomes (trouve par le relecteur)
E="0,0 0,2 0,11 1,4 1,14 2,3 2,11 2,15 3,3 3,7 3,9 4,12 4,13 4,15 5,5 5,12 6,5 6,10 6,13 7,4 7,6 7,10 8,8 8,9 8,15 9,0 9,8 9,11 10,1 10,3 10,8 11,0 11,2 11,7 12,1 12,2 12,9 13,6 13,14 14,6 14,13 15,1 15,5 15,7"
B=np.zeros((16,16))
for e in E.split(): B[tuple(map(int,e.split(",")))]=1
P,s=polaire(B);g=nx.Graph([(i,100+j) for i,j in zip(*np.nonzero(B))]);assert max(dict(g.degree()).values())==3 and nx.is_connected(g) and len(g)==32
print("32 atomes : p =",round(P[0,0],6),"det",round(np.linalg.det(B)),"sigma min",round(s[-1],4))
# certificat exact, 10 atomes : E convexe en w, E(1.01) < E(1) donc p < 0
import sympy as sp
x=sp.symbols("x");g,B=biadj("I?BD?pW[?");a,b=map(sorted,nx.bipartite.sets(g));d=(3,8) if 3 in a else (8,3)
def enc(w):
    M=sp.Matrix(B.astype(int).tolist());M[a.index(d[0]),b.index(d[1])]=w
    iv=sp.Poly((M*M.T).charpoly(x).as_expr(),x,domain="QQ").intervals(eps=sp.Rational(1,10**14))
    from fractions import Fraction as F; from math import isqrt
    lo=hi=0
    for (l,h),m in iv:
        l=F(int(l.p),int(l.q));h=F(int(h.p),int(h.q));N=10**12
        lo+=2*m*F(isqrt(int(l*N*N)),N);hi+=2*m*F(isqrt(int(h*N*N))+1,N)
    assert sum(m for _,m in iv)==5
    return lo,hi
e1,e2=enc(sp.Integer(1)),enc(sp.Rational(101,100));assert e2[1]<e1[0]
print("certificat 10 atomes : E(1) >=",float(e1[0]),"> E(1.01) <=",float(e2[1]))
# theoreme 4 : pire occupation, toutes les aretes sans carre a leurs bouts, n <= 12
import subprocess,shutil,os
G=shutil.which("geng") or ""
if os.path.exists(G):
    mi={}
    for n in range(4,13):
        for l in subprocess.run([G,"-cqb","-D3",str(n)],capture_output=True).stdout.split():
            g,B=biadj(l.decode());U,s,V=np.linalg.svd(B);r=int((s>1e-8).sum())
            F=U[:,:r]@V[:r]-np.outer(np.linalg.norm(U[:,r:],axis=1),np.linalg.norm(V[r:],axis=0))
            c=B@B.T;np.fill_diagonal(c,0);k=B.T@B;np.fill_diagonal(k,0)
            ok=(c.max(1,initial=0)<2)[:,None]&(k.max(1,initial=0)<2)[None,:]&(B>0)
            for i,j in zip(*np.nonzero(ok)):
                t=tuple(sorted((int(B[i].sum()),int(B[:,j].sum()))));mi[t]=min(mi.get(t,9),F[i,j])
            if r==len(B)==len(B.T): assert F[B>0].min()>=1/7**.5-4/7
    assert mi[3,3]>=1/5**.5-.4 and min(mi.values())>.0166
    print("theoreme 4, n <= 12, minimum par degres :",{k:round(float(v),4) for k,v in sorted(mi.items())})
