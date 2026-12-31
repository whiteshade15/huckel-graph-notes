# Can a DNA tile set also build something else of the same size? The question is NP-hard

Author: Cyrus White (whiteshade15). Found and written with the help of an AI system (Claude). 31 December 2026. Not peer reviewed by a human.

Labels: [P] proved here; [C] cited, source read; [S] cited, source not read directly.

## 1. Question and answer

We use the flexible tile model as defined by Almodóvar, Ellis-Monaghan, Harsy, Johnson and Sorrells ([arXiv 2108.00035](https://arxiv.org/abs/2108.00035), sections 1.3 and 2) [C].

- All graphs have at least one vertex. A *tile* is a multiset of labels a or â; its elements are its arms. A *pot* is a set of tiles in which every label has its complement.
- A pot P *realizes* a graph G (loops and multiple edges allowed) if the half-edges of G can be labeled so that each edge carries some a and â, and the labels around each vertex form a tile of P. Tiles may be reused or left out.
- For a labeling λ of G, the *assembling pot* P_λ(G) is the set of tiles that appear in G. So every tile of P_λ(G) is used in G.

The authors prove two hardness results: deciding whether a pot realizes a graph of a given order (Theorem 2.1), and whether an assembling pot of G realizes a graph of a given smaller order (Theorem 2.3). They then write (end of section 2.2) [C]:

> We leave open the computational complexity of determining if an assembling pot for a graph G can also realize a graph H the same order as G but not isomorphic to G, but conjecture that this problem is NP-hard as well.

**Theorem 1 [P].** The conjecture is true: given a graph G and a labeling λ, it is NP-hard to decide whether P_λ(G) realizes a graph H with as many vertices as G and not isomorphic to G.

**Theorem 1' [P].** This remains so when all of the following hold:

1. G is simple, connected, and has maximum degree 4;
2. all vertices of G carry different tiles;
3. P_λ(G) realizes no graph with fewer vertices than G.

**Corollary 2 [P].** A labeling is valid in "Scenario 3" of the model if its pot realizes G, nothing smaller, and nothing of the same order other than G. Checking this is coNP-hard, even for a labeling already guaranteed to satisfy "Scenario 2" (nothing smaller).

Theorem 1 alone has a half-page proof (section 2), so the difficulty is modest. Theorem 1' takes more work (sections 3 to 5): it shows that the problem stays hard for plain graphs with at most four arms per molecule and no repeated molecule. Its combinatorial core is checked in Lean 4 (section 6).

The pot alone is enough as input for Theorem 1': there, G is the only graph that uses each tile exactly once. NP-hardness is under polynomial-time many-one reductions. It says that no fast method works for all inputs unless P = NP. It says nothing about particular molecules.

## 2. Short proof of Theorem 1 and Corollary 2

This proof was found during the AI review of a first version of this note.

X3C: given 3q elements and m different triples of elements, are there q triples that cover every element exactly once? X3C is NP-complete (it contains 3-dimensional matching, R. M. Karp, 1972) [S]. We may assume q ≥ 2 (q = 1 is decided directly). Let d_i be the number of triples containing element i. The tiles are:

- M = {x_i repeated d_i + 1 times for each i, t_s three times for each triple s, f repeated 2q + 2 times};
- for each triple s: T_s = {t̂_s, t̂_s, x̂_i for the three i in s} and N_s = {t̂_s};
- Z = {x̂_1, …, x̂_{3q}, f̂ repeated q + 1 times} and F = {f̂}.

G uses M, Z, each T_s and each N_s once, and F q + 1 times. All labels balance, and every arm is joined to M. So G is connected, with N = 2m + q + 3 vertices.

*Nothing smaller.* Let a realized graph use M k times, and write T_s, N_s, Z, F also for the numbers of uses. All other tiles have only hatted arms, so k ≥ 1. The balances of t_s, f, x_i are

2T_s + N_s = 3k, (q+1)Z + F = (2q+2)k, Σ_{s ∋ i} T_s + Z = (d_i + 1)k.

Summing the last one over i and dividing by 3 gives Σ T_s + qZ = (m + q)k. The order is k + Σ(T_s + N_s) + Z + F = k + 3mk − ΣT_s + (2q+2)k − qZ = (2m + q + 3)k = kN.

*Order N.* Then k = 1, so T_s ∈ {0, 1} and Z ≤ 2. By the third balance, for every i the number of triples s containing i with T_s = 0 equals Z − 1. So Z ≥ 1. If Z = 1, all T_s are 1 and the graph is G, since all arms go to the single M. If Z = 2, the triples with T_s = 0 form an exact cover, and each exact cover arises this way. The graph then has Σ N_s + F = (m + 2q) + 0 vertices of degree 1, whereas G has m + q + 1. As q ≥ 2 these differ, so it is not isomorphic to G. ∎

Here G has multiple edges, two vertices of very large degree (M and Z), and q + 1 equal tiles F. The rest of the note removes these features.

### Starting problem for the stronger version

RX3C: given q ≥ 1, 3q elements and a list of 3q triples, each element lying in exactly three triples, is there an exact cover? It is attributed to T. F. Gonzalez, Theoretical Computer Science 38 (1985) 293–306 [S], and quoted as NP-hard in [arXiv 2302.11291](https://arxiv.org/abs/2302.11291) [C]. As we did not read Gonzalez's paper, here is a reduction from X3C [P]. It gives no repeated triple. A web post (dobranow.ski, "RX3C is NP-complete", only a summary seen [S]) uses the same two steps.

*At most three.* If an element x lies in d ≥ 4 triples, replace it by copies x_1, …, x_d, one in each of these triples. Add new elements a_j, b_j and triples {x_j, a_j, b_j}, {a_j, b_j, x_{j+1}} for 1 ≤ j < d. In an exact cover each pair a_j, b_j is covered by one of these two triples, so d − 1 different copies are used and exactly one copy is left for its original triple. Any copy x_i can be the one left: use x_j for j < i and x_{j+1} for j ≥ i. Now copies lie in at most three triples, a_j and b_j in two.

*Exactly three.* The first step adds 3(d − 1) elements for each such x, so the number of elements stays a multiple of 3. With 3n elements and m triples, 9n − 3m occurrences are missing in total, a multiple of 3. (An element in no triple gives a "no" instance and counts as missing three.) Group the missing occurrences by threes x, y, z, repeats allowed. For each group add new elements a, b, c and triples {x,a,b}, {y,a,c}, {z,b,c}, {a,b,c}. Every element now lies in three triples. An exact cover cannot use {x,a,b}: every triple containing c meets {a, b}, so c would stay uncovered. The same holds for the next two. So it uses {a,b,c}, and the rest covers the old instance exactly. ∎

## 3. From triples to a system of equations

Let T_1, …, T_{3q} be the triples of an RX3C instance. All unknowns are nonnegative integers. Each equation has the form: *the sum of the unknowns in a set e equals |e|*. So "all unknowns equal 1" is always a solution.

**Triples.** For each triple s, unknowns W_s, N_{s,0}, …, N_{s,5}, P_{s,0}, P_{s,1}, and nine equations:

- W_s + N_{s,0} + N_{s,1} = 3, W_s + N_{s,2} + N_{s,3} = 3, W_s + N_{s,4} + N_{s,5} = 3;
- P_{s,0} + N_{s,j} = 2 for j = 0, 1, 2, and P_{s,1} + N_{s,j} = 2 for j = 3, 4, 5.

**Elements, in two copies c = 0, 1.** N_{s,0}, N_{s,1}, N_{s,2} are assigned to the three elements of T_s in copy 0, and N_{s,3}, N_{s,4}, N_{s,5} to the same elements in copy 1. Let element i lie in the three triples s, s', s'', and let A, B, D be the unknowns N assigned to i in these triples and in copy c. Add unknowns u, v, g (depending on c and i) and four equations:

- A + B + u = 3; u + v = 2, written twice; v + D + g = 3.

**Synchronization.** Let K be a connected simple cubic graph with 4q vertices, hence 6q edges (K_4 if q = 1, the circular ladder on 2q rungs otherwise). Match the 6q unknowns g one-to-one with the edges of K. Add one unknown m_x per vertex x of K, and for each edge xy with its unknown g the two equations g + m_x = 2 and g + m_y = 2.

Counting gives n = 49q unknowns and L = 63q equations.

**Lemma 3 [P].** (a) Each unknown occurs in exactly three equations (the two copies of u + v = 2 count as two). (b) Two different unknowns do not occur in the same three equations. (c) The system has a solution other than all ones if and only if the instance has an exact cover.

*Proof.* (a) W_s: its three equations. N_{s,j}: one equation with W, one with P, one for an element. P: three. u and v: the two copies, plus one each. g: one element equation and two synchronization equations. m_x: the three edges at x.

(b) W_s is the only unknown common to its three equations, since each N_{s,j} is in just one of them. P_{s,0} and P_{s,1} are treated the same way. The equation P + N_{s,j} = 2 contains no other N, and P is in no equation with W, so N_{s,j} is alone too. The equations of u include A + B + u = 3, which contains neither v nor an unknown shared with u + v = 2; likewise for v. For g, the equations g + m_x = 2 and g + m_y = 2 with x ≠ y share only g. For m_x, its three equations contain three different g.

(c) *Triples.* From P_{s,0}, N_{s,0} = N_{s,1} = N_{s,2} = a, and from P_{s,1}, N_{s,3} = N_{s,4} = N_{s,5} = b. The first three equations read W + 2a = 3, W + a + b = 3, W + 2b = 3, so a = b and W = 3 − 2a. As W ≥ 0, a is 0 or 1. Call s *chosen* if a = 0. Then W_s = 3 and P = 2 if s is chosen, W_s = 1 and P = 1 otherwise.

*Elements.* u = 3 − A − B, v = 2 − u = A + B − 1, and g = 3 − v − D = 4 − (A + B + D). As A, B, D are 0 for a chosen triple and 1 otherwise, g = 1 + (number of chosen triples containing i). The value is the same in both copies.

*Synchronization.* If xy is an edge of K with unknown g, then m_x = m_y = 2 − g. K is connected, so all m_x are equal, and all g have a common value γ. From m_x ≥ 0 we get γ ≤ 2, and from the previous step γ ≥ 1.

If γ = 1, no element lies in a chosen triple, so no triple is chosen, and all unknowns are 1. If γ = 2, every element lies in exactly one chosen triple: the chosen triples are an exact cover.

Conversely, let an exact cover be given. Set a = b = 0 for its triples and 1 for the others, W and P as above, g = 2, m = 0. At most one of A, B is 0, so A + B is 1 or 2; hence u = 3 − A − B is 2 or 1 and v = A + B − 1 is 0 or 1. All values are nonnegative and all equations hold. As W_s = 3 for a chosen triple, this is not the all-ones solution. ∎

## 4. From equations to tiles

Let e_1, …, e_L be the equations, as sets of unknowns. The labels are x_i and c_i (1 ≤ i ≤ L) and p_i (1 ≤ i < L). The tiles are:

- for each unknown v, contained in e_i, e_j, e_k: S_v = {x̂_i, x̂_j, x̂_k};
- for each equation: E_i = {x_i repeated |e_i| times, c_i};
- a chain: Q_i = {ĉ_i, p̂_{i−1}, p_i}, without p̂_0 for i = 1 and without p_L for i = L.

G has one vertex for each of these N = n + 2L = 175q tiles. Its edges are S_v E_i for v in e_i, E_i Q_i, and Q_i Q_{i+1}. The labeling λ is the obvious one: label x_i on S_v E_i, c_i on E_i Q_i, p_i on Q_i Q_{i+1}. At E_i there are |e_i| edges with label x_i, as required.

G is simple. It is connected, since the Q_i form a path, E_i hangs on Q_i, and each S_v is joined to some E_i. S_v has degree 3, Q_i at most 3, and E_i has |e_i| + 1 ≤ 4. By Lemma 3(b) the tiles S_v are distinct, and the others carry different labels c_i, so all tiles are distinct. Everything is built in polynomial time.

**Lemma 4 [P].** (a) Every graph realized by P_λ(G) has order hN for an integer h ≥ 1. In particular none is smaller than G. (b) The graphs of order N correspond to the solutions r of the system: E_i and Q_i are used once each, S_v is used r_v times, and the graph H_r is determined by r. (c) H_r is isomorphic to G only if r is all ones.

*Proof.* (a) Let a realized graph use each tile t exactly R(t) times. Each label occurs as often as its complement. Label c_i gives R(E_i) = R(Q_i), and p_i gives R(Q_i) = R(Q_{i+1}). So all R(E_i) and R(Q_i) equal one number h. Label x_i gives Σ_{v ∈ e_i} R(S_v) = h|e_i|. Add these over i. Each v is in three equations, so 3 Σ_v R(S_v) = h Σ_i |e_i| = 3hn. Hence Σ_v R(S_v) = hn and the order is hn + 2hL = hN. A graph has at least one vertex, so h ≥ 1.

(b) Order N means h = 1. Then r_v = R(S_v) solves the system. Only one vertex carries E_i, and only one carries Q_i. So every arm x̂_i is joined to that E_i, and the edges labeled c_i and p_i are forced. The graph is therefore determined by r. Conversely, for each solution r, using these numbers of tiles balances every label, and the arms can be joined.

(c) Call two vertices *twins* if they have the same neighbors. G has no twins. Q_i is adjacent to E_i and to no other E-vertex, and E_i to Q_i and to no other Q-vertex. So two E-vertices, or two Q-vertices, are not twins. Two S-vertices are not twins by Lemma 3(b). E_i has the Q-neighbor Q_i, and an S-vertex has none. Q_j has the single E-neighbor E_j, and an S-vertex has three. If Q_j were a twin of E_i, then E_j, a neighbor of Q_j, would be a neighbor of E_i, but no two E-vertices are adjacent. If r is not all ones, then since Σ r_v = n, some r_v ≥ 2. Two vertices carrying S_v have the same neighbors E_i, E_j, E_k, so H_r has twins, and H_r is not isomorphic to G. ∎

**Proof of Theorem 1'.** By Lemma 4, P_λ(G) realizes a graph of order N not isomorphic to G if and only if the system has a solution other than all ones. By Lemma 3(c), this happens if and only if the RX3C instance has an exact cover. Properties 1 to 3 were shown above. ∎

**Corollary 2 again.** The same holds in this restricted class: by Lemma 4(a) the labeling λ always satisfies Scenario 2. It satisfies Scenario 3 if and only if there is no exact cover. ∎

**Remarks [P].** The alternative graphs H_r are also simple, connected and of maximum degree 4: allowing or forbidding loops, multiple edges or disconnected structures does not change the result. The covers can be read off H_r: T_s is chosen when S_{W_s} is used three times.

**Remark: the bounded case is NP-complete.** If all tiles have at most four arms, the problem is in NP: give H with its labeling, and check that H is not isomorphic to G. Isomorphism of graphs of bounded degree is decidable in polynomial time (E. M. Luks, 1982) [S].

## 5. Checks by program

- `python3 teste.py` (about 10 seconds) takes 106 instances with q = 1 to 5 (up to 875 vertices), 65 with an exact cover and 41 without. It checks the properties above and the smallest order of the pot with an exact integer solver, and compares the existence of a second composition with a direct enumeration of the covers.
- `python3 relecture/verif.py` (about 4.5 minutes) was written separately from the text during the AI review. On 32 instances the number of solutions is 1 + the number of covers. On 5 instances (q = 1, 2) it assembles all graphs bond by bond and runs a real isomorphism test. It also tests both reductions of section 2.

All checks pass. The proof does not depend on them.

## 6. What is verified in Lean

`lean/SecondStructure.lean` (Lean 4.27.0, Mathlib v4.27.0; no `sorry`, only the standard axioms propext, Classical.choice, Quot.sound). The theorem `FlexTile.main_explicit` states, for every instance with 3q elements, q ≥ 1, each in exactly three triples, that the graph G of section 4 (`build` in the file) has these properties:

- G is simple and connected, has at most 4 arms per vertex, all tiles different, and order 175q;
- its pot realizes no smaller graph;
- its pot realizes a graph of the same order not isomorphic to G if and only if there is an exact cover.

Graphs, loops, multiple edges, tiles, pots, realization and isomorphism are defined there as in section 1. **Not** verified in Lean: the NP-completeness of the starting problems, the fact that G is built in polynomial time, Corollary 2, membership in NP, and everything in section 2 (the short proof and the reduction from X3C to RX3C). For q = 1 Lean uses a ladder with double rails instead of K_4; this changes nothing in the argument.

To check: from a Mathlib v4.27.0 folder with its cache, `lake env lean path/to/SecondStructure.lean`.

## 7. Limits

- Theorem 1 is not claimed to be NP-completeness in general: a certificate would have to show that H is not isomorphic to G.
- Tiles with at most three arms are not settled here. Our tiles E_i have up to four, against ten in the cited Theorem 2.3.
- Labels are numerous (189q − 1 bond-edge types). A bounded number of label types is not treated.
- The model is combinatorial: no geometry, energy or yield.
- Prior work: on 30 December 2026 we searched the web, OpenAlex and GitHub (repositories, issues, code) and found no proof of the conjecture. Zenodo answered only in part. The conjecture was read in the only arXiv version (30 July 2021). The journal version (Natural Computing, 2024, doi 10.1007/s11047-024-09998-x) states it as open in the same words; we saw that passage as an extract, not the whole article.

Most fragile points: for the mathematics, the classical results marked [S]; for novelty, the limits of the literature search.
