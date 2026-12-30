# Universal limits for the π bond orders of benzenoids

Cyrus White (whiteshade15), 30 December 2026. Not peer reviewed. The proof, the programs and the text were produced with an AI system (Claude). A separate AI reviewer read the proof and re-verified all four certificates with an independent program. No human has checked them yet.

## Result

Hückel model with equal resonance integrals and one π electron per carbon atom. A *benzenoid* is here any finite union of hexagons of the honeycomb lattice, with its vertices and edges. Holes are allowed, and the union need not be connected. Helicenes, whose hexagons overlap in the plane, are not included. A lattice edge that lies in no hexagon of the union is not a bond of it, so the bond between the two rings of biphenyl is not covered. As the graph is bipartite, its adjacency matrix is A = (0 B ; Bᵀ 0).

**Theorem (computer-assisted, exact arithmetic).** For every bond of every benzenoid, whatever its size and whatever the occupation of the nonbonding orbitals (if there are any), the Coulson bond order p satisfies

**0.325 ≤ p ≤ 0.83.**

For comparison, the extreme values that we found are 0.4070 (17 hexagons) and 0.7910 (11 hexagons) among benzenoids without nonbonding orbitals. They come from complete enumeration up to 8 hexagons and a heuristic search up to 22 hexagons. So the true limits lie in [0.325, 0.4071] and [0.7910, 0.83]. We do not know them.

In particular every bond of every benzenoid is bonding (this already follows from Theorem 4 of our note [negative-bond-orders](../negative-bond-orders/note.md)). This fails for general alternant molecules, where bonds in squares can have negative order.

## Proof

**1. A spectral measure.** Let uv be a bond, f = (e_u+e_v)/√2, and μ the spectral measure of A at f. It is carried by [−3, 3], as the maximum degree is at most 3. Let Q be the matrix whose off-diagonal blocks are the bond orders between the two classes. On the levels λ > 0 it is 1, on the levels λ < 0 it is −1, and on ker A it is between −1 and 1. (On ker A the density matrix minus the identity is some W with −1 ≤ W ≤ 1. With D = diag(1, −1) on the two classes, −DWD satisfies the same inequalities, and Q is there (W − DWD)/2.) The diagonal blocks of Q are zero, and u, v are in different classes. So p = ⟨f,Qf⟩ lies between ∫σ₋dμ and ∫σ₊dμ, where σ₋ and σ₊ are the sign function with value −1 and +1 at 0.

**2. Moments are counts of walks.** m_k = ∫λ^k dμ = ⟨f, A^k f⟩. For even k this is half the number of closed walks of length k at u, plus half the number at v. For odd k it is the number of walks of length k from u to v. So m_0, …, m_K depend only on the hexagons near the bond.

**3. Polynomials.** If a polynomial q of degree at most K satisfies q ≤ −1 on [−3,0] and q ≤ 1 on [0,3], then q ≤ σ₋ and p ≥ ∫q dμ = Σ c_k m_k. If q ≥ −1 on [−3,0] and q ≥ 1 on [0,3], then p ≤ Σ c_k m_k.

**4. A finite tree of neighbourhoods.** Put the bond on a fixed edge of the honeycomb lattice. Only the hexagons that contain an edge of a walk counted in step 2 (from u or v back to u or v, length at most K) matter; there are 24 for K = 9 and 30 for K = 11. Decide them one by one, the nearest first: present or absent. At least one of the two hexagons that contain the bond is present. At each node of this binary tree the number of walks is monotone: it lies between L_k (undecided hexagons absent) and U_k (undecided hexagons present). So for a lower bound Σ c_k m_k ≥ Σ c_k L_k [c_k > 0] + Σ c_k U_k [c_k < 0], and similarly for the upper bound. If one polynomial of a fixed list gives the target value at a node, the whole branch is settled.

**5. The certificate.** The polynomials were found by linear programming in floating point, then rounded to integers over 2⁶⁰. `certify.py` checks, with exact arithmetic only, that every polynomial satisfies its two inequalities (Sturm sequences) and that every branch of the tree is settled. The files are:

| file | degree K | polynomials (distinct) | nodes | bound |
|---|---|---|---|---|
| cert-9-low.txt | 9 | 99 (36) | 47,362 | p ≥ 0.30 |
| cert-9-up.txt | 9 | 49 (16) | 1,008 | p ≤ 0.86 |
| cert-11-low.txt | 11 | 236 (175) | 668,878 | p ≥ 0.325 |
| cert-11-up.txt | 11 | 52 (17) | 164,816 | p ≤ 0.83 |

∎

## Limits and prior work

- Larger K gives better bounds, at a growing cost. With moments up to order 11 alone, this method cannot give a lower bound above about 0.328 or an upper bound below about 0.825 (floating-point estimate from single neighbourhoods found by a heuristic search).
- The values 0.4070 and 0.7910 come from floating-point computation, and the search beyond 8 hexagons is heuristic.
- Simple Hückel theory ignores bond-length alternation and strain. A linear relation between bond order and bond length turns the theorem into a range of bond lengths, but such relations are empirical and we do not use one.
- On 30 December 2026 we searched OpenAlex and the web for bounds on bond orders in benzenoids and found none. We do not claim novelty. P. W. Fowler and B. T. Pickup, MATCH 92 (2024) 371–416, give general bounds on bond numbers, and |p| ≤ 1 for bond orders of bipartite graphs; we read only part of it. We could not read "The bond orders of alternant hydrocarbon molecules", Proc. R. Soc. A (1955), doi:10.1098/rspa.1955.0085.

## Files

- `python3 certify.py cert-9-low.txt cert-9-up.txt …` (needs sympy; at most about two minutes per file on four cores).
  The bounds are printed as fractions (13/40 = 0.325, 83/100 = 0.83).
- `python3 extremes.py 8`: complete enumeration up to 8 hexagons; output in `extremes.txt` (needs numpy).
- `python3 climb.py min|max 22 1 SECONDS`: the heuristic search (needs numpy). `climb.txt` holds the best results, with seed 1 and 45 seconds for the minimum. The result depends on the speed of the machine, as the search stops after a given time.
- Comments and outputs are partly in French.
- `search/`: the programs that found the polynomials (C++ and Python with scipy). They are not needed for the proof.
