# Marges exactes des seuils (vérification indépendante de seuils.py, en entiers et en mpmath 50 chiffres)
# et comptage à la main pour k <= 11 : un graphe sans K_{2,3} vérifie somme_v C(d_v,2) <= 2 C(k,2).
from mpmath import mp, mpf, log
mp.dps=50
def Emax(k,q):
    N=k*(k-1)//2; ms=[q]*(N//q)+([N%q] if N%q else [])
    # E = log2 N - H = (1/N) sum n log2 n
    return sum(mpf(m)*log(m,2) for m in ms)/N
Eico=Emax(12,30)
print("E_ico =",mp.nstr(Eico,20), " (30,30,6) :",[30,30,6])
for k,q in [(8,27),(9,32),(10,34),(11,27),(12,29)]:
    print(f"k={k} q={q}: E_ico - Emax = {mp.nstr(Eico-Emax(k,q),8)} ; q+1 : {mp.nstr(Eico-Emax(k,q+1),8)}")
print("k<=7 : E <= log2 21 =",mp.nstr(log(21,2),10))
def min_sum_c2(n,e):  # minimum de somme C(d,2) pour n degrés de somme 2e (degrés aussi égaux que possible)
    s=2*e; a,b=divmod(s,n); return (n-b)*a*(a-1)//2 + b*(a+1)*a//2
for k,E in [(8,28),(9,33),(10,35),(11,28),(12,31)]:
    print(f"k={k}, {E} arêtes : somme C(d,2) >= {min_sum_c2(k,E)} contre 2C(k,2) = {k*(k-1)}", "=> impossible" if min_sum_c2(k,E)>k*(k-1) else "=> non tranché")
