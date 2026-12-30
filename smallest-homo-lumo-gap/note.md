# The smallest HOMO–LUMO gap of a conjugated molecule with one Kekulé structure and at most three neighbours per atom

Cyrus White (whiteshade15), 30 December 2026. Not peer reviewed. The proofs, the programs and the text were produced with an AI system (Claude) and checked by a separate AI reviewer and by programs. No human has checked the proofs yet.

**Read this first.** Without the limit on the degree, the corresponding theorem is known: S. Barik, S. Fallat and D. Mondal, Linear Algebra Appl. 740 (2026) 103–138, doi:10.1016/j.laa.2026.03.023. **We could not read the full paper**, only the publisher's page with extracts (read by automatic extraction). Theorem A below is a version of that theorem with degree at most 3. For up to 10 atoms the two extremal graphs coincide. We do not claim novelty.

## 1. Statements

Hückel model with α = 0 and β = 1. The molecule is a bipartite graph G (alternant hydrocarbon) with n = 2m atoms, m in each class, and adjacency matrix (0 B ; Bᵀ 0) with B a square 0/1 matrix. The HOMO–LUMO gap is gap(G) = 2σ_min(B), with σ_min the smallest singular value. It is nonzero exactly when B is invertible, and then gap(G) = 2/‖B⁻¹‖ (spectral norm).

Narayana sequence: a₁ = a₂ = a₃ = 1 and a_k = a_{k−1} + a_{k−3} for k ≥ 4 (1, 1, 1, 2, 3, 4, 6, 9, 13, 19, 28, …), and a_k = 0 for k ≤ 0. Its growth rate is ψ = 1.46557…, the real root of x³ = x² + 1.

The molecule G_m: the matrix B* of order m has ones exactly at (i,i), (i,i−1) and (i,i−3).

**Theorem A.** Let G be bipartite with 2m vertices and exactly one perfect matching (one Kekulé structure), and suppose that the vertices of one of the two classes have degree at most 3. Then gap(G) ≥ gap(G_m), with equality only if G is isomorphic to G_m. Moreover gap(G_m) = Cψ^(−m)(1 + O(ψ^(−m))) with C = 2(1 − ψ^(−2))/α = 2.56174…, where α = lim a_k/ψ^k = 0.417238….

G_m is connected, planar and has maximum degree at most 3. So it is also optimal among connected planar graphs of maximum degree at most 3 with one Kekulé structure.

**Theorem B.** Let G be bipartite with 2m vertices, maximum degree at most 3 and gap(G) ≠ 0, with any number of Kekulé structures. Then gap(G) ≥ (2/m)·24^(−(m−1)/7).

**Theorem C (computer-assisted).** Under the same hypotheses, gap(G) ≥ 1.25/(m·κ^(m−1)) with κ = 1.55734.

So if g(m) is the smallest nonzero gap of a bipartite graph with 2m vertices and maximum degree at most 3, the lower and upper limits of g(m)^(−1/m) lie in [1.4655, 1.5574]. **Conjecture:** both are ψ.

## 2. Proof of Theorem A

**(a) Triangular form** (attributed to Godsil 1985 by Yang and Ye, arXiv:1611.06535). Take as rows the class with degrees at most 3. A bipartite graph with a unique perfect matching has a pendant vertex in each class. Otherwise, walk by alternating matching edges and other edges, always leaving the same class by an edge outside the matching; this closes an alternating cycle, which gives a second matching. Remove a pendant row vertex and its partner, and repeat. This numbers rows and columns so that B is lower triangular with unit diagonal. So row i has at most two ones off the diagonal.

**(b) Lemma.** Let x₁ = 1 and x_i = −Σ_{k∈N(i)} x_k for i ≥ 2, with N(i) ⊂ {1,…,i−1} and |N(i)| ≤ 2. Then |x_i| ≤ a_i for all i.

*Proof.* Induction on i, for all sequences of this type. For i ≤ 3: |x₂| ≤ 1, and x₃ ∈ {0, −x₁, −x₂, −(x₁+x₂)} with x₂ ∈ {0, −1}, so |x₃| ≤ 1. Note that a is nondecreasing. If an index ≥ 2 is not used by later terms that matter, we may delete it and shift the later ranks by one; the result is again of this type.

