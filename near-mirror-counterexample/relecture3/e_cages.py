"""Convertit scripts/cage*.json en dual (rotation) pour d_etapes. Usage : e_cages.py dossier_sortie"""
import json,sys,os
from carte import rotation
b=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','scripts')
for c in('128A','128B','198A','198B'):
    d=json.load(open(f'{b}/cage{c}.json')); F=d['faces']; V=d['voisins']
    # orienter les faces de facon coherente
    ed={}
    for i,f in enumerate(F):
        for a,x in zip(f,f[1:]+f[:1]): ed.setdefault(frozenset((a,x)),[]).append(i)
    ori={0:F[0]}; st=[0]
    while st:
        i=st.pop(); f=ori[i]
        for a,x in zip(f,f[1:]+f[:1]):
            j=[t for t in ed[frozenset((a,x))] if t!=i][0]
            if j not in ori:
                g=F[j]; ok=(x,a) in zip(g,g[1:]+g[:1]); ori[j]=g if ok else g[::-1]; st.append(j)
    arc={(a,x):i for i,f in ori.items() for a,x in zip(f,f[1:]+f[:1])}
    R=[[arc[(x,a)] for a,x in zip(ori[i],ori[i][1:]+ori[i][:1])] for i in range(len(F))]
    with open(f'{sys.argv[1]}/{c}.txt','w') as o:
        print(len(R),file=o)
        for L in R: print(len(L),*L,file=o)
