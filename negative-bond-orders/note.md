# Can a π bond be antibonding in the ground state of its own molecule?

Cyrus White (whiteshade15), 30 December 2026. Not peer reviewed. The proofs, the programs and the text were produced with an AI system (Claude). A separate AI reviewer checked Theorems 1 and 2 and Proposition 3 and found the proofs of Theorems 4 and 5. A second AI reviewer then checked all of them. No human has checked the proofs yet.

Labels: **[proved]** means proved below. **[computed]** means an exhaustive floating-point computation. **[search]** means a heuristic search, which only gives examples.

## Question

We use the Hückel model with equal resonance integrals. G is a simple connected graph with adjacency matrix A and one π electron per atom. The Coulson bond order of an edge uv is p_uv = Σ (occupation) ψ_u ψ_v. If it is negative for two bonded atoms, the π electrons push these atoms apart. Can this happen in the ground state, how small can the molecule be, and how negative can p_uv get?

We treat alternant molecules: G is bipartite and A = (0 B ; Bᵀ 0). Write B = Σ σ_i u_i v_iᵀ (singular value decomposition). The bond orders between the two classes form the matrix P₀ = Σ_{σ_i>0} u_i v_iᵀ, the polar factor of B. If there are nonbonding orbitals, P₀ describes equal occupation of them. Any other occupation gives P₀ + K, where K maps ker B to ker Bᵀ, vanishes on (ker B)^⊥ and has norm at most 1. All these occupations have the same Hückel energy. Δ is the maximum degree and d_u the degree of u.

## 1. A lower bound [proved]

**Theorem 1.** For every edge uv of an alternant molecule with maximum degree Δ ≥ 2, and every occupation of the nonbonding orbitals, p_uv ≥ −1 + 2/Δ. Equality forces G = K_{Δ,Δ}, and occurs there for K = −(I − J/Δ). With P₀ the inequality is always strict.

*Proof.* Let P = P₀ + K and S = (BBᵀ)^{1/2}. Then ‖P‖ ≤ 1 and BPᵀ = S, because BKᵀ = 0. The entry (u,u) gives Σ_{s adjacent to u} p_us = S_uu =: N, the bond number of u. The eigenvalues of S lie in [0, Δ], so S² ≤ ΔS and N ≥ (S²)_uu/Δ = d/Δ with d = d_u. Put x = −p_uv and suppose x ≥ 0. Row u of P has norm at most 1, so by Cauchy–Schwarz on the other d − 1 neighbours

d/Δ + x ≤ N + x = Σ_{s≠v} p_us ≤ √((d−1)(1−x²)).

So h(x) = (d/Δ + x)² − (d−1)(1−x²) ≤ 0. The function h increases on x ≥ 0. With a = d − 1 and b = Δ − 1, we get Δ²·h(1−2/Δ) = (a+b)² − 4ab = (a−b)² ≥ 0. Hence x ≤ 1 − 2/Δ.

Equality needs d = Δ and N = (S²)_uu/Δ. Then the spectral measure of S² at u is supported on {0, Δ²}, so (S⁴)_uu = Δ²·Δ = Δ³. But (S⁴)_uu = Σ_w c_w², where c_w is the number of common neighbours of u and w, with c_w ≤ Δ and Σ_w c_w ≤ Δ². So each c_w is 0 or Δ, and Δ vertices have exactly the neighbours of u. Hence G = K_{Δ,Δ}. There, P₀ = J/Δ has positive entries, so the inequality is strict for P₀. ∎

The same proof works for every graph with P = sign(A), that is, with all levels λ > 0 filled and all levels λ < 0 empty. The number of electrons is then not always n.

## 2. The bound is sharp for large degree [proved]

**Theorem 2.** For Δ ≥ 3, let M_Δ be K_{Δ,Δ} minus Δ − 1 pairwise disjoint edges, and let uv be the edge that would complete them to a perfect matching. Then M_Δ is connected, has 2Δ atoms and no nonbonding orbital, and

p_uv = −(Δ−3)/√((Δ−1)²+4) = −1 + 2/Δ + O(1/Δ²).

