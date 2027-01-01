"""Boucle par hyperarête : contrôle numérique de la conjecture 3.7 (cas non couvert par le théorème B).
Siphon {X1,X2}, u = tau.
Rapides : X1+U->2X1+U (1), X1->0 (2), X1->X2 (1)      => s1 = u-3
          X2->0 (c2)                                    => s2 = -c2
          2X2 -> 2X2 + X1 (h)    hyperarête : alimente {X1} avec le poids 2 (niveau 2 psi2)
Arêtes : X1->X2 rapide (poids 1), {X2} => {X1} par l'hyperarête : cycle d'alimentation.
Plus petite solution de (3) : itération de Kleene sur une grille, depuis les entrées.
"""
import numpy as np
from scipy.integrate import solve_ivp

def least_solution(c2, T, a1=0.0, a2=-np.inf, n=40001):
    t = np.linspace(0, T, n); dt = t[1]-t[0]
    s1 = t-3.0; s2 = -c2*np.ones_like(t)
    P1 = np.concatenate([[0], np.cumsum((s1[1:]+s1[:-1])/2*dt)])
    P2 = np.concatenate([[0], np.cumsum((s2[1:]+s2[:-1])/2*dt)])
    def step(F, P, a):
        # psi(t) = max(a+P(t), max_{s<=t}[F(s)-P(s)] + P(t))
        m = np.maximum.accumulate(F - P)
        return np.maximum(a + P, m + P)
    p1 = a1 + P1; p2 = np.full_like(t, -np.inf) if a2 == -np.inf else a2 + P2
    for it in range(200):
        n1 = step(2*p2, P1, a1); n2 = step(p1, P2, a2)
        if np.allclose(np.nan_to_num(n1, neginf=-1e9), np.nan_to_num(p1, neginf=-1e9)) and \
           np.allclose(np.nan_to_num(n2, neginf=-1e9), np.nan_to_num(p2, neginf=-1e9)): break
        p1, p2 = n1, n2
    mx = np.maximum(p1, p2)
    i = np.where((mx >= 0) & (t > 0.01))[0]
    return t, p1, p2, (t[i[0]] if len(i) else None)

def simulate(eps, c2, h=1.0, rho=0.01, T=7.0):
    def f(t, y):
        a, b = y                              # log z1, log z2
        da = ((t-3.0) + h*np.exp(2*b - a))/eps
        db = (np.exp(a-b) - c2)/eps
        return [da, db]
    ev = lambda t, y: np.logaddexp(y[0], y[1]) - np.log(rho) if t > 0.05 else -1.0
    ev.terminal = True; ev.direction = 1
    sol = solve_ivp(f, (0, T), [np.log(rho), np.log(rho*1e-6)], events=ev, rtol=1e-10, atol=1e-12, method='LSODA', max_step=0.005)
    return sol.t_events[0][0] if len(sol.t_events[0]) else None

if __name__ == '__main__':
    for c2 in [0.5, 1.0]:
        t, p1, p2, tex = least_solution(c2, 7.0)
        _, q1, q2, tac = least_solution(c2, 7.0) if False else (None, None, None, None)
        # sans hyperarete (acyclique) : psi1 = P1 seul
        tA = 3 + np.sqrt(9 - 0)  # premier zero de tau^2/2 - 3 tau : tau = 6
        print(f"c2={c2}: prediction plus petite solution tau_ex={tex:.4f} ; sans hyperarete : 6")
        for eps in [0.05, 0.02, 0.01, 0.005, 0.0025]:
            print(f"   eps={eps:<7} tau_eps={simulate(eps, c2):.4f}")
