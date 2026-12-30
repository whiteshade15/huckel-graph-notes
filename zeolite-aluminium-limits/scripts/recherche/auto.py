from z import *
def bary(n,N):
    M=np.zeros((n,n)); b=np.zeros((n,3))
    for i in range(n):
        for j,t in N[i]: M[i,j]+=1; M[i,i]-=1; b[i]-=np.array(t)
    M[0]=0; M[0,0]=1; b[0]=0
    return np.linalg.solve(M,b)
def autos(n,N):
    """automorphismes (perm, decalages, matrice entiere) du reseau, verifies exactement sur les listes de voisins"""
    p=bary(n,N); P={}
    pos=lambda j,t: p[j]+np.array(t)
    cel={}
    for i in range(n): cel.setdefault(tuple(np.round((p[i]%1)*50).astype(int)%50),[]).append(i)
    def find(q):
        for d in itertools.product((-1,0,1),repeat=3):
            for i in cel.get(tuple((np.round((q%1)*50).astype(int)+d)%50),[]):
                t=np.round(q-p[i])
                if abs(q-p[i]-t).max()<1e-6: return i,tuple(int(x) for x in t)
    base=None
    for i in range(n):
        for c in itertools.combinations(range(4),3):
            B=np.array([pos(*N[i][k])-p[i] for k in c]); d=abs(np.linalg.det(B))
            if base is None or d>base[0]: base=(d,i,c,B)
    d,v,c,B=base; assert d>1e-6; Bi=np.linalg.inv(B); out=[]
    for w in range(n):
        for o in itertools.permutations(range(4),3):
            M=Bi@np.array([pos(*N[w][k])-p[w] for k in o]); Mi=np.round(M)
            if abs(M-Mi).max()>1e-6: continue
            Mi=Mi.astype(int); im=[find((p[i]-p[v])@Mi+p[w]) for i in range(n)]
            if None in im or len({x for x,_ in im})<n: continue
            ok=all({(im[j][0],tuple(int(x) for x in np.array(im[j][1])+np.array(t)@Mi-np.array(im[i][1]))) for j,t in N[i]}==set(N[i2]) for i in range(n) for i2 in [im[i][0]])
            if ok: out.append((im,Mi))
    return out
def orbits(n,N):
    G=autos(n,N); r=list(range(n))
    for i in range(n): r[i]=min(im[i][0] for im,_ in G)
    return len(G),r
if __name__=="__main__":
    D='/root/zeo/x/RASPA2-2.0.4/structures/zeolites/cif/'
    for f in 'MOR_SI FER MEL MFI_SI BEA DDR ITQ-1 MFS MAZ CFI DON ISV ITQ-12 ITQ-3 ITQ-7 MEI SFF STF BOG_SI CON MTW_SI TON'.split():
        n,N,ty,T,A=net(D+f+'.cif'); g,r=orbits(n,N)
        print(f,n,'autos/maille',g,'orbites',sorted(Counter(r).values()) if 0 else sorted([r.count(x) for x in set(r)]),'etiquettes',sorted([ty.count(x) for x in set(ty)]),flush=True)
