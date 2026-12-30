"""Test direct du mecanisme de preuve du theoreme 3 (et de l'ajout << mange >>) : le long du chemin de la preuve, a petite distance de z0,
un etat mixte doit exister. ii : z_p seul augmente ; iii : z_p seul diminue ; iv : poisons et signaux x(1-t) ; mange : z0 x(1+t).
Applique a TOUS les reseaux complets de classe interdite (la grille de r2 rate les etats mixtes portes par une droite exacte lambda=0)."""
import sys; m_,seed_,T_=sys.argv[1:4]; sys.argv=['r2_hasard.py',m_,seed_,'0']
exec(open('r2_hasard.py').read()); from scipy.optimize import linprog
def lp(S,z0,D,z):
    for o in range(n):
        hs=[s['h'] for i,s in enumerate(S) if i!=o]; N=sum(hs); a=0; G=np.zeros((N,N)); E=np.zeros((m,N))
        for i,s in enumerate(S):
            if i==o: continue
            M,e=mats(s,z[None]); h=s['h']; G[a:a+h,a:a+h]=M[0]; E[:,a:a+h]=e[0]; a+=h
        b=(z-z0)*D; b=b/np.abs(b).max()
        r=linprog(np.zeros(N),A_ub=-G,b_ub=np.full(N,1e-9),A_eq=E,b_eq=b,bounds=[(0,None)]*N,method='highs')
        if r.status==0: return True
    return False
def roles(S):
    F=[any(s['A'][:,p].any() for s in S) for p in range(m)]; P=[any(s['x'][:,p].any() for s in S) for p in range(m)]; Q=[any(s['q'][:,:,p].any() for s in S) for p in range(m)]
    return map(np.array,(F,P,Q))
st=Counter(); T=float(T_); t0=time.time(); ns=['ii','iii_pasnourr','iv','mange']; H=np.array([1e-2,1e-3,1e-4,1e-5,1e-6,1e-7])
while time.time()-t0<T:
    nom=ns[g.integers(4)]; cl=classe(nom); S=[souche(cl) for _ in range(n)]; D=g.exponential(1,m)+.1; z0=g.exponential(1,m)+.1
    L=[lam(mats(s,z0[None])[0][0]) for s in S]
    if any((s['d']+l<=0).any() for s,l in zip(S,L)): continue
    for s,l in zip(S,L): s['d']=s['d']+l
    if not complet_z0(S,z0): continue
    F,P,Q=roles(S); dirs=[]
    dirs+=[np.eye(m)[p] for p in range(m) if not P[p] and not Q[p]]
    dirs+=[-np.eye(m)[p] for p in range(m) if not F[p] and not Q[p]]
    if not (F&(P|Q)).any() and (P|Q).any(): dirs.append(-z0*(P|Q))
    if min(s['A'].sum(1).min() for s in S)>=1: dirs.append(z0)
    for d in dirs:
        Z=z0+H[:,None]*d; lm=min(lam(mats(s,z[None])[0][0]) for s in S for z in Z); st[nom,'chemins']+=1
        if lm<-1e-9: st[nom,'LAMBDA NEGATIF']+=1
        r=mixte(S,z0,D,Z)
        if r.any(): st[nom,'mixte trouve (rayons)']+=1
        elif any(lp(S,z0,D,z) for z in Z): st[nom,'mixte trouve (LP)']+=1
        else: st[nom,'RESISTE']+=1; print(nom,S,D,z0,d)
print('m',m,'graine',seed); [print('  ',*k,v) for k,v in sorted(st.items())]
