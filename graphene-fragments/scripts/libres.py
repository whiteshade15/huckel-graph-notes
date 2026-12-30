# Nombre de fragments optimaux a isometrie pres (Burnside). usage: libres.py NMAX_formule NMAX_brut
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0]); from formule import *
def mul(a,b,K):
    r=[0]*(K+1)
    for i,x in enumerate(a):
        if x:
            for j in range(K+1-i): r[i+j]+=x*b[j]
    return r
def fac(r,e,s,K,inverse=False):          # multiplie (ou divise) r par (1 + s q^e)
    r=r[:]
    if inverse:
        for k in range(e,K+1): r[k]-=s*r[k-e]
    else:
        for k in range(K,e-1,-1): r[k]+=s*r[k-e]
    return r
def cyc(a,k):                            # coefficient de (1-q^c)/prod (q)_ai, c = somme
    c0=sum(a); return prod(tuple(sorted(a)),k)-(prod(tuple(sorted(a)),k-c0) if k>=c0 else 0)
def rot(N,p):
    f1=f2=f3=0
    if p%6==0:
        s=p//6; A=6*s*s
        if A>=N and (A-N)%12==0: f1=cyc((s,),(A-N)//12)
    if p%3==0:
        c0=p//3
        for x in range(c0+1):
            y=c0-x; A=x*x+4*x*y+y*y
            if A>=N and (A-N)%6==0: f2+=cyc((x,y),(A-N)//6)
    if p%2==0:
        c0=p//2
        for x in range(c0+1):
            for y in range(c0+1-x):
                z=c0-x-y; A=2*(x*y+y*z+x*z)
                if A>=N and (A-N)%4==0: f3+=cyc((x,y,z),(A-N)//4)
    return f1,f2,f3
def sym(paires,centres,k):               # paires: tailles des blocs echanges ; centres: deux blocs fixes
    K=k; t=[3 if c0%2 else 1 for c0 in centres]; m=[c0//2 for c0 in centres]; n=sum(paires)+sum(m)
    r=[1]+[0]*K
    for i in range(n):
        for tt in t: r=fac(r,2*i+tt,1,K)
        r=fac(r,2*i+2,-1,K)
        r=fac(r,2*(n-1+i)+t[0]+t[1],-1,K,True)
    for x in paires+m:
        for j in range(1,x+1): r=fac(r,2*j,-1,K,True)
    for tt,mm in zip(t,m):
        for i in range(mm): r=fac(r,2*i+tt,1,K,True)
    return r[K]
def refl(N,p):
    e=o=0
    for a1 in range(p//2+1):
        for a2 in range(p//2+1-a1):      # a0+a1=a3+a2, a0+a3=p-2a1-2a2
            u=p-2*a1-2*a2
            if (u+a2-a1)%2: continue
            a0=(u+a2-a1)//2; a3=u-a0
            if a0<0 or a3<0: continue
            A=aire((a0,a1,a2,a3,a2,a1))
            if A>=N: e+=sym([a1,a2],[a0,a3],(A-N)//2)
    if p%2==0:
        for x in range(p//4+1):
            y=(p-4*x)//2; A=aire((x,x,y,x,x,y))
            if A>=N: o+=sym([x,x,y],[0,0],(A-N)//2)
    return e,o
def libre(N):
    p=pmin(N); f1,f2,f3=rot(N,p); e,o=refl(N,p); S=c(N)+2*f1+2*f2+f3+3*e+3*o
    assert S%12==0,(N,c(N),f1,f2,f3,e,o); return S//12
# --- controle : engendrement des mots, formes canoniques sous les 12 isometries
def mots(a,K):
    from mots import canon
    p=sum(a); cur={canon(tuple(i for i in range(6) for _ in range(a[i])),p)}
    for k in range(K):
        nx=set()
        for w in cur:
            e=list(w)+[w[0]+6]
            for j in range(p):
                if e[j]<e[j+1]:
                    v=list(w)
                    if j<p-1: v[j],v[j+1]=v[j+1],v[j]
                    else: v[p-1],v[0]=w[0]+6,w[p-1]-6
                    nx.add(canon(v,p))
        cur=nx
    return cur
def brut(N):
    from mots import canon
    p=pmin(N); W=set()
    for a in hexagones(p):
        A=aire(a)
        if A>=N: W|=mots(a,(A-N)//2)
    vu=set(); orb=0
    for w in W:
        if w in vu: continue
        orb+=1
        for m in range(6):
            vu.add(canon(tuple(x+m for x in w),p)); vu.add(canon(tuple(m-x for x in reversed(w)),p))
    assert len(W)==c(N) and vu==W; return orb
if __name__=="__main__":
    M,B=int(sys.argv[1]),int(sys.argv[2])
    L=[libre(n) for n in range(1,M+1)]; print(L)
    print("mots, N <=",B,"desaccords:",[(n,brut(n),L[n-1]) for n in range(1,B+1) if brut(n)!=L[n-1]])
