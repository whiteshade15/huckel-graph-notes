# Almost all alkanes have structural isomers that standard graph spectra cannot tell apart

*Graph spectra here means eigenvalues of the adjacency, Laplacian and distance matrices of the molecular graph, not NMR, infrared or mass spectra.*

Cyrus White (whiteshade15), 30 December 2026. Found and written with the help of an AI system (Claude).

**Low novelty.** The exchange of two branches behind this result, and the conclusion for trees in general, are due to McKay (1977), after Schwenk (1973) for the adjacency matrix alone; see section 6. We read his paper only in a machine-extracted text without the figures. What is added here is the restriction to degree at most 4, the graphs with hydrogens, a count of the twins, the minimal size 16 of the exchanged pair for data 1, and a table.

Status labels: **[P]** proved here (text plus exact script), **[C]** cited, source read, **[S]** source known only through its abstract or a secondary account, **[calc]** computed, not a proof.

## 1. Statement

An *alkane* with n carbons is a tree on n vertices with all degrees ≤ 4 (its carbon skeleton; stereochemistry is ignored). Its *full graph* adds 4 − deg(v) hydrogen leaves at each carbon v. For a graph, A is the adjacency matrix, Deg the diagonal degree matrix, D the distance matrix. Call two alkanes **twins** if they are not isomorphic but share all of the following:

1. det(xI + yDeg + zA), as a polynomial in x, y, z, for the skeletons and for the full graphs. This contains the spectra of A, of the Laplacian Deg − A, of the signless Laplacian Deg + A, of the normalized Laplacian, the degree sequence, and Hosoya's index Z.
2. det(xI + wD) for the skeletons, and det(xI + yDeg + wD) for the full graphs. This contains the distance spectra of both graphs and the spectra of D ± Deg of the full graph.
3. The number of pairs of vertices at each distance, for both graphs (hence the Wiener index).

**Theorem [P].** There are constants ε > 0, c > 0, C such that for all n, the proportion of alkanes with n carbons having at least εn twins, pairwise non-isomorphic, is at least 1 − C e^(−cn). In particular, the proportion of alkanes determined among alkanes by all the data 1–3 together tends to 0.

**Warning on size.** The theorem is asymptotic. Up to 23 carbons twins are very rare (section 5), and the decay rate given by the single exchange used here is at most about 10⁻⁷ per carbon [calc]. The result says nothing against using these descriptors on molecules of ordinary size.

## 2. Two interchangeable alkyl groups

An *alkyl* is a rooted tree in which every vertex has at most 3 children; its root carries one free bond, which is counted in the degree of the root. In SMILES, root first:

    R1 = C(C(CCC(CC)CC)CCC)CC(C)C        R2 = C(CC(CCC(C)C)CCC)C(CC)CC

Both have 16 carbons; with their hydrogens, 49 atoms (C16H33). They are not isomorphic as rooted trees: the root of each has two branches, of 11 and 4 carbons in R1 and of 10 and 5 carbons in R2.

**Lemma 1 (exchange) [P].** Let X be any alkyl with at least one carbon. Joining X by a bond between roots to R1 or to R2 gives two alkanes sharing all the data 1–3.

*Proof.* For an alkyl R with root r let M_R be the matrix of the relevant kind restricted to R (degrees counted with the free bond).

*Data 1.* With P_R = det M_R and Q_R = det of M_R with the row and column of r deleted, expansion along the single joining edge gives det M = P_R P_X − z² Q_R Q_X. The script `certificat.py`, part (I), computes P and Q as exact integer polynomials in x, y (z = −1; the general case follows from homogeneity, and only z² occurs in a tree) and finds P_R1 = P_R2, Q_R1 = Q_R2, for skeletons and for full graphs.

*Data 2.* For u in R and v in X, d(u,v) = a(u) + 1 + b(v), where a, b are distances to the roots. The off-diagonal block is therefore w·V N, where V has the two columns **1** and a, and N depends only on X. By the Schur complement, det M = det(M_R) · det(M_X − w² Nᵀ (Vᵀ M_R⁻¹ V) N), over the field of rational functions. So it is enough that det M_R and the three entries of Vᵀ M_R⁻¹ V agree. By Cramer's rule these entries are −det[M_R p; qᵀ 0]/det M_R for symmetric combinations, (p,q) = (**1**,**1**), (**1**,a), (a,a). Setting w = 1 (homogeneity), the four determinants are polynomials of degree ≤ 16 in x for the skeleton; for the full graph, with s = x + y on hydrogens and t = x + 4y on carbons, of degree ≤ 33 in s and ≤ 16 in t. Part (II) of the script evaluates them exactly on 17 points and on a 34 × 17 grid, which determines them, and finds equality.

