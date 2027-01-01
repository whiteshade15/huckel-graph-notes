"""Contrôle numérique du théorème B (alimentation cyclique par une arête lente).
Siphon {X1,X2}, u = tau (0->U lente, taux 1).
Rapides : X1+U->2X1+U (1), X1->0 (2), X1->X2 (1), X2->0 (1).   s1 = u-3, s2 = -1.
Lente   : X2->X1+X2 (k).   Arêtes : X1->X2 rapide, X2->X1 lente : cycle d'alimentation.
Plus petite solution : psi1 = psi2 = int_0^tau max(s1,s2) ; tau_ex = 3+sqrt(5) = 5.2361.
Sans l'arête lente (k=0, acyclique) : tau_ex = 6.  Perron du bloc complet : aussi 3+sqrt(5)
(matrice triangulaire) — le cas k=0 montre que c'est bien la boucle lente qui l'atteint.
"""
import numpy as np
from scipy.integrate import solve_ivp

def run(eps, k, rho=0.01, T=7.0):
    def f(t, y):           # y = (log z1, log z2)
        a, b = y
        da = ((t-3.0) + (eps*k*np.exp(b-a) if k else 0.0))/eps
        db = (np.exp(a-b) - 1.0)/eps
        return [da, db]
    # entree : z(0) = (rho, rho*1e-3)  (a1 = a2 = 0)
    ev = lambda t, y: np.logaddexp(y[0], y[1]) - np.log(rho) if t > 0.05 else -1.0
    ev.terminal = True; ev.direction = 1
    sol = solve_ivp(f, (0, T), [np.log(rho), np.log(rho*1e-3)], events=ev, rtol=1e-10, atol=1e-12, method='LSODA', max_step=0.01)
    return sol.t_events[0][0] if len(sol.t_events[0]) else None

if __name__ == '__main__':
    print("prediction cyclique 3+sqrt5 =", 3+np.sqrt(5), " ; acyclique (k=0) = 6")
    for eps in [0.05, 0.02, 0.01, 0.005, 0.0025]:
        print(f"eps={eps:<7} k=1 : tau_eps={run(eps,1.0):.4f}    k=0 : tau_eps={run(eps,0.0):.4f}")
