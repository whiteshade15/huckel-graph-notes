# Orders of regular signed nut graphs: an answer to Questions 23 and 24 of Bašić, Fowler, Pisanski and Sciriha

Cyrus White (whiteshade15), 31 December 2026

**How this was made.** The statement, the proof, the programs and this text were produced by an AI system (Claude) working for the author. The proof was also examined by a separate AI reviewer, who wrote an independent checker; this is not peer review. No human mathematician has checked it. The finite part (13 + 8 small blocks, 90 graphs) is checked in exact arithmetic by the enclosed program `verify.py`.

## 1. Statement

A *signed graph* is a simple graph whose edges carry signs +1 or −1; A denotes its signed adjacency matrix. It is a *signed nut graph* if it has at least two vertices and ker A is spanned by one vector without zero entry. It is *balanced* if every cycle has an even number of negative edges, and *unbalanced* otherwise. In Hückel language, a nut graph is a π system with exactly one non-bonding orbital, spread over all atoms; the signs describe phase changes, as in Möbius systems. This is motivation only: for degree above 3 the graphs are not π systems. U(ρ) is the set of orders of ρ-regular unbalanced signed nut graphs.

Bašić, Fowler, Pisanski and Sciriha [1] determined U(ρ) for ρ ≤ 11 and asked (Question 24 in the journal version, Question 2 in the arXiv version) for a proof or a counterexample of a formula for all ρ ≥ 6. The formula holds.

**Theorem 1.** For every ρ ≥ 6,

- if ρ ≡ 0 (mod 4), U(ρ) = {n : n ≥ ρ + 1};
- if ρ ≡ 2 (mod 4), U(ρ) = {n : n ≥ ρ + 2};
- if ρ is odd, U(ρ) = {n even : n ≥ ρ + 3}.

They also asked (Question 23, or Question 1 on arXiv) whether some pair (ρ, n) has a ρ-regular balanced nut graph of order n but no unbalanced one.

**Corollary 2.** There is no such pair.

Call (ρ, n) *admissible* if n satisfies the condition of Theorem 1 (ρ ≥ 6), or ρ = 4 and n ∈ {5} ∪ {7, 8, 9, …}, or ρ = 5 and n is even and n ≥ 10. We prove that each admissible pair is realised. For ρ = 4, 5 these are the sets of [1]; only existence is needed, and it is proved again here.

## 2. Necessity (ρ ≥ 6)

nρ is even and n ≥ ρ + 1. If n = ρ + 1, then A is symmetric with zero diagonal and all other entries ±1. Changing the sign of a symmetric pair of entries changes det A by a multiple of 4: if A' = A + t(E_ij + E_ji) with t = ±2, then, as the (i,j) and (j,i) cofactors of A are equal, det A' − det A = 2t·C_ij + t²·(integer). Hence det A ≡ det(J − I) = (−1)^{n−1}(n − 1) (mod 4). As det A = 0, n ≡ 1 (mod 4), so ρ ≡ 0 (mod 4). (This case is already in [1].) For ρ odd, n is even, so n ≠ ρ + 2 and n ≥ ρ + 3. This argument does not use unbalance: it bounds the order of every ρ-regular signed nut graph. ∎

## 3. Three operations

In this section G is a connected ρ₀-regular unbalanced signed nut graph of order n₀, with matrix A and kernel vector x. Each operation yields a connected unbalanced signed nut graph.

**General principle.** Let N be an invertible symmetric m×m matrix, C an n₀×m matrix, and M = [[A, C],[Cᵀ, N]]. If C N⁻¹ Cᵀ = 0, the Schur complement of N in M is A. So M has nullity 1, with kernel vector (x, −N⁻¹Cᵀx). In the first two operations G is an induced subgraph of the new graph, so the new graph is unbalanced. It is connected, because G is connected and every new vertex is adjacent to an old one (in D because |V₁| > r ≥ 0 and |V₂| ≥ 1).

