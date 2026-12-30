"""Exact check (integers and fractions only, no dependency) of the examples in note.md.  python3 verify.py"""
from fractions import Fraction as F
if not __debug__: raise SystemExit("run without -O: the checks are assertions")

# Edges are given as walks: "a b c / d e" means edges ab, bc, de.
CHEMICAL = {
    47: """0 3 7 27 38 23 24 41 42 9 10 11 1 2 11 / 1 35 36 45 46 22 26 29 30 19 20 24 / 2 44 43 25 30 / 3
        21 34 15 16 32 4 8 6 26 / 4 16 / 5 7 / 6 36 / 9 14 20 / 10 13 14 / 12 13 / 18 28 37 38 / 22 33
        34 / 28 12 18 17 0 40 39 5 31 32""",
    49: """0 5 12 13 11 43 44 3 17 38 25 18 24 14 18 / 1 7 41 42 6 9 21 22 27 34 4 5 / 2 11 / 3 28 46 45 33
        34 / 6 15 16 20 29 30 39 40 26 36 47 48 32 40 / 9 1 19 30 / 10 16 / 12 0 8 22 / 14 31 32 / 20 10
        35 36 / 24 23 2 28 / 26 37 38""",
}
NINE = "HEhbtiz"          # graph6 code of the 9-vertex graph A

def inverse(A):
    n = len(A)
    M = [[F(x) for x in r] + [F(i == j) for j in range(n)] for i, r in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c])           # StopIteration if A is singular
        M[c], M[p] = M[p], M[c]
        q = M[c][c]; M[c] = [x / q for x in M[c]]
        for r in range(n):
            if r != c and M[r][c]:
                f = M[r][c]; M[r] = [x - f * y if y else x for x, y in zip(M[r], M[c])]
    X = [r[n:] for r in M]
    assert all(sum(A[i][k] * X[k][j] for k in range(n) if A[i][k]) == (i == j) for i in range(n) for j in range(n))
    return X

def connected(A):
    seen, todo = {0}, [0]
    while todo:
        i = todo.pop()
        for j, a in enumerate(A[i]):
            if a and j not in seen: seen.add(j); todo.append(j)
    return len(seen) == len(A)

support = lambda X: [[int(x != 0) for x in r] for r in X]

for n, walks in CHEMICAL.items():
    A = [[0] * n for _ in range(n)]
    for w in walks.split("/"):
        w = list(map(int, w.split()))
        for a, b in zip(w, w[1:]):
            assert a != b and not A[a][b]
            A[a][b] = A[b][a] = 1
    X = inverse(A)
    assert connected(A) and max(map(sum, A)) <= 3 and all(X[i][i] == 0 for i in range(n))
    print("order", n, "edges", sum(map(sum, A)) // 2, ": connected, max degree 3, invertible, zero diagonal of the inverse")

bits = [(ord(c) - 63) >> k & 1 for c in NINE[1:] for k in range(5, -1, -1)]
A = [[0] * 9 for _ in range(9)]; k = 0
for j in range(9):
    for i in range(j): A[i][j] = A[j][i] = bits[k]; k += 1
B = support(inverse(A))
assert support(inverse(B)) == A
P = [[A[i // 9][j // 9] * B[i % 9][j % 9] for j in range(81)] for i in range(81)]
G = support(inverse(P))                                       # conduction graph of P, computed directly
swap = lambda i: 9 * (i % 9) + i // 9
assert all(P[i][i] == 0 for i in range(81)) and connected(P)
assert all(G[i][j] == P[swap(i)][swap(j)] for i in range(81) for j in range(81))
print("order 81 edges", sum(map(sum, P)) // 2, ": simple, connected, isomorphic with its conduction graph")
print("A =", *["".join(map(str, r)) for r in A]); print("B =", *["".join(map(str, r)) for r in B])
