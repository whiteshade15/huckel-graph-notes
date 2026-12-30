from ex import *
import sys,math,collections
def parse(l):
    v=l.split();mode,N,J=map(int,v[1:4]);q=4;sp=[]
    for _ in range(J):
        n=int(v[q]);q+=1;la=[float(x) for x in v[q:q+n+1]];q+=n+1;f=[float(x) for x in v[q:q+n+1]];q+=n+1;sp.append((la,f))
    sA,A,sB,B=int(v[q]),float(v[q+1]),int(v[q+2]),float(v[q+3]);return mode,N,sp,sA,A,sB,B
def rat(x):return Fr(x)
def ints(v):
    L=1
    for x in v:L=L*x.denominator//gcd(L,x.denominator)
    return [int(x*L) for x in v],L
def exact(l):
    mode,N,sp,sA,A,sB,B=parse(l);S=[];fs=[]
    for la,f in sp:
        m=max(la);a,_=ints([Fr(math.exp(x-m)).limit_denominator(10**60) for x in la]);S.append(a)
        fs.append([Fr(x) for x in f])
        if mode in(4,5): # f_i=c i exact
            c=Fr(f[1]);fs[-1]=[c*i for i in range(len(f))]
    flat,L=ints([x for f in fs for x in f]);q=0;s2=[]
    for a in S:s2.append((a,flat[q:q+len(a)]));q+=len(a)
    k={1:1,2:2,3:3,4:2,5:2,6:2}[mode];Q,P=build(s2);R=ders(Q,P,k)[k]
    if mode in(4,6):
        (AA,BB),M=ints([sA*Fr(math.exp(A)),sB*Fr(math.exp(B))]);R=water([M*c for c in R],P,AA*L,BB*L)
    b={1:N-1,2:2*N-1,3:3*N-1,4:2*N+1,5:2*N-1,6:2*N+1}[mode]
    return (changes(R) if R else 0),b,mode,N,tuple(len(a)-1 for a in S)
if __name__=='__main__':
    C=collections.Counter();mx={};bd={}
    for fn in sys.argv[1:]:
        for l in open(fn):
            if l[:4] in('SYS ','OVER'):
                c,b,mode,N,comp=exact(l);k=(mode,N,comp);C[k]+=1;mx[k]=max(mx.get(k,0),c);bd[k]=b
                if l[0]=='O':print('OVER flottant, exact',c,'borne',b)
                if c>b:print('*** VIOLATION',l)
    for k in sorted(C):print(k,'systemes',C[k],'max exact',mx[k],'borne',bd[k])
    print('TOTAL',sum(C.values()))
