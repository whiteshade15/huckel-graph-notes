# zone 0<t<t_M : profil de passages, mp, exemples ; + escaliers cibles ; + D : R exact en rationnels (Sturm sur B^.. p entier)
import sympy as sp, random, time
random.seed(5); x=sp.symbols('x')
t0=time.time(); cnt=0; h={}
# p=P/Q entiers : exposants -P,0,Q ; X=e^{t} ; R polynome de Laurent en X ; compter racines X>0 exactement
while time.time()-t0<50:
    P=random.randint(1,7);Q=random.randint(1,7)
    a=sp.Rational(random.randint(1,1000),random.randint(1,1000))*sp.Integer(10)**random.randint(-6,6); b=sp.Rational(random.randint(1,1000),random.randint(1,1000))*sp.Integer(10)**random.randint(-6,6)
    lam=[0,P,P+Q]; c=[a,1,b]
    d=lambda f: sp.Poly(sp.Poly(x,x)*f.diff(x),x)
    F=sp.Poly(sum(c[i]*x**lam[i] for i in range(3)),x)
    # invariant par multiplication e^{kt} : W et r'' : multiplier P par e^{kt} multiplie r par 1 (P et sqrt W), donc R comptage inchange
    F1=d(F);F2=d(F1);W=F*F2-F1*F1;W1=d(W);W2=d(W1)
    R=F2*W*W-F1*W1*W+F*(W1*W1*sp.Rational(3,4)-W*W2*sp.Rational(1,2))
    R=sp.Poly(sp.Poly(R,x).monic(),x); 
    while R.eval(0)==0: R=sp.quo(R,sp.Poly(x,x))
    n=R.count_roots(0,None); h[n]=h.get(n,0)+1; cnt+=1
print('comptage exact zeros de R, niveaux entiers:',cnt,h)