**Operation J (join).** Let N be the matrix of a w-regular signed graph on m vertices, invertible, with c = N⁻¹**1** having no zero entry and sum zero. Join each new vertex to all old vertices, the edge at the old vertex i having sign εᵢ. Then C = ε**1**ᵀ, C N⁻¹ Cᵀ = (**1**ᵀN⁻¹**1**) εεᵀ = 0, and the new entries are −(ε·x)c. We choose ε with ε·x ≠ 0 (εᵢ = sign of x_i). Old vertices have degree ρ₀ + m and new ones n₀ + w. With δ = n₀ − 1 − ρ₀, the graph is regular if and only if m = δ + 1 + w, and

 (ρ₀, n₀) → (ρ₀ + m, n₀ + m), with δ unchanged.

Disjoint unions of admissible blocks N with the same w are again admissible.

**Operation D.** Let N be the matrix of a signed graph on 8 vertices, the first four (class 1) of degree w₁ and the last four (class 2) of degree w₂. Let e₁, e₂ be the indicator vectors of the classes, N invertible, a = N⁻¹e₁, b = N⁻¹e₂. We require

condition (i) e₁ᵀa = e₁ᵀb = e₂ᵀb = 0;  condition (ii) no index i has a_i = b_i = 0.

Let r be the number of distinct values −b_i/a_i with a_i ≠ 0 and b_i ≠ 0. Take j disjoint copies of N, so 8j new vertices, 4j in each class. The conditions, and the value r, are unchanged. Split the old vertices into V₁ and V₂ with |V₁| = ρ₀ + 4j − w₁ and |V₂| = ρ₀ + 4j − w₂. This is possible when both are non-negative and

 n₀ = 2ρ₀ + 8j − (w₁ + w₂).  (1)

Join every new vertex of class t to every vertex of V_t, with a sign that depends only on the old vertex. Old vertices gain 4j; new vertices have degree ρ₀ + 4j. So the graph is regular and

 (ρ₀, n₀) → (ρ₀ + 4j, n₀ + 8j), with d = n − 1 − 2ρ unchanged, and (1) reads w₁ + w₂ = 8j − 1 − d.

Here C = c₁e₁ᵀ + c₂e₂ᵀ, where c_t is the sign vector supported on V_t, and C N⁻¹Cᵀ = 0 by (i). The new entries are −(p a_i + q b_i) with p = c₁·x, q = c₂·x. *They can be made non-zero if |V₁| > r and |V₂| ≥ 1.* Choose c₂ with q ≠ 0. Then p must avoid 0 and the r numbers q·(−b_i/a_i), at most r + 1 values. Starting from p = Σ_{V₁}|x_i| and changing the signs one at a time, p takes |V₁| + 1 distinct values (strictly decreasing). This is more than r + 1. If a_i = 0 the entry is −q b_i ≠ 0, and if b_i = 0 it is −p a_i ≠ 0.

