# Exemples 5 et 6 : programme independant, arithmetique exacte (Fraction). f(r)=k3 a b-km3 w^2-r est un QUADRATIQUE en r.
from fractions import Fraction as Q
import math
def lin(k):
    ka,kma,kb,kmb,k3,km3=k; D=1+ka/kma+kb/kmb
    w=(1/D,(1/kma+1/kmb)/D); a=(ka/kma*w[0],ka/kma*w[1]-1/kma); b=(kb/kmb*w[0],kb/kmb*w[1]-1/kmb); return w,a,b
def vit(k,eps=Q(1,10**12)):
    w,a,b=lin(k); k3,km3=k[4:]; ev=lambda l,r:l[0]+l[1]*r
    f=lambda r:k3*ev(a,r)*ev(b,r)-km3*ev(w,r)**2-r
    rm=min(-l[0]/l[1] for l in(a,b) if l[1]<0); assert f(Q(0))>0 and f(rm)<0
    assert a[1]+b[1]<0                      # jamais les deux croissantes
    if a[1]*b[1]<0: assert k3*a[1]*b[1]-km3*w[1]**2<0   # f concave ; sinon a,b decroissantes, w croissante, f decroissante
    lo,hi=Q(0),rm
    while hi-lo>eps*hi:
        m=(lo+hi)/2; m=m.limit_denominator(10**25) if lo<m.limit_denominator(10**25)<hi else m
        if f(m)>0: lo=m
        else: hi=m
    c=[ev(l,lo) for l in(w,a,b)]; assert min(c)>0
    return lo,hi,[float(x) for x in c]
K5=lambda t:(148*t,Q(1,20)/t**3,148*t**2,7/t**2,7/t**2,t**6/7)
K6=lambda u:(Q(1,200)*u,Q(256,55)*u**8,Q(1,37)*u**2,Q(4,37)*u**4,8*u**3,Q(0))
def ext(K,G):
    v=[(x,)+vit(K(x)) for x in G]; o=[]
    for i in range(1,len(v)-1):
        if v[i][1]>max(v[i-1][2],v[i+1][2]): o.append(('sommet',)+v[i])
        if v[i][2]<min(v[i-1][1],v[i+1][1]): o.append(('creux',)+v[i])
    return o,v
def XA(K,x,i,h=Q(1,10**5)):
    k=list(K(x)); r=[]
    for s in(1+h,1-h): z=k[:]; z[2*i]*=s; z[2*i+1]*=s; r.append(math.log(vit(z,Q(1,10**22))[0]))
    return (r[0]-r[1])/(2*float(h))
for nom,K,G in (('Ex.5',K5,[Q(j,200) for j in range(4,1200,2)]),('Ex.6',K6,[Q(j,400) for j in range(8,400)])):
    o,v=ext(K,G); print(nom,'grille',float(G[0]),'a',float(G[-1]),len(G),'points')
    for e in o: print("  ",e[0],"en",float(e[1]),"r =",float(e[2]),"(w,a,b) =",["%.4g"%c for c in e[4]],"X =",[round(XA(K,e[1],i),3) for i in range(3)], "" if nom=='Ex.5' else "T = %.3f"%(-1/math.log(e[1])))
k=K5(Q(7,5)); print("Ex.5 K_global =",float(k[0]*k[2]*k[4]/(k[1]*k[3]*k[5])),"= constant :",K5(Q(1,3))[0]*K5(Q(1,3))[2]*K5(Q(1,3))[4]/(K5(Q(1,3))[1]*K5(Q(1,3))[3]*K5(Q(1,3))[5])==k[0]*k[2]*k[4]/(k[1]*k[3]*k[5]))
print("r(0.15), r(1.35), r(2.45) =",[float(vit(K5(Q(j,100)))[0]) for j in(15,135,245)])
print("Ex.5 en kT : ln(k/k') de chaque etape aux deux sommets",[[round(math.log(K5(t)[2*i]/K5(t)[2*i+1]),2) for i in range(3)] for t in(Q(3,20),Q(49,20))])
