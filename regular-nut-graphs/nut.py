"""Regular nut graphs with prescribed bipartite edge frustration (Conjecture 45 of Basic and Fowler, arXiv:2610.15679).
Builds the graphs of note.md and checks them exactly.   python3 nut.py d k [d k ...]   (no dependency)
Checks: simple, connected, d-regular; nullity 1 (nullity mod p bounds the rational nullity) and an explicit rational
kernel vector without zero entry; a cut with k frustrated edges and k pairwise edge-disjoint odd cycles."""
if not __debug__: raise SystemExit("run without -O: the checks are assertions")
import sys
from fractions import Fraction as F
from math import gcd
P = (1 << 61) - 1
class G:
    def __init__(s, d): s.d, s.q, s.adj, s.col, s.loops = d, d - 1, [], [], []
    def v(s, c): s.adj.append(set()); s.col.append(c); return len(s.adj) - 1
    def e(s, a, b): assert a != b and b not in s.adj[a]; s.adj[a].add(b); s.adj[b].add(a)
    # gadgets acting as a weighted edge uv; ca = colour of the inner end next to u
    def minus(s, u, v, ca):                      # weight -1/q: K_{d+1,d+1} minus a perfect matching, minus the edge ab
        n = s.d + 1; A = [s.v(ca) for _ in range(n)]; B = [s.v(1 - ca) for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if i != j and (i, j) != (0, 1): s.e(A[i], B[j])
        s.e(u, A[0]); s.e(B[1], v)
    def plus(s, u, v, ca):                       # weight 1
        a, b = s.v(ca), s.v(1 - ca); s.e(u, a); s.e(b, v)
        for _ in range(s.q): s.minus(a, b, 1 - ca)
    def big(s, u, v, ca):                       # weight -q
        a, b = s.v(ca), s.v(1 - ca); s.e(u, a); s.e(b, v); s.e(a, b)
        for _ in range(s.q - 1): s.minus(a, b, 1 - ca)
    def bundle(s, u, v, np, nm, ng):             # u, v of opposite colours
        c = s.col[v]; assert c != s.col[u]
        for f, n in ((s.plus, np), (s.minus, nm), (s.big, ng)):
            for _ in range(n): f(u, v, c)
    def loop(s, f, u):
        n0 = len(s.adj); f(u, u, 1 - s.col[u]); s.loops.append((u, n0, len(s.adj)))
    def special(s, u, v, ca):                    # d = 2 mod 4: weight -(d/2 - 1)
        d = s.d; b = (d - 6) // 4
        p1, q1 = s.v(ca), s.v(1 - ca); p2, q2 = s.v(ca), s.v(1 - ca)
        s.e(u, p1); s.e(q1, v)
        s.bundle(p1, q1, 3, 0, 0); s.bundle(p1, q2, d - 5, 0, 1); s.bundle(p2, q1, d - 4 - b, b, 0); s.bundle(p2, q2, 2, 1, 1)
def small(d, k):                            # d = 3 (tree) and d = 4, k >= 4 (cycle)
    g = G(d)
    if d == 3:
        f = [(g.v(0), -2), (g.v(1), -2)]; g.big(f[0][0], f[1][0], 1)
        while len(f) < k:
            u, w = f.pop(0)
            for z in ((1, 1) if w == -2 else (1, -2)):
                x = g.v(1 - g.col[u]); (g.plus if z == 1 else g.big)(u, x, g.col[x]); f.append((x, z))
        for u, w in f: g.loop(g.plus if w == -2 else g.minus, u)
    else:
        c = [g.v(i % 2) for i in range(k)]
        for i in range(k): (g.big if i % 2 else g.plus)(c[i], c[(i + 1) % k], g.col[c[(i + 1) % k]])
        for u in c: g.loop(g.plus, u)
    return g
def build(d, k):
    if d == 3 or (d == 4 and k > 2): return small(d, k)
    g = G(d); pend = {}                          # pend: loops of weight 1 still to be placed
    if k % 2 == 0:
        u, w = g.v(0), g.v(1); g.bundle(u, w, d - 3, 0, 1); pend = {u: 1, w: 1}; t = (k - 2) // 2; bout = w
    elif d % 2:
        c = g.v(1); x = [g.v(0) for _ in range(3)]
        for i in (0, 1):
            g.bundle(x[i], c, 1, 0, 0)
            for _ in range((d - 1) // 2): g.loop(g.minus, x[i])
        g.bundle(x[2], c, d - 3, 0, 1); pend = {x[2]: 1}; t = (k - d) // 2; bout = x[2]
    else:
        assert d % 4 == 2; u = g.v(0); g.loop(g.special, u); pend = {u: d // 2 - 1}; t = (k - d // 2) // 2; bout = u
    assert t >= 0
    mx = (d - 3) // 2 if d % 2 else (d - 4) // 2
    while t:                                     # extension: 2s more loops
        s = min(t, mx); t -= s; r = d - 2 - 2 * s; pend[bout] -= 1
        p = g.v(1 - g.col[bout]); g.bundle(bout, p, 2, 0, 0); pp = g.v(g.col[bout]); g.bundle(p, pp, r - 1, 0, 1)
        pend[p] = (d - 2 - r) // 2; pend[pp] = (d - r) // 2; bout = pp
    for u, n in pend.items():
        for _ in range(n): g.loop(g.plus, u)
    return g
def kernel(adj):                                  # sparse elimination mod P: (nullity, vector mod P)
    import heapq
    n = len(adj); R = [dict.fromkeys(a, 1) for a in adj]; C = [set(a) for a in adj]; piv = []; lib = set(range(n)); 
    H = [(len(R[i]), i) for i in range(n)]; heapq.heapify(H)
    while H:
        l, i = heapq.heappop(H)
        if i not in lib or l != len(R[i]): continue
        if not R[i]: lib.discard(i); continue
        c = min(R[i], key=lambda j: len(C[j])); inv = pow(R[i][c], P - 2, P); lib.discard(i)
        for j in R[i]: C[j].discard(i)
        for r in list(C[c]):
            f = R[r][c] * inv % P
            for j, a in R[i].items():
                z = (R[r].get(j, 0) - f * a) % P
                if z: R[r][j] = z; C[j].add(r)
                elif j in R[r]: del R[r][j]; C[j].discard(r)
            heapq.heappush(H, (len(R[r]), r))
        piv.append((i, c))
    x = [None] * n; pc = {c for _, c in piv}; fr = [j for j in range(n) if j not in pc]
    for j in fr: x[j] = 1
    for i, c in reversed(piv): x[c] = -sum(a * x[j] for j, a in R[i].items() if j != c) * pow(R[i][c], P - 2, P) % P
    return len(fr), x
def rat(a):                                      # rational reconstruction
    r0, r1, s0, s1 = P, a, 0, 1
    while r1 * r1 * 2 > P: q = r0 // r1; r0, r1, s0, s1 = r1, r0 - q * r1, s1, s0 - q * s1
    return F(r1, s1)
def check(d, k):
    if d < 3 or k < 2 or (k % 2 and (d % 4 == 0 or k < (d if d % 2 else d // 2))):
        raise SystemExit(f"d={d} k={k}: not admissible")
    g = build(d, k); n = len(g.adj)
    assert all(len(a) == d for a in g.adj)
    vu = {0}; pile = [0]
    while pile:
        for w in g.adj[pile.pop()]:
            if w not in vu: vu.add(w); pile.append(w)
    assert len(vu) == n
    nul, x = kernel(g.adj); assert nul == 1       # nullity over Q <= nullity mod P = 1
    y = [rat(a) for a in x]; assert all(y) and all(sum(y[j] for j in a) == 0 for a in g.adj)   # exact over Q
    assert sum(g.col[i] == g.col[j] for i in range(n) for j in g.adj[i]) == 2 * k and len(g.loops) == k
    L = sorted(t[1:] for t in g.loops); assert all(s[1] <= t[0] for s, t in zip(L, L[1:]))   # disjoint vertex ranges
    for u, a, b in g.loops:                      # odd cycle in each loop gadget (disjoint edge sets)
        dist = {}; st = [w for w in g.adj[u] if a <= w < b]; assert len(st) == 2; dist = {st[0]: 0}; f = [st[0]]
        for w in f:
            for z in g.adj[w]:
                if a <= z < b and z not in dist: dist[z] = dist[w] + 1; f.append(z)
        assert (dist[st[1]] + 2) % 2 == 1
    print(f"d={d} k={k}: {n} vertices, simple, connected, regular, nut graph, frustration {k}: OK", flush=True)
if __name__ == "__main__":
    a = list(map(int, sys.argv[1:]))
    if not a or len(a) % 2: raise SystemExit("usage: python3 nut.py d k [d k ...]")
    for d, k in zip(a[::2], a[1::2]): check(d, k)
