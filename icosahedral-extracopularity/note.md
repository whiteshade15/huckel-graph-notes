# The regular icosahedron maximizes the extracopularity parameter among spherical bond sets with k ≤ 12

Cyrus White (whiteshade15), 31 December 2026. Computer-assisted proof. Not peer reviewed: the search, proof, programs and text were produced with an AI system (Claude) and checked by a separate AI reviewer and by programs; no human has checked them yet. Script comments are in French. Status tags: [P] proved here (script and exact output in this folder), [C] source actually read, [S] source not read or only its abstract.

Short article version: [PDF](icosahedral-extracopularity.pdf) (source `article.tex`, figure `figure.py`).

**Limits, first.** The proof is computer-assisted: two finite graph statements (Lemma 4b and Lemma 5) are settled by a SAT solver, with DRAT proofs checked by `drat-trim`, and cross-checked by a second, independent CP-SAT model. The equality case (uniqueness) relies on Shinohara's classification of 12-point 3-distance sets in R³: we read its statement, but its proof is itself computer-assisted, it is an arXiv preprint, and we did not re-verify it. The inequality does not depend on it. The two finite graph statements were also checked by a second, independent method: a complete enumeration with nauty's `geng` (folder `independent-check/`). Angles are compared exactly (the "microscopic" definition, Eq. (16) of the source), not with the smoothed entropy that the source uses for noisy data.

## 1. Statement

Çamkıran, Parsch and Hibbard (arXiv:2602.10779 v1, Feb. 2026) [C] define, for a bond set B of k ≥ 2 vectors, the extracopularity parameter

E = log₂ C(k,2) − H(θ),  H(θ) = −Σᵢ (nᵢ/n) log₂(nᵢ/n),  n = C(k,2),

where n₁,…,n_m are the multiplicities of the distinct bond angles among the C(k,2) pairs (their Lemma 5 and Eq. (16)). A bond set is *spherical* when its k > 2 bonds all have the same length (their Definition 9). Their Proposition 12 proves that a *lower bound* of E is maximized by the regular icosahedron for spherical bond sets in R³ with k ≤ 12. Just after it they write that it is "reasonable to conjecture that E too is maximized by the icosahedral arrangement under those same conditions".

