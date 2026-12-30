# balais_grand.py : illustration (non certifiee) de la lenteur de la convergence.
# Double balai equilibre D(a,k,a), n=2a+k tres grand ; sommes remplacees par leurs equivalents
# (sum e^al ~ K^(al+1)/(al+1) + K^al/2). Sert seulement a montrer la tendance de alpha/sqrt(log2 n).
from mpmath import mp, mpf, log, sqrt, findroot
mp.dps=40
def F_minus(n,k,al):
    a=(n-k)/2; N=n-2
    S1=(k-2)**(al+1)/(al+1)+(k-2)**al/2          # sum_{e=1}^{k-2} e^al
    S2=k**(al+2)/((al+1)*(al+2))                 # sum_e (k-e) e^al
    return 2*a*((a+k-2)/N)**al+(2*a*S1+S2)/N**al-(k-1)   # F-(n-1)
def alpha_nk(n,k):
    lo,hi=mpf(1),mpf(200)
    for _ in range(200):
        m=(lo+hi)/2
        if F_minus(n,k,m)>0: lo=m
        else: hi=m
    return hi
for p in (10,20,40,80,160,320):
    n=mpf(2)**p; L=mpf(p); best=None
    lo,hi=mpf(1),L       # k = n 2^(-x), x dans [1, L]
    for _ in range(120): # recherche ternaire sur x
        x1=lo+(hi-lo)/3; x2=hi-(hi-lo)/3
        if alpha_nk(n,n*2**(-x1))<alpha_nk(n,n*2**(-x2)): hi=x2
        else: lo=x1
    al=alpha_nk(n,n*2**(-lo))
    print("n=2^%d  alpha~%s  alpha/sqrt(log2 n)=%s  (k=n/2^%s)"%(p,mp.nstr(al,8),mp.nstr(al/sqrt(L),6),mp.nstr(lo,5)))
