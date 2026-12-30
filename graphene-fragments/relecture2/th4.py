# Theoreme 4 reimplemente depuis le seul enonce de note.md (section 8). Series tronquees a l'ordre K.
from math import isqrt
def pmin(N):
    p=isqrt(6*N-1)+1
    return p if (p-N)%2==0 else p+1
class S:  # series tronquees, listes d'entiers
    @staticmethod
    def one(K): return [1]+[0]*K
    @staticmethod
    def mulbin(a,e,s): # *(1+s q^e)
        r=a[:]
        for i in range(e,len(a)): r[i]+=s*a[i-e]
        return r
    @staticmethod
    def divbin(a,e,s): # /(1+s q^e)
        assert e>0; r=a[:]
        for i in range(e,len(a)): r[i]-=s*r[i-e]
        return r
def poch(a,n,div=False,e0=1,st=1,s=-1): # (∓q^e0; q^st)_n
    f=S.divbin if div else S.mulbin
    for i in range(n): a=f(a,e0+st*i,s)
    return a
def coef(K2,den,f):
    if K2<0 or K2%den: return 0
    k=K2//den; return f(k)[k]
def lemD(bl,e):
    def f(k):
        a=S.mulbin(S.one(k),e,-1)
        for b in bl: a=poch(a,b,True)
        return a
    return f
def Sa(ech,b,bp,K):
    m,mp=b//2,bp//2; t=3 if b%2 else 1; tp=3 if bp%2 else 1; n=m+mp+sum(ech); a=S.one(K)
    a=poch(a,n,False,2,2); a=poch(a,n,False,t,2,1); a=poch(a,n,False,tp,2,1)
    a=poch(a,n,True,t+tp+2*n-2,2)
    for u in ech: a=poch(a,u,True,2,2)
    for mm,tt in((m,t),(mp,tp)): a=poch(a,mm,True,2,2); a=poch(a,mm,True,tt,2,1)
    return a
def aire(a): return (a[0]+a[1]+a[2])**2-a[0]**2-a[2]**2-a[4]**2
def types(p):
    for x in range(p+1):
        for y in range(p+1-x):
            z=p-x-y
            for a1 in range(min(x,y)+1):
                a=(x-a1,a1,y-a1); 
                # a3+a4=x, a4+a5=y, a2+a3=z
                a3=z-a[2]; a4=x-a3; a5=y-a4
                if min(a3,a4,a5)>=0: yield a+(a3,a4,a5)
def tout(N):
    p=pmin(N); c=0
    for a in types(p):
        def f(k):
            s=S.one(k)
            for b in a: s=poch(s,b,True)
            return s
        c+=coef(aire(a)-N,2,f)
    F1=coef(p*p//6-N,12,lemD([p//6],p//6)) if p%6==0 else 0
    F2=sum(coef(x*x+4*x*(p//3-x)+(p//3-x)**2-N,6,lemD([x,p//3-x],p//3)) for x in range(p//3+1)) if p%3==0 else 0
    F3=0
    if p%2==0:
        h=p//2
        for x in range(h+1):
            for y in range(h+1-x):
                z=h-x-y; F3+=coef(2*(x*y+y*z+z*x)-N,4,lemD([x,y,z],h))
    R0=R1=0
    for a1 in range(p//2+1):
        for a2 in range(p//2+1-a1):
            for a0 in range(p-2*a1-2*a2+1):
                a=(a0,a1,a2,p-2*a1-2*a2-a0,a2,a1)
                if a[0]+a[1]==a[3]+a[4] and a[1]+a[2]==a[4]+a[5]:
                    R0+=coef(aire(a)-N,2,lambda k:Sa([a1,a2],a0,a[3],k))
    if p%2==0:
        for x in range(p//4+1):
            y=(p-4*x)//2; a=(x,x,y,x,x,y)
            R1+=coef(aire(a)-N,2,lambda k:Sa([x,x,y],0,0,k))
    s=c+2*F1+2*F2+F3+3*R0+3*R1
    return p,c,s,F1,F2,F3,R0,R1
if __name__=="__main__":
    import sys,glob
    M={}
    for fn in ("enum-brut.txt","enum-elague.txt","enum-suite.txt"):
        for l in open(fn):
            if '|' not in l: continue
            A,B,C=l.split('|'); N,p,c,o=map(int,A.split()); r=list(map(int,B.split())); m=[int(x) for x in C.split()[:6]]
            P,cc,s,F1,F2,F3,R0,R1=tout(N)
            ok=(P,cc,s)==(p,c,12*o) and r==[c,F1,F2,F3,F2,F1] and sorted(m)==sorted([R0]*3+[R1]*3) and 'sous_min=0' in C
            M.setdefault(fn,[]).append((N,ok))
    for fn in M: print(fn,len(M[fn]),"valeurs, N =",[n for n,_ in M[fn]],"desaccords:",[n for n,k in M[fn] if not k])
    L=[tout(N) for N in range(1,301)]
    print("divisible par 12 pour N<=300:",all(l[2]%12==0 for l in L)); print("c*:",[l[2]//12 for l in L[:60]])
    print("c*=1:",[i+1 for i,l in enumerate(L) if l[2]==12])
