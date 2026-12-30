import json,random
from corr import *
B='../scripts/'
d=json.load(open(B+'solution.json')); S=Super(d['H']); col=[0]*S.N
for p,t,c in d['uns']:
    i=AUC[tuple(p)]; assert TY[i]==t; col[S.id((i,c))]=1
print('solution.json: mailles',S.n,'uns',sum(col),'h,P,cond',analyse(S,col))
print('  A-A,B-B',[sum(col[a]==col[b]==v for a,b in S.edges) for v in (0,1)])
d=json.load(open(B+'composition-27-19/ordre-222.json')); print({k:v for k,v in d.items() if k!='Pn'}); S=Super([[2,0,0],[0,2,0],[0,0,2]]); col=[0]*S.N
for i,t in d['Pn']: col[S.id((A2M[i],t))]=1
print('ordre-222:',analyse(S,col),'Pn-Pn,T-T',[sum(col[a]==col[b]==v for a,b in S.edges) for v in (1,0)],'Pn par maille',[sum(col[46*k:46*k+46]) for k in range(8)],'Pn par type',Counter(TY[v%46] for v in range(S.N) if col[v]))
# identite et inegalites sur arrangements aleatoires (y compris mailles repliees)
r=random.Random(1); k=0; eq=0
for H in ([[1,0,0],[0,1,0],[0,0,1]],[[1,0,0],[0,1,0],[0,0,2]],[[1,0,1],[0,1,1],[0,0,4]],[[2,0,0],[0,2,0],[0,0,2]]):
    S=Super(H)
    for _ in range(400):
        p=r.random(); col=[int(r.random()<p) for _ in range(S.N)]
        for _ in range(r.randrange(3)*S.N):   # descente partielle
            v=r.randrange(S.N); nbv=[(b if a==v else a) for a,b in S.edges if v in(a,b)] if S.n<3 else None
            if nbv and sum(col[w]==col[v] for w in nbv)>=2: col[v]^=1
        h,_,c=analyse(S,col); assert (h==17*S.n)==all(c); k+=1
