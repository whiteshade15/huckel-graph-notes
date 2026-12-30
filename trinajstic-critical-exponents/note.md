# Critical exponents of the general Trinajstić index of trees: explicit bounds, and values for n ≤ 26

**Cyrus White (whiteshade15)**, 30 December 2026. *Not peer reviewed.*

**Read this first.**

- **The limit αₙ/√(log₂ n) → 1 is not new.** It was posted by Proof Ledger [PL] on 21 December 2026, a week before we wrote this note. On 29 December 2026 a stronger result was posted with a Lean proof [G]: αₙ² − log₂ n → log₂ e ≈ 1.4427. We found our proof before we knew of either, but we claim no priority for the limit.
- **What this note may still add:** a condition with explicit constants under which the star is the only minimiser (Theorem 1), an upper bound valid from an explicit n on (Theorem 2), and computed values for 17 ≤ n ≤ 26. Values for n ≤ 16 were already posted by LyLyTM [L] on 21 December 2026; ours agree with all the digits given there.
- **Not proved:** the table is a double-precision computation without error bounds, and Conjecture 5 is only a guess from it.
- **Not checked:** no human has verified the proofs. We read the texts of [PL], [G] (README and history only) and [L], but did not check their proofs.

**Use of AI.** The proofs, programs and text were produced with Claude, an AI system by Anthropic. The proofs were checked by separate AI reviewers and tested by programs.

## 1. Setting

For a tree T of order n and vertices u, v, let n(u) be the number of vertices strictly closer to u than to v, and η(u,v) = n(u) − n(v). The general Trinajstić index is NT_α(T) = Σ |η(u,v)|^α over unordered pairs of distinct vertices (α > 0). For the star, NT_α(S_n) = (n−1)(n−2)^α.

Pacheco, Ponciano and Dantas (arXiv:2612.29822v1, 18 December 2026; "PPD" below) prove that for every n ≥ 4 there is a unique critical exponent α_n such that S_n minimises NT_α over trees of order n exactly when α ≤ α_n (uniquely when α < α_n) [PPD, Theorem 14], and that limsup α_n/√(log₂ n) ≤ 1 [PPD, Proposition 15]. They leave open the exact values of α_n, their order of growth, and the minimising trees at the critical exponent. The order of growth has since been settled in [PL] and, more precisely, in [G].

Throughout, N = n − 2 and F_T(α) = NT_α(T)/N^α = Σ φ(|η|) with φ(x) = (x/N)^α, so F_{S_n} = n − 1. D(a,k,b) denotes the double broom: a path p_1 … p_k with a leaves attached to p_1 and b leaves attached to p_k.

## 2. Results

**Theorem 1 (lower bound).** Let α ≥ 2 and n be such that

    log₂ N ≥ α² + 7α + 2α·log₂ α + log₂ α + 4.        (C)

Then every tree T of order n other than the star satisfies NT_α(T) > NT_α(S_n). Hence α_n > α.

**Theorem 2 (upper bound).** If L := log₂ N ≥ 16, then α_n < √L + 4.

**Corollary 3.** √L − ½·log₂ L − O(1) ≤ α_n < √L + 4. In particular α_n/√(log₂ n) → 1, so the order of growth of α_n is exactly √(log₂ n), including the constant. The limit is due to [PL], and [G] gives the sharper form α_n² − log₂ n → log₂ e. Theorem 2 is a quantitative version of [PPD, Proposition 15]: same trees, same upper bound on F_T, an analogous choice of k; what is added is the choice α = √L + 4 and explicit constants. For large n both bounds of Corollary 3 are weaker than [G]; their only advantage is that Theorems 1 and 2 hold from an explicit n on.

**Computation 4 (exhaustive, floating point).** α_n for 4 ≤ n ≤ 26, obtained by enumerating all trees (279 793 450 trees for n = 26), is given in Section 5. For every 5 ≤ n ≤ 26 the non-star tree attaining α_n is unique and is a balanced double broom D(a,k,a). The sequence is not monotone: α_16 < α_15.

**Conjecture 5.** For every n ≥ 5 the tree attaining α_n is a balanced double broom.