Let i ≥ 4. If N(i) has at most one index, or two indices whose values do not have the same strict sign, then |x_i| ≤ max_{k<i}|x_k| ≤ a_{i−1} ≤ a_i. Otherwise N(i) = {j,k} with j < k, and x_j, x_k have the same strict sign.

1. k ≤ i−2. The index i−1 is not used by x_i. Delete it: x_i moves to rank i−1, so |x_i| ≤ a_{i−1} ≤ a_i.
2. k = i−1 and j ≤ i−3. Then |x_i| ≤ a_{i−1} + a_{i−3} = a_i.
3. k = i−1 and j = i−2. If i = 4, |x₄| ≤ 2 = a₄. Let i ≥ 5. We have |x_{i−2}| ≤ a_{i−2}. If i−2 ∉ N(i−1), delete the index i−2 to get |x_{i−1}| ≤ a_{i−2}. If i−2 ∈ N(i−1), then x_{i−1} = −x_{i−2}, which is impossible as the signs agree, or x_{i−1} = −(x_{i−2} + x_l) with l ≤ i−3. As x_{i−1} and x_{i−2} have the same sign, |x_{i−1}| = |x_l| − |x_{i−2}| < a_{i−3} ≤ a_{i−2}. In both cases |x_i| ≤ 2a_{i−2}. Finally a_i = a_{i−1} + a_{i−3} = a_{i−2} + a_{i−4} + a_{i−3}, and a_{i−3} + a_{i−4} ≥ a_{i−3} + a_{i−5} = a_{i−2}, so a_i ≥ 2a_{i−2}. ∎

**(c) Comparison of inverses.** Column j of B⁻¹ is zero above row j, equals 1 at row j, and then follows the recurrence of the lemma. So |(B⁻¹)_{ij}| ≤ a_{i−j+1}. For B*, (B*⁻¹)_{ij} = (−1)^{i−j}a_{i−j+1}, because i−1 and i−3 have the same parity. Let K = |B⁻¹| and K* = |B*⁻¹| entrywise. As K* = D B*⁻¹ D with D diagonal with entries ±1, ‖K*‖ = ‖B*⁻¹‖, and ‖B⁻¹‖ ≤ ‖K‖ ≤ ‖K*‖. Hence gap(G) ≥ gap(G_m).

**(d) Uniqueness.** In case of equality ‖K‖ = ‖K*‖. Let u, v ≥ 0 be unit vectors with uᵀKv = ‖K‖. Then ‖K‖ ≤ uᵀK*v ≤ ‖K*‖, so u, v are top singular vectors of K*. The first column and the last row of K* are positive, so K*K*ᵀ and K*ᵀK* are positive and u, v > 0 (Perron). As uᵀ(K*−K)v = 0, K = K*. Now read B off. For i ≥ 2, (B⁻¹)_{i,i−1} = −b_{i,i−1} gives b_{i,i−1} = 1. For i ≥ 3, (B⁻¹)_{i,i−2} = 1 − b_{i,i−2} = ±1 gives b_{i,i−2} = 0. For i ≥ 4, (B⁻¹)_{i,i−3} = −(1 + b_{i,i−3}) = ±2 gives b_{i,i−3} = 1. So row i has its three ones for i ≥ 4, and rows 1 to 3 are fully read. Hence B = B*. ∎

**(e) Asymptotics.** a_k = αψ^k + O(ψ^(−k/2)), as the other two roots have modulus ψ^(−1/2). K* differs from the rank-one matrix (αψ^{i−j+1})_{ij} by a matrix of bounded norm, because the error is O(ψ^{−(i−j)/2}) on and below the diagonal and αψ^{1−(j−i)} above it. The norm of the rank-one matrix is αψ^m/(1−ψ^{−2}) + O(ψ^{−m}). So ‖K*‖ = αψ^m/(1−ψ^{−2}) + O(1).

