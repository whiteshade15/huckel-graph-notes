"""Verifie sans dependance, en entiers, chaque fichier donnees/RESEAU-REGLE.json. Usage : python3 verif.py
Regle L : deux Al jamais voisins. Regle T : en plus, au plus un Al par cycle de 5.
Un site du reseau infini est (i, t), i dans 0..n-1, t dans Z^3 ; voisins[i] = liste des (j, s) : (i,0) est lie a (j,s)."""
import json,glob,os
from fractions import Fraction
add=lambda a,b:tuple(x+y for x,y in zip(a,b)); sub=lambda a,b:tuple(x-y for x,y in zip(a,b))
mul=lambda t,M:tuple(sum(t[k]*M[k][c] for k in range(3)) for c in range(3))
O=(0,0,0)
def cinq(n,N):
    """cycles de 5 passant par (i,0), comme ensembles de sites"""
    R=[]
    for i in range(n):
        ch=[[(i,O)]]
        for _ in range(4): ch=[c+[(j,add(c[-1][1],s))] for c in ch for j,s in N[c[-1][0]] if (j,add(c[-1][1],s)) not in c]
        R+=[frozenset(c) for c in ch if (i,O) in {(j,add(c[-1][1],s)) for j,s in N[c[-1][0]]}]
    return set(R)
def maximum(m,w,E):
    """max exact de la somme des poids d'une partie de {0..m-1} sans paire interdite (E), par balayage de frontiere"""
    nb=[set() for _ in range(m)]
    for a,b in E: nb[a].add(b); nb[b].add(a)
    todo=set(range(m)); front=set(); etats={frozenset():0}; big=0
    while todo:
        v=min(todo,key=lambda v:(len([u for u in front|{v} if nb[u]&(todo-{v})]),v)); todo.discard(v); front.add(v)
        garde={u for u in front if nb[u]&todo}; new={}
        for s,val in etats.items():
            for t,q in ((s,val),)+(((s|{v},val+w[v]),) if not s&nb[v] else ()):
                t=t&garde
                if new.get(t,-1)<q: new[t]=q
        etats=new; front=garde; big=max(big,len(etats))
    return max(etats.values()),big
def verifie(d):
    n=d['n']; N=[[(j,tuple(t)) for j,t in x] for x in d['voisins']]
    assert all(len(set(x))==4 for x in N) and all((i,sub(O,t)) in N[j] and (j,t)!=(i,O) for i in range(n) for j,t in N[i])
    par=list(range(n))
    def tete(x):
        while par[x]!=x: x=par[x]
        return x
    for g in d['symetries']:                     # chaque g est un automorphisme du reseau
        im=[(j,tuple(t)) for j,t in g['image']]; M=g['matrice']
        det=sum(M[0][a]*(M[1][(a+1)%3]*M[2][(a+2)%3]-M[1][(a+2)%3]*M[2][(a+1)%3]) for a in range(3))
        assert abs(det)==1 and len({j for j,_ in im})==n
        for i in range(n): assert {(im[j][0],sub(add(im[j][1],mul(t,M)),im[i][1])) for j,t in N[i]}==set(N[im[i][0]])
        for i in range(n):
            a,b=tete(i),tete(im[i][0]); par[max(a,b)]=min(a,b)
    orb=[tete(i) for i in range(n)]; taille={o:orb.count(o) for o in set(orb)}
    C5=cinq(n,N) if d['regle']=='T' else set()
    confl=[set(N[i]) for i in range(n)]           # sites incompatibles avec (i,0)
    for c in C5:
        for i,t in c:
            if t==O: confl[i]|=c-{(i,O)}
    V=[(i,tuple(t)) for i,t in d['amas']]; w=d['poids']; D=d['D']; assert min(w)>=0 and len(set(V))==len(V)==len(w)
    for o in taille: assert sum(x for x,v in zip(w,V) if orb[v[0]]==o)==D*taille[o]
    E=[(a,b) for a in range(len(V)) for b in range(a) if (V[b][0],sub(V[b][1],V[a][1])) in confl[V[a][0]]]
    M,big=maximum(len(V),w,E); val=Fraction(*d['valeur']); assert Fraction(M,D)==val
    H=d['periode']; red=lambda v:(v[0],tuple(x%h for x,h in zip(v[1],H))); A={(i,tuple(t)) for i,t in d['aluminium']}
    assert all(red(v)==v for v in A) and not any(red((j,add(s,t))) in A for i,t in A for j,s in confl[i])
    assert Fraction(len(A),H[0]*H[1]*H[2])==val
    return n,val,len([x for x in w if x]),big
if __name__=="__main__":
    ici=os.path.dirname(os.path.abspath(__file__))
    for f in sorted(glob.glob(ici+'/donnees/*.json')):
        d=json.load(open(f)); n,v,m,b=verifie(d); print(f"{d['reseau']:7s} {d['regle']}  Al max = {str(v):>5s} sur {n:3d} sites   Si/Al min = {float((n-v)/v):.3f}   amas {m} sites, {b} etats  OK")
