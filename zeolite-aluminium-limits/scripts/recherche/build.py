from sup import *; from auto import autos; import json,glob; from certify import charge
def ipsol(n,cons,H,tot):
    G=list(itertools.product(*[range(h) for h in H])); m=cp_model.CpModel(); X={(i,g):m.NewBoolVar('') for i in range(n) for g in G}
    for c,b in cons:
        for g in G: m.Add(sum(X[a,tuple(x%h for x,h in zip(add(t,g),H))] for a,t in c)<=b)
    m.Add(sum(X.values())==tot); s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=60; st=s.Solve(m); assert st in(2,4),s.StatusName(st)
    return [[i,list(g)] for (i,g),v in X.items() if s.Value(v)]
HH={'ITQ-1-T':(2,1,1),'BEA-L':(1,1,3),'HEU-L':(1,1,2),'BIK-L':(2,1,1)}
for fn in sorted(glob.glob('cert/*.json')):
    d=json.load(open(fn)); f,k=d['reseau'],d['regle']; n,N,ty,T,A,L,Tk=charge(f); assert [[[j,list(t)] for j,t in x] for x in N]==d['voisins']
    G=autos(n,N); orb=lambda S:(lambda r:r)([frozenset(im[i][0] for im,_ in S) for i in range(n)])
    # generateurs suffisants pour la transitivite sur les orbites
    par=list(range(n)); 
    def fd(x):
        while par[x]!=x: x=par[x]
        return x
    gen=[]
    for im,M in G:
        ch=0
        for i in range(n):
            a,b=fd(i),fd(im[i][0])
            if a!=b: par[max(a,b)]=min(a,b); ch=1
        if ch: gen.append(dict(image=[[j,list(t)] for j,t in im],matrice=M.tolist()))
    assert all(fd(i)==d['orbites'][i] for i in range(n)),f
    H=HH.get(f'{f}-{k}',(1,1,1)); g=Fr(*d['valeur']); tot=g*H[0]*H[1]*H[2]; assert tot.denominator==1
    d.update(reseau=f.replace('_SI',''),symetries=gen,periode=H,aluminium=ipsol(n,L if k=='L' else Tk,H,int(tot)))
    nm=d['reseau']; json.dump(d,open(f'/mnt/project-files/zeolithes-aluminium/scripts/donnees/{nm}-{k}.json','w'),separators=(',',':')); print(nm,k,H,tot,len(gen))
