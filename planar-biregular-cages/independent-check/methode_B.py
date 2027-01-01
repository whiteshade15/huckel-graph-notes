# Methode B (controle croise) : triangulations simples de degre min >= 5 (plantri -m5),
# puis existence d'un f-facteur H de T (aretes a retirer) via la reduction de Tutte
# a un couplage parfait (networkx.max_weight_matching, maxcardinality).
# Pour chaque n, traite tous les m de 8..13 avec n <= 2m+2.
# Compte aussi les triangulations de degre max <= 6 (a comparer avec fullgen C_{2n-4}).
# Usage : python3 -I methode_B.py n res mod
import sys, subprocess, itertools
import networkx as nx

PLANTRI = "/tmp/claude-0/pl/plantri"

def lire_planar_code(flux):
    hdr = flux.read(15)
    assert hdr == b">>planar_code<<", hdr
    while True:
        b = flux.read(1)
        if not b:
            return
        n = b[0]
        adj = []
        for v in range(n):
            nb = []
            while True:
                w = flux.read(1)[0]
                if w == 0:
                    break
                nb.append(w - 1)
            adj.append(nb)
        yield adj

def f_facteur(adj, x):
    """Existe-t-il H sous-graphe de T avec deg_H(v) = x[v] pour tout v ? (Tutte -> couplage parfait)
    Renvoie la liste d'aretes de H, ou None."""
    n = len(adj)
    Gm = nx.Graph()
    aretes = [(u, v) for u in range(n) for v in adj[u] if u < v]
    for (u, v) in aretes:
        Gm.add_edge(("e", u, v, u), ("e", u, v, v))
    for v in range(n):
        d = len(adj[v])
        for i in range(d - x[v]):
            for u in adj[v]:
                a, b = min(u, v), max(u, v)
                Gm.add_edge(("i", v, i), ("e", a, b, v))
    M = nx.max_weight_matching(Gm, maxcardinality=True)
    if 2 * len(M) != Gm.number_of_nodes():
        return None
    H = []
    for p, q in M:
        if p[0] == "e" and q[0] == "e":
            H.append((p[1], p[2]))
    return H

def main():
    n = int(sys.argv[1]); res = sys.argv[2]; mod = sys.argv[3]
    ms = [m for m in range(8, 14) if n <= 2 * m + 2]
    proc = subprocess.Popen([PLANTRI, "-m5", str(n), f"{res}/{mod}"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    nT = 0; nT56 = 0
    trouves = {m: 0 for m in ms}      # nombre de couples (T,K) realisables
    exemple = {m: None for m in ms}
    appels = 0
    for adj in lire_planar_code(proc.stdout):
        nT += 1
        deg = [len(a) for a in adj]
        assert min(deg) >= 5 and sum(deg) == 2 * (3 * n - 6)
        if max(deg) <= 6:
            nT56 += 1
        for m in ms:
            grands = [v for v in range(n) if deg[v] >= m]
            for r in range(1, len(grands) + 1):
                for K in itertools.combinations(grands, r):
                    Ks = set(K)
                    x = [deg[v] - (m if v in Ks else 5) for v in range(n)]
                    if sum(x) % 2:
                        continue
                    # filtre necessaire : x[v] <= nb de voisins u avec x[u] > 0
                    if any(x[v] > sum(1 for u in adj[v] if x[u] > 0) for v in range(n)):
                        continue
                    appels += 1
                    H = f_facteur(adj, x)
                    if H is not None:
                        trouves[m] += 1
                        if exemple[m] is None:
                            Hs = {frozenset(e) for e in H}
                            G = sorted((u, v) for u in range(n) for v in adj[u] if u < v and frozenset((u, v)) not in Hs)
                            exemple[m] = (K, H, G)
    proc.wait()
    print(f"n={n} part={res}/{mod} triangulations={nT} deg<=6:{nT56} appels_couplage={appels}")
    for m in ms:
        print(f"  m={m} couples(T,K)_realisables={trouves[m]}")
        if exemple[m]:
            K, H, G = exemple[m]
            print(f"  EX m={m} n={n} K={K} H={H} G=" + " ".join(f"{u}-{v}" for u, v in G))

main()
