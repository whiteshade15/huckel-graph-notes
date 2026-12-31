"""6.3 (viii) : tous les tubes (l,l0)=(6,11), k=1..6, tous decalages ; symetries, bascules ; mot non palindrome en controle."""
from math import gcd
from carte import rotation,canon
def mot(l1,l2):
    c=l1+l2; s=next(s for s in range(1,c) if (s*l1+1)%c==0); w=[2]*c
    for t in range(1,l1+1): w[t*s%c]=1
    return w
def tube(w1,w2,l,m,k,off,rev):
    T=[]
    for i in range(l): T.append(('K',('a',i),('a',(i+1)%l)))
    def anneau(w,a,z,la,lz,flip,sh):
        i=j=0
        for x in w:
            if x==1: t=(a(i+1),a(i),z(j+sh)); i+=1
            else: t=(a(i),z(j+sh),z(j+1+sh)); j+=1
            T.append(t if not flip else t[::-1])
    anneau(w1,lambda i:('a',i%l),lambda j:(0,j%m),l,m,False,0)
    for t in range(k):
        for i in range(m):
            T.append(((t,i),(t+1,(i+1)%m),(t,(i+1)%m))[::1]); T.append(((t,i),(t+1,i),(t+1,(i+1)%m)))
    anneau(w2,lambda i:('b',i%l),lambda j:(k,j%m),l,m,True,off)
    for i in range(l): T.append((('b',(i+1)%l),('b',i),'K*'))
    return T
w=mot(6,11); print("mot",''.join(map(str,w)))
for k in range(1,7):
    s=set(); deg=set(); ipr=set(); nb=0; autre=0
    for off in range(11):
        for ww in(w,w[::-1]):
            R=rotation(tube(w,ww,6,11,k,off,0)); c,A=canon(R); s.add((len(A),sum(1 for t,_ in A if t==A[0][0])))
            D=[len(x) for x in R.values()]; deg.add((min(D),max(D),D.count(5)))
            ipr.add(all(not(len(R[x])==5==len(R[y])) for x in R for y in R[x]))
    print("k=%d faces=%d (|Aut|,|Aut+|)=%s degres(min,max,nb5)=%s IPR=%s"%(k,len(R),sorted(s),sorted(deg),ipr))
