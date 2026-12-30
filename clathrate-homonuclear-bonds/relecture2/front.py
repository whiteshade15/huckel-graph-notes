import json,subprocess
from corr import *
SC='./'
def run(n,w,e,mode): 
    r=subprocess.run([SC+'front'],input=f"{n} {len(e)} {mode}\n{' '.join(map(str,w))}\n"+'\n'.join('%d %d %d'%tuple(x) for x in e),text=True,capture_output=True); return r.stdout.strip(),r.stderr.strip()
for f in ('poids-mu1.json','poids-mu1.3.json'):
    d=json.load(open(SC+f)); o,e=run(d['n'],d['w'],d['e'],0); print(f,o,'attendu',(20*d['mu'][1]+19*d['mu'][0])*d['D']/d['mu'][1],e)
S=Super([[1,0,0],[0,1,0],[0,0,1]]); assert len(set(map(frozenset,S.edges)))==92
o,e=run(46,[0]*46,[(a,b,1) for a,b in S.edges],1); print(e); print(o)
t={int(x.split(':')[0]):int(x.split(':')[1]) for x in o.split()}
L=[l for l in open('../scripts/composition-27-19/sortie-maille.txt') if l.startswith('{')][0]
print('table identique a celle de l auteur :',t==eval(L))
