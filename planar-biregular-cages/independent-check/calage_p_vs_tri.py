# Calage croise de deux generateurs de plantri :
#  (i)  plantri -pc1m5 -e<E> n : cartes planaires simples connexes, degre min >= 5, E aretes
#  (ii) plantri -m5 n : triangulations, puis retrait de s = 3n-6-E aretes en gardant degre min >= 5
# On compare le nombre de classes d'isomorphisme de GRAPHES obtenues par (i) et (ii).
# Usage : python3 -I calage_p_vs_tri.py nmin nmax
import sys, subprocess
import networkx as nx
sys.path.insert(0, "/tmp/claude-0/revue-cages")
PLANTRI = "/tmp/claude-0/pl/plantri"

def lire(args):
    out = subprocess.run([PLANTRI] + args, capture_output=True).stdout
    assert out[:15] == b">>planar_code<<"
    i = 15; res = []
    while i < len(out):
        n = out[i]; i += 1; adj = []
        for v in range(n):
            nb = []
            while out[i] != 0:
                nb.append(out[i] - 1); i += 1
            i += 1; adj.append(nb)
        res.append(adj)
    return res

def vers_nx(n, aretes):
    G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(aretes); return G

class Classes:
    def __init__(self): self.b = {}; self.nb = 0
    def contient(self, G):
        h = nx.weisfeiler_lehman_graph_hash(G, iterations=4)
        return any(nx.is_isomorphic(G, H) for H in self.b.get(h, []))
    def tous(self):
        for L in self.b.values(): yield from L
    def ajoute(self, G):
        h = nx.weisfeiler_lehman_graph_hash(G, iterations=4)
        L = self.b.setdefault(h, [])
        for H in L:
            if nx.is_isomorphic(G, H): return
        L.append(G); self.nb += 1

def main():
    for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        tris = lire(["-m5", str(n)])
        for E in range((5 * n + 1) // 2, 3 * n - 5):
            s = 3 * n - 6 - E
            A = Classes()
            cartes = lire([f"-pc1m5e{E}", str(n)])
            for adj in cartes:
                A.ajoute(vers_nx(n, [(u, v) for u in range(n) for v in adj[u] if u < v]))
            B = Classes()
            for adj in tris:
                deg = [len(a) for a in adj]
                ar = [(u, v) for u in range(n) for v in adj[u] if u < v and deg[u] > 5 and deg[v] > 5]
                # enumeration des sous-ensembles de s aretes retirables
                def rec(i, choisies, d):
                    if len(choisies) == s:
                        Hs = set(choisies)
                        G = vers_nx(n, [(u, v) for u in range(n) for v in adj[u] if u < v and (u, v) not in Hs])
                        if nx.is_connected(G): B.ajoute(G)
                        return
                    for j in range(i, len(ar)):
                        u, v = ar[j]
                        if d[u] > 5 and d[v] > 5:
                            d[u] -= 1; d[v] -= 1
                            rec(j + 1, choisies + [ar[j]], d)
                            d[u] += 1; d[v] += 1
                rec(0, [], deg[:])
            AinB = all(B.contient(G) for G in A.tous()); BinA = all(A.contient(G) for G in B.tous())
            print(f"AinB={AinB} BinA={BinA}", end=" ")
            print(f"n={n} E={E} s={s} cartes_plantri_p={len(cartes)} classes_graphes(i)={A.nb} classes_graphes(ii)={B.nb} {'OK' if A.nb == B.nb else 'DIFFERENT'}", flush=True)

main()
