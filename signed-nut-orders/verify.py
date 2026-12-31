#!/usr/bin/env python3
"""Checks everything the note uses. Python 3 standard library only, exact arithmetic.
usage: python3 verify.py [RMAX]     (graphs are built and tested for 4 <= rho <= RMAX, default 24)"""
import json,sys,os
from fractions import Fraction as F
P=2**61-1
def need(c,msg):
    if not c: raise SystemExit('FAILED: '+msg)
def allowed(d,n):
    """claimed U(d) for d>=4"""
    if d<4 or n<=d or n*d%2: return False
    if d==4: return n==5 or n>=7
    if d==5: return n>=10
    return n>=d+1 if d%4==0 else n>=d+2
def is_signed_regular(A,d):
    n=len(A)
    return all(len(r)==n for r in A) and all(A[i][i]==0 and all(A[i][j] in(-1,0,1) and A[i][j]==A[j][i] for j in range(n)) and sum(map(abs,A[i]))==d for i in range(n))
def unbalanced_connected(A):
    n=len(A);s=[0]*n;s[0]=1;q=[0];neg=False
    for v in q:
        for j in range(n):
            if A[v][j]:
                w=s[v]*A[v][j]
                if s[j]==0: s[j]=w;q.append(j)
                elif s[j]!=w: neg=True
    return neg and len(q)==n
def rank_mod(A):
    M=[[x%P for x in r] for r in A];n=len(M);rk=0
    for c in range(n):
        p=next((i for i in range(rk,n) if M[i][c]),None)
        if p is None: continue
        M[rk],M[p]=M[p],M[rk];iv=pow(M[rk][c],-1,P);R=M[rk]
        for i in range(rk+1,n):
            if M[i][c]:
                f=M[i][c]*iv%P;M[i]=[(x-f*y)%P for x,y in zip(M[i],R)]
        rk+=1
    return rk
def check_nut(A,x,d,what):
    need(is_signed_regular(A,d),what+' regular')
    need(all(v!=0 for v in x),what+' full')
    need(all(sum(a*b for a,b in zip(r,x))==0 for r in A),what+' kernel')
    need(rank_mod(A)==len(A)-1,what+' rank')          # rank over Q >= rank mod P = n-1, and x is in the kernel
    need(unbalanced_connected(A),what+' unbalanced')
def solve(A,b):
    n=len(A);M=[[F(v) for v in r]+[F(t)] for r,t in zip(A,b)]
    for c in range(n):
        p=next((i for i in range(c,n) if M[i][c]),None)
        need(p is not None,'singular block')
        M[c],M[p]=M[p],M[c];d=M[c][c];M[c]=[v/d for v in M[c]]
        for i in range(n):
            if i!=c and M[i][c]:
                f=M[i][c];M[i]=[u-f*v for u,v in zip(M[i],M[c])]
    return [r[n] for r in M]
def load():
    d=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'data.json')))
    base={}
    for k,v in d['base'].items():
        r,n=map(int,k.split(','));A=[[0]*n for _ in range(n)];it=iter(v['e'])
        for i in range(n):
            for j in range(i+1,n): A[i][j]=A[j][i]={'0':0,'+':1,'-':-1}.get(next(it,None),9)
        need(next(it,None) is None,'length');base[r,n]=(A,[int(c) for c in v['x']])
    return {int(s):v for s,v in d['D'].items()},d['J'],base
D,J,base=load()
need(set(base)=={(d,n) for d in range(4,12) for n in range(d+1,5*d) if allowed(d,n) and not allowed(d,n-2*d)}|{(14,43),(15,46)},'base list')
# ---------- blocks
Dab={}
for s,v in D.items():
    w1,w2=v['w'];A=v['A'];need(w1+w2==s and len(A)==8,'D size')
    need(all(A[i][j]==A[j][i] and A[i][j] in(-1,0,1) and A[i][i]==0 for i in range(8) for j in range(8)),'D sym')
    need([sum(map(abs,r)) for r in A]==[w1]*4+[w2]*4,'D degrees')
    a=solve(A,[1]*4+[0]*4);b=solve(A,[0]*4+[1]*4)
    need(sum(a[:4])==sum(a[4:])==sum(b[:4])==sum(b[4:])==0,'D sums')
    need(all(u or t for u,t in zip(a,b)),'D full')
    r=len({-t/u for u,t in zip(a,b) if u and t})
    need(12-w1>r and 12-w2>=1,'D ratios');Dab[s]=(a,b,r)
need(sorted(D)==list(range(2,15)),'D list')
Jc={}
for key,A in J.items():
    w={'0:4':3,'1:6':4}.get(key) or int(key[1:].split(':')[0]);m=int(key.split(':')[1])
    need(len(A)==m and is_signed_regular(A,w),'J regular')
    c=solve(A,[1]*m);need(sum(c)==0 and all(c),'J vector');Jc[w,m]=(A,c)
print('blocks: 13 blocks of type D and',len(J),'blocks of type J correct')
def dsum(L):
    m=sum(map(len,L));M=[[0]*m for _ in range(m)];o=0
    for B in L:
        for i,r in enumerate(B):
            for j,v in enumerate(r): M[o+i][o+j]=v
        o+=len(B)
    return M