*Data 3.* The number of pairs at distance k depends on R only through the pairs inside R and the distribution of a, which agree (part (W)). ∎

**Lemma 2 (minimality) [P, computer search].** No two different alkyls with at most 15 carbons have the same (P, Q) for the skeleton, and at 16 carbons {R1, R2} is the only such pair. So 16 is the least size of a pair of alkyls of equal size interchangeable, in every alkane, for data 1.
*Proof.* `cherche.cpp` enumerates all alkyls (counts 1, 1, 2, 4, 8, 17, 39, …, 124906 at 16) and evaluates P and Q at fixed points modulo 2⁶¹ − 1. Equal polynomials give equal values, so the absence of collisions is conclusive; the single collision at 16 is Lemma 1. Equality of P and Q is also necessary: if P_R1 P_X − z² Q_R1 Q_X = P_R2 P_X − z² Q_R2 Q_X for X = methyl and X = ethyl, then P_R1 = P_R2 and Q_R1 = Q_R2, because P_X/Q_X differs for these two X. Alkyls of different sizes cannot be interchangeable, since P has degree n in x. ∎

## 3. Counting

Let r_n be the number of alkyls with n carbons (r_0 = 1 for hydrogen), R(x) = Σ r_n xⁿ, with radius of convergence ρ. Counting root children as multisets of three (Pólya),

  R(x) = 1 + (x/6)(R(x)³ + 3R(x)R(x²) + 2R(x³)).

Forgetting symmetry, r_n is at most the number of ordered ternary trees, so ρ > 0.

**Growth.** Placing two alkyls and a hydrogen on a new root gives r_{m+n+1} ≥ r_m r_n / 2. Hence s_n = r_{n−1}/2 satisfies s_{m+n} ≥ s_m s_n, and by Fekete's lemma r_n^{1/n} → 1/ρ, with 1/ρ ≥ s_6^{1/6} = 4^{1/6} > 1 (r_5 = 8).

For an alkyl B let N(B) be the number of vertices of B whose descendant subtree is isomorphic to R1 or R2. For 0 < u < 1 put S(x) = Σ_B u^{N(B)} x^{|B|}, with radius ρ_u ≥ ρ. As N is additive over the branches at the root, except that R1 and R2 themselves count once more,

  S(x) = 1 + (x/6)(S(x)³ + 3S(x)A(x) + 2C(x)) − 2(1−u)x¹⁶,

where A(x) = Σ_B u^{2N(B)} x^{2|B|} and C(x) = Σ_B u^{3N(B)} x^{3|B|} converge for |x| < ρ^{1/2}, a disc containing ρ in its interior.

**Lemma 3 [P].** ρ_u > ρ for every u in (0,1).
*Proof.* On (0,ρ), R ≥ xR³/6, so R² ≤ 6/x and R(ρ) is finite. Differentiating the equation of R gives R′(1 − G) = K with G(x) = x(R(x)² + R(x²))/2 and K(x) > 0 on (0,ρ). So G never equals 1 there; it is continuous and tends to 0 at 0, so G < 1 on (0,ρ) and G(ρ) ≤ 1. Now suppose ρ_u = ρ. The coefficients of S are at most those of R, and strictly smaller at x¹⁶, so S(ρ) < R(ρ), and G_u(ρ) := ρ(S(ρ)² + A(ρ))/2 < G(ρ) ≤ 1. Thus the derivative in S of (left side − right side) at (ρ, S(ρ)) is 1 − G_u(ρ) ≠ 0. By the implicit function theorem there is an analytic solution near ρ, unique near that point; S is continuous up to ρ (Abel), so it coincides with this solution to the left of ρ and extends analytically across ρ. Since S has non-negative coefficients, Pringsheim's theorem says ρ is a singular point: contradiction. ∎

