"""Controles de deux-caps.md. (A) identites exactes sur Q(sqrt5). (B) recherche des g avec g m_w = m_v."""
from fractions import Fraction as F
import itertools, numpy as np
class Q:
    def __init__(s,a,b=0): s.a,s.b=F(a),F(b)
    def __add__(s,o): o=q(o); return Q(s.a+o.a,s.b+o.b)
    def __sub__(s,o): o=q(o); return Q(s.a-o.a,s.b-o.b)
    def __mul__(s,o): o=q(o); return Q(s.a*o.a+5*s.b*o.b,s.a*o.b+s.b*o.a)
    __radd__=__add__; __rmul__=__mul__
    def __eq__(s,o): o=q(o); return s.a==o.a and s.b==o.b
q=lambda x: x if isinstance(x,Q) else Q(x)
tau=Q(F(1,2),F(1,2)); ti=tau-1; al2=Q(5,2); k=2*Q(1)-tau; K2=al2*k*k      # kappa = alpha k
assert tau*tau==tau+1 and tau*ti==1
assert 2*tau-al2*k*ti==1                        # z(v)=(v, .)
assert Q(1)-k*tau==k                            # z(v)=(., kappa)
assert k*tau*tau==1                             # <z(v),m_w> = -(alpha/tau)(1-v.w)
eta2=al2*ti*ti*F(1,4); c=tau*F(1,2)
assert eta2==Q(F(5,8),F(1,8)) and 2*Q(1)+4*c==2*tau*tau
assert 2*tau*tau*eta2==Q(F(5,2),1)              # 5/2+sqrt5
assert Q(1)+2*c-4*c*c==0                        # p z(w) est sur le mur de u
print("(A) identites exactes : OK")
t=(1+5**.5)/2; al=(5+2*5**.5)**.5; J=np.diag([1,1,1,1,-1.]); kap=al*(2-t)
T=np.array([[s if i==j else 0 for j in range(4)] for i in range(4) for s in (1,-1)]+[list(s) for s in itertools.product((.5,-.5),repeat=4)])
M=np.c_[al*T/t,np.full(24,t)]; B=np.c_[2*t*T,np.full(24,al)]; z=B-kap*M
assert np.allclose(z,np.c_[T,np.full(24,kap)])
S=np.array([np.eye(5)-2*np.outer(m,J@m) for m in M]); D=T@T.T
bound=-1.5-5**.5
def test(g,found,L):
    im=g@M.T; G=M@J@im                          # G[v,w]=<m_v,g m_w>
    for v,w in zip(*np.nonzero(np.abs(G-1)<1e-7)):
        if np.allclose(im[:,w],M[v],atol=1e-7): found.append((L,v,w,B[v]@J@g@B[w]))
# (B1) tous les mots reduits au sens libre, longueur <= 4, 24 reflexions
found=[]; lev=[((i,),S[i]) for i in range(24)]
for L in range(1,5):
    G=np.array([g for _,g in lev]); im=G@M.T; P=np.einsum('vi,nij->nvj',M@J,im)
    for n,v,w in zip(*np.nonzero(np.abs(P-1)<1e-7)):
        if np.allclose(im[n][:,w],M[v],atol=1e-7): found.append((L,lev[n][0],v,w,B[v]@J@G[n]@B[w]))
    if L<4: lev=[(wd+(i,),g@S[i]) for wd,g in lev for i in range(24) if i!=wd[-1]]
ok=all(L==4 and wd[0]==wd[2]==w and wd[1]==wd[3]==v and abs(D[v,w]-.5)<1e-9 for L,wd,v,w,_ in found)
print("(B1) mots de longueur 1 a 4 :",len(found),"solutions, toutes de la forme s_w s_u s_w s_u avec v=u :",ok,"; nombre attendu",24*8,"; produit",{round(x[-1],6) for x in found},"; -2-sqrt5 =",round(-2-5**.5,6))
# (B2) enchainements de pas p
rng=np.random.default_rng(0); worst=-9e9; n=0
for _ in range(20000):
    w0=w=int(rng.integers(24)); g=np.eye(5); prev=None
    for _ in range(int(rng.integers(1,4))):
        ad=[x for x in np.nonzero(np.abs(D[w]-.5)<1e-9)[0] if x!=prev]; u=int(rng.choice(ad)); g=S[w]@S[u]@S[w]@S[u]@g; prev,w=w,u
    assert np.allclose(g@M[w0],M[w],atol=1e-4); n+=1; worst=max(worst,B[w]@J@g@B[w0])
print("(B2)",n,"enchainements de 1 a 3 pas, produit maximal",round(worst,6),"; borne prouvee",round(bound,6)); assert worst<=bound
