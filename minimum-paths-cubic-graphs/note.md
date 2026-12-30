# The minimum number of paths in a connected cubic graph

Cyrus White (whiteshade15), 30 December 2026. Found and written with the help of an AI system (Claude). Not peer reviewed.

## 1. Result

Let pn(G) be the number of paths of a simple graph G, single vertices included, a path and its reverse being counted once. Knor, Sedlar, Škrekovski and Yang (arXiv 2503.00558, Conjecture 16) conjectured that an explicit chain-like graph Lₙ is the unique minimiser of pn among connected cubic graphs of order n. Cambie (arXiv 2608.23542, Theorem 2) disproved their conjecture by showing that the minimum is quadratic in n. He added that the sharp bound might be provable and that the extremal graphs might not be unique, for instance "by attaching optimal subcubic graphs to the leaves of any tree of the correct size". This note confirms both points.

**Theorem.** For even n ≥ 10 the minimum of pn(G) over connected cubic graphs of order n is

| n | minimum |
|---|---|
| n ≡ 4 (mod 6) | (16n² − 21n − 104)/2 |
| n ≡ 0 (mod 6) | (16n² + 187n − 1460)/2 |
| n ≡ 2 (mod 6), n ≥ 32 | (16n² + 395n − 1464)/2 |
| n = 14, 20, 26 | 2759, 5864, 9545 |

For n = 4, 6, 8 it is 34, 135, 376.

**Extremal graphs.** Let B5 be K4 with one edge subdivided, and let B7 be the graph on 7 vertices with graph6 code `FQjR_`. The root of each is its vertex of degree 2. Put t = ⌊(n−10)/6⌋. Take any tree with t internal vertices, all of degree 3 (a single edge if t = 0), and replace every leaf by a rooted block attached by its root. For n ≥ 10 the minimisers are exactly the graphs obtained as follows:

- n ≡ 4: all blocks are B5.
- n ≡ 0: one block is B7, the others are B5.
- n ≡ 2, n ≥ 32: two blocks are B7, the others are B5.
- n = 14, 20, 26: all blocks are B5, and a diamond (K4 minus an edge) is inserted in the edge carrying one of them.

The shape of the tree and the position of the B7 blocks are free. The minimiser is unique for 10 ≤ n ≤ 28, and there are 2, 3, 2 minimisers for n = 30, 32, 34.

The proof is by hand except for one finite table (Lemma 2), which is an exhaustive computation.

## 2. Tools

In a multigraph, paths using different parallel edges are counted as different.

The *pieces* of G are its components after deleting all bridges. They form a tree. Deleting one bridge leaves two rooted graphs, called *branches*. Since degrees are at most 3, a piece is either a single vertex or a 2-connected graph, called *big*. A big piece B has k ports (vertices of degree 2 in B, one bridge each) and n_B = k − 2 + 2q vertices. It has 2q − 2 vertices of degree 3, hence cyclomatic number q. An *end block* is a big piece with k = 1. It has an odd number m ≥ 5 of vertices.

For a rooted graph, R is the number of paths starting at the root (the trivial one included) and T is the total number of paths. The *weight* of a branch is its R, rooted at its endpoint of the bridge. If a bridge splits G into two rooted parts, then pn(G) = T₁ + T₂ + R₁R₂.

**Lemma 1.** In a 2-connected multigraph with cyclomatic number c, any two distinct vertices u, v are joined by at least c + 1 paths.

*Proof.* Take an ear decomposition starting with a cycle through u and v, which gives two paths. For an ear with ends a ≠ b, Menger's theorem gives two disjoint paths between {u,v} and {a,b} in the previous graph. Joining them through the ear gives a new path. There are c − 1 ears. ∎

**Lemma 2 (exhaustive computation).**
(a) B5 is the only end block with 5 vertices, and (R,T) = (23, 57). End blocks with 7 vertices have R ≥ 57 and T ≥ 176, and only B7 attains either value.
(b) End blocks with 9, 11, 13, 15 vertices have R ≥ 111, 207, 337, 575 and T ≥ 457, 1078, 2397, 4966.
(c) If the root subdivides an edge of a 2-connected cubic multigraph on 14 vertices, then R ≥ 379.
(d) Every 2-connected cubic multigraph on 18 vertices has T ≥ 9735.
(e) The theorem holds for n ≤ 20.

**Lemma 3.** (a) An end block with m ≥ 15 vertices has R ≥ (m² + 2m + 503)/2. (b) A 2-connected cubic graph on N ≥ 20 vertices has more paths than the value in the theorem.

