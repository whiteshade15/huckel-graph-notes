# verif (2), r'', flot, y decomposition, schwarzienne
import sympy as sp
t,k,l=sp.symbols('t k l',positive=True)
u=sp.Function('u')(t)
us=t*(u.diff(t,2)+u.diff(t)**2)+k*u.diff(t)
y=t**2*u.diff(t,2); D=lambda f:t*sp.diff(f,t)
lhs=t*t**2*us.diff(t,2)
rhs=D(D(y))+(k-3+2*t*u.diff(t))*D(y)+2*y*(y-(k-1))
print('(2)',sp.simplify(sp.expand(lhs-rhs)))
P=sp.Function('P')(t);W=P*P.diff(t,2)-P.diff(t)**2
Wf=sp.Function('W')(t)
r=P/sp.sqrt(Wf)
R=P.diff(t,2)*Wf**2-P.diff(t)*Wf.diff(t)*Wf+P*(sp.Rational(3,4)*Wf.diff(t)**2-sp.Rational(1,2)*Wf*Wf.diff(t,2))
print("r''",sp.simplify(r.diff(t,2)*Wf**sp.Rational(5,2)-R))
# flot
s=sp.symbols('s');E,a=sp.symbols('E a',positive=True)
f=a*(1+s*E)**(-k)*sp.exp(-E/(1+s*E)*t)
print('flot',sp.simplify((f.diff(s)-t*f.diff(t,2)-k*f.diff(t))/f))
# flots generaux : P_s=(al+ga t)P''+(ka+mu t)P'+(nu+rho t)P ; equation de y et source au point critique
al,ga,ka,mu,nu,rho=sp.symbols('al ga ka mu nu rho')
us=(al+ga*t)*(u.diff(t,2)+u.diff(t)**2)+(ka+mu*t)*u.diff(t)+nu+rho*t
ys=t**2*us.diff(t,2); ws=sp.diff(ys,t)
Y,m,y2,y3=sp.symbols('Y m y2 y3')
# u''=Y/t^2, au point critique y'=0
yy=sp.Function('yy')(t)
u2=yy/t**2
subs={}
ex=sp.expand(ws)
ds=[u2.diff(t,j) if j else u2 for j in range(0,4)]
for j in range(3,-1,-1): ex=ex.subs(u.diff(t,j+2),ds[j].doit() if j else u2)
ex=ex.doit()
ex=ex.subs(yy.diff(t,3),y3).subs(yy.diff(t,2),y2).subs(yy.diff(t),0).subs(yy,Y).subs(u.diff(t),m)
ex=sp.expand(ex)
src=sp.factor(ex.subs({y2:0,y3:0}))
print('source critique general',src)
print(' cas note',sp.factor(src.subs({al:0,ga:1,ka:k,mu:0})))
