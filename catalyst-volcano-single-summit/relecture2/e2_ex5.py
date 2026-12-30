#!/usr/bin/env python3
"""python3 e2_ex5.py > e2.txt : exemples 5 et 6 recalcules sans verif.py (mpmath, racine de f par dichotomie) ; etape de plus grand X le long de la courbe."""
from mpmath import mp,mpf,log,matrix,lu_solve,exp
mp.dps=40
def etat(k):
    k1,k1p,k2,k2p,k3,k3p=map(mpf,k)
    W=lambda r:(1+r/k1p+r/k2p)/(1+k1/k1p+k2/k2p); a=lambda r:(k1*W(r)-r)/k1p; b=lambda r:(k2*W(r)-r)/k2p
    f=lambda r:k3*a(r)*b(r)-k3p*W(r)**2-r
    # borne : premier zero de a ou b
    D=1+k1/k1p+k2/k2p; c=1/k1p+1/k2p; z=[]
    for kk in (k1,k2):
        pente=kk*c/D-1
        if pente<0: z.append(-(kk/D)/pente)
    lo,hi=mpf(0),min(z)
    assert f(lo)>0>f(hi)
    for _ in range(130):
        m=(lo+hi)/2
        if f(m)>0: lo=m
        else: hi=m
    r=(lo+hi)/2; return r,W(r),a(r),b(r)
def X(k):
    r,w,a,b=etat(k); k1,k1p,k2,k2p,k3,k3p=map(mpf,k)
    R=[]
    for idx in ((0,1),(2,3),(4,5)):
        v=[]
        for e in (mpf(10)**-10,-mpf(10)**-10):
            q=[mpf(x) for x in k]; q[idx[0]]*=exp(e); q[idx[1]]*=exp(e); v.append(log(etat(q)[0]))
        R.append((v[0]-v[1])/(2*mpf(10)**-10))
    return R
K5=lambda t:(148*t,t**-3/20,148*t**2,7*t**-2,7*t**-2,t**6/7)
K6=lambda u:(u/200,mpf(256)/55*u**8,u**2/37,mpf(4)/37*u**4,8*u**3,0)
def extr(K,lo,hi,s):
    g=(mpf(5)**.5-1)/2; f=lambda y:s*etat(K(exp(y)))[0]; lo,hi=log(mpf(lo)),log(mpf(hi))
    for _ in range(120):
        c=hi-g*(hi-lo); d=lo+g*(hi-lo)
        if f(c)>f(d): hi=d
        else: lo=c
    return exp((lo+hi)/2)
t1=extr(K5,.12,.3,1); tm=extr(K5,.5,2,-1); t2=extr(K5,2,3,1)
for n,t in (('sommet 1',t1),('creux',tm),('sommet 2',t2)): print("ex5",n,"t=%.4f r=%.5f"%(t,etat(K5(t))[0]),"X=",[round(float(x),4) for x in X(K5(t))])
print("ex5 en t=27/20 : r=%.6f"%etat(K5(mpf(27)/20))[0],"X=",[round(float(x),5) for x in X(K5(mpf(27)/20))])
print("ex5 ecart en x = 4 ln(t2/t1) = %.3f"%(4*log(t2/t1)))
N=300; ys=[log(t1)+(log(t2)-log(t1))*i/N for i in range(N+1)]; am=[]; mg=[]
for y in ys:
    x=X(K5(exp(y))); am.append(max(range(3),key=lambda i:x[i])+1); mg.append((float(x[2]-max(x[0],x[1])),float(exp(y))))
print("ex5 etape de plus grand X sur",N+1,"points entre les deux sommets :",sorted(set(am)),"; plus petite avance de X_3 : %.4f en t=%.4f"%min(mg))
ts=[mpf(5)/100*mpf(100)**(mpf(i)/2000) for i in range(2001)]; r=[etat(K5(t))[0] for t in ts]
print("ex5 maxima locaux sur 2001 points de t=0,05 a 5 :",[round(float(ts[i]),3) for i in range(1,2000) if r[i]>r[i-1] and r[i]>r[i+1]])
us=[mpf(i)/1000 for i in range(5,1000)]; r=[etat(K6(u))[0] for u in us]
print("ex6 maxima locaux sur 995 points :",[(float(us[i]),float(r[i])) for i in range(1,994) if r[i]>r[i-1] and r[i]>r[i+1]])
a=extr(K6,.12,.21,1); b=extr(K6,.5,.9,1); c=extr(K6,.2,.4,-1); print("ex6 optima u=%.5f (r=%.4e), %.5f (r=%.4e), creux %.5f (r=%.4e) ; rapport des T = %.3f"%(a,etat(K6(a))[0],b,etat(K6(b))[0],c,etat(K6(c))[0],log(a)/log(b)))
print("ex6 X aux optima et au creux",[[round(float(x),3) for x in X(K6(z))] for z in (a,c,b)])
