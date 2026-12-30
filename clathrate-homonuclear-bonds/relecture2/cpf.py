import json,time
from ortools.sat.python import cp_model
SC='./'
for f in ('poids-mu1.json','poids-mu1.3.json'):
    d=json.load(open(SC+f)); m=cp_model.CpModel(); x=[m.NewBoolVar('') for _ in range(d['n'])]; ob=[w*v for w,v in zip(d['w'],x)]
    for a,b,w in d['e']:
        if w:
            h=m.NewBoolVar(''); m.AddBoolOr([x[a],x[b],h]); m.AddBoolOr([x[a].Not(),x[b].Not(),h]); ob.append(w*h)
    m.Minimize(sum(ob)); s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=50; s.parameters.num_workers=4; t=time.time(); r=s.Solve(m)
    print('CP-SAT',f,s.StatusName(r),s.ObjectiveValue(),'borne',s.BestObjectiveBound(),round(time.time()-t,1),'s',flush=True)
