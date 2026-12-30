# Regular nut graphs with prescribed bipartite edge frustration

Cyrus White (whiteshade15), 30 December 2026. Not peer reviewed. The proof, the programs and the text were produced with an AI system (Claude). Separate AI reviewers read the proof, and exact programs checked the graphs for finitely many pairs (d, k), listed in nut.txt. No human has checked the proof yet.

This note gives a proof of Conjecture 45 of

> N. Bašić, P. W. Fowler, *Bipartite edge frustration of nut graphs: proofs and constructions*, arXiv:2610.15679v1 (11 October 2026).

## Result

Graphs are finite and simple. A nut graph has at least two vertices, and its adjacency matrix has a one-dimensional kernel spanned by a vector without zero entries. The bipartite edge frustration φ(G) is the least number of edges whose removal makes G bipartite.

**Theorem.** Let d ≥ 3. A d-regular nut graph G with φ(G) = k exists in each of these cases:

- k ≥ 2 even;
- k ≥ d odd, if d is odd;
- k ≥ d/2 odd, if d ≡ 2 (mod 4).

By Corollary 2 and Proposition 7 of the paper, no other k occurs, and |V(G)| ≡ k (mod 2) when d ≡ 2 (mod 4). So Conjecture 45 holds. The paper proves it for 3 ≤ d ≤ 8, so the cases not covered there are d ≥ 9; our construction does not use those cases.

**Idea.** We take a very small graph with weighted edges and loops, the *core*, and replace each edge by a regular bipartite *gadget* that acts on the kernel like an edge of that weight. The frustration is then the number of loops of the core. `nut.py` builds the graphs and checks them exactly.

## 1. Gadgets

Put q = d − 1. A gadget is a connected bipartite graph H with two vertices a, b in opposite classes, where a and b have degree d − 1 and all other vertices degree d. We insert it between vertices u and v by adding the edges ua and bv. If u = v, we call it a loop at u; it adds 2 to the degree of u.

Let N be the matrix of H, with rows indexed by the class of a and columns by the class of b. Assume that N is invertible and that the solutions y of Ny = e_a and z of Nᵀz = e_b have no zero entry. Put c = y_b = z_a = (N⁻¹)_{ba}. If x is a kernel vector of the whole graph, the equations at the vertices of H give x = −x_u·y on the class of b and x = −x_v·z on the class of a. So v receives −c·x_u from b, and u receives −c·x_v from a. Hence H acts as an edge uv of **weight** w = −c, or, for a loop, as a diagonal entry 2w. If x_u and x_v are nonzero, then x has no zero in H.

**Consequence.** Let Γ be a connected multigraph (the core) with weighted edges and loops and symmetric weight matrix W, in which every vertex has degree d, loops counting twice. Here W_{uv} is the sum of the weights of the edges uv, and W_{uu} is twice the sum of the weights of the loops at u. Replace each edge and loop by a gadget of the same weight. An edge of weight 1 between two distinct vertices may also be kept as it is, at most once per pair. The result is a simple connected d-regular graph, restriction to the core is an isomorphism from its kernel to ker W, and it is a nut graph if ker W is spanned by a vector without zero entries.

**Composite gadgets.** A gadget may itself be built from a few main vertices joined by bundles of parallel gadgets (or a real edge). Let S be the matrix of the total weights of the bundles, with rows for the main vertices in the class of a and columns for those in the class of b. Eliminating the inner gadgets, whose matrices are invertible, leaves the Schur complement S. So N is invertible if and only if S is, and the parts of y and z on the main vertices are S⁻¹e_a and S⁻ᵀe_b. As above, y and z have no zero inside the inner gadgets if they have none on the main vertices. So we only need that column a and row b of S⁻¹ have no zero, and the weight is −(S⁻¹)_{ba}.

We use four gadgets. The first three exist for all d ≥ 3.

- **G₋, weight −1/q.** Take K_{d+1,d+1} minus a perfect matching and remove one more edge ab. Before the last removal the matrix is J − I of order d + 1. Its inverse J/d − I has no zero entry, and its entry (b, a) is 1/d. By the Sherman–Morrison formula, y and z are a column and a row of this inverse divided by 1 − 1/d, and c = (1/d)/(1 − 1/d) = 1/q.
- **G₊, weight 1.** Two main vertices a, b joined by q copies of G₋: S = q(−1/q) = −1 and −1/S = 1.
- **G₀, weight −q.** Two main vertices a, b joined by a real edge and q − 1 copies of G₋: S = 1 − (q − 1)/q = 1/q and −1/S = −q.
- **G\*, weight −(d/2 − 1), for d ≡ 2 (mod 4), d ≥ 6.** Main vertices a, a′ in one class and b, b′ in the other. With m = (d − 6)/4, the bundles are:

| bundle | G₊ | G₋ | G₀ | size | total weight |
|---|---|---|---|---|---|
| a–b | 3 | 0 | 0 | 3 | 3 |
| a–b′ | d − 5 | 0 | 1 | d − 4 | d − 5 − q = −4 |
| a′–b | d − 4 − m | m | 0 | d − 4 | C = (3q − 5)(q − 1)/(4q) |
| a′–b′ | 2 | 1 | 1 | 4 | D = 2 − 1/q − q = −(q − 1)²/q |

The degrees inside H are d − 1 at a and b, and d at a′ and b′. As m = (q − 5)/4, we have C = q − 3 − m − m/q = (3q² − 8q + 5)/(4q), as stated. Then det S = 3D + 4C = −2(q − 1)/q ≠ 0, so (S⁻¹)_{ba} = D/det S = (q − 1)/2 = d/2 − 1. The other entries needed are C/det S and 4/det S up to sign, and they are nonzero.

