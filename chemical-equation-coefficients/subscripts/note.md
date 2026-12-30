# How large can the coefficients of a balanced chemical equation be?

Cyrus White (whiteshade15), 30 December 2026. Found and written with the help of an AI system (Claude).

Labels: **[P]** proved here (text plus exact program), **[C]** cited, source read (extent stated), **[S]** known only through an abstract or a secondary account.

## 1. Question and answer

A chemical equation involves species built from k elements. Write the composition of each species as a column of a k-row matrix N with entries in {0, 1, …, m}: m is the largest subscript allowed. Two species may have the same composition (isomers), but no column is zero. The equation is *uniquely balanced* if the solutions of Nx = 0 form a line and no coordinate vanishes on it; its coefficients are then the absolute values of the primitive integer vector on that line. Since N ≥ 0, both signs occur, so there are species on both sides. Let f_k(m) be the largest coefficient that can occur with k elements (or fewer).

Example with C and H, m = 4: 4 CH₄ → C₄ + 16 H has the coefficient 16 = m². It is a formal equation; no claim is made that extremal equations are real reactions.

**Theorem 1 [P].** For every integer m ≥ 2:

| k | f_k(m) | m = 2 | m = 3 | m = 4 |
|--:|:--|--:|--:|--:|
| 1 | m | 2 | 3 | 4 |
| 2 | m² | 4 | 9 | 16 |
| 3 | 2m³ − 2m² + m | 10 | 39 | 100 |
| 4, m ≢ 2 mod 3 | 3m⁴ − 3m³ + 3m² | – | 189 | 624 |
| 4, m ≡ 2 mod 3 | 3m⁴ − 3m³ + 2m² − m | 30 | – | – |
| 5, m even | 5m⁵ − 4m⁴ + 6m³ − 4m² + m | 130 | – | 4420 |
| 5, m odd | 5m⁵ − 4m⁴ + 5m³ − 2m² + m | – | 1011 | – |

For m = 1 the values are 1, 1, 2, 3, 5.