**(f) Geometry.** The neighbours of row i are the columns i, i−1 and i−3. This is the honeycomb lattice modulo the relation t₂ = 3t₁ between two basis vectors at 60°. The vector 3t₁ − t₂ has squared length 9 + 1 − 3 = 7, so G_m is a cut piece of the (2,1) nanotube. A tube is a cylinder, so G_m is planar.

## 3. Proof of Theorem B

**Lemma.** If M is a 0/1 matrix of order q with row and column sums at most 3, then |det M| ≤ 24^(q/7).

This is a special case of a conjecture of Bruhn and Rautenbach (2018), which is claimed in two 2026 preprints without peer review (Iyer; Tripodo) that we have not read in full. Here is a short proof of the case we need.

*Proof.* Suppose M invertible and let P = MMᵀ, with eigenvalues y_l ∈ (0,9]. Let c = −(7/2 − log(9/2))/49 < 0 and g(y) = log 2 + (y−2)/2 + c(y−2)². Then g ≥ log on (0,9]. Indeed f = g − log satisfies f(2) = f′(2) = 0 and f(9) = 0, and f″(y) = 2c + 1/y² vanishes once, at y₀ = 3.50…. So f is convex on (0,y₀], hence ≥ 0 there, and concave on [y₀,9] with f(y₀) ≥ 0 and f(9) = 0, hence ≥ 0 there.

Let r_i and s_j be the row and column sums and e their total. Then tr P = e, and tr P² = Σr_i² + Σ_{i≠k}P_ik² ≥ Σr_i² + Σ_{i≠k}P_ik = Σr_i² + Σ_j s_j(s_j−1), because the P_ik are nonnegative integers. So 2 log|det M| ≤ Σg(y_l) ≤ q(log 2 − 1 + 4c) + Σ_i h(r_i) + Σ_j h(s_j) with h(t) = (1/4 − 5c/2)t + ct². As h increases on [0,3], the bound is largest when all sums are 3, where it equals (2q/7)·log 24. (The Fano plane has eigenvalues 9 and six times 2, with equality everywhere.) ∎

*End of proof.* The entries of B⁻¹ are minors of order m−1 divided by det B, a nonzero integer. Each is at most 24^((m−1)/7) in absolute value, so ‖B⁻¹‖ ≤ m·24^((m−1)/7). ∎

## 4. Proof of Theorem C

**(a) Averaging.** Let M be an invertible 0/1 matrix of order q with row and column sums at most 3, and let r_v be its rows. For every order of the rows, 2 log|det M| = Σ_v log dist²(r_v, span of the previous rows). The distance grows if we keep only the previous rows that share a column with v; there are k ≤ 6 of them in all. Average over all q! orders: the set S of neighbours before v has probability |S|!(k−|S|)!/(k+1)!. So 2 log|det M| ≤ Σ_v φ(v), with

φ(v) = Σ_S |S|!(k−|S|)!/(k+1)! · log(det Gram(S∪{v})/det Gram(S)).

**(b) Weights.** Let w(v) = Σ 1/s_c over the columns c of v, with s_c the sum of column c. No column is zero, so Σ_v w(v) = q. Hence for every real μ, 2 log|det M| ≤ Σ_v [φ(v) − μ(w(v) − 1)].

**(c) Enumeration.** φ(v) and w(v) depend only on the neighbourhood: the columns of v and the columns that contain at least two neighbours. There are finitely many cases. For a given structure, φ grows with the number of ones of the neighbours in outer columns, as dist² = min‖r_v − Σa_i r_i‖² can only grow. So we complete the neighbours to three ones. `neighbourhoods.py` treats the 23,245 cases with exact integer determinants.

Call a neighbourhood closed if v and its neighbours form a whole component of M; such a component has at most 7 rows. Completion does not change w(v). If the completed Gram matrix is singular, so is the original one, which is excluded. A neighbourhood is tested for closure after completion: one that is not closed stays so, and one from which nothing leaves but which is not saturated becomes not closed, so it also satisfies the bound with κ. With μ = 0.2295, all neighbourhoods that are not closed satisfy φ − μ(w−1) ≤ 2 log 1.557339. With μ = 0.1737, all satisfy φ − μ(w−1) ≤ (2/7) log 24.