*Proof.* B = J − diag(0,1,…,1) is symmetric, so P₀ = sign(B). Put k = Δ − 1. On vectors that vanish at u and have sum zero, B = −1. On the orthogonal plane, with basis e_u and the unit constant vector on the other k indices, B acts as M = (1 √k ; √k k−1), with trace k and determinant −1. Its eigenvalues have opposite signs and differ by √(k²+4). So sign(M) = (2M − k)/√(k²+4), with (u,u) entry (2−k)/√(k²+4). No eigenvalue is 0. Both u and v are adjacent to the whole opposite class, so M_Δ is connected. ∎

So the order of a bond between bonded atoms can come as close to −1 as we like, and never reaches it.

## 3. When a bond is surely bonding

**Proposition 3 [proved, standard tool].** Let G be bipartite. If every cycle through e has length ≡ 2 (mod 4), then p_e > 0 for every occupation.

*Proof.* Give e a weight w > 0. The characteristic polynomial is Σ (−1)^k b_k(w) X^{n−2k} with b_k ≥ 0. By the Sachs formula, b_k(w) = b_k(G−e) + w² b_{k−1}(G−u−v) + 2w Σ_C (−1)^{ℓ/2+1} b_{k−ℓ/2}(G−C), where C runs over the cycles through e and ℓ is the length of C. Under the hypothesis all terms are ≥ 0, so each b_k is nondecreasing in w, and b_1 has derivative 2w > 0. By Coulson's integral formula, the energy E(w) = Σ|λ_i| satisfies E(w₂) − E(w₁) = (1/π)∫ ln(Σ b_k(w₂)x^{2k} / Σ b_k(w₁)x^{2k}) dx/x² over the real line, and its derivative is positive. The rank of A is constant near w = 1, because each b_k(w) is α + βw + γw² with α, β, γ ≥ 0, which vanishes at w = 1 only if it vanishes identically. So E is differentiable at w = 1. For every occupation 2p_e is a subgradient of the convex function E there, so E′(1) = 2p_e and p_e > 0. ∎

So a bond of order ≤ 0 always lies in a cycle whose length is a multiple of 4. All bonds of trees and of catacondensed benzenoids are bonding.

**Energy [proved].** As E is convex and 2p_e is a subgradient at w = 1, E(G−e) ≥ E(G) − 2p_e. If p_e < 0, deleting the bond raises the graph energy E = Σ|λ_i|, that is, it stabilises the π system (β < 0). That deletion of an edge can raise the graph energy is known, for example for K_{n,n} (Day and So 2007; Cioabă, cited by Wang and So 2015).

## 4. At most three neighbours per atom

**Theorem 4 [proved]: no square, no antibonding bond.** Let G be bipartite with maximum degree at most 3, and let uv be an edge such that neither u nor v lies in a 4-cycle. Then p_uv > 0.0166 for every occupation, and p_uv ≥ 1/√5 − 2/5 ≈ 0.047 if u and v both have degree 3.

*Proof.* If d_u or d_v is 1, then p_uv = N ≥ 1/3. Otherwise let f = (e_u+e_v)/√2 and let μ be the spectral measure of A at f, with moments m_i. Let Q be the matrix with off-diagonal blocks P and Pᵀ. It equals sign(A) off ker A and is at least −1 on ker A. So p_uv = ⟨f,Qf⟩ ≥ ∫σ dμ, where σ = 1 for λ > 0 and σ = −1 for λ ≤ 0. The moments are m₀ = 1, m₁ = 1, m₂ = (d_u+d_v)/2 and m₃ = (A³)_uv = d_u + d_v − 1 (no 4-cycle contains uv). Also m₄ ≤ ½[(d_u²+2d_u) + (d_v²+2d_v)], because (A⁴)_uu = d_u² + Σ_{w≠u} c_w², where c_w ≤ 1 (u is in no 4-cycle) and Σ_{w≠u} c_w ≤ 2d_u, and likewise at v. For s > 0 put

g(λ) = λ(λ+s)²(3s/2 − λ) = −λ⁴ − (s/2)λ³ + 2s²λ² + (3/2)s³λ.

For λ ≤ 0, g ≤ 0. For λ > 0 its maximum is g(s) = 2s⁴: on (0, 3s/2) the logarithmic derivative 1/λ + 2/(λ+s) − 1/(3s/2−λ) decreases and vanishes at s. So g/s⁴ − 1 ≤ σ everywhere, and

p_uv ≥ [2s²m₂ + (3/2)s³ − (s/2)m₃ − m₄]/s⁴ − 1.  (1)

