"""Contre-exemple a deux molecules au plus pour la question (1). Exact (sympy), puis valeurs propres numeriques."""
import sympy as sp
a,b,y,e,c1,c2,c3,ep,z=V=sp.symbols('a b y e c1 c2 c3 epsilon z'); X=list(V[:7])
R=[(b-ep*a,{a:1,b:-1}),(a*b-ep*b**2,{a:-1,b:1}),(a*y-e,{a:-1,y:-1,e:1}),(b*y-c1,{b:-1,y:-1,c1:1}),(c1*y-c2,{c1:-1,y:-1,c2:1}),(c2*y-c3,{c2:-1,y:-1,c3:1})]
f=[sum(r*d.get(s,0) for r,d in R) for s in X]
print('rang',sp.Matrix([[d.get(s,0) for s in X] for _,d in R]).rank(),'(deficience 12-6-rang)')
J=sp.Matrix(f).jacobian(X)
bon=dict(zip(X,(1,1,2,2,2,4,8)))
print('bon etat stationnaire pour tout eps :',[sp.simplify(g.subs(bon)) for g in f]==[0]*7)
p=sp.Poly((J.subs(bon).subs(ep,0)).charpoly(z).as_expr(),z); q=sp.Poly(sp.quo(p.as_expr(),z**2,z),z)
assert sp.expand(q.as_expr()*z**2-p.as_expr())==0
c=q.all_coeffs(); H=sp.Matrix(5,5,lambda i,j: c[2*(j+1)-(i+1)] if 0<=2*(j+1)-(i+1)<=5 else 0)
print('bon etat, eps=0, polynome',c,'mineurs de Hurwitz',[H[:k,:k].det() for k in range(1,6)])
ab=(sp.sqrt(513)-21)/2; bord={a:ab,b:0,y:ab+20,e:ab*(ab+20),c1:0,c2:0,c3:0}
print('etat de bord : f=0',[sp.simplify(g.subs(bord).subs(ep,0)) for g in f]==[0]*7,' T,U =',sp.simplify(ab+bord[e]),sp.simplify(bord[y]+bord[e]),' a=',sp.N(ab,8))
B=J.subs(bord).subs(ep,0).extract([1,4,5,6],[1,4,5,6]); print('sommes des colonnes du bloc (b,c1,c2,c3) :',[sp.nsimplify(sp.simplify(sum(B[:,j]))) for j in range(4)])
import mpmath as mp; mp.mp.dps=40
F=f[:]; F[0]=a+b+e+c1+c2+c3-18; F[2]=y+e+c1+2*c2+3*c3-38
for k in (7,8,10,12):
    s=sp.Rational(1,10**k); M=B.inv()*sp.Matrix([-s*ab,0,0,0]); x0=[ab]+[M[0],ab+20,ab*(ab+20)]+list(M[1:])
    g=sp.lambdify(X,[u.subs(ep,s) for u in F],'mpmath'); r=mp.findroot(lambda *u:g(*u),[mp.mpf(str(sp.N(v,40))) for v in x0],tol=1e-50,maxsteps=60)
    ev=mp.eig(mp.matrix(sp.lambdify(X,J.subs(ep,s),'mpmath')(*r)))[0]; re=sorted([mp.re(v) for v in ev],key=lambda v:-v)
    print('eps=1e-%d a=%s tous positifs %s ; parties reelles non nulles, la plus grande %s'%(k,mp.nstr(r[0],8),all(v>0 for v in r),mp.nstr([v for v in re if abs(v)>1e-25][0],5)))