**Operation F (Fowler's construction, signed as in [1]).** Take ρ₀ ≥ 3 and a vertex v with neighbours u₁, …, u_ρ and signs s_i. Delete the edges v u_i, add vertices q_i, p_i, the positive edges v q_i and q_i p_k (i ≠ k), and the edges p_i u_i of sign s_i. The result is ρ₀-regular of order n₀ + 2ρ₀. Let y be a kernel vector. The equations at the q_i say that y(p_i) = Y does not depend on i and that y(v) = −(ρ₀ − 1)Y (subtract two of them, then use one). The equation at v gives Σ y(q_i) = 0, so the one at p_i gives y(q_i) = s_i y(u_i). Then the vector equal to y on the old vertices other than v and to Y at v satisfies the old equations, at v because Σ s_i y(u_i) = 0. So it is a multiple of x, and conversely x gives such a y. Nullity 1 and the absence of zeros are preserved. The new graph is connected: for each i, v q_k p_i u_i (k ≠ i) is a path, which replaces the deleted edge v u_i, each q_i is adjacent to v and each p_i lies on such a path. It is unbalanced: in a negative cycle of G, replace a passage u_a v u_b, if there is one, by u_a p_a q_k p_b u_b with k ≠ a, b, which has the same sign. The graph has a negative closed walk, hence a negative cycle.

 (ρ₀, n₀) → (ρ₀, n₀ + 2ρ₀).

## 4. The finite data

File `data.json`, checked by `verify.py`.

**D blocks.** For each s = 2, …, 14, one block with w₁ + w₂ = s:

| s | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (w₁, w₂) | 1,1 | 1,2 | 1,3 | 1,4 | 2,4 | 3,4 | 3,5 | 3,6 | 4,6 | 4,7 | 5,7 | 6,7 | 7,7 |
| r | 0 | 2 | 0 | 2 | 2 | 1 | 2 | 4 | 3 | 1 | 3 | 5 | 0 |

In every case 12 − w₁ > r and 12 − w₂ ≥ 5.

**J blocks**, with (w, m): (3, 4) a signed K₄; (4, 6) a signed octahedron; (1, 4) a positive and a negative edge; (2, 6) a positive and a negative triangle; (2, 8); (2, 10) a positive and a negative pentagon; (3, 8) a positive and a negative K₄; (3, 12).

**Base graphs.** 90 connected unbalanced signed nut graphs with explicit kernel vectors: all admissible pairs with 4 ≤ ρ ≤ 11 for which (ρ, n − 2ρ) is not admissible, and the pairs (14, 43) and (15, 46).

## 5. Sufficiency

Induction on (ρ, n) in lexicographic order. All admissible pairs with ρ ≤ 11 come from the base graphs by operation F. Let ρ ≥ 12, (ρ, n) admissible, δ = n − 1 − ρ and d = n − 1 − 2ρ = δ − ρ. If (ρ, n − 2ρ) is admissible, use F. Otherwise n − 2ρ ≤ ρ + 1, with n − 2ρ = ρ + 1 only if 4 ∤ ρ (for ρ odd, n − 2ρ is even, so it cannot be ρ + 2). So d ≤ ρ. In what follows m is even in J, and 4j, 8j are even in D, so the parity of nρ is preserved.

**Case 1: δ ≤ 1 or d ≤ −8. Use J from (ρ − m, n − m).**

- δ = 0: then 4 | ρ; block (3, 4), and ρ₀ = ρ − 4 ≥ 8 is divisible by 4.
- δ = 1: then n and ρ are even; block (4, 6), ρ₀ = ρ − 6 ≥ 6 is even and n₀ = ρ₀ + 2.
- δ ≥ 2, so δ ≤ ρ − 8.
  - δ ≡ 2 (mod 4): w = 1, m = δ + 2 is a multiple of 4, copies of (1, 4). ρ₀ ≥ 6.
  - δ ≡ 0 (mod 4): w = 3, m = δ + 4 ≥ 8 is a multiple of 4, copies of (3, 8) and at most one (3, 12). ρ₀ ≥ 4.
  - δ odd: w = 2, m = δ + 3 ≥ 6 is even, copies of (2, 6) and at most one of (2, 8), (2, 10). ρ₀ ≥ 5; as n ≡ ρ (mod 2) and nρ is even, ρ₀ is even, so ρ₀ ≥ 6.

 Here n₀ = ρ₀ + 1 + δ ≥ ρ₀ + 3. If ρ₀ is 4 or 5 then δ ≥ 4 and n₀ ≥ 9, or n₀ ≥ 10. So (ρ₀, n₀) is admissible.

**Case 2: −7 ≤ d ≤ 5. Use D with j = 1 and s = 7 − d ∈ {2, …, 14}.** ρ₀ = ρ − 4 ≥ 8 and n₀ = 2ρ₀ + 1 + d ≥ ρ₀ + 2. If n₀ = ρ₀ + 2, then ρ₀ = 8. If n₀ ≥ ρ₀ + 3 the pair is admissible by parity.

**Case 3: 6 ≤ d ≤ ρ. Use D with the unique j such that s = 8j − 1 − d ∈ {2, …, 9}.**

- 6 ≤ d ≤ 13: j = 2, ρ₀ = ρ − 8 ≥ 4.
- 14 ≤ d ≤ 21: j = 3, ρ₀ = ρ − 12. If ρ ≥ 16, ρ₀ ≥ 4. If ρ = 14, d = 14 and n = 43; if ρ = 15, n is even, so d is odd, d = 15 and n = 46. Both are base graphs.
- d ≥ 22: 4j = (d + 1 + s)/2 ≤ (ρ + 10)/2, so ρ₀ ≥ (ρ − 10)/2 ≥ 6.

 And n₀ = 2ρ₀ + 1 + d ≥ 2ρ₀ + 7 ≥ 15, which makes (ρ₀, n₀) admissible.

In cases 2 and 3, |V₁| = ρ₀ + 4j − w₁ = ρ − w₁ ≥ 12 − w₁ > r and |V₂| = ρ − w₂ ≥ 5, so D applies. This proves Theorem 1. ∎

**Proof of Corollary 2.** For ρ ≥ 6, Section 2 shows that the order of any ρ-regular signed nut graph, balanced or not, lies in the set of Theorem 1. For ρ ≤ 5 we use the sets listed in [1]. There is no nut graph for ρ = 0, 1, 2 (for ρ = 0 and n ≥ 2 the nullity is n). For ρ = 3, balanced orders are 12 and the even n ≥ 18, unbalanced ones all even n ≥ 12. For ρ = 4, balanced orders are 8, 10, 12 and all n ≥ 14, all admissible. For ρ = 5, both are the even n ≥ 10. ∎

## 6. Checks

`python3 verify.py 30` (standard library only) checks every block and base graph exactly, checks the arithmetic of Section 5 for ρ ≤ 600 and n ≤ 5ρ + 2 (larger n follow by F), then builds a graph by the recipe above for each admissible pair with ρ ≤ 30 and n ≤ 3ρ + 2. For each graph it checks regularity, symmetry, the integer kernel vector, nullity 1 (rank n − 1 modulo the prime 2⁶¹ − 1 forces rank at least n − 1 over the rationals), connectedness and unbalance.

The file `SignedNut.lean` (Lean 4.27, Mathlib v4.27.0, no `sorry`) proves the algebraic principle of Section 3 (`schur_kernel`, over the rationals) and the whole induction of Section 5 (`induction_scheme`: a set of pairs that contains the base pairs and is closed under the moves J, D and F contains every admissible pair). The graph constructions themselves, the necessity part and the finite data are not formalised.

## 7. What is and is not new

- Taken from [1]: the questions, the values for ρ ≤ 11 and for n = ρ + 1, ρ + 2, the signed Fowler construction. For ρ ≥ 6 all of these are reproved here. Corollary 2 relies on [1] for ρ ≤ 5.
- We found no earlier answer in the articles citing [1] that OpenAlex lists (titles only), nor by web search, nor on GitHub (code, issues, pull requests), on 31 December 2026. Zenodo refused direct queries, so it was only covered through web search. None of this proves that no earlier answer exists.
- For unsigned regular nut graphs of degree at least 13, the corresponding question was answered on 27 December 2026 by S. Lamsika [2], by a different method. That result does not cover small orders for signed graphs, and it is not used here.
- Theorem 1 is about existence only. It says nothing on the number of such graphs, or on which underlying graphs can be signed.

## References

[1] N. Bašić, P. W. Fowler, T. Pisanski, I. Sciriha, *On singular signed graphs with nullspace spanned by a full vector: signed nut graphs*, Discussiones Mathematicae Graph Theory 42 (2022) 1351–1382, doi:10.7151/dmgt.2436, arXiv:2009.09018.

[2] S. Lamsika, github.com/Sachalmsk/regular-nut-graph-thresholds, December 2026.
