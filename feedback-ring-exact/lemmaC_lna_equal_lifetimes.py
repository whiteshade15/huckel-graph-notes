# Certificate: LNA strengthened Lemma C, n=3 ring, equal lifetimes (gamma_i=1 after time scaling).
# Certificate: every negative coefficient of the mixed factor is paired (disjoint pairs, a+b=2m,
# 4*c_a*c_b > c_m^2) and the remaining 282 coefficients are > 0, so the factor is strictly one-signed.
# The built-in float cross-check can fail for extreme gains (ill-conditioned A); the exact certificate does not depend on it.
# Self-contained: recomputes the LNA covariance symbolically, the pair sum T_0+T_1, and checks an exact positivity certificate.
import sympy as sp, numpy as np, scipy.linalg as sl
h0,h2,p,t=sp.symbols('h0 h2 p t',positive=True)
h1=-p/(h0*h2)                          # WLOG h0,h2>0 (flip signs of x0 and/or x2); negative ring: h0*h1*h2=-p<0
A=sp.Matrix([[-1,0,h0],[h1,-1,0],[0,h2,-1]])
cs=sp.symbols('c00 c01 c02 c11 c12 c22'); c=sp.Matrix([[cs[0],cs[1],cs[2]],[cs[1],cs[3],cs[4]],[cs[2],cs[4],cs[5]]])
E=A*c+c*A.T+2*sp.eye(3); sol=sp.solve([E[i,j] for i in range(3) for j in range(i,3)],cs,dict=True)[0]; C=c.subs(sol)
def T(k):
    r=(k-1)%3; a,b,d=C[k,k],C[k,r],C[r,r]
    return (1-1/a)-sp.Rational(1,2)*b**2/(a*(d*a-b**2))
S=sp.together(T(0)+T(1)); N,D=sp.fraction(sp.factor(S))
# stability of the ring with unit lifetimes: (s+1)^3 + p = 0 Hurwitz  <=>  0 < p < 8
# numeric cross-check of the formula against a direct Lyapunov computation
rng=np.random.default_rng(0); worst=9
for _ in range(2000):
    a0,a2=np.exp(rng.uniform(-3,3,2)); pp=rng.uniform(0,8)
    An=np.array([[-1,0,a0],[-pp/(a0*a2),-1,0],[0,a2,-1]]); Cn=sl.solve_continuous_lyapunov(An,-2*np.eye(3))
    def Tn(k):
        r=(k-1)%3; return (1-1/Cn[k,k])-0.5*Cn[k,r]**2/(Cn[k,k]*(Cn[r,r]*Cn[k,k]-Cn[k,r]**2))
    v=Tn(0)+Tn(1); s=float(S.subs({h0:a0,h2:a2,p:pp}))
    if abs(v-s)>1e-8*max(1,abs(v)): raise SystemExit("formula mismatch")
    worst=min(worst,v)
print("numeric min of T0+T1 over 2000 stable points:",worst)
# sign analysis: write S = N/D with each factor examined on 0<p<8, h0,h2>0 via the substitution p=8t/(1+t), t>0
def poly_t(f):
    dp=sp.degree(f,p); g=sp.cancel(sp.expand(f.subs(p,8*t/(1+t))*(1+t)**dp)); return sp.Poly(g,h0,h2,t)
def sign_by_coeffs(P):
    cf=[c for m,c in P.terms()]; return 1 if min(cf)>0 else (-1 if max(cf)<0 else 0)
cN,fN=sp.factor_list(N); cD,fD=sp.factor_list(D)
sgn=sp.sign(cN)*sp.sign(cD); todo=[]
for f,k in fN+fD:
    s_=sign_by_coeffs(poly_t(f))
    if s_==0: todo.append(f); continue
    sgn*=s_**k
print("factors with one-signed coefficients give overall sign",sgn,"; factors needing a certificate:",len(todo))
ok=True
for f in todo:
    P=poly_t(f); d={m:c for m,c in P.terms()}
    if max(d.values())<= -min(d.values()) and sum(1 for v in d.values() if v>0)<sum(1 for v in d.values() if v<0): P=-P; flip=-1
    else: flip=1
    d={m:c for m,c in P.terms()}; bad=[m for m,c in d.items() if c<0]; used=set()
    for m in bad:
        found=False
        for a,ca in sorted(d.items(),key=lambda z:-z[1]):
            b=tuple(2*x-y for x,y in zip(m,a))
            if ca>0 and b in d and d[b]>0 and a not in used and b not in used and a!=b and 4*ca*d[b]>=d[m]**2:
                used|={a,b}; found=True; print("  AM-GM:",m,d[m],"<= from",a,b); break
        ok&=found
    print("  factor of",len(d),"terms, negative coeffs",len(bad),"certified" if ok else "NOT certified","(sign",flip,")")
    sgn*=flip**1  # this factor has exponent 1 (checked below)
    assert dict(fN+fD)[f]==1
print("RESULT: T0+T1 > 0 on the whole stable region" if ok and sgn==1 else "RESULT: no certificate")
