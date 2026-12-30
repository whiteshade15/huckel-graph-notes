# usage : python3 enumeration.py -cqb|-cqbf n0 n1 [degre max] (geng de nauty) ; bipartis connexes ; P0 = noyau occupe a parts egales ; f : sans cycle de 4
# neg = nombre de graphes ayant une arete d'ordre < 0, zero = min nul a 1e-9 pres
import sys,subprocess,numpy as np,networkx as nx,collections
import shutil;G=shutil.which('geng') or 'geng'
opt=sys.argv[1];n0,n1=int(sys.argv[2]),int(sys.argv[3])
for n in range(n0,n1+1):
    cnt=0;c=collections.Counter();best={}
    for l in subprocess.Popen([G,opt,'-D'+(sys.argv[4] if len(sys.argv)>4 else '3'),str(n)],stdout=subprocess.PIPE).stdout:
        s=l.decode().strip()
        g=nx.from_graph6_bytes(l.strip());a,b=nx.bipartite.sets(g);a=sorted(a);b=sorted(b)
        B=nx.to_numpy_array(g)[np.ix_(a,b)]
        U,sv,V=np.linalg.svd(B,full_matrices=False);r=int((sv>1e-8).sum())
        assert r==len(sv) or sv[r]<1e-11
        assert sv[r-1]>1e-4
        P=np.where(B>0,U[:,:r]@V[:r],9)
        k='nul<=1' if n-2*r<=1 else 'nul>=2'
        m=P.min();c[k]+=1;c[k,'neg']+=m<-1e-9;c[k,'zero']+=abs(m)<=1e-9
        best.setdefault(k,[]).append((round(float(m),6),s))
    print(n,dict(c),{k:sorted(v)[:3] for k,v in best.items()},flush=True)