Limitation: condition (C) with α ≥ 2 requires n ≥ 2²⁷ + 2. Theorem 1 is an asymptotic statement and says nothing useful for small n.

## 3. Proof of Theorem 1

Let T be a non-star tree of order n and α ≥ 2. Root T at a centroid c, so every component of T − c has at most n/2 vertices. For v ≠ c let p(v) be its parent and s_v the size of the subtree of v (v included); s_v ≤ n/2, and s_y ≤ s_v − δ if y is a descendant of v at distance δ. Since n ≥ 3, c is not a leaf.

**Lemma A.** Let u be a strict ancestor of x, d = d(u,x), and y the vertex on the u–x path at distance ⌈d/2⌉ from u. Then η(u,x) ≥ n − 2s_y ≥ 0. Moreover (A1) if d = 1, η = n − 2s_x; (A2) if d = 2 with midpoint v, η = n − s_v − s_x.

*Proof.* A vertex w is closer to x than to u iff the point where the path from w meets the u–x path is closer to x. If d is odd, the vertices closer to x are exactly the subtree of y, and all others are closer to u: η = n − 2s_y. If d is even, let z = y be the midpoint and y′ the child of z towards x: the vertices closer to x form the subtree of y′, those closer to u are the ones outside the subtree of z, so η = n − s_z − s_{y′} ≥ n − 2s_z + 1. ∎

**Decomposition.** Let I be the set of internal vertices other than c; I ≠ ∅ because T is not a star. The edges are the pairs {v, p(v)}, contributing φ(n − 2s_v) by (A1), which is 1 for a leaf. Since n − 1 = (number of leaves) + |I|,

    F_T − (n−1) = Σ_{non-adjacent pairs} φ(|η|) − Σ_{v ∈ I} (1 − φ(n − 2s_v)).        (1)

**Light and heavy vertices.** Call v ∈ I light if φ(n − 2s_v) ≥ 1/2 and heavy otherwise; let h be the number of heavy vertices. Internal descendants of light vertices are light; the parent of a heavy vertex is heavy or equal to c. If v is heavy then (n − 2s_v)/N < 2^(−1/α), hence s_v > 1 + N(1 − 2^(−1/α))/2 ≥ s° := 1 + N/(4α), using 1 − 2^(−x) ≥ x/2 on [0,1].

**Lemma B.** For a light v let P_v be the set of pairs {p(v), x}, x a child of v. These are pairs at distance 2 with midpoint v, so the sets P_v are pairwise disjoint. By (A2), η = n − s_v − s_x ≥ n − 2s_v + 1, so each pair contributes more than φ(n − 2s_v) ≥ 1/2; as v has a child, Σ_{P_v} φ > 1/2 ≥ 1 − φ(n − 2s_v).

Consequently, if 𝒢 is any family of non-adjacent pairs disjoint from all P_v (v light) and G = Σ_𝒢 φ(|η|), then by (1)

    F_T − (n−1) ≥ G − h,   and   F_T − (n−1) > 0 if h = 0.        (2)

It remains to find, when h ≥ 1, such a family with G > h.

**Case A: 1 ≤ h ≤ h₁ := 2^(−α)N/(8α).** There is a heavy child w of c, and s_w > s°. Every non-heavy vertex x in the subtree of w has a nearest heavy ancestor u (u ≠ c); let y be the child of u on the path to x. Three types:

1. x = y is a leaf: take the pair {x, p(u)}, at distance 2 with heavy midpoint u. By (A2), η = n − s_u − 1 ≥ N/2, so the contribution is ≥ 2^(−α).
2. x lies strictly below y (then y is a light internal vertex): take {x, p(u)}, at distance d ≥ 3. By Lemma A, η ≥ n − 2s_{y″} with y″ at distance ⌈d/2⌉ ≥ 2 below p(u), hence in the subtree of y: η ≥ n − 2s_y and the contribution is ≥ φ(n − 2s_y) ≥ 1/2.
3. x = y is a light internal vertex: no pair. Each such y has at least one vertex strictly below it and these sets are disjoint, so n₂ ≥ n₃, where n_i is the number of vertices of type i.

