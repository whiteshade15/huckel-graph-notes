# relaxation locale : lois sur les independants de chaque polyedre, coherentes sur les faces communes
from cl2 import *
from scipy.sparse import lil_matrix,csr_matrix
from collections import defaultdict
pos=[np.array(p) for p in A15[1]]; from fractions import Fraction
P4=[tuple(int(round(4*x)) for x in p) for p in pos]
def xyz(c): return tuple(P4[c[0]][k]+4*c[1][k] for k in range(3))
def lab(x):
    r=tuple(v%4 for v in x); i=P4.index(r); return (i,tuple(v//4 for v in x))
ops=[]
for perm in itertools.permutations(range(3)):
    for sg in itertools.product((1,-1),repeat=3):
        for sh in ((0,0,0),(2,2,2)):
            f=lambda x,p=perm,s=sg,h=sh: tuple(s[k]*x[p[k]]+h[k] for k in range(3))
            try: 
                [lab(f(q)) for q in P4]; ops.append(f)
            except ValueError: pass
print('ops',len(ops))
def act(f,shift,c): return lab(tuple(a+b for a,b in zip(f(xyz(c)),shift)))
def mapto(c,d):
    out=[]
    for f in ops:
        y=f(xyz(c)); s=tuple(a-b for a,b in zip(xyz(d),y))
        if all(v%4==0 for v in s): out.append((f,s))
    return out
def indep(vs):
    vs=list(vs); N=len(vs); ad=[0]*N
    for i in range(N):
        for j in range(N):
            if i!=j and adj(vs[i],vs[j]): ad[i]|=1<<j
    res=[]
    def rec(i,cur,ban):
        if i==N: res.append(cur); return
        rec(i+1,cur,ban)
        if not ban>>i&1: rec(i+1,cur|1<<i,ban|ad[i])
    rec(0,0,0); return vs,res
if __name__=="__main__":
    a=(0,O);c=(2,O); dat={}
    for x,mx in((a,8),(c,9)):
        vs,res=indep(cells[x]); print(x,len(res),max(bin(r).count('1') for r in res)); 
        from collections import Counter; print(Counter(bin(r).count('1') for r in res)); dat[x]=(vs,res)
    # orbites
    reps={}
    var=0; sizev=[]; obj=[]; ov={}
    for x in (a,c):
        vs,res=dat[x]; ix={t:i for i,t in enumerate(vs)}; gs=mapto(x,x); perms=[[ix[frozenset(act(f,s,q) for q in t)] for t in vs] for f,s in gs]
        print('stab',len(gs)); m={}
        for r in res:
            if r in m: continue
            o={sum(1<<p[i] for i in range(len(vs)) if r>>i&1) for p in perms}
            for q in o: m[q]=var
            var+=1; sizev.append(len(o)); obj.append(bin(r).count('1'))
        ov[x]=(vs,ix,res,m)
    M0=min(ov[c][3].values())
    rows=[];rhs=[]
    A=defaultdict(float); R=[]
    row={v:1.0 for v in range(M0)}; R.append((row,1.0)); R.append(({v:1.0 for v in range(M0,var)},1.0))
    seen=set()
    def marg(x,face):   # face: liste de sommets de x -> dict motif -> {var:poids}
        vs,ix,res,m=ov[x]; I=[ix[t] for t in face]; d=defaultdict(lambda:defaultdict(float))
        for r in res: d[tuple(r>>i&1 for i in I)][m[r]]+=1.0/sizev[m[r]]
        return d
    stabc=mapto(c,c)
    done=set()
    for d in near(c):
        if d in done: continue
        for f,s in stabc: done.add(act(f,s,d))
        face=sorted(cells[c]&cells[d],key=lambda t:sorted(t)); x=a if d[0]<2 else c
        f,s=mapto(d,x)[0]; face2=[frozenset(act(f,s,q) for q in t) for t in face]
        m1=marg(c,face);m2=marg(x,face2)
        for k in set(m1)|set(m2):
            r=defaultdict(float)
            for v,w in m1[k].items(): r[v]+=w
            for v,w in m2[k].items(): r[v]-=w
            R.append((r,0.0))
    print('var',var,'contraintes',len(R))
    Mx=lil_matrix((len(R),var)); 
    for i,(r,_) in enumerate(R):
        for v,w in r.items(): Mx[i,v]=w
    co=[-(2 if v<M0 else 6)*obj[v]/4 for v in range(var)]
    r=linprog(co,A_eq=Mx.tocsr(),b_eq=[q for _,q in R],bounds=(0,None),method='highs'); print(r.status,-r.fun)
    sup=[(sizev[v],obj[v],round(r.x[v],4)) for v in range(var) if r.x[v]>1e-7]; print(sup[:20])
