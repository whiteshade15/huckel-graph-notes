import sympy as sp
A,B,p,z=sp.symbols('A B p z')
# exposants -p,0,1 : derivation d(A)=-pA, d(B)=B
d=lambda f: sp.expand(-p*A*sp.diff(f,A)+B*sp.diff(f,B))
P=1+A+B; P1=d(P);P2=d(P1)
W=sp.expand(P*P2-P1**2)
assert sp.expand(W-(p**2*A+(p+1)**2*A*B+B))==0
W1=d(W);W2=d(W1)
R=sp.expand(4*(P2*W**2-P1*W1*W)+P*(3*W1**2-2*W*W2))   # 4R
pol=sp.Poly(R,A,B)
T=pol.terms()
print(len(T),'monomes'); 
for (i,j),c in T: print((i,j),sp.factor(c))
def G(k): return sp.expand(sum(c*(-p*i+j-k)**2*A**i*B**j for (i,j),c in T))
def pos(f,lo,hi,strict_name):
    """min des coefs apres p=(lo+hi z)/(1+z) ou lo+z. renvoie poly en A,z (liste coefs)"""
    f=sp.Poly(f,A,p); n=f.degree(p)
    if hi is None: g=sp.expand(f.as_expr().subs(p,lo+z))
    else: g=sp.expand(sp.cancel(sp.together(f.as_expr().subs(p,(lo+hi*z)/(1+z))*(1+z)**n)))
    return sp.Poly(g,A,z)
def show(name,f,lo,hi):
    f=sp.expand(f)
    content=sp.factor_list(f)
    print(name,'facteurs:',[ (sp.factor(a),b) for a,b in content[1] if len(sp.Poly(a,A,p).terms())<4], 'const',content[0])
    g=pos(f,lo,hi,name)
    neg=[(m,c) for m,c in g.terms() if c<0]
    print('   intervalle',lo,hi,'termes',len(g.terms()),'negatifs',len(neg),neg[:6])
    return g,neg
H=sp.Rational(3,2)
for kk,lo,hi in ((0,sp.Integer(1),H),(2-p,H,None)):
    print('=== k=',kk)
    g=sp.Poly(G(kk),B); r=[g.coeff_monomial(B**j) for j in range(5)]
    print('deg B',g.degree(),'r4',r[4])
    disc=sp.expand(4*r[0]*r[2]-r[1]**2)
    for n,f in (('r0',r[0]),('r1',r[1]),('r2',r[2]),('r3',r[3]),('disc',disc)): show(n,f,lo,hi)
    print(' disc facteurs',sp.factor_list(disc)[1] if False else [ (str(a)[:150],b) for a,b in sp.factor_list(disc)[1]])