These pairs are distinct (each is determined by its lower vertex x), non-adjacent, and disjoint from the P_v (type 1 has a heavy midpoint, type 2 is at distance ≥ 3). Since ½·n₂ ≥ ¼(n₂ + n₃) and 2^(−α) ≤ 1/4, G ≥ 2^(−α)(n₁ + n₂ + n₃) > 2^(−α)(s° − h) ≥ 2^(−α)(N/(4α) − N/(32α)) > h₁ ≥ h.

**Case B: h > h₁.** The heavy vertices form a rooted forest H.

- Let r be the number of heavy vertices with no heavy child. Their subtrees are disjoint, lie in T − c and each has more than s° vertices, so r·s° < n − 1 and r < (N+1)/(1 + N/(4α)) ≤ 4α.
- Call a heavy vertex a *bottom* if it has 0 or at least 2 heavy children; there are at most 2r − 1 < 8α bottoms. Following the unique heavy child from any heavy vertex leads to a unique bottom; the heavy vertices leading to the same bottom form a descending path q_1, …, q_t (a *segment*). Segments partition the heavy vertices and there are fewer than 8α of them.
- For a segment with t ≥ 2 let R be the set of pairs {q_j, x}, 1 ≤ j ≤ t − 1, x a strict descendant of q_t. Then d(q_j,x) ≥ t − j + 1 ≥ 2, and by Lemma A η ≥ n − 2s_y with y at distance ⌈d/2⌉ ≥ (t − j + 1)/2 below q_j. Since s_{q_j} ≤ s_{q_1} − (j−1) ≤ n/2 − (j−1), we get η(q_j,x) ≥ t + j − 1 ≥ t. There are s_{q_t} − 1 > N/(4α) choices of x, so Σ_R φ > (t−1)(N/(4α))(t/N)^α ≥ (t/2)(N/(4α))(t/N)^α, which is ≥ 2t as soon as t ≥ t₀ := N(16α/N)^(1/α).
- Disjointness. A pair of R at distance 2 has midpoint q_t, which is heavy, so it lies in no P_v; the others are at distance ≥ 3. Two distinct segments Q, Q′ share no pair: {q_j,x} = {q′_i,x′} would force q_j = x′ and x = q′_i, making x a strict descendant of itself.
- Balance. Call a segment long if t ≥ max(2,t₀). Short segments contain fewer than 8α·max(2,t₀) vertices in total. Condition (C) is equivalent to t₀ ≤ 2^(−α)N/(128α²) = h₁/(16α), and it implies 2 ≤ h₁/(16α) (the difference of the two right-hand sides is α² + 6α + (2α−1)log₂α − 4 > 0). So short segments contain fewer than h₁/2 < h/2 vertices, long ones more than h/2, and G ≥ Σ_{long} 2t > h.

By (2), F_T − (n−1) > 0 in all cases. Since F_T is strictly decreasing in α with limit the number of leaves < n − 1 [PPD, Lemma 13], this gives α(T) > α for every non-star T, i.e. α_n > α. ∎

*Remark.* Case B only uses α ≥ 1. With α = 1, (C) reads n ≥ 4098, which makes the whole balance of Case B testable on actual trees.

## 4. Proof of Theorem 2

This follows the proof of [PPD, Proposition 15] with explicit constants. Let T = D(a,k,a), n = 2a + k, k ≥ 3, a ≥ 1. The values of |η| are computed directly (the vertices closer to one end of a path are those attached to it on that side of its midpoint; this is [PPD, Lemma 3]). For instance, for p_i and p_j with M = (i+j)/2, n(p_i) = a + ⌈M⌉ − 1 and n(p_j) = a + k − ⌊M⌋. The five types below cover every pair exactly once:

- the 2a pendant edges have |η| = N (contribution 1 each);
- two leaves have η = 0;
- a leaf at p_1 and p_2 (or a leaf at p_k and p_{k−1}): |η| = a + k − 2 = (N + k − 2)/2; there are 2a such pairs;
- a leaf at p_1 and p_j, 3 ≤ j ≤ k (and symmetrically): |η| = k + 1 − j ≤ k − 2; 2a(k−2) pairs;
- p_i and p_j, i < j: |η| = |k + 1 − i − j| ≤ k − 2; k(k−1)/2 pairs.

