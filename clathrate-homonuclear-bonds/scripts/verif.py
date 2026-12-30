# Verifie : (1) les faits d'incidence utilises dans la preuve, (2) l'inegalite locale, (3) la solution a 17 liaisons. Sans dependance.
import json,itertools
from collections import Counter
from reseau import *
C=cycles(); plus=lambda a,b: tuple(x+y for x,y in zip(a,b))
def norm(u,v):
    return min(((u[0],v[0],tuple(b-a for a,b in zip(u[1],v[1])))),((v[0],u[0],tuple(a-b for a,b in zip(u[1],v[1])))))
def E(b): return [(u,v) for u,v in itertools.combinations(b,2) if any(j==v[0] and plus(u[1],t)==v[1] for j,t in N[u[0]])]
ty=lambda e:''.join(sorted((TY[e[0]],TY[e[1]])))
inc={'A':Counter(),'B':Counter()}
for b in C[5]:
    es=[norm(u,v) for u,v in E(b)]; T=Counter(map(ty,es)); assert len(es)==5
    k='A' if T==Counter({'ik':4,'kk':1}) else 'B'; assert k=='A' or T==Counter({'ii':1,'ik':2,'ck':2})
    inc[k].update(es)
    if k=='B':   # une liaison ik a chaque bout de ii
        ii=[e for e in E(b) if ty(norm(*e))=='ii'][0]; assert all(sum(u in e for e in E(b) if ty(norm(*e))=='ik')==1 for u in ii)
al={norm((i,(0,0,0)),(j,t)) for i in range(46) for j,t in N[i]}
assert Counter(map(ty,al))==Counter({'ii':8,'ik':48,'kk':12,'ck':24})
for e in al: assert (inc['A'][e],inc['B'][e])=={'ii':(0,3),'ik':(2,1),'kk':(2,0),'ck':(0,2)}[ty(e)]
# chaque paire de liaisons ik d'un meme site i est dans exactement un pentagone A, et un pentagone A contient deux sites i
pa=Counter()
for b in C[5]:
    es=E(b)
    if sum(TY[u[0]]=='i' for u in b)==2 and sum(TY[u[0]]=='c' for u in b)==0:
        for u in b:
            if TY[u[0]]=='i': pa[u[0],tuple(sorted(tuple((v[0],tuple(x-y for x,y in zip(v[1],u[1])))) for e in es for v in e if u in e and v!=u))]+=1
assert len(pa)==48 and set(pa.values())=={1}
print("faits d'incidence : ok")
mn=None
for u in(0,1):
    for e in itertools.product((0,1),repeat=6):
        n,m=sum(e[:3]),sum(e[3:]); c=sum((1+u+e[j]+e[3+j])%2 for j in range(3))
        v=4*u+2*c+3*(n*(n-1)//2+m*(m-1)//2)+(n+m)-4; assert v>=0,(u,e)
        if v==0: print("egalite : ii homo =",u,"ik homo aux deux bouts :",e[:3],e[3:])
print("inegalite locale : ok (128 cas)")
d=json.load(open(__file__.rsplit('/',1)[0]+'/solution.json')); H=d['H']
def red(t):
    t=list(t)
    for k in range(3):
        q=t[k]//H[k][k]; t=[x-q*y for x,y in zip(t,H[k])]
    return tuple(t)
U={(P.index(tuple(p)),tuple(g)) for p,_,g in d['uns']}; G=list(itertools.product(*[range(H[k][k]) for k in range(3)]))
h=[0,0]
for i in range(46):
    for g in G:
        for j,t in N[i]:
            a,b=(i,g) in U,(j,red(plus(g,t))) in U
            if a==b: h[a]+=1
print("solution : periodes",H,"; mailles",len(G),"; atomes de l'espece 1 :",len(U),"sur",46*len(G),"; liaisons 0-0, 1-1 :",h[0]//2,h[1]//2,"; par maille :",sum(h)/2/len(G)); assert sum(h)==2*17*len(G)
