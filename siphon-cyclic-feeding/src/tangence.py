"""Réseau T (alimentation cyclique, E* vide, sortie tangente).
Siphon {X1,X2}, lente U (u(0)=0, u'=1 en temps lent).
Rapides : X1+U->2X1+U (4), X1+2U->2U (1), X1->0 (2), X1->X2 (1), X2->0 (10).
Lentes  : 0->U (1), X2->X1+X2 (k).
eps z1' = g(u) z1 + eps k z2,  eps z2' = z1 - 10 z2,  g(u) = -(u-1)(u-3), u = tau.
Récursion tropicale : psi1 = psi2 = Psi(tau) = int_0^tau g = -(tau/3)(tau-3)^2,
tau_ex = 3, E = {X1,X2}, E* vide.  Entrée z(0) = (eps*rho, 0) : a_1 = lim eps log(eps rho) = 0.
On intègre en variables logarithmiques (z1 = e^{p}, r = z2/z1) pour éviter tout débordement.
"""
import numpy as np
from scipy.integrate import solve_ivp
import sys

def run(eps, rho=0.01, k=1.0, T=5.0, entry_factor=None):
    if entry_factor is None: entry_factor = eps
    g = lambda t: -(t-1.0)*(t-3.0)
    # p = log z1, r = z2/z1
    def f(t, y):
        p, r = y
        dp = (g(t) + eps*k*r)/eps
        dr = (1.0 - 10.0*r)/eps - r*dp
        return [dp, dr]
    z10 = entry_factor*rho
    ts = np.linspace(0, T, 50001)
    sol = solve_ivp(f, (0, T), [np.log(z10), 0.0], t_eval=ts, rtol=1e-11, atol=1e-13, method='LSODA')
    p, r = sol.y
    l1 = p + np.log1p(r)          # log |z|_1
    above = np.where((l1 >= np.log(rho)) & (ts >= 0.05))[0]
    tau_exit = ts[above[0]] if len(above) else None
    i3 = np.argmin(abs(ts-3.0))
    return tau_exit, l1[i3]-np.log(rho), (eps*l1).max(), eps*(l1[i3])

if __name__ == '__main__':
    print("eps   entree     tau_eps   log(|z|/rho) a tau=3   eps*log|z| a 3")
    for eps in [0.05, 0.02, 0.01, 0.005]:
        for name, ef in [("eps*rho", None), ("rho", 1.0)]:
            te, gap, _, lv = run(eps, entry_factor=ef)
            print(f"{eps:<6}{name:<10}{str(te):<10}{gap:>12.4f}{lv:>18.5f}")