**Theorem** ([P] for the inequality; uniqueness [P] conditional on Shinohara's theorem, [C] statement read). Let B be a set of k distinct vectors of equal length in R³, with 3 ≤ k ≤ 12. Then

E(B) ≤ E_ico = log₂ 66 − H(30, 30, 6) = 4.69580622334603…,

with equality if and only if k = 12 and B is a regular icosahedron (up to rotation, reflection and scale).

So the conjecture holds, and the maximizer is unique.

Restated: among at most 12 points on a sphere, the C(k,2) pairs are split into classes by their angle. The icosahedron's split (30, 30, 6) is the most "redundant" one, measured by E.

## 2. Prior art

We searched on 31 Dec. 2026 and found no proof or counterexample:

- arXiv: only v1 of the source.
- OpenAlex: no citing work.
- GitHub code and issue search for "2602.10779", "extracopularity" and "bond angle entropy icosahedral".
- Extended web search on the arXiv number.
- The repositories blakestone-x/math, FlareZ123/sniper and Infinilux/xiaoti-kuangzuo.

An empty search does not prove novelty.

The older conjecture of arXiv:2107.02117, about the extracopularity *coefficient*, is Proposition 12 of the source and is not what is proved here.

## 3. Proof

Write N = C(k,2). All points lie on the unit sphere and are distinct, so every angle is in (0°, 180°].

**Lemma 1 (spreading the multiplicities) [P].** Let n₁,…,n_m be positive integers with sum N, all ≤ q. Write v* = (q, …, q, r), with ⌊N/q⌋ entries equal to q and r = N mod q (omitted if 0). Then H(n) ≥ H(v*), with equality iff n is a permutation of v*.

*Proof.* H = log₂ N − (1/N) Σ g(nᵢ), with g(x) = x log₂ x strictly convex. Suppose two entries satisfy 0 < a ≤ b < q. Replace (a, b) by (a−1, b+1), dropping a zero entry. This keeps the sum and the cap. By strict convexity, g(b+1) − g(b) > g(a) − g(a−1), so Σ g strictly increases and H strictly decreases. Each such move strictly increases Σ nᵢ², so the process ends. It ends only at a vector with at most one entry strictly between 0 and q, which is v*. Hence any n other than v* has strictly larger H than some vector reached from it, and therefore than v*. ∎

*Lean.* The inequality of Lemma 1, in the form Σ nᵢ ln nᵢ ≤ ⌊N/q⌋·q ln q + r ln r, is checked in Lean 4 with Mathlib (v4.27.0), without `sorry`: `lean/Majorisation.lean` (`#print axioms` gives only propext, Classical.choice, Quot.sound). The proof there adds the entries one by one and uses the convexity of x ln x on two points. The equality case is not formalized.

**Lemma 2 (thresholds) [P].** Let E_max(k, q) = log₂ N − H(v*). For k ≤ 7, E ≤ log₂ C(k,2) ≤ log₂ 21 = 4.392 < E_ico. For k = 8…12, `marges.py` gives (50-digit arithmetic):

| k | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|
| largest q with E_max(k,q) < E_ico | 27 | 32 | 34 | 27 | 29 |
| margin E_ico − E_max(k,q) | 0.1107 | 0.0291 | 0.0063 | 0.0274 | 0.0630 |

For k = 12 and q = 30, v* = (30, 30, 6) and E_max(12, 30) = E_ico exactly.

So, by Lemma 1, the theorem follows if **every angle class has at most q_k pairs**, with q_k = 27, 32, 34, 27, 30 for k = 8, 9, 10, 11, 12. Note that for k = 12 we use the cap 30, one more than the strict threshold 29 in the table: the cap q = 30 gives E ≤ E_ico, with equality only if the multiplicities are exactly (30, 30, 6).

**Lemma 3 (geometry of one angle class) [P].** Fix an angle α. Let G_α be the graph on B joining two bonds at angle α.

- (a) If α ≠ 90°, 180°, then G_α has no K_{2,3}: two distinct vertices have at most 2 common neighbours.
  *Proof.* The neighbours of a are the points x of the sphere with x·a = cos α. If b ≠ ±a, the planes x·a = cos α and x·b = cos α meet in a line, which meets the sphere in at most 2 points. If b = −a, the planes x·a = cos α and x·a = −cos α are distinct and parallel because cos α ≠ 0, so there are no common neighbours. ∎
- (b) α = 90°. Group the bonds into lines through the origin. A line has weight w = 2 if it holds a bond and its opposite, and w = 1 otherwise. The orthogonal pairs number Σ w_L w_M over pairs of orthogonal lines {L, M}. The orthogonality graph on lines has no 4-cycle: the only line orthogonal to two distinct lines L, M is the one spanned by their cross product, so L and M have at most one common neighbour in the graph (that line need not belong to B). ∎
- (c) α = 180°: the pairs form a matching, so there are at most ⌊k/2⌋ ≤ 6 < q_k of them.

**Lemma 4 (non-right angles) [P].** A K_{2,3}-free graph on k vertices has at most q_k edges, for k = 8…12.

- (a) For k ≤ 11, count by hand. Each pair of vertices has at most 2 common neighbours, so Σ_v C(d_v, 2) ≤ 2·C(k,2). A graph with more than q_k + 1 edges contains one with exactly q_k + 1 edges, still K_{2,3}-free, so it suffices to rule out q_k + 1 edges. With q_k + 1 edges, the left side is at least the value for degrees as equal as possible: 168, 210, 210 and 115 for k = 8, 9, 10, 11. The right side is 56, 72, 90 and 110. Contradiction (`marges.py`).
- (b) For k = 12, no K_{2,3}-free graph on 12 vertices has 31 edges. Counting is not enough here (130 ≤ 132). SAT encoding `cnf_k23.py`: one clause per pair {u, v} and triple of other vertices forbids a K_{2,3}, and a sequential counter asks for at least 31 edges. Symmetry breaking: since 2·31 > 5·12, some vertex has degree ≥ 6; we name it 0 and six of its neighbours 1…6. Result: CaDiCaL answers UNSAT and `drat-trim` answers `s VERIFIED` (`reproduire.txt`). An independent CP-SAT model (`k23_31.py`, run as `python3 k23_31.py 12 31 600`, with a different symmetry breaking: degrees sorted in decreasing order) also answers INFEASIBLE (`k23_12_31.log`). Independent check: the enumeration of all graphs on 12 vertices in which two vertices have at most 2 common neighbours (nauty `geng` with a pruning hook, `independent-check/`) finds none with 31 edges, and exactly two with 30 edges, both 5-regular: the icosahedral graph and a second graph with 16 triangles. The maxima for k = 8…12 are 16, 19, 22, 25, 30.

**Lemma 5 (right angle) [P].** For k = 8…12 and every number d ≤ k/2 of doubled lines, a C4-free graph on the l = k − d lines, weighted as in Lemma 3(b), has weight at most q_k. The bounds tested are 28, 33, 35, 28 and 31.

The check is `cnf_droit.py`. Each edge {L, M} is counted w_L·w_M times through equivalent copies of its variable. Every (k, d) case is either UNSAT with a verified DRAT proof, or has total weight below the bound even for the complete graph (`reproduire.txt`, 24 solver cases). An independent CP-SAT model (`angle_droit.py`, `angle_droit.txt`) gives the exact maxima 17, 20, 24, 26 and 29 for k = 8, …, 12. For k = 11 and 12 with d = 0 CP-SAT only gives upper bounds (20 and 27). The `geng` enumeration of all C4-free graphs on at most 12 vertices (`independent-check/droit.py`) gives the exact values 18 and 21 there, and the same overall maxima 17, 20, 24, 26, 29. Note that CP-SAT and SAT solve the same reduction; the enumeration is the independent check.

**Proof of the theorem.**

1. For k ≤ 7, use Lemma 2.
2. For 8 ≤ k ≤ 12, Lemmas 3, 4 and 5 bound every angle class by q_k. Lemmas 1 and 2 then give E < E_ico for k ≤ 11 and E ≤ E_ico for k = 12.
3. If E = E_ico, then k = 12 and the multiplicities are (30, 30, 6), by the equality case of Lemma 1. So B has exactly three distinct angles. Since all its points have the same norm, B has exactly three distinct distances: it is a 12-point 3-distance set in R³.
4. Shinohara (arXiv:1309.2047, "Uniqueness of maximum three-distance sets in the three-dimensional Euclidean space", Theorem 1.2; [C], statement read, computer-assisted proof not checked) proves that such a set is unique up to isometry and scaling: the regular icosahedron. Since 12 non-coplanar points lie on a unique sphere, and B lies on a sphere centred at the origin, B is a regular icosahedron centred at the origin.
5. Conversely, the icosahedron has multiplicities (30, 30, 6) (`verifie.py`). ∎

## 4. Checks

`verifie.py` computes, with exact angles, E for:

- the icosahedron: 4.6958, multiplicities (30, 30, 6);
- the cuboctahedron: 4.2213;
- the cube: 3.3585;
- the octahedron: 3.1850;
- the icosahedron minus one vertex: 4.4328.

## 5. Dependencies and weakest point

- **Shinohara's theorem** is used only for uniqueness. If it failed, the inequality E ≤ E_ico would still stand. Only "equality only for the icosahedron" would be lost.
- **Shinohara's proof** is the weakest point: computer-assisted, preprint, not re-verified here. It affects uniqueness only.
- **The finite graph statements** (Lemmas 4b and 5): DRAT checking certifies the CNF files, not that they say what we claim. This is mitigated by an independent complete enumeration with `geng` (trusted code: nauty), by positive controls (the SAT encodings find the extremal graphs at the exact maxima, see `reproduire.txt`), and by the short size of the encodings.
- **The margins** of Lemma 2 are at least 0.006, far above floating-point error. `marges.py` uses 50 digits.

## 6. Reproduce

```
CADICAL=/path/to/cadical DRATTRIM=/path/to/drat-trim bash reproduire.sh
```

Requirements: python-sat (tested with 1.9.dev28), sympy and mpmath. Tested with CaDiCaL commit 601d873c and drat-trim commit 2e3b2dc0. The run takes about 2 minutes, and the expected output is `reproduire.txt`. The CP-SAT cross-checks need ortools: `python3 k23_31.py 12 31 600` and `python3 angle_droit.py`.
