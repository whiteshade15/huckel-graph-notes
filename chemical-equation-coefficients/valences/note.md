# Balanced chemical equations with prescribed valences: the largest coefficient

Cyrus White (whiteshade15), 30 December 2026. Found and written with the help of an AI system (Claude).

Labels: **[P]** proved here, **[C]** cited, source read, **[S]** known through a secondary account only, **[N]** computed, not proved in general.

This note continues `../atoms/note.md` (called [A]), where valences are ignored and the largest coefficient with k elements and at most s atoms per species is s(s−1)^(k−1).

## 1. Model and results

Each of k elements has a fixed valence w_i ≥ 1. A *molecule* is a connected multigraph without loops, with at least 2 and at most s atoms, in which every atom of element i has degree w_i. (So: no free atoms, radicals, ions or charges; multiple bonds of any order are allowed, for instance C₂ with a quadruple bond; no geometric constraint.) A *species* is the composition of a molecule. Uniquely balanced equations and their coefficients are defined as in [A]. Let H(s) be the largest coefficient, the valences being given.

**Theorem 1 [P]** (all valences ≥ 2). Let k ≥ 1 and s ≥ 3.

1. If all valences are even, H(s) = s(s−1)^(k−1): the valences cost nothing.
2. If at least one valence is odd, H(s) ≤ s(s−1)^(k−1)/2.
3. If exactly one valence w₀ is odd and k ≥ 2, equality holds in 2 if s is even, or s = 3, or k = 2, or if all the even valences except the largest are at most (s−1)w₀. Without a condition of this kind it can fail, for instance for valences 14, 14, 3 and s = 5 **[N]** (section 6).
4. If all valences are odd and s ≥ 4, then H(s) = s'(s'−1)^(k−1)/2, where s' is the largest even integer ≤ s.

The upper bounds in 1 and 2 do not use that the valences are ≥ 2, so they also hold with hydrogen.

**Theorem 2 [P]** (one element of valence w, and hydrogen, of valence 1).

| elements | largest coefficient | first values |
|:--|:--|:--|
| O, H (w = 2), s ≥ 3 | s | 3, 4, 5, 6 (s = 3, …) |
| N, H (w = 3), s ≥ 4 | m(m+1), m = ⌊s/2⌋ | 6, 6, 12, 12, 20 (s = 4, …) |
| C, H (w = 4), s ≥ 3 | s ⌊(s+1)/3⌋ | 3, 4, 10, 12, 14, 24 (s = 3, …) |

Example for C, H and s = 5: 10 C₂H₂ → 3 C₅ + 5 CH₄. The balance is exact (20 C, 20 H) and all three species satisfy the valence rules; C₅ is a ring of double bonds. Nothing is claimed about stability or about the reaction taking place.

So a monovalent element changes the growth: with two elements the maximum is s(s−1) for O, S but about s²/3 for C, H, s²/4 for N, H, and only s for O, H.

## 2. Which compositions are molecules

**Lemma 1.** Let N ≥ 2 and let d_1, …, d_N ≥ 1 be integers with sum W. A connected loopless multigraph with degrees d_i exists if and only if W is even, 2 max d_i ≤ W, and W ≥ 2(N − 1). (Usually attributed to Senior, 1951 **[S]**.)

*Proof.* Necessity: W is twice the number of edges; the edges at a vertex end at other vertices; a connected graph has at least N − 1 edges. Sufficiency: put the W half-edges in a list, grouped by vertex, and join the j-th to the (j + W/2)-th. No vertex has more than W/2 half-edges, so there is no loop. Among the loopless multigraphs with these degrees take one with the fewest components. If it is not connected, it has at least N − 1 edges and at least 2 components, so some component contains a cycle (possibly a double edge). Take an edge xy of this cycle and an edge zt of another component (it has one, as degrees are ≥ 1), and replace them by xz and yt. Degrees are unchanged, no loop appears, and the two components merge: a contradiction. ∎

If all valences are ≥ 2, the third condition holds automatically.

## 3. Upper bound in Theorem 1

