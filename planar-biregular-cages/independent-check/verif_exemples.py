# Verifie independamment les exemples (liste d'aretes "u-v") : simple, planaire (networkx), degres, n.
# Lit exemples.txt de l'auteur (lignes "m=.. n=.." suivies d'une ligne d'aretes) et les exemples de mes methodes.
import sys, re
import networkx as nx

def verifie(m, n, txt, source):
    ar = [tuple(map(int, t.split("-"))) for t in txt.split()]
    G = nx.Graph(); G.add_nodes_from(range(n))
    doublons = len(ar) - len({frozenset(a) for a in ar})
    boucles = sum(1 for u, v in ar if u == v)
    G.add_edges_from(ar)
    sommets_ok = set(G.nodes()) == set(range(n))
    planaire, _ = nx.check_planarity(G)
    degs = sorted(set(d for _, d in G.degree()))
    k = sum(1 for _, d in G.degree() if d == m)
    ok = (doublons == 0 and boucles == 0 and sommets_ok and planaire and degs == [5, m])
    print(f"[{source}] m={m} n={n} aretes={G.number_of_edges()} doublons={doublons} boucles={boucles} "
          f"planaire={planaire} degres={degs} nb_deg_m={k} connexe={nx.is_connected(G)} "
          f"triangles={sum(nx.triangles(G).values())//3} => {'OK' if ok else 'ECHEC'}")
    return ok

tout_ok = True
lignes = open("/mnt/project-files/cages-planaires/plantri/exemples.txt").read().splitlines()
for i, l in enumerate(lignes):
    mm = re.match(r"m=(\d+) n=(\d+)", l)
    if mm:
        tout_ok &= verifie(int(mm[1]), int(mm[2]), lignes[i + 1], "auteur")
for f, pat in [("/tmp/claude-0/revue-cages/sortie_B_resume.txt", r"EX m=(\d+) n=(\d+) .* G=(.*)$")]:
    for l in open(f):
        mm = re.search(pat, l)
        if mm:
            tout_ok &= verifie(int(mm[1]), int(mm[2]), mm[3], "methodeB")
cur = None
for l in open("/tmp/claude-0/revue-cages/sortie_A.txt"):
    mm = re.match(r"m=(\d+) n=(\d+)", l)
    if mm: cur = (int(mm[1]), int(mm[2]))
    mm = re.match(r"G n=(\d+) k=\d+ :(.*)$", l)
    if mm: tout_ok &= verifie(cur[0], int(mm[1]), mm[2], "methodeA")
print("TOUT_OK", tout_ok)
