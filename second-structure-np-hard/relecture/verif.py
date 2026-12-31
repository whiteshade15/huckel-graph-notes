"""Independent check of note.md, written from its text only (reduction.py is NOT imported, no ILP solver).
Run:  python3 verif.py > verif.txt        needs networkx only.
A  system of section 3: ALL solutions by own backtracking, compared with ALL exact covers (bijection expected)
B  tiles of section 4: graph properties; exact certificate that order = N * (uses of Q_1)
C  real assembly: exhaustive bond-by-bond growth from one tile at order <= N using only the rule "a meets a^",
   then isomorphism with G (Weisfeiler-Leman hash, VF2 when hashes agree); no linear system used
D  random pairing of arms from tile multisets of order N: result does not depend on the pairing
E  X3C -> RX3C (exactly three, no repeated triple) reduction proposed in rapport.md, brute force
F  short alternative pot (hub M) proposed in rapport.md: all compositions, order identity, isomorphism"""
import itertools, random, sys, time
from collections import Counter, defaultdict
from fractions import Fraction
import networkx as nx
sys.setrecursionlimit(10**6); random.seed(7); t0=time.time()

# ---------- instances
def covers(n,T): return [c for c in itertools.combinations(range(len(T)),n//3) if len({x for s in c for x in T[s]})==n]
def rand_rx3c(q):
    n=3*q
    while True:
        slots=[i for i in range(n) for _ in range(3)]; random.shuffle(slots)
        T=[tuple(slots[3*k:3*k+3]) for k in range(n)]
        if all(len(set(t))==3 for t in T): return T

# ---------- section 3
def cubic(q):
    if q==1: return list(itertools.combinations(range(4),2))
    m=2*q; return [e for i in range(m) for e in ((i,(i+1)%m),(m+i,m+(i+1)%m),(i,m+i))]
def system(q,T):
    n=3*q; eq=[]
    for s in range(n):
        N=lambda j: f'N{s},{j}'
        eq+=[(f'W{s}',N(0),N(1)),(f'W{s}',N(2),N(3)),(f'W{s}',N(4),N(5))]
        eq+=[(f'P{s},{j//3}',N(j)) for j in range(6)]
    gs=[]
    for c in range(2):
        nxt={s:3*c for s in range(n)}; occ=defaultdict(list)
        for s in range(n):
            for i in T[s]: occ[i].append(f'N{s},{nxt[s]}'); nxt[s]+=1      # order of T_s as given
        for i in range(n):
            A,B,D=random.sample(occ[i],3); u,v,g=(f'{z}{c},{i}' for z in 'uvg'); gs.append(g)
            eq+=[(A,B,u),(u,v),(u,v),(v,D,g)]
    K=cubic(q); random.shuffle(K); assert len(K)==len(gs)==6*q
    for g,(x,y) in zip(gs,K): eq+=[(g,f'm{x}'),(g,f'm{y}')]
    return [frozenset(e) for e in eq]
def all_solutions(eq):
    """all nonnegative integer solutions of  sum(e)=|e| ; interval propagation + branching"""
    inc=defaultdict(list)
    for k,e in enumerate(eq):
        for v in e: inc[v].append(k)
    out=[]
    def prop(lo,hi,todo):
        todo=set(todo)
        while todo:
            e=eq[todo.pop()]; L=sum(lo[v] for v in e); H=sum(hi[v] for v in e)
            if not L<=len(e)<=H: return False
            for v in e:
                a=max(lo[v],len(e)-(H-hi[v])); b=min(hi[v],len(e)-(L-lo[v]))
                if a>b: return False
                if (a,b)!=(lo[v],hi[v]): lo[v],hi[v]=a,b; todo|=set(inc[v]); L=sum(lo[x] for x in e); H=sum(hi[x] for x in e)
        return True
    def rec(lo,hi,todo):
        if not prop(lo,hi,todo): return
        fr=[v for v in lo if lo[v]<hi[v]]
        if not fr: out.append(dict(lo)); return
        v=min(fr,key=lambda z:(hi[z]-lo[z],z))
        for x in range(lo[v],hi[v]+1):
            l,h=dict(lo),dict(hi); l[v]=h[v]=x; rec(l,h,inc[v])
    rec({v:0 for v in inc},{v:3 for v in inc},range(len(eq))); return out

# ---------- section 4 : a tile is a tuple of arms (label, +1/-1)
def tileset(eq):
    L=len(eq); inc=defaultdict(list)
    for i,e in enumerate(eq):
        for v in e: inc[v].append(i)
    t={('S',v):tuple((f'x{i}',-1) for i in I) for v,I in inc.items()}
    for i,e in enumerate(eq):
        t['E',i]=((f'x{i}',1),)*len(e)+((f'c{i}',1),)
        t['Q',i]=((f'c{i}',-1),)+(((f'p{i-1}',-1),) if i else ())+(((f'p{i}',1),) if i<L-1 else ())
    return t,inc
def pair_up(comp,tiles):
    """random real assembly: put the tiles on a table, join complementary arms at random"""
    G=nx.MultiGraph(); arms=defaultdict(lambda:([],[]))
    for t,k in comp.items():
        for c in range(k):
            G.add_node((t,c))
            for lab,s in tiles[t]: arms[lab][s<0].append((t,c))
    for a,b in arms.values():
        assert len(a)==len(b); random.shuffle(b); G.add_edges_from(zip(a,b))
    return G
def h(G): return nx.weisfeiler_lehman_graph_hash(simple(G),edge_attr='m',iterations=12)
def simple(G):
    S=nx.Graph(); S.add_nodes_from(G)
    for (a,b),m in Counter(tuple(sorted(e[:2],key=repr)) for e in G.edges()).items(): S.add_edge(a,b,m=str(m))
    return S
def iso(G,H,hg=None):
    if (hg or h(G))!=h(H): return False                     # different hash: certainly not isomorphic
    return nx.algorithms.isomorphism.GraphMatcher(simple(G),simple(H),edge_match=lambda a,b:a['m']==b['m']).is_isomorphic()
def order_certificate(tiles,ref,N,combo):
    """check by exact arithmetic: sum_t R_t - N R_ref = sum_label combo[label]*(balance of label), for all R"""
    for t,arms in tiles.items():
        lhs=1-(N if t==ref else 0); rhs=sum((s*combo[lab] for lab,s in arms),Fraction(0))
        assert lhs==rhs,(t,lhs,rhs)

# ---------- C : exhaustive growth, only the bonding rule
def grow(tiles,nmax,start):
    offers=defaultdict(list)
    for t,arms in tiles.items():
        for a in set(arms): offers[a].append(t)
    forced={a:o[0] for a,o in offers.items() if len(o)==1}
    comp=lambda a:(a[0],-a[1])
    def need(op):
        """lower bound on further tiles: arms that only one tile type can satisfy call for that tile, and so on"""
        d=Counter({a:k for a,k in op.items() if k}); add=0
        while True:
            todo=None
            for a,k in d.items():
                b=comp(a)
                if k>d.get(b,0) and b in forced: todo=(a,b,k-d.get(b,0)); break
            if not todo or add>nmax: return add
            a,b,miss=todo; t=forced[b]; per=tiles[t].count(b); r=-(-miss//per); add+=r
            for x in tiles[t]: d[x]+=r
    res=[]; nodes=[0]
    # state: vertices = tile names, op = open arms -> vertex ids, edges, last = last new tile put on (vertex,label)
    # equal arms of one vertex are interchangeable, so new neighbours are added in nondecreasing tile order
    rank={t:i for i,t in enumerate(tiles)}
    def options(vs,op,a,last):
        b=comp(a); w=op[a][0]; o=[('old',x) for x in dict.fromkeys(op.get(b,[]))]
        o+=[('new',t) for t in offers[b] if rank[t]>=last.get((w,a),-1)]
        good=[]
        for kind,x in o:                                   # drop options that already need more than nmax tiles
            d=Counter({z:len(l) for z,l in op.items() if l}); d[a]-=1
            if kind=='new': d.update(tiles[x])
            d[b]-=1
            if len(vs)+(kind=='new')+need(d)<=nmax: good.append((kind,x))
        return good
    def rec(vs,op,edges,last):
        nodes[0]+=1
        live=sorted((a for a in op if op[a]),key=lambda a:(a[1],a[0]))        # hatted arms first
        if not live: res.append((vs,edges)); return
        best=None
        for a in live:
            o=options(vs,op,a,last)
            if best is None or len(o)<len(best[1]): best=(a,o)
            if len(o)<=1: break
        a,opts=best; b=comp(a); w=op[a][0]
        for kind,x in opts:
            op2={k:list(l) for k,l in op.items()}; op2[a].remove(w); vs2=vs; last2=last
            if kind=='new':
                vs2=vs+[x]; idx=len(vs); last2={**last,(w,a):rank[x]}
                for z in tiles[x]: op2.setdefault(z,[]).append(idx)
            else: idx=x
            op2[b].remove(idx); rec(vs2,op2,edges+[(w,idx)],last2)
    op0=defaultdict(list)
    for z in tiles[start]: op0[z].append(0)
    rec([start],dict(op0),[],{}); return res,nodes[0]

def twins(G):
    c=Counter(frozenset(G[v]) for v in G); return max(c.values())>1

print('A/B/D. sections 3 and 4')
print(' q  instance        covers  solutions  n  L  N   all other graphs non-isomorphic to G')
insts=[(1,[(0,1,2)]*3)]
seen=set()                                      # q=2: every instance (multisets, repeats allowed), up to renaming
for T in itertools.combinations_with_replacement(list(itertools.combinations(range(6),3)),6):
    if any(k!=3 for k in Counter(x for t in T for x in t).values()) or len({x for t in T for x in t})<6: continue
    if T in seen: continue
    insts.append((2,T))
    for p in itertools.permutations(range(6)): seen.add(tuple(sorted(tuple(sorted(p[x] for x in t)) for t in T)))
insts+=[(3,rand_rx3c(3)) for _ in range(12)]+[(4,rand_rx3c(4)) for _ in range(8)]+[(5,rand_rx3c(5)) for _ in range(4)]
sm=Counter()
for q,T in insts:
    n=3*q; eq=system(q,T); C=covers(n,T); S=all_solutions(eq); tiles,inc=tileset(eq); L=len(eq); N=len(tiles)
    assert len(inc)==49*q and L==63*q and N==175*q and all(len(set(I))==3 for I in inc.values()) and len({tuple(I) for I in inc.values()})==len(inc)
    assert len({tuple(sorted(t)) for t in tiles.values()})==N and len({a[0] for t in tiles.values() for a in t})==189*q-1
    ones=[s for s in S if set(s.values())=={1}]; assert len(ones)==1 and len(S)==1+len(C)
    chosen={tuple(s for s in range(n) if z[f'W{s}']==3) for z in S if z is not ones[0]}; assert chosen==set(C)
    # B certificate: weights -1/3 for x_i, telescoping weights for c_i and p_i
    combo={f'x{i}':Fraction(-1,3) for i in range(L)}
    for i,e in enumerate(eq): combo[f'c{i}']=1+Fraction(len(e),3)
    acc=None
    for i in range(L-1,-1,-1):                  # Q_i : -c_i - p_{i-1} + p_i = 1 (Q_0: 1-N)
        acc=(combo[f'p{i}'] if i<L-1 else 0)-combo[f'c{i}']-1
        if i: combo[f'p{i-1}']=acc
    order_certificate(tiles,('Q',0),N,combo)
    G=pair_up(Counter(list(tiles)),tiles); sg=nx.Graph(G)
    assert G.order()==N and sg.size()==G.size() and nx.is_connected(sg) and max(d for _,d in G.degree())==4 and not twins(sg)
    if q<=3: assert iso(G,pair_up(Counter(list(tiles)),tiles))
    hg=h(G)
    for z in S:
        comp=Counter({t:(z[t[1]] if t[0]=='S' else 1) for t in tiles}); assert sum(comp.values())==N
        H=pair_up(comp,tiles); assert H.order()==N and nx.is_connected(H) and nx.Graph(H).size()==H.size() and max(d for _,d in H.degree())==4
        if z is ones[0]: continue
        assert not iso(G,H,hg) and twins(nx.Graph(H))
        if q<=2: assert iso(H,pair_up(comp,tiles))
    sm[q,bool(C)]+=1
    if q<=3: print(f' {q}  {" ".join("".join(map(str,sorted(t))) for t in T):36s} {len(C):2d} {len(S):3d}  {len(inc)} {L} {N}  ok')
print(' summary (q, has cover):',dict(sorted(sm.items())), f' [{time.time()-t0:.0f}s]')

print('C. exhaustive bond-by-bond assembly at order <= N')
no2=[T for q,T in insts if q==2 and not covers(6,T)][:2]; yes2=[T for q,T in insts if q==2 and covers(6,T)][:3]
for q,T in [(1,insts[0][1])]+[(2,T) for T in no2+yes2]:
    eq=system(q,T); tiles,inc=tileset(eq); N=len(tiles); res,k=grow(tiles,N,('Q',0))
    G=pair_up(Counter(list(tiles)),tiles); classes=[]; same=0; comps=set()
    for vs,ed in res:
        assert len(vs)==N; comps.add(tuple(sorted(Counter(vs).items(),key=repr)))
        H=nx.MultiGraph(); H.add_nodes_from(range(len(vs))); H.add_edges_from(ed)
        if iso(G,H): same+=1; assert set(Counter(vs).values())=={1}
        elif not any(iso(H,K) for K in classes): classes.append(H)
    ok=(len(classes)>0)==bool(covers(3*q,T)) and len(comps)==1+len(covers(3*q,T)); assert ok and same
    print(f'  q={q} covers={len(covers(3*q,T))}: search nodes {k}, complete graphs {len(res)} (all of order {N}), tile compositions {len(comps)}, isomorphism classes other than G: {len(classes)}')
# every graph contains Q_1 (certificate B: order = N*R(Q_1)), so starting the growth at Q_1 loses nothing.
print(f'  [{time.time()-t0:.0f}s]')

print('E. X3C -> exactly-three version')
def exact3(n,T):
    T=[list(t) for t in T]; fresh=itertools.count(n); m0=len(T)
    for x in range(n):                                  # step 1: at most three occurrences
        occ=[(k,t.index(x)) for k,t in enumerate(T[:m0]) if x in t]
        if len(occ)<=3: continue
        cp=[x]+[next(fresh) for _ in occ[1:]]
        for (k,p),y in zip(occ,cp): T[k][p]=y
        for j in range(len(cp)-1): a,b=next(fresh),next(fresh); T+=[[cp[j],a,b],[a,b,cp[j+1]]]
    n1=next(fresh); fresh=itertools.count(n1); cnt=Counter(x for t in T for x in t)
    miss=[x for x in range(n1) for _ in range(3-cnt[x])]; assert len(miss)%3==0
    for k in range(0,len(miss),3):                      # step 2: three missing occurrences x,y,z at a time
        x,y,z=miss[k:k+3]; a,b,c=(next(fresh) for _ in range(3)); T+=[[x,a,b],[y,a,c],[z,b,c],[a,b,c]]
    return next(fresh),T
def ncov(n,T):
    by=defaultdict(list)
    for t in T:
        for x in t: by[x].append(frozenset(t))
    def rec(left):
        if not left: return 1
        x=min(left,key=lambda z:sum(t<=left for t in by[z])); return sum(rec(left-t) for t in by[x] if t<=left)
    return rec(frozenset(range(n)))
st=Counter()
for _ in range(1500):
    n=random.choice((3,6,6,9,9)); al=list(itertools.combinations(range(n),3)); T=random.sample(al,random.randint(1,min(len(al),12)))
    n2,T2=exact3(n,T); assert n2%3==0 and len(T2)==n2 and all(len(set(t))==3 for t in T2) and len({frozenset(t) for t in T2})==len(T2)
    assert set(Counter(x for t in T2 for x in t).values())=={3}; a,b=ncov(n,T),ncov(n2,T2); assert a==b; st[a>0]+=1
print('  random X3C instances (has cover):',dict(st),': exactly three occurrences, no repeated triple, same NUMBER of covers')

print('F. short alternative pot, straight from X3C')
def hubpot(q,T):
    n=3*q; d=Counter(x for t in T for x in t)
    P={'M':sum((((f'x{i}',1),)*(d[i]+1) for i in range(n)),())+sum((((f't{s}',1),)*3 for s in range(len(T))),())+(('f',1),)*(2*q+2),
       'Z':tuple((f'x{i}',-1) for i in range(n))+(('f',-1),)*(q+1),'F':(('f',-1),)}
    for s,t in enumerate(T): P['T',s]=((f't{s}',-1),)*2+tuple((f'x{i}',-1) for i in t); P['N',s]=((f't{s}',-1),)
    return P
st=Counter()
for _ in range(400):
    q=random.choice((2,2,3)); n=3*q; al=list(itertools.combinations(range(n),3)); T=random.sample(al,random.randint(q,9)); m=len(T); P=hubpot(q,T); N=2*m+q+3
    combo={**{f'x{i}':Fraction(1,3) for i in range(n)},**{f't{s}':Fraction(-1) for s in range(m)},'f':Fraction(-1)}
    order_certificate(P,'M',N,combo)
    g={'M':1,'Z':1,'F':q+1,**{(k,s):1 for k in 'TN' for s in range(m)}}; G=pair_up(g,P); assert G.order()==N and nx.is_connected(G); hg=h(G); found=0
    # all compositions of order N (one M): brute force over uses of Z and of every T_s within what M offers
    for z in range(0,3):
        for y in itertools.product(range(2),repeat=m):       # 2T+N=3 leaves T in {0,1}
            use=Counter(x for s in range(m) if y[s] for x in T[s]); d=Counter(x for t in T for x in t)
            if any(use[i]+z!=d[i]+1 for i in range(n)): continue
            c={'M':1,'Z':z,'F':(q+1)*(2-z),**{('T',s):y[s] for s in range(m)},**{('N',s):3-2*y[s] for s in range(m)}}
            H=pair_up(c,P); assert H.order()==N
            if c==g: continue
            found+=1; assert not iso(G,H,hg)
    assert found==ncov(n,T); st[found>0]+=1
print('  random X3C instances (has cover):',dict(st),': other graphs of order N = number of covers, never isomorphic to G; every order is a multiple of N')
for T,want in (([(0,1,2),(3,4,5),(0,1,3)],1),([(0,1,2),(2,3,4),(0,4,5)],0),([(0,1,2),(3,4,5),(0,1,3),(2,4,5)],2)):
    P=hubpot(2,T); N=2*len(T)+5; res,k=grow(P,N,'M'); g=pair_up({t:(3 if t=='F' else 1) for t in P},P); cl=[]
    for vs,ed in res:
        assert len(vs)==N; H=nx.MultiGraph(); H.add_nodes_from(range(N)); H.add_edges_from(ed)
        if not iso(g,H) and not any(iso(H,K) for K in cl): cl.append(H)
    comps={tuple(sorted(Counter(vs).items(),key=repr)) for vs,_ in res}; assert ncov(6,T)==want and len(comps)==1+want and (len(cl)>0)==(want>0)
    print(f'  bond-by-bond growth, {len(T)} triples, {want} cover(s): complete graphs of order <= {N}: {len(res)}, compositions {len(comps)}, classes other than G: {len(cl)}')
# q=1 must be excluded from F: there G and the other graph ARE isomorphic
P=hubpot(1,[(0,1,2)]); a=pair_up({'M':1,'Z':1,'F':2,('T',0):1,('N',0):1},P); b=pair_up({'M':1,'Z':2,('N',0):3},P); assert a.order()==b.order()==6 and iso(a,b)
print('  q=1 excluded for F: checked that the two graphs are then isomorphic')
print('ALL CHECKS PASS  [%.0fs]'%(time.time()-t0))
