"""Contrôles exacts du théorème (sympy, arithmétique entière). python3 exact.py [graine]
1) identités de la preuve ; 2) comptage exact des changements de signe de kappa3 sur x>0."""
import sys, random
import sympy as S
t,s=S.symbols('t s'); u=S.Function('u')(t,s)
d=lambda f,k=1: S.diff(f,t,k)
us=d(u,2)+d(u)**2
m,b,w=d(u),d(u,2),d(u,3)
assert S.expand(d(us,2)-(d(b,2)+2*m*d(b)+2*b**2))==0
assert S.expand(d(us,3)-(d(w,2)+2*m*d(w)+6*b*w))==0
print("identites : OK")
x=S.symbols('x'); random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def changes(a):
    n=len(a)-1; P=S.Poly(a[::-1],x); X=S.Poly(x,x); D=lambda f: X*f.diff(x)
    W=P*D(D(P))-D(P)**2; N=D(W)*P-2*W*D(P)
    c=0
    for f,e in N.sqf_list()[1]:
        if e%2: c+=f.count_roots(0,None)-(1 if f.eval(0)==0 else 0)
    return c
assert changes([10,41,10])==3 and changes([1,4,1])==1 and changes([10,39,10])==1  # K1/K2 = a^2, seuil a = 4
print("seuil 16 pour deux sites : OK")
for n in range(1,8):
    h={}
    for _ in range(300):
        q=random.choice([0,1,2,3]); r=random.choice([1,2,4,6])
        a=[max(1,int(2**(q*i*(n-i)+random.uniform(0,2*r)))) for i in range(n+1)]
        k=changes(a); assert k%2==1 and k<=2*n-1,(a,k)
        h[(k+1)//2]=h.get((k+1)//2,0)+1
    print("n =",n,"nombre de pics : effectif",dict(sorted(h.items())),flush=True)