print('identite h=17+d/4+3/4(x-paires)+ecarts verifiee sur',k,'arrangements')
# exhaustif local : ecart de (3) sur tous les coloriages du voisinage de chaque ii ; x_f >= paires sur chaque D
def adjc(u): return nb(u)
T=[c for c in P5 if any(TY[j]=='c' for j,_ in c)]; Dp=[c for c in P5 if all(TY[j]!='c' for j,_ in c)]
z=Counter()
for (a,b,dv) in [e for e in E if te(e)=='ii']:
    u,v=(a,O),(b,dv); TT=[]
    for c in T:
        for t in itertools.product((-2,-1,0,1,2),repeat=3):
            q=[(j,add(w,t)) for j,w in c]
            if u in q and v in q: TT.append(q)
    assert len(TT)==3; sites=sorted({w for q in TT for w in q}); ix={w:i for i,w in enumerate(sites)}
    ck=[];ikk=set()
    for q in TT:
        for m in range(5):
            e=(q[m],q[(m+1)%5]); ty=''.join(sorted(TY[e[0][0]]+TY[e[1][0]]))
            if ty=='ck': ck.append(e)
            if ty=='ik': ikk.add(frozenset(e))
    assert len(ikk)==6 and len(ck)==6
    for x in itertools.product((0,1),repeat=len(sites)):
        ho=lambda e:x[ix[e[0]]]==x[ix[e[1]]]
        n=[sum(x[ix[w]]==x[ix[s]] for w in nb(s) if TY[w[0]]=='k') for s in(u,v)]
        U=ho((u,v)); g=sum(map(ho,ck)); s4=4*U+2*g+3*(n[0]*(n[0]-1)//2+n[1]*(n[1]-1)//2)-4+n[0]+n[1]; assert s4>=0
        if s4==0: z[(int(U),g,tuple(n))]+=1
print('cas d egalite de (3) (u,gamma,(ns,ns\')) :',dict(z),'sites du voisinage',len(sites))
for c in Dp:
    for x in itertools.product((0,1),repeat=5):
        ho=[x[m]==x[(m+1)%5] for m in range(5)]; pa=sum(TY[c[m][0]]=='i' and ho[m] and ho[m-1] for m in range(5)); assert (sum(ho)-1)//2>=pa
print('x_f >= paires : ok')
# poids
def grp():
    G=[]
    for pe in itertools.permutations(range(3)):
        for sg in itertools.product((1,-1),repeat=3):
            for sh in (0,.5):
                im=[]
                for q in XY:
                    w=np.array([sg[k]*q[pe[k]]+sh for k in range(3)]); m=[(i,tuple(int(round(v)) for v in w-p)) for i,p in enumerate(XY) if np.abs((w-p)-np.round(w-p)).max()<1e-6]; im.append(m[0] if m else None)
                if None not in im: G.append((pe,sg,im))
    return G
G=grp(); print('groupe',len(G))
def act(g,u): pe,sg,im=g; return im[u[0]][0],add(im[u[0]][1],tuple(sg[k]*u[1][pe[k]] for k in range(3)))
for g in G:
    assert {ekey(act(g,(a,O)),act(g,(b,t))) for a,b,t in E}==set(E)
for f in ('poids-mu1.json','poids-mu1.3.json'):
    d=json.load(open(B+'composition-27-19/'+f)); s=[((A2M[i],tuple(t)),w) for i,t,w in d['sites']]; D_=d['D']
    assert len({u for u,_ in s})==len(s)
    for a,b,_ in d['aretes']: assert s[b][0] in nb(s[a][0])
    assert len({frozenset(e[:2]) for e in d['aretes']})==len(d['aretes'])
    W=Counter();Q=Counter()
    for (i,t),w in s: W[TY[i]]+=w
    for a,b,w in d['aretes']: Q[''.join(sorted(TY[s[a][0][0]]+TY[s[b][0][0]]))]+=w
    print(f,d['mu'],D_,len(s),len(d['aretes']),'sommes/D',{k:v/D_ for k,v in W.items()},{k:v/D_ for k,v in Q.items()},'exact',all(W[t]*d['mu'][1]==D_*d['mu'][0]*c for t,c in Counter(TY).items()) and all(Q[t]==D_*c for t,c in Counter(map(te,E)).items()))
    print('  min/max a',min(w for _,w in s),max(w for _,w in s),'min/max b',min(e[2] for e in d['aretes']),max(e[2] for e in d['aretes']),'nuls a,b',sum(w==0 for _,w in s),sum(e[2]==0 for e in d['aretes']))
    # comptage direct de la moyenne : poids recu par chaque site/liaison sous les 48 elements, a translation pres
    rs=Counter();re=Counter()
    for g in G:
        for u,w in s: rs[act(g,u)[0]]+=w
        for a,b,w in d['aretes']: re[ekey(act(g,s[a][0]),act(g,s[b][0]))]+=w
    print('  poids recus sites/D',{v/D_ for v in rs.values()},len(rs),'liaisons/D',{v/D_ for v in re.values()},len(re))
    ind={frozenset((s[a][0],s[b][0])) for a,b,_ in d['aretes']}; full={frozenset((u,w)) for u,_ in s for w in nb(u) if w in {x for x,_ in s}}
    print('  liaisons du reseau entre sites de l amas absentes :',len(full-ind))
    C=np.array([XY[i]+np.array(t) for (i,t),_ in s]); print('  centre',C.mean(0).round(3),'rayon',np.linalg.norm(C-C.mean(0),axis=1).max().round(3))
    json.dump({'n':len(s),'w':[w for _,w in s],'e':d['aretes'],'D':D_,'mu':d['mu']},open('./'+f,'w'))
