# exact comparison: E(n) = (1/N) sum n_i log2 n_i ; compare via integer powers
from math import comb, log2
def vstar(N,q): return [q]*(N//q)+([N%q] if N%q else [])
def P(ms,expo):  # prod n^(expo*n)
    r=1
    for m in ms: r*=m**(expo*m)
    return r
ico=[30,30,6]
def cmpE(ms,N):  # sign of E(ms)-E_ico : E(ms)=sum m log m / N ; E_ico = sum log /66
    a=P(ms,66); b=P(ico,N)
    return (a>b)-(a<b)
print("k<=7: log2 21 < E_ico ?", 21**66 < P(ico,1), "(21^66 vs 30^60 6^6)")
for k in range(3,13):
    N=comb(k,2)
    qs=[q for q in range(1,N+1) if cmpE(vstar(N,q),N)<0]
    qe=[q for q in range(1,N+1) if cmpE(vstar(N,q),N)<=0]
    # monotonicity of E_max in q
    vals=[sum(m*log2(m) for m in vstar(N,q))/N for q in range(1,N+1)]
    mono=all(vals[i]<=vals[i+1]+1e-15 for i in range(len(vals)-1))
    print(k,N,"largest q with E_max<E_ico:",max(qs) if qs else None," largest q with <=:",max(qe) if qe else None,"E_max monotone in q:",mono)
