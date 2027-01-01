"""Départ au niveau 0 sur une boucle par hyperarête (cas type de l'article) : écart qui ne disparaît pas ?
Réseau de hyper_boucle.py : s1 = u - 3, s2 = -c2, arête rapide X1 -> X2, hyperarête rapide 2X2 -> 2X2 + X1 (h).
Entrées z1(0) = z2(0) = rho : a1 = a2 = 0. On impose u = tau. Écart = tau_eps - tau_ex (plus petite solution).
Relancer : python3 niveau_zero.py  (aucune graine : calcul déterministe).
"""
import numpy as np
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hyper_boucle import least_solution
from scipy.integrate import solve_ivp

def simulate(eps, c2, h, rho, T=7.0):
    def f(t, y):
        a, b = y
        return [((t-3.0) + h*np.exp(2*b - a))/eps, (np.exp(a-b) - c2)/eps]
    ev = lambda t, y: np.logaddexp(y[0], y[1]) - np.log(rho) if t > 0.05 else -1.0
    ev.terminal = True; ev.direction = 1
    sol = solve_ivp(f, (0, T), [np.log(rho), np.log(rho)], events=ev, rtol=1e-10, atol=1e-12,
                    method='LSODA', max_step=min(0.005, 20*eps))
    return sol.t_events[0][0] if len(sol.t_events[0]) else None

if __name__ == '__main__':
    for c2, h in [(0.5, 1.0), (1.0, 1.0), (0.2, 10.0)]:
        _, _, _, tex = least_solution(c2, 7.0, a1=0.0, a2=0.0)
        print(f"c2={c2} h={h}: plus petite solution (a1=a2=0) tau_ex={tex:.4f}")
        for eps in [0.02, 0.01, 0.005, 0.0025, 0.00125, 0.000625]:
            te = simulate(eps, c2, h, 0.01)
            print(f"   eps={eps:<9} tau_eps={te:.4f}  ecart={te-tex:+.4f}", flush=True)
