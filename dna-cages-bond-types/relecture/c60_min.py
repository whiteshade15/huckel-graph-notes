"""usage : c60_min.py ENS K duree_s. Boucle : cas non refutes (C++) -> MILP HiGHS (petit assemblage equilibre <=59 tuiles) -> verifie en entiers et ajoute (C++)."""
import subprocess,sys,time,random,highspy
from concurrent.futures import ThreadPoolExecutor
ENS,K,TL=sys.argv[1],sys.argv[2],float(sys.argv[3]); p=subprocess.Popen(['/tmp/c60_min',ENS,K],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True); t0=time.time(); random.seed(1)
def small(asg,v):
    h=highspy.Highs(); h.setOptionValue('output_flag',False); h.setOptionValue('threads',1); h.setOptionValue('time_limit',20.0)
    lab={}
    for a,b,c,q in asg:
        w=a+b-c; d=lab.setdefault((c,q),{}); d[w]=d.get(w,0)+1; d[c]=d.get(c,0)-1
    for u in range(60): h.addVar(1 if u==v else 0,59); h.changeColIntegrality(u,highspy.HighsVarType.kInteger); h.changeColCost(u,1)
    for d in lab.values(): h.addRow(0,0,len(d),list(d),[float(x) for x in d.values()])
    h.addRow(1,59,60,list(range(60)),[1.0]*60); h.run()
    if h.getInfo().primal_solution_status!=2: return None,h.getModelStatus()
    r=[round(x) for x in h.getSolution().col_value]
    if any(sum(x*r[u] for u,x in d.items()) for d in lab.values()) or not 1<=sum(r)<=59: return None,'arrondi'
    return r,None
pool=ThreadPoolExecutor(1); it=0; log=lambda s:print(s,flush=True); cert=open(f'c60_{K}_certificats.txt','w'); tailles={}; bad=[]
while True:
    p.stdin.write('N\n'); p.stdin.flush(); S=[]
    while True:
        l=p.stdout.readline().split()
        if not l: log('serveur arrete'); sys.exit(1)
        if l[0]=='D': break
        x=list(map(int,l[1:])); S.append([tuple(x[i:i+4]) for i in range(0,360,4)])
    it+=1
    if it%10==1 or not S: log(f'tour {it} ensembles {l[1]}/{l[2]} coupes {l[3]} cas {l[4]} t={time.time()-t0:.0f}s tailles {dict(sorted(tailles.items()))}')
    if not S: break
    if time.time()-t0>TL: log('TEMPS ECOULE, non conclu'); sys.exit(2)
    for asg in random.sample(S,min(3,len(S))):
        ok=False
        for v in random.sample(range(60),3 if it>5 else 12)+list(range(60)):
            r,st=small(asg,v)
            if r: ok=True; tailles[sum(r)]=tailles.get(sum(r),0)+1; cert.write(' '.join(map(str,r))+' | '+' '.join(f'{c}>{a+b-c}' for a,b,c,q in asg if r[a]!=r[b])+'\n'); cert.flush(); p.stdin.write('R '+' '.join(' '.join(map(str,a)) for a in asg)+' '+' '.join(map(str,r))+'\n')
            if ok and (v%7==0): break
        if not ok: log('AUCUN PETIT ASSEMBLAGE pour '+repr(asg)); open(f'/tmp/survivant_{K}.txt','a').write(repr(asg)+'\n'); sys.exit(3)
p.stdin.write('F\n'); p.stdin.flush(); l=p.stdout.readline().split(); log(f'PASSE FINALE COMPLETE : ensembles {l[1]}/{l[2]} coupes {l[3]} cas refutes {l[4]} -> aucun etiquetage a {K} classes ; {time.time()-t0:.0f}s')
