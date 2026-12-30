import json,itertools,sys
J=json.load(open('/mnt/project-files/fullerenes-presque-miroirs/scripts/cage128A.json'))
F=[list(f) for f in J['faces']]; n=128
from collections import defaultdict,deque
e2f=defaultdict(list)
for k,f in enumerate(F):
    for a,b in zip(f,f[1:]+f[:1]): e2f[frozenset((a,b))].append(k)
done={0};st=[0]
while st:
    k=st.pop();f=F[k]
    for a,b in zip(f,f[1:]+f[:1]):
        j=[x for x in e2f[frozenset((a,b))] if x!=k][0];h=F[j]
        if j not in done:
            if (a,b) in list(zip(h,h[1:]+h[:1])): h.reverse()
            done.add(j);st.append(j)
nx={}
for f in F:
    L=len(f)
    for i in range(L): nx[(f[i],f[i-1])]=f[(i+1)%L]
nb=[]
for v in range(n):
    a=min(J['voisins'][v]); r=[a,nx[(v,a)]]; r.append(nx[(v,r[1])]); assert nx[(v,r[2])]==a and sorted(r)==J['voisins'][v]; nb.append(r)
def step(s,k):
    x,y,j=s; x2=nb[x][k]; y2=nb[y][(j+2*k)%3]
    return x2,y2,(nb[y2].index(y)+nb[x2].index(x))%3
def run(r,w,j,W):
    s=(r,w,j)
    for k in W: s=step(s,k)
    return s
def visited(r,W):
    v=[r]
    for k in W: v.append(nb[v[-1]][k])
    return v
def cl(vs): return set(vs)|{y for x in vs for y in nb[x]}
def dist(r):
    d={r:0};q=deque([r])
    while q:
        x=q.popleft()
        for y in nb[x]:
            if y not in d:d[y]=d[x]+1;q.append(y)
    return d
def contra(p,q): (a,b),(c,d)=p,q; return (a==c and b!=d) or (b==c and d!=a) or (b==d and a!=c)
def paths(r,allowed):
    """arbre BFS dans allowed (sommets interieurs): sommet -> mot"""
    P={r:[]};q=deque([r])
    while q:
        x=q.popleft()
        for k in range(3):
            y=nb[x][k]
            if y in allowed and y not in P: P[y]=P[x]+[k];q.append(y)
    return P
def explore(r,R):
    """interieurs: boule rayon R; pour chaque image, contradiction par aretes hors arbre"""
    d=dist(r); I={v for v in d if d[v]<=R}; P=paths(r,I)
    # mots : pour chaque arete x-y de I, mot P[x]+[k] qui arrive en y : compare a P[y]
    menu=[(P[x]+[k],P[nb[x][k]]) for x in I for k in range(3) if nb[x][k] in I and P[nb[x][k]]!=P[x]+[k] and P[x]!=P[nb[x][k]]+[nb[nb[x][k]].index(x)]]
    menu+= [(P[x],P[y]) for x in I for y in I if x!=y and len(P[x])<=2 and len(P[y])<=2]
    cov=[]
    for A,B in menu:
        cov.append({(w,j) for w in range(n) for j in range(3) if contra(run(r,w,j,A)[:2],run(r,w,j,B)[:2])})
    allp={(w,j) for w in range(n) for j in range(3)}; left=set(allp); ch=[]
    while left:
        i=max(range(len(menu)),key=lambda i:(len(cov[i]&left),-len(menu[i][0])-len(menu[i][1])))
        if not cov[i]&left: break
        ch.append(menu[i]); left-=cov[i]
    return cl(I),ch,left
if __name__=='__main__':
    for r in range(0,128,9):
        for R in(3,4,5):
            m,ch,left=explore(r,R); print(r,R,len(m),len(ch),sorted(left)[:8],len(left))