**Theorem 2 [P].** For every fixed k, f_k(m) ≤ D_k m^k, and f_k(m)/m^k → D_k as m → ∞, where D_k is the largest determinant of a k × k matrix with entries 0 and 1 (1, 1, 2, 3, 5, 9, 32, 56, … for k = 1, 2, …; Hadamard's maximal determinant problem).

## 2. Reduction to determinants

Let N be the matrix of a uniquely balanced equation with r + 1 species. Its rank is r ≤ k; keep r independent rows. By Cramer's rule the coefficients are |minors of order r| / g', with g' the gcd of these r + 1 minors. Fix one species, with column v, and let M be the r × r matrix of the others; we may assume det M ≠ 0, as its coefficient is |det M| / g' and is not 0. Let g(M) be the gcd of the minors of order r − 1 of M (g = 1 if r = 1). Expanding along v, every other minor is a multiple of g(M), and so is det M. Hence

(1)  coefficient of v ≤ |det M| / g(M).

Conversely, for any invertible M with entries in [0, m] and any column v, each nonzero coordinate of the kernel of [M | v] gives a species of a uniquely balanced equation with at most k elements (drop the columns with coordinate 0; the relation left is still unique up to scale).

A determinant is affine in each entry, so on a box |det| is maximal at a vertex. Hence |det M| ≤ D_r m^r, and D_r ≤ D_k, which gives the upper bound of Theorem 2.

**Lemma 1.** If m ≥ 2 and g(M) = 1, then after permuting rows and columns the entries (i,i), i < r, of M lie in [1, m−1].
*Proof.* Let p be a prime divisor of m. Some minor of order r − 1 is nonzero mod p, so some product of r − 1 entries in distinct rows and columns is nonzero mod p. Such entries are different from 0 and from m. ∎

Call *vertices* the matrices with entries (i,i), i < k, in {1, m−1} and the others in {0, m}. There are 2^(k²) of them (with repetitions if m = 2).

## 3. Proof of Theorem 1

k = 1 is immediate: the coefficients of (a, b) are a/gcd, b/gcd ≤ m, and (m, 1) gives m. Let U_k(m) be the formula of the table for k = 2, 3, for k = 4 with m ≢ 2 mod 3 and for k = 5 with m even, and F_k(m) the other formula for k = 4, 5.

**Upper bound.** The formulas increase with k for given m, so assume r = k.

*If g(M) ≥ 2*, the coefficient is at most D_k m^k / 2, which is less than or equal to every formula for m ≥ 2 (direct check of the polynomials; for k = 3 the difference is m(m−1)²).

*If g(M) = 1*, by Lemma 1 and affinity |det M| is at most the maximum over the vertices. For each vertex, det is a polynomial in m of degree at most k with integer coefficients. The program `majorant.c` runs over all 2^(k²) vertices and both signs, and checks that the forward differences of orders 0 to k of U_k(m) ∓ det at m = 2 are ≥ 0. By Newton's formula, |det| ≤ U_k(m) for all integers m ≥ 2. This ends the upper bound for k = 2, 3, for k = 4 with m ≢ 2 mod 3 and for k = 5 with m even.

*k = 4, m ≡ 2 mod 3, m ≥ 5; k = 5, m odd, m ≥ 3.* Suppose |det M| > F_k(m), M being as in Lemma 1. As |det| is a convex function of each entry, each entry can be moved by unit steps to one end of its interval without |det| ever decreasing; so M is joined to a vertex V with |det V| > F_k(m) by a path on which |det| > F_k(m). The program lists the vertices that exceed F_k (4 for k = 4, 24 for k = 5, for all m in the range at once, by the same difference criterion) and checks that every matrix obtained from one of them by one unit step inside the box has |det| ≤ F_k(m). So the path has length 0 and M is one of these vertices. But for them g is a multiple of 3 (k = 4) or of 2 (k = 5): the minors are integer polynomials in m, so their class mod 3 (mod 2) depends only on that of m, and the program checks m = 5 (m = 3). This contradicts g(M) = 1.

*k = 4, m = 2.* Here the unit steps may leave the vertices. `region.cpp` explores all matrices joined to a vertex inside {|det| > 29}: 50 matrices, for which |det| / g(M) ≤ 30 = F_4(2). ∎

**Realisation.** `realise.py` gives an explicit [M | v] for each line of the table, checks that det M is ± the formula, and proves that its k + 1 maximal minors, which are integer polynomials in m, have gcd 1 for every m of the class. A common divisor of their values at m divides every pairwise resultant; the program computes the gcd of these resultants, then checks, for each prime p dividing it, that no residue of m allowed by the class makes all the minors divisible by p. It also checks that no minor has an integer root m ≥ 2 in the class. The restriction to the class is needed: the matrix used for k = 4, m ≢ 2 mod 3, has minors of gcd 3 when m ≡ 2 mod 3, and the one for k = 5, m even, has gcd 2 when m is odd. For example, for three elements,

    rows (1, m, m | 0), (m, m−1, 0 | 0), (m, 0, m | 1), minors m(m−1), m², m²−m+1, 2m³−2m²+m.

For m = 1, `cas_m1.py` enumerates k ≤ 4; for k = 5 the bound D_5 = 5 is reached by an example. ∎

## 4. Proof of the limit in Theorem 2

Let k ≥ 2, let B be a 0/1 matrix with det B = D_k, and 0 < ε < 1/2. Put h = ⌊εm⌋. Below, m is large in terms of k and ε, and C denotes constants depending on k and ε only.

**Step 1: k − 1 columns.** We choose columns c_1, …, c_{k−1}, each entry of c_j being in the block of h consecutive integers of [0, m] at the end 0 or m according to b_ij, such that for each j the vectors c_1, …, c_j are *primitive*: they generate a direct summand L_j of Z^k. Suppose c_1, …, c_j chosen, 0 ≤ j ≤ k − 2. The rows of a basis of the lattice L_j^⊥ give a matrix A, with q = k − j ≥ 2 rows, inducing Z^k / L_j ≅ Z^q; the basis can be taken with entries ≤ C m^C (reduced basis). Then c_1, …, c_j, x are primitive if and only if Ax is a primitive vector, for which it suffices that its first two coordinates a·x and b·x are coprime. As A is surjective, a and b are independent modulo every prime. Count the x among the h^k candidates for which a prime p divides both.

- *p ≤ h.* Some 2 × 2 minor of (a, b) is nonzero mod p, so two coordinates of x are determined mod p by the others: the proportion is at most (1/p + 1/h)². The sum over primes p ≤ h is at most Σ 1/p² + o(1) < 0.46 for large m.
- *p > h.* Fix coordinates i ≠ l with Δ = a_i b_l − a_l b_i ≠ 0; |Δ| ≤ C m^C, so at most C primes p > h divide Δ. For each of them the previous argument gives a proportion ≤ 1/h², as residues mod p are then distinct on the block. If p does not divide Δ, then p divides E = b_l (a·x) − a_l (b·x) = Δ x_i + (terms without x_i, x_l). For given coordinates other than x_i and x_l, at most one x_i makes E = 0: proportion ≤ 1/h. If E ≠ 0, then |E| ≤ C m^C has at most C prime factors p > h, and for each of them x_l is determined mod p, as p does not divide both a_l and b_l: proportion ≤ C/h.

The total is < 1 for large m, so a choice exists.

**Step 2: the last column** is c_k = m times the last column of B. The matrix M = (c_1, …, c_k) satisfies |det M| ≥ (D_k − Cε) m^k with C depending only on k, and g(M) = 1 because the minors of order k − 1 of the first k − 1 columns are already coprime.

**Step 3: the column v.** Put n = |det M|. As g(M) = 1, Z^k / MZ^k is cyclic of order n; let φ_i in Z/n be the image of e_i. They generate Z/n. The coefficient of v in the kernel of [M | v] is the order of Σ v_i φ_i, so we want this sum prime to n. Put v_1 = 1 and choose v_2, …, v_k in turn so that, for every prime p dividing n, p divides w_i = v_1φ_1 + … + v_iφ_i only if p divides φ_1, …, φ_i. At step i, if p divides φ_i nothing depends on v_i and the property is inherited; if p does not divide φ_i, one residue of v_i mod p is forbidden. By the Chinese remainder theorem this amounts to finding an integer prime to a divisor of n in an interval, and 2^ω(n) consecutive integers suffice (Kanold's bound for Jacobsthal's function **[S]**). Since n ≤ D_k m^k and ω(n) = O(log n / log log n), this is < m for large m. At the end w_k is prime to n.

So f_k(m) ≥ (D_k − Cε) m^k for large m, with C depending only on k. Let ε → 0. ∎

## 5. What was known

- **Closest to Theorem 2.** A public GitHub issue of 15 October 2026 (the-omega-institute/trureturing, no. 17348) **[C, text of the issue read, not its comments; proof not checked line by line]** gives a proof, produced and checked by AI systems and not independently reviewed as far as we know, that would settle the open question of Girard and Plagne on the signed box [−m, m]^d: the largest length of a minimal zero-sum sequence with support of size d + 1, divided by m^d, tends to a maximal determinant with entries ±1. It uses the same outline as section 4: affinity of the determinant for the upper bound, then a perturbation making the maximal minors coprime, obtained there by a shorter argument (Smith normal form). Our Theorem 2 concerns another box, [0, m], and the largest coefficient instead of the sum. We found it after our proof; its idea is therefore not claimed as new. We did not see the exact values of Theorem 1 there.

- The general bound for small integer solutions is Siegel's lemma. For one more unknown than equations, bounding coefficients by determinants is the standard approach (circuits; see the introduction of arXiv 2611.14140).
- Alon and Vu (1997), anti-Hadamard matrices **[S]**, through arXiv 2611.14140 and 2612.28495: control of the gcd by changing entries of a special Hadamard matrix, for large dimension; 2611.14140 states that an adaptation covers entries in [−R, R] when the dimension is a power of 2.
- Kuhlmann, Oertel and Wengiel, arXiv 2611.14140 **[C, introduction read]**: large primitive relations between vectors of [−R, R]^d for growing d, by random perturbation of Hadamard matrices.
- Girard and Plagne, arXiv 2610.16562 **[C, abstract and introduction read]**: the source of that question. For vectors in [−m, m]^d with d + 1 distinct vectors, they determine the largest *sum* of coefficients of a minimal positive relation, exactly for d = 2 and asymptotically for d = 3. The box, the quantity and the sign condition are different here.
- Plagne and Tringali, arXiv 1405.4363 **[C, abstract, introduction and statements read]**: the largest total length of a minimal zero-sum sequence over [−m, m]^d is of order m^d for fixed d. Girard and Plagne also treat balls and boxes (arXiv 2510.20412) and the interval (arXiv 2601.07950) **[S]**. Changing the sign of the products turns a chemical equation into such a sequence, so the chemical question belongs to this family; those papers measure the total length, not the largest coefficient.
- Prajapati, arXiv 2612.28495 **[C, first pages read]**: denominators for 0/1 matrices.

We found neither the chemical question nor the formulas of Theorem 1 on arXiv, OpenAlex, OEIS (as a statement of this kind), GitHub or by web search on 30 December 2026. Zenodo's own search was repeated in the evening of the same day with field-specific queries, and answered: nothing similar. OpenAlex was searched too. We also searched the purely mathematical form (kernels of integer matrices, circuits, Graver bases, Siegel's lemma, bounded determinants) and found general bounds and orders of magnitude, not these formulas. This is not a proof of novelty. The polynomial 2m³ − 2m² + m is OEIS A059722, without any mention of this problem in the comments we read (at m = 1 it gives 1, whereas f_3(1) = 2).