*Proof.* Let H be a 2-connected cubic multigraph on N ≥ 4 vertices, possibly with a root subdividing an edge. Take an ear decomposition starting with a cycle (through the root, if there is one). The last ear is a single edge xy, since an inner vertex of it would have degree 2. Suppressing x and y in H − xy gives a multigraph of the same kind on N − 2 vertices. There is no loop, because a loop would create a cut vertex. As in Lemma 1, every remaining pair of vertices gains at least one path through xy. Every pair containing x or y has at least N/2 + 2 paths.
In the rooted case, with m = N + 1, this gives R(m) ≥ R(m−2) + (m−3) + (m+3). With Lemma 2(c) this proves (a).
In the unrooted case, T(N) ≥ T(N−2) + C(N−2,2) + (2N−3)(N/2+2) + 2 = T(N−2) + 3N²/2 − 1. Starting from Lemma 2(d), this gives T(N) ≥ N³/4, which exceeds the value of the theorem for N ≥ 50. For 20 ≤ N < 50 the recurrence is compared with it numerically. ∎

**Lemma 4.** Every branch has weight at least 23, with equality only for B5.

*Proof.* The branch contains an end block, with R ≥ 23. A fixed path from the root of the branch to the root of that block, continued by each path of the block starting there, gives 23 paths. If the branch is not an end block, its trivial path is one more. ∎

**Gadgets.** For m = 6t + 5 + 2i with i ∈ {0,1,2} (and m ≥ 11 if i = 2), let D(m) be a rooted tree with t single vertices and t + 1 end blocks, i of them B7 and the others B5. It has R = 24t + 23 + 34i. In particular D(11), D(13), D(15) have (R,T) = (47,690), (81,1625), (115,3716). Let D9 be the diamond followed by B5, with (R,T) = (103,333). The diamond itself has R = 11 from either port, T = 23, and 4 paths between its ports.

## 3. Proof

Let G be a minimiser with n ≥ 20. A bridgeless connected cubic graph is 2-connected, so by Lemma 3(b) G has a bridge. Each step below replaces a part of G by another of the same order. The result is again simple, cubic and connected, and it has fewer paths, which is a contradiction.

**Step 1: every end block is B5 or B7.** An end block attached to a rest of weight A ≥ 23 contributes T + AR. For m = 7 use Lemma 2(a). For m = 9, 11, 13, 15, both R and T are smaller for D9, D(11), D(13), D(15). For m ≥ 17, D(m) has R ≤ 4m + 55 and T ≤ R²/2 ≤ (4m+55)²/2. The bound on T holds because T = R²/2 + Σ(Tᵢ − Rᵢ²/2) by the formula of Step 6, and that sum is negative (each end block contributes at most −207.5, each single vertex 1/2). Lemmas 1 and 3 give R ≥ (m²+2m+503)/2 and T ≥ m + m(m−1)(m+3)/4 for the end block. Replacing it by D(m) saves at least m³/4 + 4m² − 289m + 3000 > 0.

**Notation for steps 2 and 3.** Let B be a big piece with k ≥ 2 ports and branches of weights a₁, …, a_k ≥ 23. Let S be their sum and e₂ the sum of the products a_i a_j over i < j. Then B contributes at least T_B + R·S + τ·e₂, where R is the least number of paths starting at a port and τ the least number of paths between two ports. By Lemma 1, τ ≥ q + 1, R ≥ 1 + (q+1)(n_B − 1) and T_B ≥ n_B + (q+1)C(n_B, 2). Also e₂ ≥ 23(k−1)S/2 and S ≥ 23k.

**Step 2: q ≤ 2 for these pieces.** Suppose q = 3j + r ≥ 3. Replace B by a path of k − 2 single vertices carrying the branches (an edge if k = 2). Insert j further single vertices in it, each carrying an end block. All these blocks are B5, except that one is B7 if r = 1 and one is D9 if r = 2. Let T′ be the total number of paths of the inserted part and w the number of paths in it starting at any point where a branch is attached. Then w = k − 2 + 24j + (0, 34, 80) for r = 0, 1, 2. The saving is at least S·[2(R − w) + 23q(k−1)]/2 + T_B − T′. The bracket is positive, so S may be replaced by 23k. With p = k − 2, the result is a quadratic polynomial in p whose coefficients of p and p² are positive and whose constant term is

- 54j³ + 549j² + 831j for r = 0,
- 54j³ + 603j² + 591j − 230 for r = 1,
- 54j³ + 657j² + 99j − 576 for r = 2.

These are positive for j ≥ 1.

**Step 3: the remaining big pieces with k ≥ 2.** They are cycles (q = 1, k ≥ 3, R = 2k − 1, T = k², τ = 2) or have q = 2. If there are any, choose B among them so that at most one branch contains another one. The other branches are *clean*: they consist of single vertices, B5 and B7, and each contains an end block. The weight of a clean branch is at least 57 if it contains a B7. In each case the saving is a function of the weights with positive partial derivatives, so its minimum is at the smallest weights: 57 for a clean branch in which a B7 is changed, 23 for the others. The formulas, with S and e₂ as above, are listed after the cases.