**(d) End.** If G is not connected, its gap is the minimum over its components, which are all balanced, and the bound decreases with m. So let G be connected. A minor of order m−1 of B corresponds to G minus two vertices, hence to at most 6 components. If it is nonzero, each component is square and invertible. Closed ones have at most 7 rows and determinant at most 24^(q/7), the others at most κ^q. So |minor| ≤ κ^(m−1)·(24^(1/7)/κ)^42 ≤ 1.6κ^(m−1), ‖B⁻¹‖ ≤ 1.6mκ^(m−1), and gap(G) ≥ 1.25/(mκ^(m−1)). ∎

**Limit of the method.** It only bounds determinants. An open chain of k Fano planes, each with one incidence removed, has determinant 16^k and closes into a connected B of maximum degree at most 3 with one more row and column (with det B = ±8^k, checked for k = 1 to 4). So bounds on minors alone cannot go below 16^(1/7) = 1.486 > ψ.

## 5. Computer checks

- `enum_unique.cpp`: all 6,288,128 lower triangular 0/1 matrices with unit diagonal and at most two other ones per row for m = 8, and all for m ≤ 7, in exact integers. No violation of |B⁻¹|_{ij} ≤ a_{i−j+1}, and one equality case for each m.
- `enum_general.cpp`: all 0/1 matrices with row and column sums at most 3 for m ≤ 6 (floating point). With one Kekulé structure the smallest gap is that of G_m. With several structures it can be smaller: 0.1929 instead of 0.2619 for 12 atoms. So Theorem A does not extend as it stands to all molecules.
- `check.py`: exact inverse of B* up to m = 30, connectivity, planarity, the constant C and the determinant bound.
- `neighbourhoods_test.py`: the inequality 2 log|det| ≤ Σφ on 4,000 random matrices.
- The `annealing_*.cpp` files are heuristic searches for counterexamples to the conjecture. They found none, which proves nothing. The rates slightly above ψ in `annealing_periodic.txt` (such as 1.465612) are numerical error: recomputed precisely, they equal ψ. In `annealing_fast.txt` and `annealing_two.txt` some graphs beat ‖B⁻¹‖ of G_m by a factor of up to 1.76 (m = 13). A bounded factor is compatible with the conjecture. The lower ratios for m ≥ 20 show that the search weakens.

Run: `g++ -O3 enum_unique.cpp -o eu && ./eu 8`; `g++ -O3 enum_general.cpp -o eg && ./eg 6`; `python3 check.py` (numpy, networkx); `python3 neighbourhoods.py`; `python3 neighbourhoods_test.py`. Comments and outputs are in French.

## 6. Prior work and reservations

- R. L. Graham and N. J. A. Sloane, *Anti-Hadamard matrices* (1984): triangular 0/1 matrices without a limit on the number of ones. The cofactors are bounded by Fibonacci numbers, and the extremal matrix is the Toeplitz matrix 1,1,0,1,0,1,…. Our approach (bound the cofactors, then compare the inverses) is theirs. The lemma in 2(b) and the extremal graph are different.
- C. D. Godsil (1985), not read, known through papers that cite it: the case of trees, and of a subclass that contains G_m.
- Barik, Fallat and Mondal (2026), **full text not read**. By the extracts, without a degree condition the minimum among connected bipartite graphs with a unique perfect matching is reached by a graph whose degrees grow with m. It has a vertex of degree above 3 from m = 6 on, so it does not give the minimum for degree at most 3 from 12 atoms on (0.26185 for G_6, against 0.24354 without the limit). In what we could read we saw no bound on the degree and no Narayana sequence. The full text may contain more.
- On 30 December 2026 we found no earlier version with degree at most 3 in OpenAlex, on the web, or in public GitHub issues and pull requests. This does not show that there is none.
- G_m is a graph model. So thin a tube would be very strained, and simple Hückel theory is crude for it.
