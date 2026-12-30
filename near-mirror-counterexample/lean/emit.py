import pickle,json
from gen import nb,n,J
nb_,C=pickle.load(open('cert.pkl','rb')); assert nb_==nb
T=sum(nb[x][i]<<(8*(3*x+i)) for x in range(n) for i in range(3))
mask=lambda m:sum(1<<v for v in m)
from gen import cl,visited
def L(xs,f=str): return '['+', '.join(map(f,xs))+']'
def pr(ab): return f'({L(ab[0])}, {L(ab[1])})'
regs=[]
for r,m,ch,sv in C:
    svs=[f'({w}, {j}, {L([(mask(cl(visited(r,A)+visited(r,B))),(A,B)) for A,B in c],lambda q:f"({q[0]}, {pr(q[1])})")})' for w,j,c in sv]
    regs.append(f'  ⟨{r}, {mask(m)},\n   {L(ch,pr)},\n   {L(svs)}⟩')
# ordre pour l'asymetrie : glouton, ferme les faces
F=J['faces']
def order(r):
    asg=[r];A={r};out=[]
    while len(A)<n:
        best=None
        for v in range(n):
            if v in A: continue
            b=[y for y in nb[v] if y in A]
            if not b: continue
            fc=max(sum(u in A for u in f)-len(f) for f in F if v in f)
            key=(len(b),fc,-asg.index(b[0]) if 0 else asg.index(b[-1]))
            if best is None or key>best[0]: best=(key,v,b)
        _,v,b=best; p=b[0]; s=[y for y in nb[p] if y in A]
        out.append((v,p,b[1:],s)); A.add(v); asg.append(v)
    return out
def count(r,o,lim=10**6):
    S=[set(x) for x in nb]; c=0
    for w in range(n):
        st=[(0,{r:w})]
        while st:
            i,a=st.pop(); c+=1
            if i==len(o): assert all(k==v for k,v in a.items()); continue
            v,p,b,s=o[i]
            for x in nb[a[p]]:
                if all(x in S[a[y]] for y in b) and all(a[y]!=x for y in s): st.append((i+1,{**a,v:x}))
            if c>lim: return c
    return c
best=min(((count(r,order(r),40000),r) for r in range(0,128,4))); print(best); r0=best[1]; o=order(r0)
# phi explicite
import sys; sys.path.insert(0,'/mnt/project-files/fullerenes-presque-miroirs/scripts')
import verif
adj=[set(x) for x in nb]; allv=frozenset(range(n)); V=allv-{29,30}; W=allv-{35,36}
ph=list(verif.isos(V,W,adj,verif.colors(V,adj),verif.colors(W,adj))); assert len(ph)==1; ph=ph[0]
PH=sum(ph.get(x,0)<<(8*x) for x in range(n))
open('data.lean','w').write(f"""def T : Nat := {T}
def phiTable : Nat := {PH}
def regions : List Region := [
{(","+chr(10)).join(regs)}]
def root0 : Nat := {r0}
def order0 : List (Nat × Nat × List Nat × List Nat) :=
  {L(o,lambda q:f"({q[0]}, {q[1]}, {L(q[2])}, {L(q[3])})")}
""")
