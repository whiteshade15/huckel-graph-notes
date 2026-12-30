"""Reseaux reconstruits par gemmi depuis les CIF de RASPA2 et compares aux listes de voisins des json ; BEA et DDR contre OEIS ; ISV = ITQ-7 ?"""
import sys,json,itertools,subprocess,re,glob,numpy as np,gemmi
from collections import Counter
from controle import suite,cycles5,voisins
D=sys.argv[1]
def reseau(fn):
    b=gemmi.cif.read(fn).sole_block(); s=gemmi.make_small_structure_from_block(b); A=np.array([s.cell.orthogonalize(gemmi.Fractional(*e)).tolist() for e in np.eye(3)])
    T=[]
    for a in s.get_all_unit_cell_sites():
        if a.element.name in('Si','Al','P') or a.type_symbol.startswith('T'):
            p=np.array(a.fract.tolist())%1
            if all(np.linalg.norm(((p-q+.5)%1-.5)@A)>.5 for q in T): T.append(p)
    n=len(T); N=[]
    for i in range(n):
        L=sorted((float(np.linalg.norm((T[j]+np.array(t)-T[i])@A)),j,t) for j in range(n) for t in itertools.product((-1,0,1),repeat=3))[1:6]
        assert L[3][0]<3.5<L[4][0],L; N.append([(j,t) for _,j,t in L[:4]])
    return n,N
S=lambda n,N,k=12:Counter(tuple(suite(N,i,k)) for i in range(n))
for f in sorted(glob.glob('../scripts/donnees/*.json')):
    d=json.load(open(f)); r=d['reseau']
    for nm in (r,r+'_SI'):
        try: n,N=reseau(f'{D}/{nm}.cif'); break
        except (OSError,RuntimeError): n=0
    if not n: print(r,'pas de CIF RASPA'); continue
    N2=[[(j,tuple(t)) for j,t in x] for x in d['voisins']]
    print(r,d['regle'],n==d['n'] and S(n,N,10)==S(n,N2,10),'anneaux5',len(cycles5(N)),len(cycles5(N2)))
def oeis(q):
    o=json.loads(subprocess.run(['curl','-sS','-G','https://oeis.org/search','--data-urlencode','q='+q,'--data-urlencode','fmt=json'],capture_output=True,text=True).stdout)
    return {tuple(map(int,x['data'].split(',')[:13])) for x in o if q[1:-1].split(' Code ')[1] in x['name']}
for c in ('BEA','DDR'):
    n,N=reseau(f'{D}/{c}.cif'); s=S(n,N); q='"Zeolite Code *BEA"' if c=='BEA' else '"Zeolite Code DDR"'; o=oeis(q)
    print(c,n,'orbites (suites)',sorted(s.values()),'OEIS',len(o),set(s)==o,'anneaux5',len(cycles5(N)))
    json.dump(dict(n=n,voisins=N),open('/tmp/claude-0/-home-user/167be29a-f438-5936-94f4-2211459174c5/scratchpad/%s.json'%c,'w'))
a,b=[json.load(open(f'../scripts/donnees/{k}-T.json')) for k in('ISV','ITQ-7')]
g=lambda d:(d['n'],Counter(tuple(suite([[(j,tuple(t)) for j,t in x] for x in d['voisins']],i,20)) for i in range(d['n'])))
print('ISV et ITQ-7 : memes suites de coordination jusqu\'au rang 20 :',g(a)==g(b))
