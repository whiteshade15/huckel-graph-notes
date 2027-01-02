# Smallest graphs with cyclomatic number 4 whose line graph has the same Wiener index (and partial results for 5 and 6)

Cyrus White (whiteshade15), January 2027.

**Limits, read first.**
- The values below rest on exhaustive computer searches. They were done by two programs that use different methods, and a separate reviewer read them. No person has checked them yet.
- The reduction lemma (Section 3) is proved by hand. The searches depend on the graph generator `geng` (nauty, version shipped in passagemath-nauty 10.8.17) producing every graph exactly as documented. Its output counts match OEIS A054924 wherever we compared.
- For λ = 5 the lower bound is INCOMPLETE: cores with 15 to 20 vertices were not searched (the run was stopped). For λ = 6 we only give an upper bound.
- The 1997 source paper of the question (in Russian) and the 2012 survey chapter by Dobrynin and Mel'nikov were not accessible to us. We take the state of the art from the 2016 survey quoted below.
- This note was produced with the help of an AI system (Claude, Anthropic), which carried out the searches, wrote the programs and drafted the text under the direction of the author.

## 1. The question

For a connected graph G, W(G) is the Wiener index (sum of distances over unordered vertex pairs) and L(G) the line graph. The cyclomatic number is λ(G) = |E| − |V| + 1. Let n(λ) be the smallest order of a connected graph G with cyclomatic number λ and W(L(G)) = W(G).

Knor, Škrekovski and Tepeh, *Mathematical aspects of Wiener index*, Ars Math. Contemp. 11 (2016), arXiv:1510.00800, Section 7.5:
"Then n(2) = 9 and n(3) = 12. … It is known that n(λ) ≤ 5λ for λ ≥ 4, n(5) ≤ 21 and n(7) ≤ 29. The following problem was posed in [14]. **Problem 7.17.** Find an exact value of n(λ) for small λ ≥ 4."
Reference [14] there is Dobrynin, Gutman, Jovašević, Diskretn. Anal. Issled. Oper. Ser. 2, 4(2) (1997) 3–9. The same section states Conjecture 7.16: the graphs of Dobrynin and Mel'nikov (2005), of order about (2 + √5)λ ≈ 4.236λ, have the minimum order.

## 2. Results

**Theorem.**
1. n(4) = 17.
2. n(5) ≤ 21 (15 explicit graphs on 21 vertices, checked). Moreover, no graph with n ≤ 20 vertices works whose 2-core has at most 14 vertices (the solutions at n = 21 found with such cores are the 15 examples above). So either n(5) = 21, or some graph on at most 20 vertices works, with a 2-core of 15 to 20 vertices (hence at most 5 vertices outside the core). This remaining case is NOT settled here.
3. n(6) ≤ 25.

There are exactly 2351 connected graphs of order 17 with cyclomatic number 4 and W(L(G)) = W(G), up to isomorphism (list in `data/lambda4_n17_all.g6`, canonical graph6). Their 2-cores are 21 graphs, exactly the 21 cores found by the second program. Three examples, in graph6 (W = W(L) = 279, 297, 266):

```
PV|?OOGA?O@?A?A?@??O??_?
PV|AA@?O?O@?A?A?@??O?A??
PCzwGGC@?G?_@?@??_?G??_?
```

## 3. Reduction lemma

Let G be connected with λ(G) = λ ≥ 1. Deleting leaves repeatedly gives the 2-core H: it is connected, has minimum degree at least 2 and the same cyclomatic number. G is H with a rooted tree T_v (root v) attached at each vertex v of H; T_v may be the single vertex v.

Notation. n_H = |V(H)|, m_H = |E(H)| = n_H + λ − 1, d the distance in H. For v in H: t_v = |V(T_v)| − 1, D_v = Σ_{x ∈ T_v} d(x, v), σ(v) = Σ_u d(u, v), B_v = Σ_{ab ∈ E(H)} (min(d(v,a), d(v,b)) + 1), A_v = B_v − (n_H − 1) − σ(v). Let T = Σ t_v and Δ_H = W(L(H)) − W(H).

**Lemma.** W(L(G)) − W(G) = Δ_H − C(T+1, 2) + Σ_v t_v A_v + λ X, with X = Σ_v (D_v − t_v).

*Proof.*
- For distinct edges e, f, d_{L(G)}(e, f) = 1 + min of the four distances between an endpoint of e and an endpoint of f.
  - Let e = x_0 x_1 … x_k = f be a path in L(G). Consecutive edges share a vertex, so there is a walk from an endpoint of e to an endpoint of f of length k − 1.
  - Conversely, a shortest path P between endpoints of e and f gives e, the edges of P, f, a walk in L(G) of length |P| + 1.
- Every path between vertices of different trees goes through the two roots. So, with s_v = t_v + 1:
  W(G) = Σ_v W(T_v) + Σ_{u<v} [ s_u s_v d(u,v) + s_v D_u + s_u D_v ].
