"""Relecture : les 13 sommets-centres induisent une foret ; les 7 autres comptes x_v sont libres et determinent tout.
Pour chaque pot : formes lineaires r_c(x), total(x)=somme w_v x_v, nombre de x a examiner, solutions."""
import itertools
from fractions import Fraction as F
from math import lcm
def analyse(M,show=False):
    out={}; 
    for c in M:
        a,b=c[0]; s=set.intersection(*[set(e) for e in c]); assert len(s)==1; s=s.pop(); out[s]=[ (y if x==s else x) for x,y in c]
    I=[v for v in range(20) if v not in out]; r={v:{v:F(1)} for v in I}
    def form(c):
        if c not in r:
            d={}
            for w in out[c]:
                for k,q in form(w).items(): d[k]=d.get(k,0)+q/len(out[c])
            r[c]=d
        return r[c]
    for c in out: form(c)     # recursion finie <=> orientation acyclique
    w={v:sum(r[u].get(v,0) for u in range(20)) for v in I}; assert sum(w.values())==20
    den=1
    for v in w.values(): den=lcm(den,v.denominator)
    sols=[];cnt=0
    def rec(i,x,t):
        nonlocal cnt
        if i==7:
            cnt+=1; d=dict(zip(I,x))
            if any(x) and all(sum(q*d[k] for k,q in r[c].items()).denominator==1 for c in out): sols.append(tuple(x))
            return
        k=0
        while t+k*w[I[i]]<=20: rec(i+1,x+[k],t+k*w[I[i]]); k+=1
    rec(0,[],F(0))
    if show:
        for c in sorted(out): print(f'  r{c} = '+' + '.join(f'{q}*x{k}' for k,q in sorted(r[c].items())))
        print('  total = '+' + '.join(f'{q}*x{k}' for k,q in w.items()))
    return cnt,sols
T={}
for l in open('dodeca.txt'):
    if l.startswith('valide'): T[len(T)]=[[tuple(int(x) for x in a.split('>')) for a in c.split(',') if a] for c in l.split(' :')[1].split()]
for i,M in T.items(): print('pot',i,'vecteurs x de total<=20 :',*analyse(M))
line=[l for l in open('../note-fr.md') if l.startswith('a : 0→1')][0]
print('pot affiche (numerotation de la note)'); print(analyse([[tuple(map(int,p.split('→'))) for p in x.split(':')[1].strip(' .\n').split(', ')] for x in line.split(';')],True))
# congruences utilisees dans la preuve a la main (sans r18) : suffisent-elles ?
W=dict(zip((3,6,8,10,13,15,17),(71,79,70,68,60,70,62)))   # total*24
S=[x for x in itertools.product(*[range(480//w+1) for w in W.values()]) if any(x) and sum(a*b for a,b in zip(x,W.values()))<=480 and (lambda a,b,c,d,e,f,g: (a+b)%2==(b+f)%2==(b+c)%2==(f+g)%2==0 and (a+b+2*c)%4==0 and (a+b+2*c+4*d)%8==0 and (2*a+b+f+2*g)%6==0 and (c+d+e)%3==0 and (4*d+2*e+f+g)%8==0 and (2*e+f+g)%4==0 and (b+c+2*e+2*f)%6==0 and (9*a+b+2*c+4*d)%16==0)(*x)]
print('avec les seules congruences r0,1,2,4,5,7,9,11,12,14,16,19 :',S)
# doublement du tetraedre pour les 5 independants, les 64 orientations, les 2 couleurs
import networkx as nx
D=nx.dodecahedral_graph(); ok=0; con=set()
for I in itertools.combinations(range(20),8):
    if any(D.has_edge(a,b) for a,b in itertools.combinations(I,2)): continue
    C=[c for c in D if c not in I]; Q=nx.Graph([tuple(w for w in D[c] if w in I) for c in C]); col=nx.bipartite.color(Q); inn=[e for e in D.edges() if e[0] in C and e[1] in C]
    for o in itertools.product((0,1),repeat=len(inn)):
        star={c:[w for w in D[c] if w in I] for c in C}
        for e,b in zip(inn,o): star[e[b]].append(e[1-b])
        for k in (0,1):
            mult={v:1 for v in C}; mult.update({v:2 for v in I if col[v]==k}); assert sum(mult.values())==20
            H=nx.Graph()
            for c,s in star.items():
                ends=[(w,i) for w in s for i in range(mult.get(w,0))]; assert len(ends)==len(s)
                H.add_edges_from(((c,0),x) for x in ends)
            assert H.number_of_edges()==30 and len(H)==20 and nx.girth(H)==4; ok+=1; con.add(nx.is_connected(H))
print('doublements verifies',ok,'connexe :',con)