## 6. Limits

- Weakest point: `majorant.c`, above all for k = 5 (33 million vertices); if it were wrong the upper bounds of Theorem 1 for k = 2 to 5 would fall, not Theorem 2. A separate program (not included here), written by another instance of the AI system and not by a human checker, confirms its conclusions, and an exhaustive search from the definition confirms the table for k = 2 (m ≤ 8), k = 3 (m ≤ 5) and k = 4 (m ≤ 2). For k = 4 (m = 3, 4, 5, 8) and k = 5 (m = 2, 3, 4, 5), random searches of about one minute each reached the stated values and never exceeded them. No human specialist has reviewed the proof.
- The bound is on formal equations. Real molecules satisfy valence rules, which are ignored.
- Open here: exact values for k ≥ 6. The note in `../atoms/` treats the same question with a bound on the total number of atoms per molecule.

## Reproduce

    gcc -O3 -march=native -fopenmp -o majorant majorant.c && for k in 2 3 4 5; do ./majorant $k; done   # majorant.txt
    g++ -O3 -o region region.cpp && ./region 4 2 29                                                     # region.txt
    python3 realise.py      # needs sympy; realise.txt
    python3 cas_m1.py       # cas_m1.txt
    gcc -O3 -o sommets sommets.c && ./sommets 4 2 14     # optional table of small values