def jblock(delta):
    """list of basic pieces of a w-regular block on m=delta+1+w vertices"""
    if delta==0: return [(3,4)]
    if delta==1: return [(4,6)]
    if delta%4==2: return [(1,4)]*((delta+2)//4)
    if delta%4==0:
        m=delta+4; return [(3,8)]*(m//8) if m%8==0 else [(3,8)]*((m-12)//8)+[(3,12)]
    m=delta+3; t={0:[(2,6)],2:[(2,8)],4:[(2,10)]}[m%6]
    return [(2,6)]*((m-t[0][1])//6)+t
def step(d,n):
    """which reduction the proof uses for (d,n)"""
    if (d,n) in base: return ('B',)
    if n>=3*d+1 and allowed(d,n-2*d): return ('F',d,n-2*d)
    need(d>=12,'J and D are used only for rho >= 12'); dl=n-1-2*d; de=n-1-d
    if de<=1 or dl<=-8:
        L=jblock(de);m=sum(t[1] for t in L);w=L[0][0]
        need(all(t[0]==w for t in L) and m==de+1+w and all(t in Jc for t in L),'J arithmetic')
        return ('J',d-m,n-m,L)
    j,s=(1,7-dl) if dl<=5 else next((j,8*j-1-dl) for j in range(1,10**6) if 2<=8*j-1-dl<=9)
    need(2<=s<=14 and 8*j-1-s==dl,'D arithmetic')
    return ('D',d-4*j,n-8*j,s,j)
# ---------- arithmetic of the induction
for d in range(4,601):
    for n in range(d+1,5*d+3):
        if not allowed(d,n): continue
        t=step(d,n)
        if t[0]!='B': need((t[0]=='F' and t[2]<n or t[1]<d) and allowed(t[1],t[2]),'induction %d %d'%(d,n))
print('induction: every (rho,n) with 4<=rho<=600, n<=5rho+2 reduces to an admissible smaller pair or a base graph')
# ---------- base graphs
for (d,n),(A,x) in sorted(base.items()): check_nut(A,x,d,'base %d %d'%(d,n))
print('base:',len(base),'graphs correct')
# ---------- the three operations
def signs(x,sup,avoid):
    """signs on the support such that sum(sign*x) is not in avoid"""
    c={i:(1 if x[i]>0 else -1) for i in sup};p=sum(c[i]*x[i] for i in sup);k=0
    while p in avoid:
        i=sup[k];k+=1;c[i]=-c[i];p+=2*c[i]*x[i]
    return c,p
def ints(x):
    from math import lcm,gcd
    x=[F(v) for v in x];l=1
    for v in x: l=lcm(l,v.denominator)
    x=[int(v*l) for v in x];g=0
    for v in x: g=gcd(g,v)
    return [v//g for v in x]
def join(A,x,L):
    n=len(A);N=dsum([Jc[t][0] for t in L]);c=[v for t in L for v in Jc[t][1]];m=len(N)
    e,p=signs(x,list(range(n)),{0})
    M=[A[i]+[e[i]]*m for i in range(n)]+[[e[i] for i in range(n)]+N[k] for k in range(m)]
    return M,ints(list(x)+[-p*v for v in c])
def dil(A,x,d,s,j):
    n=len(A);w1,w2=D[s]['w'];a,b,_=Dab[s];n1=d+4*j-w1
    e2,q=signs(x,list(range(n1,n)),{0});e1,p=signs(x,list(range(n1)),{0}|{-q*t/u for u,t in zip(a,b) if u})
    m=8*j;N=dsum([D[s]['A']]*j);M=[r[:]+[0]*m for r in A]+[[0]*n+r for r in N]
    for k in range(m):
        for i,v in (e1 if k%8<4 else e2).items(): M[i][n+k]=M[n+k][i]=v
    return M,ints(list(x)+[-(p*a[k%8]+q*b[k%8]) for k in range(m)])
def fowler(A,x,v=0):
    n=len(A);nb=[u for u in range(n) if A[v][u]];d=len(nb);M=[r[:]+[0]*(2*d) for r in A]+[[0]*(n+2*d) for _ in range(2*d)]
    def put(i,j,s): M[i][j]=M[j][i]=s
    y=list(x)+[0]*(2*d);y[v]=-(d-1)*x[v]
    for i,u in enumerate(nb):
        s=A[v][u];put(v,u,0);put(v,n+i,1);put(n+d+i,u,s);y[n+d+i]=x[v];y[n+i]=s*x[u]
        for k in range(d):
            if k!=i: put(n+i,n+d+k,1)
    return M,y
memo={}
def build(d,n):
    if (d,n) not in memo:
        t=step(d,n)
        if t[0]=='B': memo[d,n]=base[d,n]
        else:
            A,x=build(t[1],t[2])
            memo[d,n]=fowler(A,x) if t[0]=='F' else join(A,x,t[3]) if t[0]=='J' else dil(A,x,t[1],t[3],t[4])
    return memo[d,n]
if __name__=='__main__':
    R=int(sys.argv[1]) if len(sys.argv)>1 else 24;cnt={}
    for d in range(4,R+1):
        for n in range(d+1,3*d+3):
            if allowed(d,n):
                A,x=build(d,n);check_nut(A,x,d,'built %d %d'%(d,n));k=step(d,n)[0];cnt[k]=cnt.get(k,0)+1
    print('built and checked for rho<=%d, n<=3rho+2:'%R,cnt);print('ALL CHECKS PASSED')