A *branch* of an alkane T is one of the two components left by removing an edge, rooted at its end of that edge. Let c(T) be the number of branches of T isomorphic to R1 or R2, and a_n the number of alkanes.

**Lemma 4 [P].** There are ε, c > 0 and C with #{T with n carbons : c(T) < εn} ≤ C e^{−cn} a_n.
*Proof.* For n ≥ 2, remove a leaf carbon of T and root the rest at its neighbour: this gives an alkyl B with n − 1 carbons and N(B) ≤ c(T) (the subtree at each vertex of B, B itself included, is a branch of T). T is recovered from B, so the number of T with c(T) < K is at most the number of B with N(B) < K, which is ≤ u^{−K}[x^{n−1}]S(x). Conversely each alkane comes from at most n alkyls B in this way, so a_n ≥ r_{n−1}/n. Fix u, say 1/2, choose ε with ε log(1/u) < log(ρ_u/ρ), and take K = εn: the quotient is at most n u^{−εn}[x^{n−1}]S / r_{n−1}, which decays exponentially by Lemma 3 and the growth statement. ∎

## 4. Proof of the theorem

Let n > 32 and let T have m = c(T) branches isomorphic to R1 or R2. Two different branches with 16 vertices are disjoint: two branches are nested, disjoint, or cover the whole tree; nesting is impossible for equal sizes, and covering needs n ≤ 32. For 0 ≤ j ≤ m, let T_j be obtained by putting R1 at j of these m places and R2 at the others. Going from T to T_j one place at a time, Lemma 1 applies at each step, since X is arbitrary there and each place keeps the same joining edge, root to root; so all T_j share the data 1–3 with T.

T_j has exactly j branches isomorphic to R1. Indeed a branch of T_j isomorphic to R1 has 16 vertices, so it is one of the m places or is disjoint from all of them; in the latter case it is unchanged from T, so it was a branch of T isomorphic to R1, and was already one of the m places. Hence T_0, …, T_m are pairwise non-isomorphic. One of them has as many R1 as T (it may differ from T); the other m are not isomorphic to T, so T has at least m twins. Lemma 4 gives the theorem for n > 32; enlarge C for smaller n. ∎

## 5. Small alkanes [calc]

Number of alkanes with n carbons that share the stated data with at least one other alkane (`table.cpp`, exhaustive; values compared modulo 2⁶¹ − 1 at random points, so zeros are certain and positive entries are certain up to accidental collisions). Rows n = 9 to 17 were confirmed by a separate program; rows 18 to 23 rest on `table.cpp` alone.

For the last column the program compares data 1 and the distance counts on skeletons only, plus det(xI + wD) for the skeleton and det(xI + yDeg + wD) for the full graph. The two items not compared follow from the skeleton ones. Eliminating the hydrogens by a Schur complement writes data 1 of the full graph in terms of data 1 of the skeleton. The distance counts of the full graph need, at each distance k, the sums of deg(u) + deg(v) and of deg(u)deg(v) over pairs at distance k; in a tree each neighbour of u is one step nearer to or farther from v, so these are linear in the skeleton counts, together with the degree sequence.

| n | isomers | spectrum of A | spectrum of L | data 1, skeleton | data 1–3 |
|--:|--:|--:|--:|--:|--:|
| 9 | 35 | 10 | 0 | 0 | 0 |
| 10 | 75 | 4 | 0 | 0 | 0 |
| 11 | 159 | 44 | 6 | 2 | 0 |
| 12 | 355 | 91 | 6 | 2 | 0 |
| 13 | 802 | 274 | 18 | 2 | 0 |
| 14 | 1858 | 532 | 28 | 8 | 0 |
| 15 | 4347 | 1580 | 48 | 2 | 0 |
| 16 | 10359 | 3278 | 66 | 14 | 0 |
| 17 | 24894 | 9097 | 201 | 30 | 2 |
| 18 | 60523 | 18495 | 210 | 30 | 4 |
| 19 | 148284 | 46262 | 420 | 52 | 10 |
| 20 | 366319 | 96264 | 572 | 108 | 22 |
| 21 | 910726 | 237043 | 940 | 88 | 54 |
| 22 | 2278658 | 497901 | 1359 | 258 | 128 |
| 23 | 5731580 | 1187445 | 2366 | 516 | 314 |

