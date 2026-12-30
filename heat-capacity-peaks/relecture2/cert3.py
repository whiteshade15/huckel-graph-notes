import sympy as sp
src=open('cert2.py').read().split("for kk,lo,hi")[0].replace("src=open('cert.py').read().split(\"H=sp.Rational\")[0]\nexec(src)","")
exec(open('cert.py').read().split("H=sp.Rational")[0]); exec(src)
one=sp.Integer(1)
g=sp.Poly(G(0),B); r=[g.coeff_monomial(B**j) for j in range(4)]
q=sp.Poly(sp.cancel((4*r[0]*r[2]-r[1]**2)/(A**2*p**4)),A); c=[q.coeff_monomial(A**j) for j in range(5)]
ps=sp.Rational(6,5)
print('racines c2',[sp.N(x) for x in sp.real_roots(sp.Poly(c[2],p))])
print('racines trinome',[sp.N(x) for x in sp.real_roots(sp.Poly(sp.expand(4*c[1]*c[3]-c[2]**2),p))])
print('c2 sur [11/10,3/2]',signs(c[2],ps,H)); print('4c1c3-c2^2 sur [1,11/10]',signs(sp.expand(4*c[1]*c[3]-c[2]**2),one,ps))
