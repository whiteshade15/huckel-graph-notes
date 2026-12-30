# r contre t = ln x, exposants (0,1,5) : r'' change 4 fois de signe, plus que 2n-1 = 3 (calcul exact)
import sympy as sp
x=sp.symbols('x',positive=True)
L=(0,1,5);a=(10,37,26);f=(0,20,19)
P=sum(c*x**l for c,l in zip(a,L));Q=sum(c*g*x**l for c,g,l in zip(a,f,L))
th=lambda h:x*sp.diff(h,x)
n=sp.numer(sp.cancel(sp.together(th(th(Q/P)))))
p=sp.Poly(n,x)
sf=[(q,m) for q,m in p.factor_list()[1]]
print(p.as_expr()); 
for q,m in sf:
    r=[i for i in sp.real_roots(q) if i>0]; print('multiplicite',m,'racines > 0 :',[sp.N(i,6) for i in r])