The smallest twins are one pair with 17 carbons (C17H36), obtained from Lemma 1 with X = methyl:

    C(CC(C(CC)CC)C)(CCC(C)C)CCC        C(CCC(CC)CC)(C(CC(C)C)C)CCC

The dominant growth rates are 1/ρ = 2.81546… and, for alkyls avoiding R1 and R2, log(ρ_0/ρ) = 1.012 × 10⁻⁷ per carbon (`constantes.py`).

## 6. What was known

- Schwenk (1973): almost all trees have a cospectral mate for A. **[S]** original not read; known through its restatement in Wang and Yeats, arXiv 1811.12344 **[C]** (Theorem 1.1 and introduction). As restated there, the counting argument is for trees without a degree bound.
- Li and Li, arXiv 1005.1135 (2010) **[C]** (abstract, introduction, Theorem 6 and Corollary 7 read; proofs not checked): in random trees of order n with degrees at most Δ, the number of occurrences of a fixed subtree has mean (μ + o(1))n and variance (σ + o(1))n. Their Corollary 7 states the corresponding "almost all trees" version, for subtrees rather than for exact branches. With a suitable choice of pattern, a result of this type should already give that almost all alkanes contain linearly many of the needed branches. So the counting step of section 3 is of a known kind; it is given in full because it is short and yields an exponential rate.
- McKay, "On the spectral characterisation of trees", Ars Combinatoria 3 (1977), 219–232 **[C]** (read in a machine-extracted text, figures and some formulas missing): Theorem 4.2 gives two fixed rooted trees T1, T2 that can be exchanged in any tree while preserving several characteristic polynomials; Corollary 4.4 deduces that the proportion of trees characterised by those of A, J + A, A + Deg, J + A + Deg or D, taken together or separately, tends to 0. He also reports that the only trees with at most 18 vertices sharing the spectrum of D are those of his Theorem 4.2. Our 17-carbon twins share it, so they are among his pairs, and R1, R2 are very probably his T1, T2 (we could not see his figure). **The exchange and the pair are therefore not claimed as new.** No degree bound is mentioned in the text we read.
- Lin, Tang, Wang and Wang, arXiv 2608.16497 (August 2026) **[C]**: for each r ≥ 3, a pair of trees on 17r − 15 vertices cospectral for A, L, Q, D, Deg + D and Deg − D. Their base trees have 17 vertices and maximum degree 3, and the case r = 4 is a pair of full graphs of C17H36. The distances between their degree-3 vertices, {1,2,3,3,5,6} and {1,2,3,3,4,6}, are those of our 17-carbon pair, and it is the same pair (checked by isomorphism on the edge lists of their appendix).
- Rücker, Rücker and Meringer (2002), doi 10.1021/ci010121y **[S, abstract only]**: limits of discrimination of alkanes by Balaban's index J and distance eigenvalues, up to about 20 carbons.

We found no statement of the theorem for alkanes on arXiv, OpenAlex, GitHub or by web search (30 December 2026). Zenodo's own search, repeated in the evening of the same day, gave nothing similar. This is not a proof of novelty. **What this note adds is modest**: McKay's phenomenon carried over to degree at most 4 (which needs a different count, of a known type), the graphs with hydrogens, the number of twins (at least εn), the minimal size 16 for data 1, and the table. A specialist could regard the main theorem as a corollary of McKay's exchange and of a count such as Li and Li's.

## 7. Limits

- Weakest point: the exact computation of Lemma 1. If it were wrong, everything would fall.
- Deg + D on carbon skeletons (without hydrogens) is *not* covered: R1 and R2 fail the criterion there [calc], and the two C17H36 twins do have different spectra for D + Deg and D − Deg of the skeleton (exact check by the separate program). Nor are matrices mixing A and D, Balaban's J, or three-dimensional descriptors.
- Next step: find interchangeable pairs for these remaining descriptors, or prove there are none.

## Reproduce

    python3 certificat.py                                   # about 10 s, expected output certificat.txt
    g++ -O2 -o cherche cherche.cpp && ./cherche 20           # expected output cherche.txt
    g++ -O2 -o table table.cpp && ./table 23                 # expected output table.txt
    python3 constantes.py                                    # expected output constantes.txt
