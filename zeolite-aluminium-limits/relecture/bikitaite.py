"""Bikitaite, Al seulement dans l'orbite de 8 (Kocman et al. 1974 : T2 = Si seul) et regle L : structure des chaines et anneaux a deux Al."""
import json
from collections import Counter
from controle import *
x=json.load(open('../scripts/donnees/BIK-T.json')); r=controle(x); N=[[(j,tuple(t)) for j,t in y] for y in x['voisins']]; B=max(r[10],key=len)
print('voisins dans l\'orbite de 8, par site :',Counter(sum(j in B for j,_ in N[i]) for i in B))
def longueur(c):  # plus long chemin interieur : aretes entre sites de l'orbite de 8 dans l'anneau
    s=[v for v in c if v[0] in B]; return sum(u in voisins(N,v) for u in s for v in s)//2
print('aretes internes a l\'orbite de 8 dans chaque anneau de 5 :',Counter(map(longueur,r[9])))
from itertools import combinations
out=Counter()
for S in combinations(sorted(B),4):
    if any(j in S for i in S for j,_ in N[i]): continue
    out[sum(sum(v[0] in S for v in c)==2 for c in r[9])]+=1
print('maille 1x1x1, 4 Al dans l\'orbite de 8, regle L : nombre d\'anneaux a deux Al ->',dict(out))