With s = √5 this gives 1/√5 − 2/5 for degrees (3,3), more than 0.0319 for (2,3) and more than 0.0166 for (2,2). ∎

So in an alternant molecule with at most three neighbours per atom, an antibonding bond always has an end in a square. The constants are not best possible.

**Theorem 5 [proved].** Let G be bipartite with maximum degree at most 3 and no nonbonding orbital. Squares are allowed. Then every edge uv satisfies p_uv ≥ 1/√7 − 4/7 ≈ −0.1935.

*Proof.* B is invertible, so no two vertices have the same neighbours. First let d_u = d_v = 3. Then c_w ≤ 2 for w ≠ u, and Σ_{w≠u} c_w ≤ 6, so (A⁴)_uu ≤ 9 + 12 = 21. The same holds at v, so m₄ ≤ 21. Each neighbour w ≠ u of v has at most one common neighbour with u other than v, so uv lies in at most two 4-cycles and m₃ ≤ 7. Formula (1) with s = √7 and m₂ = 3 gives the bound. Now let one end, say u, have degree 2. Then Σ_{w≠u} c_w ≤ 4 and c_w ≤ 2, so (S⁴)_uu ≤ 12. By Hölder, (S²)_uu ≤ N^{2/3}((S⁴)_uu)^{1/3}, so N ≥ √(2/3). With N + x ≤ √(1−x²) this gives x < 0.17. If one end has degree 1, p_uv > 0. ∎

**Smallest molecules** (`enumeration.py`, all connected bipartite graphs with maximum degree at most 3 and 2 to 13 atoms).

- With equal occupation P₀, the only one if there is no nonbonding orbital [computed]: no negative bond up to 9 atoms. Exactly one molecule with 10 atoms has one, p = −0.012737 (graph6 `I?BD?pW[?`, planar; two squares and one 8-cycle pass through the bond). Then one with 11 atoms (−0.0206), nine with 12 (eight with at most one nonbonding orbital, down to −0.0222, and one with two, −0.0273), and seven with 13 (−0.0222). The sign for 10 atoms is certified in exact arithmetic [proved] (`verify.py`).
- With another occupation of the nonbonding orbitals, five atoms are enough: K_{2,3} gives 1/√6 − 1/√3 ≈ −0.169, and K_{3,3} reaches −1/3 [proved].
- With P₀ and no limit on the degree [computed]: seven atoms (−0.0607, one atom with four neighbours).

**Extreme value.** The best example found has 32 atoms, with p = −0.06908 [search] (its edges are listed in `verify.py`). So for molecules without nonbonding orbitals the infimum lies between −0.1935 and −0.06908. We do not know it.

**Benzenoids [computed].** For all 8,469 benzenoids with at most nine hexagons (holes allowed) and occupation P₀, every bond order is above 0.408.

## Limits and prior work

The model is simple Hückel theory with fixed equal resonance integrals. The molecules here are strained models rich in squares, not synthetic targets, and a real bond of this kind would lengthen.

On 30 December 2026 we searched OpenAlex, the web and public GitHub issues, pull requests and code, and found neither Theorems 1, 2, 4 and 5 nor the smallest examples. We do not claim novelty. In particular **we could not read** I. Gutman and J.-Y. Shao, *The energy change of weighted graphs*, Linear Algebra Appl. 435 (2011) 2425–2431, which may contain Proposition 3 and related results. We read only part of P. W. Fowler and B. T. Pickup, MATCH 92 (2024) 371–416 (bounds on bond numbers; no lower bound on a single bond order in the part we read).

- J. Day, W. So, *Singular value inequality and graph energy change*, Electron. J. Linear Algebra 16 (2007) 291–299 (read by automatic extraction).
- W.-H. Wang, W. So, *Graph energy change due to any single edge deletion*, Electron. J. Linear Algebra 29 (2015) 59–73.

## Files

`python3 verify.py` checks Theorems 1 and 2 numerically, the examples, the exact certificate for 10 atoms, and Theorems 4 and 5 on small graphs, if `geng` is found (numpy, networkx, mpmath, sympy, nauty's geng; a few seconds). Exhaustive runs: `enumeration.py -cqb 2 13`, `-cqb 2 9 8`, `-cqbf 8 17`, and `benzenoids.py 9`; outputs are in the `.txt` files. The `annealing*.py` files (with F2.py) are the heuristic searches. Comments in the programs are in French.