Part 1 follows from [A]. Suppose that at least one valence is odd, and put q = s − 1 ≥ 2. The number of atoms of odd valence in a molecule is even: call this the parity condition.

Take a uniquely balanced equation whose matrix has rank r. If r < k, its coefficients are ≤ s q^(r−1) ≤ s q^(k−2) ≤ s q^(k−1)/2 by [A] (if r = 0 there is no equation; for k = 1 we have r = 1). Let r = k, let v be a species, M the nonsingular matrix of the others and G = Z^k/MZ^k. The coefficient of v is the order of v in G. (If a coordinate of the kernel is 0, that species is dropped; the other coefficients do not change.) Decompose M in blocks C (components of its bipartite graph), of sizes n_C, so that G = ⊕ G_C, and write v = Σ v_C. Let χ_C : G_C → Z/2 count modulo 2 the atoms of odd valence; it is well defined, by the parity condition on the columns, and it is surjective if C contains an element of odd valence (call C *odd*). The parity condition on v is Σ χ_C(v_C) = 0, the sum being over odd blocks.

[A], section 4, shows that each block satisfies (S): s | exp(G_C) and exp(G_C) ≤ B_C := s q^(n_C −1), or (N): exp(G_C) ≤ B_C := q^(n_C). By the *type* of a block we mean the one assigned by the case list of [A]; there, t ≥ 2 always gives type (N).

**Lemma 2.** If C is an odd block and χ_C(v_C) = 0, the order of v_C is at most B_C/2.

*Proof.* Use the notation of [A], section 4: t columns x_i e_{r_i} with one nonzero entry, B the matrix with these columns replaced by unit columns, H the subgroup generated by the e_{r_i}, ℓ = lcm(x_i), |G_C/H| = |det B|.

- t ≤ 1. In [A] the bound B_C is in fact a bound for |det C| = |G_C| (for t = 1, ℓ|det B| = |det C|). As v_C lies in the kernel of χ_C, of order |G_C|/2, its order is ≤ B_C/2.
- t ≥ 2. The type is (N), so B_C = q^n. By [A], |det B| ≤ λ q^(n−t) with λ < 1. The order of v_C is at most ℓ times that of its image in G_C/H.
  - If none of the elements r_i has odd valence, χ_C vanishes on H, so it is defined on G_C/H, and the image of v_C has order ≤ |det B|/2. As ℓ|det B| ≤ B_C (this is how B_C is obtained in [A]), we are done.
  - If some r_i has odd valence, its x_i is even. Suppose first that ℓ ≤ (∏x_i)/2, which holds if two of the x_i are even. If at most one x_i equals s, then ∏x_i ≤ s q^(t−1), so ℓ|det B| ≤ sλ q^(n−1)/2 ≤ q^n/2 (as sλ ≤ q, inequality (iv) of [A]). If at least two equal s, then ℓ ≤ s q^(t−2), so ℓ|det B| ≤ sλ q^(n−2) ≤ q^(n−1) ≤ q^n/2.
  - Otherwise exactly one x_i is even, say x_1; r_1 is then the only element of odd valence among the r_i. Let N₀ be the order of the image of v_C in G_C/H; N₀ ≤ |det B|. Then N₀v_C ∈ H ∩ ker χ_C, so N₀v_C = Σ a_i e_{r_i} with a_1 even. As ℓ/2 is a multiple of x_1/2 and of the other x_i (odd), (ℓ/2)N₀v_C = 0. So the order is ≤ ℓ|det B|/2 ≤ B_C/2. ∎

*End of the proof of part 2.* Let w be the number of blocks of type (S).

- w ≥ 2: the exponents of these blocks are multiples of s, so the lcm of all exponents is ≤ s q^(k−w) ≤ s q^(k−2) ≤ s q^(k−1)/2.
- w ≤ 1: ∏ B_C ≤ s q^(k−1). If some odd block has χ_C(v_C) = 0, its component has order ≤ B_C/2 and the order of v is ≤ ∏B_C/2. Otherwise χ_C(v_C) = 1 for all odd blocks, whose number is even and nonzero, so there are at least two; the orders of these v_C are even, and the lcm of the orders is at most half their product. ∎

