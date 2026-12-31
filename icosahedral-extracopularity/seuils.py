# Pour chaque k, plus grand plafond q (paires par classe d'angle) qui force E < E_ico (ou = pour k=12).
# Majorisation : avec toutes les multiplicités <= q, l'entropie minimale est atteinte en (q,q,...,q,r).
from fractions import Fraction
import math
def H(ms):
    n=sum(ms); return -sum(m/n*math.log2(m/n) for m in ms if m)
def Hmin(N,q):
    ms=[q]*(N//q)+([N%q] if N%q else []); return H(ms)
Eico=math.log2(66)-H([30,30,6])
print("E_ico =",Eico, "= log2 66 - H(30,30,6)")
for k in range(5,13):
    N=k*(k-1)//2
    qs=[q for q in range(1,N+1) if math.log2(N)-Hmin(N,q) < Eico-1e-12]
    qe=[q for q in range(1,N+1) if math.log2(N)-Hmin(N,q) <= Eico+1e-12]
    print(k,N,"q max (strict):",max(qs) if qs else None,"q max (<=):",max(qe))
