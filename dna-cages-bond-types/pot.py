"""Scénario 3 du modèle des tuiles flexibles (Almodóvar et al., arXiv 2108.00035) : nombre minimal B3 de types de liaison.
Méthode : couverture exacte des arêtes par des classes (arêtes orientées de même étiquette), avec coupes ajoutées à la demande.
Fait utilisé : si deux étiquetages diffèrent par fusion d'étiquettes, tout graphe réalisé par le plus fin l'est par le plus grossier ;
une contrainte violée ne dépend donc que des paires d'arêtes de même étiquette, et ses images par automorphisme valent aussi."""
import networkx as nx, itertools, sys, time
from ortools.sat.python import cp_model
from networkx.algorithms.isomorphism import GraphMatcher

def simple_iso(edges,G):
    """edges : liste de paires (boucles, doubles possibles)."""
    s=set()
    for a,b in edges:
        if a==b or frozenset((a,b)) in s: return False
        s.add(frozenset((a,b)))
    H=nx.Graph(); H.add_nodes_from(G.nodes()); H.add_edges_from(edges)
    if sorted(d for _,d in H.degree())!=sorted(d for _,d in G.degree()): return False
    return nx.faster_could_be_isomorphic(H,G) and nx.is_isomorphic(H,G)

class Solver:
    def __init__(s,G,log=True):
        s.G=G=nx.convert_node_labels_to_integers(G); s.n=len(G); s.E=[tuple(sorted(e)) for e in G.edges()]; s.log=log; s.many=1
        s.auts=[m for m in GraphMatcher(G,G).isomorphisms_iter()]
        s.compat=s.pairs(); s.classes=s.cliques(); s.cuts=set()
        if log: print(f'n={s.n} m={len(s.E)} automorphismes={len(s.auts)} classes={len(s.classes)} non-étoiles={sum(not s.star(c) for c in s.classes)}',flush=True)
    def swap_ok(s,cl):
        """toutes les permutations des extrémités d'arrivée d'une même classe redonnent G"""
        rest=[e for e in s.E if e not in {tuple(sorted(a)) for a in cl}]
        src=[a for a,_ in cl]; dst=[b for _,b in cl]
        return all(simple_iso(rest+list(zip(src,p)),s.G) for p in set(itertools.permutations(dst)))
    def pairs(s):
        A=[(u,v) for u,v in s.E]+[(v,u) for u,v in s.E]; ok={a:set() for a in A}; memo={}
        for a,b in itertools.combinations(A,2):
            if a==b[::-1]: continue
            k=min(tuple(sorted(((m[a[0]],m[a[1]]),(m[b[0]],m[b[1]])))) for m in s.auts)
            if k not in memo: memo[k]= a[0]==b[0] or a[1]==b[1] or s.swap_ok([a,b])
            if memo[k]: ok[a].add(b); ok[b].add(a)
        return ok
    def star(s,c): return len({a for a,_ in c})==1 or len({b for _,b in c})==1
    def cliques(s):
        A=sorted(s.compat); out=set(); memo={}
        def rec(c,cand):
            cc=tuple(sorted(c)); fl=tuple(sorted((b,a) for a,b in c)); out.add(min(cc,fl))
            for i,x in enumerate(cand):
                d=c+[x]
                if s.star(d) or len(d)<3 or s.swap_ok(d): rec(d,[y for y in cand[i+1:] if y in s.compat[x] and y[::-1] not in d and y!=x[::-1]])
        for i,a in enumerate(A): rec([a],[b for b in A[i+1:] if b in s.compat[a] and b!=a[::-1]])
        return sorted(out)
    def tiles(s,L):
        """L : liste de classes ; étiquettes des demi-arêtes de chaque sommet"""
        t=[[] for _ in range(s.n)]
        for i,c in enumerate(L):
            for a,b in c: t[a].append((i,1)); t[b].append((i,-1))
        return [tuple(sorted(x)) for x in t]
    def small(s,L,total=None):
        """multi-ensemble équilibré de tuiles de taille < n (ou == total)"""
        t=s.tiles(L); T=sorted(set(t)); m=cp_model.CpModel(); r=[m.NewIntVar(0,s.n,'') for _ in T]
        for i in range(len(L)): m.Add(sum(r[j]*sum(g for (k,g) in x if k==i) for j,x in enumerate(T))==0)
        if total: m.Add(sum(r)==total)
        else: m.Add(sum(r)>=1); m.Add(sum(r)<s.n); m.Minimize(sum(r))
        S=cp_model.CpSolver(); S.parameters.num_workers=4; st=S.Solve(m)
        if st==cp_model.INFEASIBLE: return None
        assert st==cp_model.OPTIMAL
        return {T[j]:S.Value(r[j]) for j in range(len(T)) if S.Value(r[j])}
    def several(s,L,N):
        """plusieurs petites réalisations, à supports différents"""
        t=s.tiles(L); T=sorted(set(t)); m=cp_model.CpModel(); r=[m.NewIntVar(0,s.n,'') for _ in T]; b=[m.NewBoolVar('') for _ in T]
        for i in range(len(L)): m.Add(sum(r[j]*sum(g for (k,g) in x if k==i) for j,x in enumerate(T))==0)
        m.Add(sum(r)>=1); m.Add(sum(r)<s.n)
        for u,v in zip(r,b): m.Add(u<=s.n*v); m.Add(u>=v)
        m.Minimize(sum(b)); out=[]
        for _ in range(N):
            S=cp_model.CpSolver(); S.parameters.num_workers=4; S.parameters.max_time_in_seconds=2
            if S.Solve(m) not in (cp_model.OPTIMAL,cp_model.FEASIBLE): break
            sup=[j for j in range(len(T)) if S.Value(b[j])]; out.append({t.index(T[j]) for j in sup}); m.Add(sum(b[j] for j in sup)<=len(sup)-1)
        return out
    def cut_from(s,L,used,strict=True):
        """used : ensemble de sommets (tuiles) dont les fusions suffisent à la violation"""
        P=[]
        for c in L:
            h=tuple(sorted(e for e in c if e[0] in used or e[1] in used))
            if len(h)>1: P.append(h)
        n0=len(s.cuts)
        for m in s.auts:
            q=[]
            for h in P:
                a=tuple(sorted((m[x],m[y]) for x,y in h)); b=tuple(sorted((y,x) for x,y in a)); q.append(min(a,b))
            s.cuts.add(tuple(sorted(q)))
        assert len(s.cuts)>n0 or not strict; return P
    def bad_same_order(s,L):
        """tous les graphes à n sommets réalisables ; renvoie les sommets utilisés si l'un n'est pas isomorphe à G"""
        t=s.tiles(L); rep={}
        for v,x in enumerate(t): rep.setdefault(x,v)
        T=sorted(rep); 
        m=cp_model.CpModel(); r=[m.NewIntVar(0,s.n,'') for _ in T]
        for i in range(len(L)): m.Add(sum(r[j]*sum(g for (k,g) in x if k==i) for j,x in enumerate(T))==0)
        m.Add(sum(r)==s.n)
        sols=[]
        class CB(cp_model.CpSolverSolutionCallback):
            def on_solution_callback(self):
                sols.append([self.Value(v) for v in r])
                if len(sols)>=200000: self.StopSearch()
        S=cp_model.CpSolver(); S.parameters.enumerate_all_solutions=True; S.parameters.num_workers=1; S.Solve(m,CB()); assert len(sols)<200000
        s.nsol=len(sols)
        for sol in sols:
            V=[T[j] for j in range(len(T)) for _ in range(sol[j])]
            plus={};minus={}
            for v,x in enumerate(V):
                for (k,g) in x: (plus if g>0 else minus).setdefault(k,[]).append(v)
            opts=[]
            for k in plus:
                if len(set(plus[k]))==1 : opts.append([minus[k]])
                elif len(set(minus[k]))==1: opts.append([minus[k]])
                else: opts.append(sorted(set(itertools.permutations(minus[k]))))
            ks=list(plus)
            for ch in itertools.product(*opts):
                ed=[(a,b) for k,q in zip(ks,ch) for a,b in zip(plus[k],q)]
                if not simple_iso(ed,s.G): return {rep[x] for x in V}
        return None
    def check(s,L):
        r=s.small(L)
        t=s.tiles(L)
        if r is not None: return ('petit',sum(r.values()),{t.index(x) for x in r})
        u=s.bad_same_order(L)
        if u is not None: return ('autre',s.n,u)
        return None
    def solve(s,extra=None,limit=3600,maxk=None,opt=True):
        """minimise le nombre de classes ; renvoie (k, classes) optimal"""
        by={e:[] for e in s.E}; big=[c for c in s.classes]
        m=cp_model.CpModel(); x=[m.NewBoolVar('') for _ in big]
        for i,c in enumerate(big):
            for a in c: by[tuple(sorted(a))].append(i)
        for e in s.E: m.AddExactlyOne(x[i] for i in by[e])
        sup={}
        def lit(h):
            if h not in sup:
                H=set(h); F={(b,a) for a,b in h}
                sup[h]=[i for i,c in enumerate(big) if H<=set(c) or F<=set(c)]
            return sup[h]
        obj=sum(x); 
        if maxk: m.Add(obj<=maxk)
        if opt: m.Minimize(obj)
        done=set(); t0=time.time(); it=0; lb=0
        while True:
            for q in s.cuts-done: m.Add(sum(x[i] for h in q for i in lit(h))<=len(q)-1); done.add(q)
            if lb: pass
            S=cp_model.CpSolver(); S.parameters.num_workers=4; S.parameters.max_time_in_seconds=limit
            st=S.Solve(m); it+=1
            if st==cp_model.INFEASIBLE: return None
            if st!=cp_model.OPTIMAL and not (not opt and st==cp_model.FEASIBLE): print('temps limite, borne',S.BestObjectiveBound()); return ('?',S.BestObjectiveBound())
            L=[c for i,c in enumerate(big) if S.Value(x[i])]
            if opt and len(L)>lb: lb=len(L); m.Add(obj>=lb)
            bad=s.check(L); avant=len(s.cuts)
            if bad and bad[0]=='petit' and s.many>1:
                for u in s.several(L,s.many): s.cut_from(L,u,False)
            if s.log and (it%10==1 or bad is None or s.many>1): print(f'  it {it} k={len(L)} coupes={len(done)} {bad and bad[:2]} {time.time()-t0:.0f}s',flush=True)
            if bad is None: return len(L),L
            s.cut_from(L,bad[2],False); assert len(s.cuts)>avant
