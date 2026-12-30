"""Optimum exact sur supermailles (CP-SAT), sans certificat ; et optimum si l'on ne garde que la contrainte 'un Al par anneau de 5' (sans regle L ailleurs)."""
import json,glob,sys,itertools,time
from ortools.sat.python import cp_model
from controle import cycles5,voisins
def opt(d,H,regle,tl=15):
    n=d['n']; N=[[(j,tuple(t)) for j,t in x] for x in d['voisins']]; m=cp_model.CpModel(); G=list(itertools.product(*map(range,H)))
    X={(i,)+g:m.NewBoolVar('') for i in range(n) for g in G}
    at=lambda v,g:X[(v[0],)+tuple((a+b)%h for a,b,h in zip(v[1:],g,H))]
    C5=cycles5(N) if regle!='L' else []
    for g in G:
        if regle!='5':
            for i in range(n):
                for v in voisins(N,(i,0,0,0)): m.AddBoolOr([at((i,0,0,0),g).Not(),at(v,g).Not()])
        for c in C5:
            L=[at(v,g) for v in c]
            if len({x.Index() for x in L})<5:       # cycle qui s'enroule : contrainte par paires de sites distincts, et site double interdit
                raise SystemExit('enroulement')
            m.AddAtMostOne(L)
    m.Maximize(sum(X.values())); s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=8
    st=s.Solve(m); return s.ObjectiveValue()/len(G),s.BestObjectiveBound()/len(G),s.StatusName(st)
if __name__=='__main__':
    t0=time.time(); sel=sys.argv[1:]
    for f in sorted(glob.glob('../scripts/donnees/*.json')):
        d=json.load(open(f)); k=f.split('/')[-1][:-5]
        if sel and k not in sel: continue
        M=d['valeur'][0]/d['valeur'][1]; out=[]
        for H in ((1,1,1),(2,1,1),(1,2,1),(1,1,2),(1,1,3),(2,2,1)):
            if d['n']*H[0]*H[1]*H[2]>150 and H!=(1,1,1): continue
            try: v,b,st=opt(d,H,d['regle'],8)
            except SystemExit as e: out.append(f'{H}:{e}'); continue
            out.append('%s:%g%s'%(''.join(map(str,H)),v,'' if st=='OPTIMAL' else '(borne %g)'%b)); assert v<=M+1e-9,(k,H,v,M)
        print(k,'annonce %g |'%M,' '.join(out),flush=True)
