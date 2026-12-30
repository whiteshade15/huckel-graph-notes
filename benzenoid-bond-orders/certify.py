"""python3 certify.py fichier [...] : verification exacte (entiers) des bornes sur l'ordre de liaison des benzenoides.
Fichier : ligne 1 = K, sens (low|up), cible T (fraction) ; lignes suivantes = polynomes entiers c_0..c_K (a diviser par 2^S).
1) polynomes : low  c(x)+T <= -1 sur [-3,0], <= 1 sur [0,3] ; up  c(x)-T <= 1 sur [-3,0], <= -1 sur [0,3] (Sturm, sympy).
2) arbre complet des voisinages : chaque hexagone est present, absent ou inconnu ; les nombres de marches m_k sont croissants
   en les hexagones presents, donc encadres par L_k (inconnus absents) et U_k (inconnus presents) ; un noeud est clos si
   un polynome verifie sum c_k*(L_k si c_k>0, U_k sinon) >= 0. Programme ecrit sans reprendre celui de la recherche."""
import sys
from fractions import Fraction as Fr
import sympy as sp
from multiprocessing import Pool
S=60
def lire(f):
    l=[x.split() for x in open(f) if x.strip()];return int(l[0][0]),l[0][1],Fr(l[0][2]),[tuple(map(int,x)) for x in l[1:]]
def poly_ok(a):
    c,sens,T=a;x=sp.symbols('x');q=[Fr(z,2**S) for z in c];q[0]+=T if sens=='low' else -T
    b=(-1,1) if sens=='low' else (1,-1)
    for (lo,hi),m in zip(((-3,0),(0,3)),b):
        r=[-z for z in q];r[0]+=m                                  # r = m - q doit etre > 0 sur [lo,hi]
        p=sp.Poly([sp.Rational(z.numerator,z.denominator) for z in reversed(r)],x,domain='QQ')
        if p.eval((lo+hi)/sp.Integer(2))<=0 or p.count_roots(lo,hi)!=0: return False
    return True
class Reseau:
    """hexagons = paires (a,b) ; un sommet = triplet d'hexagones deux a deux voisins ; arete = deux hexagones communs"""
    def __init__(s,K):
        N=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
        hx=lambda h:[(h[0]+a,h[1]+b) for a,b in N]
        def vois(t):
            r=[]
            for z in t:
                p=[h for h in t if h!=z];w=[h for h in hx(p[0]) if h in hx(p[1]) and h!=z];
                if len(w)!=1: sys.exit('geometry')
                r.append((frozenset(p+w),tuple(sorted(p))))
            return r
        P,Q=(0,0),(1,0);w=[h for h in hx(P) if h in hx(Q)]
        s.sv=[frozenset((P,Q,h)) for h in w];dist={z:0 for z in s.sv};f=list(s.sv)
        for z in f:
            if dist[z]<(K+1)//2:
                for y,_ in vois(z):
                    if y not in dist: dist[y]=dist[z]+1;f.append(y)
        s.id={z:i for i,z in enumerate(f)};s.n=len(f);best={};E=[]
        for z in f:
            for y,p in vois(z):
                if y in dist and dist[z]+dist[y]+1<=K:              # arete utile a une marche de longueur <= K
                    E.append((s.id[z],s.id[y],p))
                    for h in p: best[h]=min(best.get(h,99),dist[z]+dist[y])
        pos=lambda h:((h[0]+h[1]/2-.5)**2+.75*h[1]**2)
        s.hex=sorted(best,key=lambda h:(best[h],round(pos(h),6),h));
        if set(s.hex[:2])!={P,Q}: sys.exit('hexagon order')
        ih={h:i for i,h in enumerate(s.hex)};s.E=[(a,b,ih[p[0]],ih[p[1]]) for a,b,p in E];s.K=K
    def marches(s,on):
        adj=[[] for _ in range(s.n)]
        for a,b,h,g in s.E:
            if on[h] or on[g]: adj[a].append(b)
        X=[]
        for d in (0,1):
            v=[0]*s.n;v[d]=1;Y=[v]
            for _ in range((s.K+1)//2):
                w=[0]*s.n
                for i,z in enumerate(v):
                    if z:
                        for j in adj[i]: w[j]+=z
                v=w;Y.append(v)
            X.append(Y)
        dot=lambda a,b:sum(p*q for p,q in zip(a,b) if p)
        return [dot(X[0][k//2],X[0][k//2])+dot(X[1][k//2],X[1][k//2]) if k%2==0 else 2*dot(X[0][k//2],X[1][k-k//2]) for k in range(s.K+1)]  # = 2 m_k
def clos(R,pool,st):
    n=len(R.hex);L=R.marches([i<len(st) and st[i]==1 for i in range(n)]);U=R.marches([i>=len(st) or st[i]==1 for i in range(n)])
    for i,c in enumerate(pool):
        if sum(z*(a if z>0 else b) for z,a,b in zip(c,L,U))>=0:
            if i: pool.insert(0,pool.pop(i))
            return True
    return False
def arbre(a):
    K,pool,racine=a;R=Reseau(K);pool=list(pool);pile=[list(racine)];nb=0;prof=0
    while pile:
        st=pile.pop();nb+=1;prof=max(prof,len(st))
        if len(st)>=2 and st[0]==st[1]==0: continue                 # uv doit etre dans un hexagone
        if clos(R,pool,st): continue
        if len(st)==len(R.hex): return ('ECHEC',st)
        pile+= [st+[0],st+[1]]
    return nb,prof
if __name__=='__main__':
    import itertools
    with Pool(4) as P:
        for f in sys.argv[1:]:
            K,sens,T,pool=lire(f)
            if sens not in ('low','up') or any(len(c)!=K+1 for c in pool): sys.exit('bad file')
            if not all(P.map(poly_ok,[(c,sens,T) for c in pool],chunksize=4)): sys.exit('polynome invalide')
            r=list(P.imap_unordered(arbre,[(K,pool,x) for x in itertools.product((0,1),repeat=8)]))
            if any(x[0]=='ECHEC' for x in r): sys.exit(str(r))
            print(f"{f} : K={K}, {len(pool)} polynomes valides, {sum(x[0] for x in r)} noeuds, profondeur {max(x[1] for x in r)}/{len(Reseau(K).hex)} hexagones : ordre de liaison {'>=' if sens=='low' else '<='} {T}",flush=True)