*Part 4, upper bound.* All molecules have an even number of atoms, so s may be replaced by s' ≥ 4, and part 2 applies.

## 4. Constructions for Theorem 1

Put q = s − 1. In each case we give the columns of M and the species v; the coefficient of v is its order in Z^k/MZ^k. The condition 2 max ≤ W of Lemma 1 is checked in brackets; parity is clear.

*Part 1.* k = 1: X_{s−1} and X_s give s. For k ≥ 2, name the elements E_1, …, E_{k−1}, L, where L has the largest valence and w(E_1) ≥ … ≥ w(E_{k−1}). M: (E_i)_q E_{i+1} for i ≤ k − 2, (E_{k−1})_q, L_s. v = E_1 L_q. [q ≥ 2 copies of the element of larger valence in each case.] The group is Z/q^(k−1) ⊕ Z/s; e_1 generates the first factor, and q is prime to s. So v has order s q^(k−1).

*Part 3, s even.* Same M, with L the element O of odd valence. v = (E_1)_2 O_2. [Two copies of each.] As q is odd, 2e_1 has order q^(k−1); 2e_O has order s/2. The order of v is s q^(k−1)/2.

*Part 3, s = 3.* Part 1 applied to the k − 1 even elements gives 3·2^(k−2) = s q^(k−1)/2.

*Part 3, s ≥ 5 odd.* Let L be the element of largest even valence, and E_1, …, E_{k−2} the other even elements, in decreasing order of valence. M: O_q E_1, (E_i)_q E_{i+1} for i ≤ k − 3, (E_{k−2})_q, L_s; for k = 2, M: O_q, L_s. v = O_2 L_2. [For O_q E_1: q ≥ 2 copies of O, and w(E_1) ≤ q w₀ by hypothesis; for k = 2 there is no such species.] q is even, so parity holds. The group is Z/q^(k−1) ⊕ Z/s, with e_O a generator of the first factor and e_L of the second. As q is even and s odd, 2e_O has order q^(k−1)/2 and 2e_L has order s; these are coprime, so v has order s q^(k−1)/2.

