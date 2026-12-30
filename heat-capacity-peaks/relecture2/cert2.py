import sympy as sp
src=open('cert.py').read().split("H=sp.Rational")[0]
exec(src)
H=sp.Rational(3,2)
def signs(f,lo,hi):
    # signe exact sur [lo,hi] par comptage de Sturm
    f=sp.Poly(f,p); 
    n=sp.count_roots(f,lo,hi) if hi is not None else sp.count_roots(f,lo,None)
    return n, f.eval(lo), (f.eval(hi) if hi is not None else f.LC())
for kk,lo,hi in ((0,sp.Integer(1),H),(2-p,H,None)):
    print('=== k=',kk)
    g=sp.Poly(G(kk),B); r=[g.coeff_monomial(B**j) for j in range(4)]
    disc=sp.expand(4*r[0]*r[2]-r[1]**2)
    disc=sp.expand(sp.cancel(disc/(A**2*p**4)))
    for name,f in (('r0/A^2',sp.expand(sp.cancel(r[0]/A**2))),('r1/A',sp.expand(r[1]/A)),('r2',r[2]),('r3',r[3]),('disc/(A^2p^4)',disc)):
        q=sp.Poly(f,A)
        print(name,'degA',q.degree())
        for j in range(q.degree()+1):
            c=q.coeff_monomial(A**j); print('   A^%d'%j, 'racines,val lo,val hi/LC',signs(c,lo,hi),' ',sp.factor(c))
        co=[q.coeff_monomial(A**j) for j in range(q.degree()+1)]
        for j in range(1,q.degree()):
            if signs(co[j],lo,hi)[0]>0 or signs(co[j],lo,hi)[1]<=0:
                t=sp.expand(4*co[j-1]*co[j+1]-co[j]**2)
                print('   trinome autour A^%d:'%j, signs(t,lo,hi))
        if q.degree()>=2:
          print('   coef dominant max neg?')
