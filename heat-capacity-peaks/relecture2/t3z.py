"""Certificat exact du théorème D (trois niveaux) et identité du flot du théorème C. python3 trois_niveaux.py (< 1 min)"""
import sympy as S
LOG=[]
# --- identité du théorème C : P_s = t P'' + k P', y = t^2 (ln P)''
t,s,k=S.symbols('t s k'); u=S.Function('u')(t,s); d=lambda f,n=1:S.diff(f,t,n)
us=t*(d(u,2)+d(u)**2)+k*d(u); y=t**2*d(u,2)
th=lambda f:t*d(f)
assert S.expand(t*t**2*d(us,2)-(th(th(y))+(k-3+2*t*d(u))*th(y)+2*y*(y+1-k)))==0
print("identite du flot C : OK")
# --- théorème D
p,q,A,C=S.symbols('p q A C'); z=S.symbols('z')
D=lambda f:S.expand(-p*A*S.diff(f,A)+q*C*S.diff(f,C))
P=1+A+C; W=p**2*A+(p+q)**2*A*C+q**2*C
assert S.expand(P*D(D(P))-D(P)**2-W)==0
R=S.expand(D(D(P))*W**2-D(P)*D(W)*W+P*(S.Rational(3,4)*D(W)**2-S.Rational(1,2)*W*D(D(W))))
def pos(Q):
    ok=all(c>0 for c in Q.coeffs())
    if ok: LOG.append(z not in Q.gens or any(m[Q.gens.index(z)]==0 for m in Q.monoms()))
    return ok
#          # coefficients tous > 0 => Q > 0 pour variables > 0
num=lambda e,*v:S.Poly(S.fraction(S.together(e))[0],*v)
den=lambda e:S.fraction(S.together(e))[1]
def cas(kk,sub,nom):
    r={j:S.S(0) for j in range(4)}
    for (i,j),c in S.Poly(R,A,C).terms(): r[j]+=(c*(-p*i+q*j-kk)**2).subs(q,1).subs(p,sub)*A**i
    for e in r.values(): assert den(e)==1 or pos(S.Poly(den(e),z))
    assert pos(num(r[0],A,z))
    # disc = 4 r0 r2 - r1^2 = A^2 (e0 + ... + e4 A^4)
    E=S.together((4*r[0]*r[2]-r[1]**2)/A**2); assert den(E)==1 or pos(S.Poly(den(E),z)); E=num(E,A,z)
    if pos(E): m="direct"
    else:
        e=[S.Poly(E.as_expr().coeff(A,i),z) for i in range(5)]
        assert E.degree(A)==4 and all(pos(e[i]) for i in(0,1,3,4)) and pos(S.Poly(4*e[1]*e[3]-e[2]**2,z)); m="par 4 e1 e3 > e2^2"
    b=[S.expand(r[3]).coeff(A,i) for i in range(3)]
    assert S.simplify(r[3]-sum(b[i]*A**i for i in range(3)))==0
    if pos(num(r[3],A,z)): l="direct"
    else: assert pos(num(b[0],z)) and pos(num(b[2],z)) and pos(num(4*b[0]*b[2]-b[1]**2,z)); l="discriminant"
    print(nom,": r0 > 0, r0 + r1 C + r2 C^2 > 0 (",m,"), r3 > 0 (",l,")")
Q=S.Rational
cas(0,Q(1),"p/q = 1, k = 0")
cas(0,(z+Q(5,4))/(1+z),"1 < p/q <= 5/4, k = 0")
cas(0,(Q(5,4)*z+Q(3,2))/(1+z),"5/4 <= p/q <= 3/2, k = 0")
cas(2-(Q(3,2)+z),Q(3,2)+z,"p/q >= 3/2, k = 2q - p")
print("Theoreme D : certificat complet")

print('tests pos',len(LOG),'avec terme z^0',sum(LOG))