- *q = 1, some clean branch contains a B5.* Replace B by a path of k − 2 single vertices and that B5 by B7. The saving is at least 2(144k² − 528k + 365) ≥ 154.
- *q = 1, no clean branch contains a B5.* There are at least two clean branches. Turn a B7 into B5 in two of them, replace B by a path of k − 2 single vertices, and insert one more single vertex carrying a B5. The saving is at least 288k² + 2448k − 918.
- *q = 2, k ≥ 3, some clean branch contains a B7.* Turn it into B5, replace B by a path of k − 2 single vertices, and insert one more single vertex carrying a B5. The saving is at least 576k² + 1488k − 2239.
- *q = 2, k ≥ 3, otherwise.* Replace B by a path of k − 2 single vertices and a B5 of a clean branch by D9. The saving is at least 576(k−1)(k−3), and it is strict for k = 3. Indeed B is then a theta graph with three subdividing ports, not all on the same edge because G is simple, and two ports on different edges are joined by 4 paths, not only 3.
- *q = 2, k = 2.* Then B is a diamond, since two ports on one edge of the theta graph would leave parallel edges. Let a and b be the weights of its branches, b being clean. If the clean branch contains a B7, turn it into B5 and replace the diamond by a single vertex carrying a B5. The saving is at least 4433. Otherwise move the diamond in front of a B5 of the clean branch. The saving is exactly 3(a−23)(b−23). So a = 23 or b = 23, and by Lemma 4 the diamond is adjacent to a B5.

So every piece that can be chosen as B is a diamond adjacent to a B5.

Savings (lower bounds) and their partial derivatives, in the order of the cases. Here e₂′ is e₂ computed with the changed weights and c(k) = k² − (k−2) − C(k−2,2).

1. S(k+1) + e₂ + c(k) − 34(S + k − 25) − 119. Derivative ≥ k − 33 + 23(k−1) > 0.
2. S(2k−1) + 2e₂ + k² − (S−68)(k+22) − e₂′ − T′, with T′ the total of k − 1 single vertices and one B5. Derivative ≥ k − 23 + 46 + 34 > 0.
3. S(3k+4) + 3e₂ + T_B − (S−34)(k+22) − e₂′ − T′, with the same T′. Derivative ≥ 2k − 18 + 46(k−1) > 0.
4. S(2k+6) + 2e₂ + T_B − (k−2) − C(k−2,2) − 80(S + k − 25) − 276. Derivative ≥ 2k + 6 + 46(k−1) − 80 > 0.
5. With a B7: 11(a+b) + 4ab + 23 − 24(a+b−34) − a(b−34) − 81. Derivatives 3b + 21 and 3a − 13. Without: 3(a−23)(b−23).

**Step 4: at most one diamond.** If there were two big pieces with k ≥ 2, there would be two possible choices of B in Step 3, and both would be diamonds lying in a D9. Replace one D9 by B5 and the other by D(13). Both R decrease, the sum of the T rises from 666 to 1682, and the product of the R drops from 10609 to 1863. That product counts at least once, so pn decreases.

**Step 5: at most two B7, and none together with a diamond.** The same argument applies to three B7 replaced by B5, B5, D(11) (sum of T: 528 to 804; sum of products: 9747 to 2691). It also applies to D9 and B7 replaced by B5 and D(11) (sum of T: 509 to 747; product: 5871 to 1081).

**Step 6: comparison.** Count a single vertex as (R,T) = (1,1) and D9 as one end block. All connections between parts are then unique. So pn = ΣT + (W² − ΣR²)/2 with W = ΣR, which depends only on t and the blocks:

| n | blocks | pn |
|---|---|---|
| 6t+10 | all B5 | 288t² + 897t + 643 |
| 6t+12 | one B7 | 288t² + 1713t + 1544 |
| 6t+14 | two B7 | 288t² + 2529t + 3601 |
| 6t+14 | one D9 | 288t² + 2817t + 2759 |

In the last case the diamond wins if and only if 288t < 842, that is t ≤ 2. ∎

## 4. Checking by computer

`bash run_all.sh` repeats every computation in about 30 minutes. It needs a C++ compiler, Python 3 and `pip install passagemath-nauty networkx`.

- `paths.cpp`: all connected cubic graphs up to 20 vertices (510489 of them for n = 20), and all 2-connected end blocks up to 17 vertices.
- `multi.cpp`, `multi18.cpp`: 2-connected cubic multigraphs up to 18 vertices (264993 of them for n = 18).
- `check.py`: the tables of Lemma 2, the case n ≤ 20, and the numerical inequalities and closed formulas of Section 3 over finite ranges. For general k and m they are comparisons of polynomials, given in the text.
- `check_graphs.py`: direct path counts in the extremal graphs for n = 10 to 52.

A second set of programs, written separately and without nauty, gave the same value 9735 in Lemma 2(d). The argument depends most on that value: starting the recurrence at 16 vertices would not settle n = 26 and n = 32.

## 5. Limits

Nothing is claimed for r-regular graphs with r ≥ 4 or for the maximum. A literature search on 30 December 2026 (OpenAlex, Zenodo, GitHub and the web) found no earlier exact value. This is not a proof of novelty. We could not open the version of Cambie's article registered under doi 10.66977/xsci.2611.006f; we read arXiv 2608.23542v1.
