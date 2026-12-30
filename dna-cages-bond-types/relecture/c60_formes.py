"""Formes lineaires exactes (fractions) r_v(x) pour l'etiquetage de c60_39.txt ; sortie pour c60_haut_verif.cpp."""
from fractions import Fraction as F
from math import lcm
s=[l for l in open('../c60_39.txt') if l.startswith('k <=')][0]; k,L=eval(s[s.index('(39'):]); out={}
for c in L:
    S={a for a,_ in c};T={b for _,b in c}; assert (len(S)==1)!=(len(T)==1); z=min(S) if len(S)==1 else min(T); assert z not in out; out[z]=[(b if a==z else a) for a,b in c]
C=sorted(out); I=[v for v in range(60) if v not in out]; q=len(I); assert len(C)==39
# (deg_c) r_c - somme_{w centre} r_w = somme_{w dans I} x_w
M=[[F(len(out[c]) if d==c else -(d in out[c])) for d in C]+[F(i in out[c]) for i in I] for c in C]
for j in range(39):
    p=next(i for i in range(j,39) if M[i][j]!=0); M[j],M[p]=M[p],M[j]; v=M[j][j]; M[j]=[a/v for a in M[j]]
    for i in range(39):
        if i!=j and M[i][j]!=0: t=M[i][j]; M[i]=[a-t*b for a,b in zip(M[i],M[j])]
print(q)
for j in range(39):
    f=M[j][39:]; assert all(a>=0 for a in f) and sum(f)==1; d=lcm(*[a.denominator for a in f]); print(d,*[int(a*d) for a in f])
