"""Finite check used for d = 5 (exact integers, no dependency, about 1 second).
Lists every x in Q^5 without zero entry such that x is a column (restricted to its support) compatible
with a 5-regular invertible 0/1 matrix, together with all possible multisets of row restrictions."""
from itertools import combinations, permutations
S = [tuple(m >> i & 1 for i in range(5)) for m in range(1, 32)]
def det(M):
    M = [list(r) for r in M]; n = len(M); s = 1; p = 1          # Bareiss
    for k in range(n - 1):
        if M[k][k] == 0:
            q = next((i for i in range(k + 1, n) if M[i][k]), None)
            if q is None: return 0
            M[k], M[q] = M[q], M[k]; s = -s
        for i in range(k + 1, n):
            for j in range(k + 1, n): M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // p
        p = M[k][k]
    return s * M[-1][-1]
from itertools import product
print('beta(1..4) =', [max(abs(det(B)) for B in combinations(list(product((0, 1), repeat=n)), n)) for n in range(1, 5)])
types = set(); best = 0; five = 0
for B in combinations(S, 5):
    D = det(B)
    best = max(best, abs(D)); five += abs(D) == 5
    if abs(D) != 5: continue
    for v in range(5):                                         # solve  B x = e_v,  y = 5x
        y = [(-1) ** (v + i) * det([r[:i] + r[i+1:] for k, r in enumerate(B) if k != v]) * D // 5 for i in range(5)]
        if all(y) and sum(y) == 1: types.add(tuple(sorted(y)))
print('beta(5) =', best, ' sets of five rows with determinant +-5:', five)
if best != 5: raise SystemExit('unexpected')
dot = lambda y, s: sum(a * b for a, b in zip(y, s))
def covers(need, Z, k=0):
    if not any(need): yield []; return
    for q in range(k, len(Z)):
        if all(a >= b for a, b in zip(need, Z[q])):
            for c in covers([a - b for a, b in zip(need, Z[q])], Z, q): yield [Z[q]] + c
print(len(types), "candidate vectors 5x up to order")
for y in sorted(types):
    Z = [s for s in S if dot(y, s) == 0]
    for v in S:
        if dot(y, v) == 5:
            for c in covers([5 - a for a in v], Z): print("5x =", y, " row v:", v, " other rows:", c)
