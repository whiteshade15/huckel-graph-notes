import numpy as np, sys
from scipy.optimize import linprog
def Ak(l,K):
    a=[np.ones_like(l), l, l*l-3]
    for k in range(3,K+1): a.append(l*a[-1]-2*a[-2])
    return a
for n in (36,38,40,42,44,46):
    g=np.linspace(-3,3,6001)[:-1]  # eigenvalues < 3 (connexe); -3 autorise
    a=Ak(g,8); a3=[float(x) for x in Ak(np.array(3.0),8)]
    P=sum(a[:5]); 
    Aeq=[np.ones_like(g)]+[a[k] for k in range(1,7)]; beq=[n-1]+[-a3[k] for k in range(1,7)]
    Aub=[-a[7],-a[8]]; bub=[a3[7],a3[8]]
    r=linprog(P*P,A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=beq,bounds=(0,None),method='highs')
    s=r.fun+46**2
    # si x<=2 partout : zeros = n^2-46n+(sumx2-46n)/2
    print(n,'LP sumx2 >=',round(s,3),' zeros(x<=2) >=',round(n*n-46*n+(s-46*n)/2,2),' zeros(x<=3) >=',round(n*n-(4*46*n-s)/3,2), 'support',np.round(g[r.x>1e-7],3), np.round(r.x[r.x>1e-7],3))
