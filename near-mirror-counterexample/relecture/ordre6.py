# Structure des 4 cages : suite g_k, T' connexe, liaisons basculables, hypothese (H), pentagones au bout.
import sys,json; sys.dont_write_bytecode=True; sys.path.insert(0,'../scripts')
from recherche import flips,flip,isos,order
for nm in ('128A','128B','198A','198B'):
    J=json.load(open(f'../scripts/cage{nm}.json')); fs=J['faces']; n=len(J['voisins'])
    at=[[] for _ in range(n)]
    for k,f in enumerate(fs):
        for x in f: at[x].append(k)
    rot=[]
    for k,f in enumerate(fs): rot.append([next(j for j in at[a] if j!=k and j in at[b]) for a,b in zip(f,f[1:]+f[:1])])
    # orientation coherente
    seen={0}; st=[0]
    while st:
        v=st.pop(); c=rot[v]
        for i,w in enumerate(c):
            x=c[(i+1)%len(c)]; r=rot[w]; ok=r[(r.index(x)+1)%len(r)]==v
            if w in seen: assert ok
            else:
                if not ok: rot[w]=r[::-1]
                seen.add(w); st.append(w)
    fl=list(flips(rot)); inc={}
    for f in fl:
        for x in f: inc[x]=inc.get(x,0)+1
    H=max(inc.values())==1
    print(nm,'liaisons basculables',len(fl),'(H) vraie ?',H)
    for A,B,C,D in fl:
        for s,m in isos(flip(rot,A,B,C,D),rot):
            g=[]; x=frozenset((C,D))
            while x!=frozenset((A,B)): x=frozenset(m[y] for y in x); g.append(tuple(sorted(x)))
            print('  bascule',(A,B),'sens',s,'ordre (faces)',order(m),"suite g",g)