*Part 4.* Replace s by s', and q by s' − 1, which is odd. Valences in decreasing order; M: (E_i)_q E_{i+1} for i < k, (E_k)_{s'}. v = (E_1)_2, of order s' q^(k−1)/2. ∎

## 5. Proof of Theorem 2

A species X_a H_b satisfies b ≡ wa mod 2 and b ≤ (w − 2)a + 2 (third condition of Lemma 1), and a + b ≤ s.

*Upper bounds.* If the matrix has rank 2, the coefficient of a species is |det| / g', where det is the determinant of two others and g' the gcd of the three determinants. If it has rank 1, all species are multiples c·u of one vector u, and the coefficients are of the form c/gcd.

- C, H. b = 2h, with h ≤ a + 1 and a + 2h ≤ s, so 3h ≤ s + 1 and h ≤ h₀ := ⌊(s+1)/3⌋; and a ≤ s. All determinants are even, and |ab' − a'b|/2 = |ah' − a'h| ≤ max(ah', a'h) ≤ s h₀. In rank 1 the coefficients are ≤ s ≤ s h₀.
- O, H. b = 2h with h ≤ 1: the same computation gives s.
- N, H. a + b is even, so s may be replaced by 2m; b ≤ a + 2 gives b ≤ m + 1; a ≤ 2m. All determinants are even, and |ab' − a'b|/2 ≤ m(m+1). In rank 1: if u has at least 2 atoms, c ≤ m; if u has one atom, all c are even; so the coefficients are ≤ m.

*Values reached.* O_{s−1}, O_s give s. For C, H and s = 3, 4: C_{s−1}, C_s give s. For s ≥ 5 (so h₀ ≥ 2), take C_s, C_aH_{2h₀} and v as follows. The three half-determinants are s h₀, s h', a h' − a' h₀ with v = C_{a'}H_{2h'}. As h' = 1 it is enough that a − a'h₀ be prime to s.

| s | a | v | a − a'h₀ |
|:--|:--|:--|:--|
| 3h₀ + 1 | h₀ | H₂ | h₀, prime to 3h₀ + 1 |
| 3h₀, h₀ ≢ 1 mod 3 | h₀ − 1 | H₂ | h₀ − 1: a common divisor with 3h₀ divides 3, and 3 ∤ h₀ − 1 |
| 3h₀, h₀ ≡ 1 mod 3 | h₀ − 1 | C₂H₂ | −(h₀ + 1): a common divisor with 3h₀ divides 3, and 3 ∤ h₀ + 1 |
| 3h₀ − 1 | h₀ − 1 | C_{s−3}H₂ | three times this number is ≡ 1 mod s (use 3h₀ ≡ 1) |

They are molecules: a ≥ 2, or a = 1 and h₀ = 2 (CH₄).

For N, H, s ≥ 4: take N_{2m}, N_{m−1}H_{m+1} and v = H₂ if m is even, v = N₃H if m is odd. The half-determinants are m(m+1), then 2m, m − 1 (m even) or m, −(m + 2) (m odd): gcd 1. They are molecules (NH₃ for m = 2). ∎

## 6. What is left open

- At least two odd and at least one even valence (all ≥ 2): only the bound of part 2 is proved. In the cases computed it is not reached for s ≥ 4, and sometimes reached for s = 3 (6 for valences 2, 3, 3). For three elements, two odd and one even, the maximum was s(s−1)(s−2)/2 in every case computed with s ≥ 4 **[N]**.
- Part 3 for odd s when its condition fails: for valences 14, 14, 3 and s = 5 the maximum is 30, not 40 **[N]**. For k = 4 the condition is not necessary (valences 3, 10, 14, 80 and s = 5 reach 160 **[N]**).
- All valences odd with s = 3, and hydrogen with an element of valence ≥ 5.
- Three or more elements including hydrogen. Values computed for (C, O, H), 3 ≤ s ≤ 10: 6, 12, 40, 60, 84, 168, 216, 270 **[N]**.

## 7. State of the art, checks, limits

- The bound of [A] and its sources (arXiv 2611.14140, 2402.17290) are the starting point; for fixed s, the order of magnitude without valences follows from the first. The question with valences was searched on 30 December 2026: five web searches (Senior's conditions, stoichiometric coefficients, hydrocarbons), OpenAlex (nine queries, in chemical and mathematical form: degree sequences of multigraphs, Hilbert bases, integer matrices with a parity constraint), the OpenAlex index of Zenodo (three queries), Zenodo's own search (repeated in the evening of the same day; no result) and GitHub issues (six queries). Nothing similar was found. The closest paper by its title, arXiv 2608.04635 **[C: abstract read]**, asks whether a given reaction network can be realised by known molecules (NP-complete); it does not bound coefficients. This is not a proof of novelty.
- `valences.cpp`: exhaustive search from the definition, for the valences and s listed in `valences.txt`.
- `verifie.py`: Lemma 1 against a direct search of graphs (N ≤ 5, degrees ≤ 5); all constructions of section 4 for k ≤ 5, s ≤ 10 and many valences; Theorem 2 from the definition for s ≤ 24, and its families for s ≤ 400.
- `relecture/`: programs written separately during the adversarial review, by another instance of the AI system. They confirmed Theorem 1 from the definition for k ≤ 4 (k = 3: all triples from 14 valences up to 101, s ≤ 8; k = 4: s ≤ 4, and a few cases with s = 5), Theorem 2 for s ≤ 45, and Lemma 2 on several million matrices. No human specialist has reviewed the proof.
- Weakest point: Lemma 2, which depends on the details of [A].
- The model is formal: it ignores charges, radicals, variable valence, strain and stability.

## Reproduce

    python3 verifie.py                                  # verifie.txt
    g++ -O3 -fopenmp -o valences valences.cpp
    ./valences 5 4 1        # s = 5, valences 4 and 1; valences.txt lists all the runs (the example printed may vary)
