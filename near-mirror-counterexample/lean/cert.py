from gen import *
import pickle
def surv(r,w,j,mask0):
    unc={(s,t) for s in range(n) for t in range(s,n) if s not in mask0 and t not in mask0}
    out=[]
    while unc:
        s,t=min(unc) if len(out)%2 else max(unc)
        I={v for v in range(n) if v not in(s,t) and not {s,t}&set(nb[v])}
        P=paths(r,I)
        val={x:run(r,w,j,p)[1] for x,p in P.items()}
        best=None
        inv=defaultdict(list)
        for x,y in val.items(): inv[y].append(x)
        c=[]
        for x,y in val.items():
            if y in val and val[y]!=x: c.append((P[x],P[y]))
            for k in range(3):
                z=nb[x][k]
                if z in I:
                    y2=run(r,w,j,P[x]+[k])[1]
                    if y2!=val[z]: c.append((P[x]+[k],P[z]))
        for y,xs in inv.items():
            if len(xs)>1: c.append((P[xs[0]],P[xs[1]]))
        assert c,(r,w,j,s,t)
        best=max(c,key=lambda ab:(lambda m:sum(1 for (s,t) in unc if s not in m and t not in m))(cl(visited(r,ab[0])+visited(r,ab[1]))))
        m=cl(visited(r,best[0])+visited(r,best[1])); out.append(best)
        unc={(s,t) for (s,t) in unc if s in m or t in m}
    return out
cand=[]
for r in range(n):
    for R in(4,5):
        m,ch,left=explore(r,R)
        if len(left)<=11: cand.append((r,R,m,ch,sorted(left)))
unc={(s,t) for s in range(n) for t in range(s,n)}; regs=[]
while unc:
    b=max(cand,key=lambda c:sum(1 for (s,t) in unc if s not in c[2] and t not in c[2])/(3+len(c[4])))
    regs.append(b); unc={(s,t) for (s,t) in unc if s in b[2] or t in b[2]}
print(len(regs),[(b[0],b[1],len(b[4])) for b in regs])
C=[]
for r,R,m,ch,left in regs:
    # masque = union des boules des mots choisis
    m2=set(cl([r]))
    for A,B in ch: m2|=cl(visited(r,A)+visited(r,B))
    sv=[(w,j,surv(r,w,j,m2)) for w,j in left]; C.append((r,m2,ch,sv)); print(r,len(m2),len(ch),[(w,j,len(c)) for w,j,c in sv],flush=True)
pickle.dump((nb,C),open('cert.pkl','wb'))