The last two types comprise at most kn pairs, each contributing at most (k/N)^α. As n − 1 = 2a + (k−1) and 2a ≤ n,

    F_T(α) − (n−1) ≤ n·2^(−α)(1 + (k−2)/N)^α + kn(k/N)^α − (k−1).        (3)

Take α = √L + 4 (so α ≥ 8), κ := 2^(3−α)N = 2^(L−√L−1) ≥ 2¹¹, k the integer with the parity of n in [κ, κ+2), a = (n−k)/2. Then 3 ≤ k < κ + 2 ≤ N and a ≥ 1.

- First term: n·2^(−α) = (κ/8)(1 + 2/N), and (1 + (k−2)/N)^α ≤ exp(αk/N) ≤ exp(α·2^(3−α) + 2α/N). For α ≥ 8, α·2^(3−α) ≤ 1/4, and 2α/N ≤ 16/65536 for L ≥ 16. So the first term is at most (κ/8)(1 + 2⁻¹⁵)·exp(0.2503) ≤ 0.161·κ.
- Second term: k/N < 2^(3−α)(1 + 2^(α−2)/N) and α·2^(α−2)/N = α·2^(√L+2−L) ≤ 0.008 for L ≥ 16, so (k/N)^α ≤ 1.01·2^((3−α)α) with (3−α)α = −L − 5√L − 4. Hence (k/N)^α ≤ 1.01·2⁻²⁴/N and kn(k/N)^α ≤ 10⁻⁷·(κ + 2).
- Balance: F_T(α) − (n−1) ≤ 0.161κ + 10⁻⁷(κ+2) − (κ−1) < 0.

So the star is not a minimiser at α = √L + 4, and by [PPD, Theorem 14] α_n < √L + 4. ∎

## 5. Values of α_n for n ≤ 26

| n | trees | α_n | attained by | α_n/√(log₂ n) |
|---|---|---|---|---|
| 4 | 2 | 1.0000000000 | P₄ | 0.7071 |
| 5 | 3 | 1.3949546022 | D(1,3,1) | 0.9155 |
| 6 | 6 | 1.6090621393 | D(1,4,1) | 1.0008 |
| 7 | 11 | 1.7464963236 | D(2,3,2) | 1.0424 |
| 8 | 23 | 1.7985548084 | D(2,4,2) | 1.0384 |
| 9 | 47 | 1.9229168278 | D(2,5,2) | 1.0800 |
| 10 | 106 | 1.9849033293 | D(3,4,3) | 1.0890 |
| 11 | 235 | 2.0256741439 | D(3,5,3) | 1.0891 |
| 12 | 551 | 2.1178059726 | D(3,6,3) | 1.1185 |
| 13 | 1301 | 2.1372836305 | D(4,5,4) | 1.1111 |
| 14 | 3159 | 2.1796511892 | D(4,6,4) | 1.1171 |
| 15 | 7741 | 2.2568404623 | D(5,5,5) | 1.1418 |
| 16 | 19320 | 2.2511690651 | D(5,6,5) | 1.1256 |
| 17 | 48629 | 2.2957195860 | D(5,7,5) | 1.1355 |
| 18 | 123867 | 2.3305767038 | D(6,6,6) | 1.1413 |
| 19 | 317955 | 2.3429616354 | D(6,7,6) | 1.1368 |
| 20 | 823065 | 2.3890225257 | D(6,8,6) | 1.1492 |
| 21 | 2144505 | 2.3974474436 | D(7,7,7) | 1.1439 |
| 22 | 5623756 | 2.4204306837 | D(7,8,7) | 1.1462 |
| 23 | 14828074 | 2.4576137193 | D(8,7,8) | 1.1555 |
| 24 | 39299897 | 2.4583401380 | D(8,8,8) | 1.1481 |
| 25 | 104636890 | 2.4876947925 | D(8,9,8) | 1.1544 |
| 26 | 279793450 | 2.5015252528 | D(9,8,9) | 1.1538 |

