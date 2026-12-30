# Cages C3 par enroulement a trois bras, puis recherche de bascules (Stone-Wales) donnant une presque-symetrie d'ordre 6
import sys, itertools
def wind(degs,start,end):
    """degs: degres des orbites; start/end 'h' (hexagone sur l'axe) ou 'v' (atome). Rend rot: listes cycliques non ordonnees -> aretes"""
    E=set(); 
    def add(p,sp,q,sq):
        for k in range(3):
            a=(p,(sp+k)%3); b=(q,(sq+k)%3)
            if a==b or frozenset((a,b)) in E: return False
            E.add(frozenset((a,b)))
        return True
    N=len(degs); rem=list(degs)
    if start=='h':
        for k in range(3):
            E.add(frozenset((('P',0),(0,k)))); E.add(frozenset((('P',0),(1,k))))
        if not(add(0,0,1,0) and add(1,0,0,1)): return None
        rem[0]-=3; rem[1]-=3; dq=[(0,0),(1,0)]; i=2
    else:
        if not add(0,0,0,1): return None
        rem[0]-=2; dq=[(0,0)]; i=1
    while i<N:
        if not dq: return None
        q,s=dq[-1]
        # relie a la fin et au debut decale
        def con(q,s):
            if rem[q]<=0: return False
            rem[q]-=1; rem[i]-=1
            return add(i,0,q,s)
        if not con(q,s): return None
        q2,s2=dq[0]
        if not con(q2,s2+1): return None
        while dq and rem[dq[0][0]]==0:
            dq.pop(0)
            if not dq: break
            if not con(dq[0][0],dq[0][1]+1): return None
        while dq and rem[dq[-1][0]]==0:
            dq.pop()
            if not dq: break
            if not con(*dq[-1]): return None
        if rem[i]<0: return None
        dq.append((i,0)); i+=1
        if len(dq)==1:
            if not add(i-1,0,i-1,1): return None
            rem[i-1]-=2
            if rem[i-1]<0: return None
    if end=='h':
        if len(dq)!=2 or any(rem[q]!=1 for q,_ in dq): return None
        for q,_ in dq:
            for k in range(3): E.add(frozenset((('Q',0),(q,k))))
    else:
        if len(dq)!=1 or rem[dq[0][0]]!=0: return None
    return E
def embed(E):
    adj={}
    for e in E:
        a,b=tuple(e); adj.setdefault(a,set()).add(b); adj.setdefault(b,set()).add(a)
    V=sorted(adj,key=str); ix={v:i for i,v in enumerate(V)}
    A=[{ix[w] for w in adj[v]} for v in V]
    n=len(A)
    if sum(map(len,A))!=6*n-12: return None
    rot=[None]*n
    for v in range(n):
        if len(A[v]) not in(5,6): return None
        # lien = cycle (pas de triangle separateur dans un dual de fullerene)
        nb={w:A[v]&A[w] for w in A[v]}
        if any(len(x)!=2 for x in nb.values()): return None
        c=[min(nb)]; p=None
        while True:
            nx=[x for x in nb[c[-1]] if x!=p]; p=c[-1]
            x=min(nx) if len(c)==1 else nx[0]
            if x==c[0]: break
            c.append(x)
        if len(c)!=len(nb): return None
        rot[v]=c
    # orientation coherente
    seen={0}; st=[0]
    while st:
        v=st.pop(); c=rot[v]
        for i,w in enumerate(c):
            nxt=c[(i+1)%len(c)]          # triangle v,w,nxt ; chez w, nxt puis v
            r=rot[w]; ok=r[(r.index(nxt)+1)%len(r)]==v
            if w in seen:
                if not ok: return None
            else:
                if not ok: rot[w]=r[::-1]
                seen.add(w); st.append(w)
    return rot if len(seen)==n else None
def ipr(rot): return all(len(rot[w])==6 for v,r in enumerate(rot) if len(r)==5 for w in r)
def flips(rot):
    for A,r in enumerate(rot):
        if len(r)!=6: continue
        for i,B in enumerate(r):
            if B<A or len(rot[B])!=6: continue
            C,D=r[(i+1)%6],r[i-1]
            if len(rot[C])==5==len(rot[D]): yield A,B,C,D
def flip(rot,A,B,C,D):
    R=[list(r) for r in rot]
    R[A].remove(B); R[B].remove(A)
    for x,y in((C,D),(D,C)):
        r=R[x]; i,j=r.index(A),r.index(B)
        k=max(i,j) if abs(i-j)==1 else 0
        r.insert(k,y)
    return R
def iso(X,Y,u,v,j,s):
    m={u:v}; inv={v:u}; st=[(u,0,v,j)]
    while st:
        x,i,y,k=st.pop(); a,b=X[x],Y[y]; D=len(a)
        if len(b)!=D: return None
        for t in range(D):
            p,q=a[(i+t)%D],b[(k+s*t)%D]
            if p in m:
                if m[p]!=q: return None
            elif q in inv: return None
            else:
                m[p]=q; inv[q]=p; st.append((p,X[p].index(x),q,Y[q].index(y)))
    return m
def isos(X,Y):
    # racine: sommet de degre 5
    u=next(i for i,r in enumerate(X) if len(r)==5)
    for v,r in enumerate(Y):
        if len(r)==5:
            for j in range(5):
                for s in(1,-1):
                    m=iso(X,Y,u,v,j,s)
                    if m: yield s,m
def order(m):
    p=dict(m); o=1
    while any(k!=v for k,v in p.items()):
        p={k:m[v] for k,v in p.items()}; o+=1
    return o
def test(F):
    """bascules de F redonnant F: (arete, sens, ordre)"""
    return [((A,B),s,order(m)) for A,B,C,D in flips(F) for s,m in isos(flip(F,A,B,C,D),F)]
if __name__=='__main__':
    lo,hi=int(sys.argv[1]),int(sys.argv[2]); tot=0; found=0
    for n in range(lo,hi+1,2):
        nf=n//2+2; cK=set(); 
        for st,en in(('h','h'),('h','v'),('v','h'),('v','v')):
            r=nf-(st=='h')-(en=='h')
            if r%3: continue
            N=r//3
            for P in itertools.combinations(range(N),4):
                d=[6]*N
                for p in P: d[p]=5
                E=wind(d,st,en)
                if not E: continue
                K=embed(E)
                if not K or not ipr(K): continue
                tot+=1
                for A,B,C,D in flips(K):
                    F=flip(K,A,B,C,D)
                    if not ipr(F): continue
                    t=test(F)
                    if t and not any(s==-1 and o==2 for _,s,o in t) and sum(1 for _ in isos(F,F))==1:
                        found+=1; print('CONTRE',n,st,en,P,(A,B),t,flush=True); break
        print(n,'cages C3 vues',tot,'trouves',found,flush=True)
