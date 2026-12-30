# Checks the inequalities and formulas of note.md. Run: python3 check.py (reads blocks.txt and multi.txt)
import re
from math import comb
t5,t7,t9,t11,t13,t15=(23,57),(57,176),(103,333),(47,690),(81,1625),(115,3716)
def comp(t,leaves):            # t single vertices + end blocks (R,T), unique connections
    W=t+sum(r for r,_ in leaves); return W, t+sum(T for _,T in leaves)+(W*W-t-sum(r*r for r,_ in leaves))//2
assert comp(1,[t5,t5])==t11 and comp(1,[t5,t7])==t13 and comp(1,[t7,t7])==t15
# --- Step 1, m = 9..15: exhaustive minima of R and of T, read from blocks.txt
LB={int(l[2:].split()[0]):(min(map(int,re.findall(r'R=(\d+)',l))),min(map(int,re.findall(r'T=(\d+)',l)))) for l in open('blocks.txt') if l.startswith('m=')}
assert LB[5]==t5 and LB[7]==t7 and 'N=14 multigraphs=2602  t=2945  R=379' in open('multi.txt').read()
for m,D in [(9,t9),(11,t11),(13,t13),(15,t15)]:
    R,T=LB[m]
    assert D[0]<R and D[1]<T
def bout(m):                   # D(m)
    t,r=divmod(m-5,6); return comp(t,[t5]*(t+1-r//2)+[t7]*(r//2))
def Rmin(m): return 379+sum(2*j for j in range(17,m+1,2))
for m in range(17,2001,2):
    R,T=bout(m); r=Rmin(m); Tb=m+(m+3)*m*(m-1)//4
    assert r==(m*m+2*m+503)//2 and r>R and 23*r+Tb>23*R+T and T<=(4*m+55)**2/2 and m**3/4+4*m*m-289*m+3000>0
# --- Lemma 3(b): bridgeless graphs, starting from T(18) in multi.txt
F={}
def f(n):
    t,r=divmod(n-10,6); c=[comp(t,[t5]*(t+2-r//2)+[t7]*(r//2))[1]]
    if r==4: c.append(comp(t,[t5]*(t+1)+[t9])[1])
    return min(c)
import re
tt={int(a):int(b) for a,b in re.findall(r'N=(\d+) .*?t=(\d+)',open('multi.txt').read())}
low={18:tt[18]}
for n in range(20,2001,2):
    low[n]=low[n-2]+comb(n-2,2)+(2*n-3)*(n//2+2)+2
for n in range(20,2001,2): assert low[n]>f(n),(n,low[n],f(n))
print('bridgeless (n, lower bound, theorem):',[(n,low[n],f(n)) for n in (20,22,24,26,28,32)])
# --- closed formulas
for n in range(10,2001,2):
    r=n%6
    g={4:(16*n*n-21*n-104)//2,0:(16*n*n+187*n-1460)//2,2:(16*n*n+395*n-1464)//2}[r]
    if n in(14,20,26): g={14:2759,20:5864,26:9545}[n]
    assert f(n)==g
# --- Step 2: q >= 3
worst=None
for q in range(3,120):
    vals={}
    for k in range(2,120):
        j,r=divmod(q,3); w,Tn=comp(k-2+j,[t5]*(j-(r>0))+([t7] if r==1 else [t9] if r==2 else []))
        nb=k-2+2*q; rho=1+(q+1)*(nb-1); Tb=nb+(q+1)*comb(nb,2)
        c=2*(rho-w)+23*q*(k-1); assert c>0,(q,k)
        v=c*23*k/2+Tb-Tn; assert v>0,(q,k,v)
        if k==2: assert v==[54*j**3+549*j*j+831*j,54*j**3+603*j*j+591*j-230,54*j**3+657*j*j+99*j-576][r]
        vals[k]=v
        if k>=4: assert vals[k]-2*vals[k-1]+vals[k-2]>0 and vals[3]>vals[2]   # quadratic in k, convex, increasing
        worst=min(worst or (v,),(v,q,k))
print('Step 2: smallest saving (saving, q, k)',worst)
# --- Step 3, q = 1: B5 -> B7, all weights 23
for k in range(3,400):
    v=23*k*(k+1)+529*comb(k,2)+k*k-(k-2)-comb(k-2,2)-34*(23*k+k-2-23)-119
    assert v>0 and 23*(k-1)+k+1-34>0 and v==2*(144*k*k-528*k+365)
    assert k==3 or v>pv
    pv=v
    if k==3: print('Step 3, q=1, k=3: saving',v)
    # two B7 -> B5, plus a single vertex with a B5
    S=23*(k-2)+114; b=[57,57]+[23]*(k-2); e=lambda L:(sum(L)**2-sum(x*x for x in L))//2
    w,Tn=comp(k-1,[t5]); v=S*(2*k-1)+2*e(b)+k*k-(S-68)*w-e([23]*k)-Tn; assert v>=288*k*k+2448*k-918>0
# --- Step 3, q = 2, k >= 3: B5 -> D9 ; or B7 -> B5 plus a single vertex with a B5
for k in range(3,400):
    nb=k+2; Tb=nb+3*comb(nb,2); S=23*k
    v=S*(3*k+4-(k-2))+2*comb(k,2)*529+Tb-(k-2)-comb(k-2,2)-80*(S+k-2-23)-276
    assert v>=576*(k-1)*(k-3) and (v>0 or k==3),(k,v)
    if k<6: print('Step 3, q=2, k =',k,': saving >=',v)
    S=23*(k-1)+57;b=[57]+[23]*(k-1); w,Tn=comp(k-1,[t5]); v=S*(3*k+4)+3*e(b)+Tb-(S-34)*w-e([23]*k)-Tn; assert v>=576*k*k+1488*k-2239>0
# --- Step 3, diamond: clean branch with a B7 ; diamond moved in front of a B5
a,b=23,57; w,Tn=comp(1,[t5]); assert 11*(a+b)+4*a*b+23-w*(a+b-34)-a*(b-34)-Tn>0
for a in range(23,90):
    for b in range(23,90): assert 4*a*b+11*(a+b)+23-(a*b+80*(a+b-23)+276)==3*(a-23)*(b-23)
# --- Steps 4 and 5: (R1, R2, R1*R2, sum of T) after < before, the product counting at least once
def moins(u,v): return all(x<=y for x,y in zip(u[:-1],v[:-1])) and u[-2]+u[-1]<v[-2]+v[-1]
assert moins((23,81,23*81,57+1625),(103,103,103**2,666))      # 9+9 -> 5+13
assert moins((23,47,23*47,57+690),(103,57,103*57,509))        # 9+7 -> 5+11
assert 529+2*23*47+57+57+690 < 3*57*57+3*176                  # 7+7+7 -> 5+5+11
# --- Lemma 2(a) and 2(e): tables
B7=[tuple(map(int,x)) for x in re.findall(r'^m=7 .*?R=(\d+),T=(\d+)',open('blocks7.txt').read(),re.M)]
assert sorted(B7)==[(57,176),(59,194),(61,196),(63,204)]
mn={int(a):(int(b),int(c)) for a,b,c in re.findall(r'^n=(\d+) .*?min=(\d+) minimisers=(\d+)',open('min.txt').read(),re.M)}
assert mn=={**{4:(34,1),6:(135,1),8:(376,1)},**{n:(f(n),1) for n in range(10,21,2)}}
print('all checks passed')