## 2. Frustration and kernel

**Lemma 1.** If the core without its loops is bipartite, then φ(G) is the number of loops of the core.

*Proof.* Take a proper 2-colouring of the core without loops and extend it so that a gets the colour opposite to u and the colouring is proper inside each gadget. A gadget between vertices of opposite colours gets no monochromatic edge, and a loop gets exactly one. So φ(G) is at most the number of loops. A loop gadget at u contains a path from a to b, of odd length, which together with ua and bu forms an odd cycle. These cycles, one for each loop, have no common edge, so φ(G) is at least the number of loops. ∎

**Lemma 2.** Suppose that the core without loops, with parallel edges merged, is a tree, that each bundle has nonzero total weight, and that at each vertex the weights of the edge ends sum to 0 (loops count twice). Then ker W is spanned by the all-ones vector.

*Proof.* The last condition gives W = −L, where L is the weighted Laplacian of the tree. The weights have different signs, so we do not argue by positivity. Write L = MᵀΔM, where M is the oriented edge–vertex incidence matrix and Δ the diagonal matrix of the bundle weights. For a tree the rows of M are independent, so Mᵀ is injective; Δ is invertible; so ker L = ker M, the constant vectors. ∎

Call a vertex *normal* if one of its d edge ends has weight −q and the other q have weight 1. The sum there is 0.

**Extension (d ≥ 5).** Take a core as in Lemma 2 with all degrees d and a loop of weight 1 at a vertex u. Choose r with 1 ≤ r ≤ d − 2 and r ≡ d (mod 2). Remove that loop and add two vertices p, p′ with

- two edges of weight 1 between u and p;
- one edge of weight −q and r − 1 edges of weight 1 between p and p′;
- (d − 2 − r)/2 loops of weight 1 at p and (d − r)/2 at p′.

The sum at u is unchanged, p and p′ are normal of degree d, and the new bundles have weights 2 and r − d ≠ 0. So Lemma 2 still applies. The number of loops grows by d − 2 − r. For r = d − 4, allowed as d ≥ 5, this is 2. As p′ has a loop of weight 1, the step can be repeated. The choice r = d − 2 adds no loop, so there are infinitely many graphs for each admissible pair (d, k) with d ≥ 5.

## 3. Cores

All loops are listed. Lemma 1 applies to every core and Lemma 2 to cores 1 to 4. Core 5 contains a cycle, so its kernel is computed directly.

1. **k = 2, all d ≥ 3.** Two vertices joined by one edge of weight −q and d − 3 edges of weight 1, with one loop of weight 1 at each. Both are normal and the bundle has weight −2. For d ≥ 5 the extension gives all even k ≥ 2.
2. **k = d, d ≥ 5 odd.** A star with centre s and leaves f₁, f₂, f₃. One edge of weight 1 joins s to f₁, and one joins s to f₂; one edge of weight −q and d − 3 edges of weight 1 join s to f₃. There are (d − 1)/2 loops of weight −1/q at each of f₁ and f₂, and one loop of weight 1 at f₃. The sums are 1 + 1 − 2 = 0 at s and 1 − (d − 1)/q = 0 at f₁ and f₂, and f₃ is normal. There are d loops. The extension at f₃ gives all odd k ≥ d.
3. **k = d/2, d ≡ 2 (mod 4), d ≥ 6.** One vertex with d/2 − 1 loops of weight 1 and one loop G\* of weight −(d/2 − 1). The sum is 0, the degree is d, and there are d/2 loops. There is a loop of weight 1, so the extension applies and gives all odd k ≥ d/2.
4. **d = 3, all k ≥ 2.** Here q = 2 and the weights are 1, −1/2, −2. Take a tree with weighted edges in which each inner vertex has degree 3, no loop, and edges of weights 1, 1, −2. A leaf on an edge of weight −2 gets a loop of weight 1; a leaf on an edge of weight 1 gets a loop of weight −1/2. All sums are 0, all degrees are 3, and k is the number of leaves. Start from a single edge of weight −2, with k = 2. Turning a leaf into an inner vertex with two new leaves raises k by 1; the new edges have weights 1, 1 if the leaf was on an edge of weight −2, and 1, −2 if it was on an edge of weight 1.
5. **d = 4, k ≥ 4 even.** Here q = 3. Take a cycle of length k with weights alternately 1 and −3, and a loop of weight 1 at each vertex. The sums are 1 − 3 + 2 = 0, the degrees are 4, and there are k loops. The cycle is even, so Lemma 1 applies. If Wx = 0, then w(x_i − x_{i+1}) has the same value f for all edges of the cycle, where w is the weight of the edge. Summing x_i − x_{i+1} around the cycle gives f(k/2)(1 − 1/3) = 0. So f = 0 and x is constant.

Cores 1 and 5 settle d = 4, core 4 settles d = 3, and cores 1 to 3 with the extension settle d ≥ 5. ∎

## Remarks

- Run `python3 nut.py d k [d k …]` to build and check graphs.
- The graphs are large: `nut.py` gives 240 vertices for d = 5, k = 2. We say nothing about the smallest order.
- Prior work: on 30 December 2026 we searched OpenAlex, the web and public GitHub issues, pull requests and code. We found no earlier proof of Conjecture 45. We do not claim priority: a proof that we missed may exist. The public repository Sachalmsk/regular-nut-graph-thresholds (28 December 2026), of which we saw only search extracts, treats another question on regular nut graphs (orbit thresholds). Conjecture 46 of the same paper is claimed, with a Lean proof, in the public repository lefttosolve2/open-math-agents; we have not checked it.
