# systemes entiers aleatoires tres disperses, comptage exact ; N=2..6 ; + lemme V direct, + zeros permis, + exposants reels entiers a trous
import time,random,collections,sys
from ex import *
from struct_parts import parts
random.seed(int(sys.argv[1]));t0=time.time();C=collections.Counter();M={};viol=0
def big(s):return max(1,int(10**(random.uniform(0,s))))
def rec(k,c,b):
    global viol
    C[k]+=1;M[k]=(max(M.get(k,(0,0))[0],c),b)
    if c>b:viol+=1;print('VIOLATION',k,c,b)
while time.time()-t0<50:
    N=random.randint(2,6);comp=random.choice(list(parts(N)));s=random.choice([1,3,6,12,20]);sp=[];sc=[]
    zero=random.random()<.2
    for n in comp:
        a=[big(s) for _ in range(n+1)]
        if random.random()<.5: # log-concave en gros: sites separes
            e=0;st=0;a=[]
            for i in range(n+1):a.append(e);st-=random.uniform(0,s/2);e+=st
            m=min(a);a=[max(1,int(10**(x-m+2))) for x in a]
        if zero and n>1:
            for i in range(1,n):
                if random.random()<.5:a[i]=0
        f=[random.randint(-100,100)*big(2) for _ in range(n+1)];sp.append((a,f));sc.append((a,[i*c for c in [big(3)] for i in range(n+1)]))
    tag='Z' if zero else ''
    Q,P=build(sp);R=ders(Q,P,4 if N<=4 else 3)
    for k in range(1,len(R)):
        if R[k]:rec((tag+'S%d'%k,N),changes(R[k]),k*N-1)
    den=big(s+3)
    if R[2]:rec((tag+'S2+eau',N),changes(water([den*x for x in R[2]],P,random.choice([-1,1])*big(3),random.choice([-1,1])*big(3))),2*N+1)
    Q,P=build(sc);R=ders(Q,P,2);rec((tag+"beta'",N),changes(R[2]),2*N-1);rec((tag+"beta'+eau",N),changes(water([den*x for x in R[2]],P,big(3),big(3))),2*N+1)
    # lemme V avec borne fine = changements de la suite des differences
    MM=random.randint(2,10);b=[big(s) for _ in range(MM+1)];rho=[random.randint(-5,5) for _ in b];d=[y-x for x,y in zip(rho,rho[1:]) if y!=x]
    if d:
        r=ders([x*y for x,y in zip(b,rho)],b,1)[1];c=changes(r);bd=sum(1 for x,y in zip(d,d[1:]) if x*y<0);rec(('lemmeV',MM),c-bd,0)
    # exposants a trous : S'' <= |L+L|-2, S''' <= |3L|-2
    n=random.randint(2,5);L=[0]+sorted(random.sample(range(1,15),n));a=[0]*(L[-1]+1);f=a[:]
    for i in L:a[i]=big(s);f[i]=random.randint(-99,99)
    R=ders([x*y for x,y in zip(a,f)],a,3);L2={x+y for x in L for y in L};L3={x+y for x in L2 for y in L}
    if R[2]:rec(('trous S2 - borne',n),changes(R[2])-(len(L2)-2),0)
    if R[3]:rec(('trous S3 - borne',n),changes(R[3])-(len(L3)-2),0)
for k in sorted(C):print(k,'essais',C[k],'max',M[k][0],'borne',M[k][1])
print('TOTAL comptages',sum(C.values()),'violations',viol)
