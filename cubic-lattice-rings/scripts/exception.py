"""Controle exact de la section 5 : min de p + somme h(n_i), n_i <= p, somme n_i = a^3+1, pour chaque p <= a^2-1.
La note prouve que ce minimum est >= 3a^2+3 ; ici programmation dynamique, a = 3..12."""
from math import isqrt
def h(m): r=isqrt(4*m); return r if r*r==4*m else r+1
for a in range(3,13):
    n=a**3+1; best=10**9
    for p in range(1,a*a):
        L=h(p); INF=10**9; f=[0]+[INF]*n
        # parts utiles : plus grande part pour chaque valeur de h (croissance) ; f[m] = cout pour au moins m
        parts=[(max(x for x in range(1,p+1) if h(x)==v),v) for v in {h(x) for x in range(1,p+1)}]
        for m in range(1,n+1): f[m]=min(f[max(0,m-x)]+v for x,v in parts)
        best=min(best,p+f[n])
    print("a =",a,"minimum",best,">= 3a^2+3 =",3*a*a+3,best>=3*a*a+3)