- For an edge e of T_v, let h(e) be the distance from its endpoint nearer to v to v. Then Σ_{e ∈ T_v} h(e) = D_v − t_v = F_v. Sorting edge pairs by where they lie:
  - (a) both in T_v: the pairs give W(L(T_v)) = W(T_v) − C(s_v, 2), a classical identity for trees (Buckley 1981). Proof:
    - Send each edge of a rooted tree T (s vertices, depth sum D) to its lower endpoint. This is a bijection onto the s − 1 non-root vertices.
    - For edges with lower endpoints x, y where neither is an ancestor of the other, the edge distance is d(x, y) − 1.
    - If x is an ancestor of y (a nested pair), the edge distance is d(x, y). There are Σ_x (depth(x) − 1) = D − (s − 1) nested pairs.
    - Hence W(L(T)) = (W(T) − D) − [C(s−1, 2) − (D − (s−1))] = W(T) − C(s, 2).
    - Distances in G between two vertices of T_v, or between two core vertices, are the distances in T_v or in H, because v is a cut vertex and the trees hang off single vertices.
  - (b) e in T_u, f in T_v, u ≠ v: distance h(e) + h(f) + d(u,v) + 1.
  - (c) e in T_v, f in H: distance h(e) + min(d(v,a), d(v,b)) + 1.
  - (d) both in H: the pairs give W(L(H)).
  So W(L(G)) = W(L(H)) + Σ_v [ W(T_v) − C(s_v, 2) + m_H F_v + t_v B_v ] + Σ_{u<v} [ t_u t_v (d(u,v) + 1) + t_v F_u + t_u F_v ].
- Subtract, and write D_v = F_v + t_v.
  - The W(T_v) cancel.
  - The coefficient of each F_v is m_H + Σ_{u≠v} t_u − Σ_{u≠v} s_u = m_H − n_H + 1 = λ.
  - The remaining terms, with all F_v = 0, expand to Δ_H − Σ_v C(t_v + 1, 2) − Σ_{u<v} t_u t_v + Σ_v t_v A_v.
  - The first two sums combine to −C(T + 1, 2). ∎

**Realisable depth sums.** For s ≥ 1 vertices, the depth sums D of rooted trees fill every integer of [s − 1, C(s, 2)].
- *Proof.* Take a path from the root of length a, and attach the other s − 1 − a vertices as leaves, each at depth between 1 and a + 1. This realises every integer in I_a = [a(a+1)/2 + (s−1−a), a(a+1)/2 + (s−1−a)(a+1)].
- The upper end of I_a minus the lower end of I_{a+1} equals a(s − 2 − a) ≥ 0, so consecutive intervals overlap.
- I_0 = {s − 1} and I_{s−1} = {C(s, 2)}. ∎

**Consequence.** For a fixed core H and fixed sizes t_v, some choice of trees gives W(L(G)) = W(G) if and only if both hold:
- K = C(T+1, 2) − Δ_H − Σ t_v A_v is a non-negative multiple of λ;
- K/λ ≤ Σ_v C(t_v, 2).
Only the core and the sizes matter. The program `coeurs.c` runs through all cores, from `geng -c -d2`, and does a dynamic programme over (T, Σ t_v A_v) that keeps the largest Σ C(t_v, 2).

## 4. Computations (all reproducible, see `src/`)

| Check | Result |
|---|---|
| `formule_test.py`: lemma against direct networkx computation, 3 000 random graphs (seed 20270102) | 0 discrepancies |
| `wl.c` (direct, all graphs from `geng -c n m:m`), λ = 2, n = 9 and 10 | 26 and 166 graphs, as in Dobrynin–Gutman–Jovašević (zbMATH review) |
| `wl.c`, λ = 3, n ≤ 12 | none below 12, 71 at n = 12, as in the 2016 survey |
| `coeurs.c`, λ = 2 and 3 | n(2) = 9, n(3) = 12 |
| `wl.c`, λ = 4, every n from 5 to 16 | none (16 vertices: 149 685 670 graphs, equal to OEIS A054924) |
| `coeurs.c`, λ = 4, cores of 5 to 17 vertices | first solutions at n = 17 (23 core/size configurations) |
| `construit.py`: an explicit graph for each configuration, checked with networkx | 23 / 23 |
| `wl.c`, λ = 4, n = 17 (584 070 235 graphs, equal to OEIS A054924) | 2351 graphs, all rechecked with networkx; their 21 cores = the 21 cores of `coeurs.c`; the 23 graphs of `construit.py` are among them |
| `coeurs.c`, λ = 5, cores of 5 to 14 vertices, n ≤ 21 | solutions only at n = 21 (15 configurations, 15 graphs built and checked). Cores of 15 to 20 vertices: NOT searched |
| `coeurs.c`, λ = 6, cores of 6 to 11 vertices, n ≤ 30 | first solution at n = 25 (built and checked) |

## 5. Remarks

- Conjecture 7.16 concerns the graphs of Dobrynin and Mel'nikov (2005), whose cyclomatic numbers grow fast; the survey does not say they exist for λ = 4 or 5, so our values do not test it. For comparison only: (2 + √5)λ is 12.7, 16.9 and 21.2 for λ = 3, 4, 5, against n(λ) = 12, 17 and 21.
- The bound n(6) ≤ 25 is below the bound n(λ) ≤ 5λ = 30 quoted in the 2016 survey. We have not read the 2005 and 2012 papers of Dobrynin and Mel'nikov, which may contain better bounds.

## Reproduce

```
gcc -O2 -o wl src/wl.c ; gcc -O2 -o coeurs src/coeurs.c
geng -cq 16 19:19 | ./wl                       # λ = 4, n = 16 : 0 graphs
for nh in $(seq 5 17); do geng -cq -d2 $nh $((nh+3)):$((nh+3)); done | ./coeurs 4 17
python3 src/construit.py 4 data/lambda4_n17_configurations.txt
python3 src/formule_test.py
```

## Review

A separate reviewer read the lemma and the programs and redid the small cases with its own code:
- λ = 2 and 3 values, including 733 graphs at n = 13 for λ = 3;
- λ = 4 up to n = 13;
- the 23 configurations for λ = 4 and the 15 configurations for λ = 5.
It found no mathematical error in the lemma. It corrected the justification of the tree identity (now proved in case (a)), pointed out that the 5-vertex core K5 − e had been left out for λ = 5 (it has been searched since, with no solution), and asked that n(5) not be stated as settled.