These values come from an exhaustive enumeration in double precision (no interval arithmetic), so they are computed, not proved. The tree counts agree with OEIS A000055. The smallest gap to the second-best tree is 6·10⁻⁴ (n = 15: D(5,5,5) against D(4,7,4)). The values agree with PPD's statement that α_4 = 1, 1 < α_n < 2 for 5 ≤ n ≤ 10 and α_n > 2 for n ≥ 11. The ratio in the last column is still above 1 and rising at n = 26; among balanced double brooms it only starts decreasing for much larger n (about 1.06 at n = 2²⁰ and 1.01 at n = 2⁸⁰, by a non-rigorous estimate). The same estimate gives α² − log₂ n ≈ 1.41 at n = 2³²⁰, which is consistent with the limit log₂ e ≈ 1.44 of [G].

## 6. How this was checked, and what is fragile

- Table: a second, independent program (different tree generator, η from the definition, 50-digit arithmetic) reproduces α_n to 15 digits for n ≤ 14; a third enumeration reproduces n ≤ 13; a closed formula for double brooms reproduces all 22 values for n = 5 to 26.
- Theorem 1: every intermediate inequality (Lemma A at all distances, identity (1), Lemma B, the pair-by-pair bounds, disjointness of the pair families, r < 4α, the segment count, G > h in Cases A and B) was tested from the definition on more than 40 000 trees of up to 320 vertices from 13 families, with no failure. With α close to 1, the complete balance of Case B was tested on 251 trees with 4098 ≤ n ≤ 4700.
- Theorem 2: the |η| formulas were compared with the definition on more than 100 small double brooms, and the full sum F_T(α) − (n−1) was evaluated in double precision for the stated (α, k), for n = 2^(L) + 2 and 2^(L) + 3 with L = 16, …, 30 and for 40 further values of n up to 10⁸: it is about −0.85·(k−1) throughout. The sub-inequalities were checked with interval arithmetic for 16 ≤ L ≤ 2000.
- Most fragile point: in Case B, the bound on the total size of short segments is only verified by hand (no short segment of length ≥ 2 occurred in the tests).
- Dependence on PPD: Theorem 14 (existence of α_n, and the star is a minimiser for every α ≤ α_n), Lemma 13 (monotonicity of F_T), and the argument of Proposition 15, which Theorem 2 follows.
- Prior work: our search of 28 December 2026 (OpenAlex, Zenodo, arXiv) missed [PL] and [L]. A web search on 30 December 2026 found [G], which cites both.

## 7. Programs

Comments and outputs are in French. Run from this folder.

- `bash lance.sh 20`: the table up to n = 20 (without argument: up to n = 26, 30 to 40 minutes on 4 cores). It rewrites the files in `journaux/`; the full table is `journaux/table.txt`.
- `python3 controle.py 14`: the second program (needs networkx and mpmath). `python3 balais.py 5 40`: double brooms only.
- `python3 teste_lemmes.py`: the inequalities of Section 3 on 5 934 trees (expected: `0 echec`). The larger tests quoted in Section 6 were run by the AI reviewers, whose programs were not kept.
- `python3 maj.py`: the check of Theorem 2 (output: `journaux/maj.txt`). `python3 balais_grand.py`: the non-rigorous estimate for large n.

## References

- [PPD] D. Pacheco, V. S. Ponciano, S. Dantas, *Trinajstić indices of trees: counterexamples to Wang et al.'s theorem, a new proof of Furtula's conjecture, and critical exponents*, arXiv:2612.29822v1 (18 December 2026).
- [PL] Proof Ledger, *The critical exponent of the general Trinajstić index on trees*, 21 December 2026 (date as reported in [G]): https://github.com/vinnor/proof-ledger/blob/0029c5bf40b4a8aa8173ca780ddec0119fb81878/conjectures/pacheco-ponciano-dantas-tree-critical-exponent/paper.tex
- [G] Trinajstić Critical Exponent Project (contact: G. Dobbels), *The second-order term for star minimization of the general Trinajstić index*, version 1.0.1, 29 December 2026: https://github.com/greyfd/trinajstic-critical-exponent
- [L] LyLyTM, *trinajstic-lab*, 21 December 2026 (date as reported in [G]): https://github.com/LyLyTM/trinajstic-lab
