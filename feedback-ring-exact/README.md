# The feedback-ring noise conjecture in the exact model: a reduction, a false lemma, and a candidate lemma

Cyrus White (whiteshade15), 1 January 2027. Research note, not peer reviewed.

Tags: [P] proved here; [C] taken from a source we read; [G] conjectured or formal; [computed] floating-point computation by the scripts below, not a proof.

**Limits, first.** The feedback-ring conjecture stays **open**. Nothing here proves it, not even for three nodes. The note gives:
- a proved reduction,
- a computed counterexample to the most natural lemma,
- a second lemma ("Lemma C") that would settle three-node rings. Lemma C is supported only by computation and by a formal large-copy-number limit;
- a proof, in that limit only (LNA), of the form Lemma C takes there, for three-node rings with equal lifetimes (update of 1 January, about 07:30 UTC).

## 1. Setting and known results

Take a ring X_0 → X_1 → … → X_{n−1} → X_0, indices mod n. Species i gains one molecule at rate f_i(x_{i−1}) ≥ 0, for any function f_i, and loses one at rate x_i/τ_i. Write F_i = Var(X_i)/E(X_i) for the stationary Fano factor and γ_i = 1/τ_i.

**Conjecture** (Yan, Hilfinger, Vinnicombe, Paulsson, PRL 123, 108101, 2019; we have read it only as quoted in [1] and [4]). In a feedback ring, at most one component has F_i < 1. The pairwise form (Yan et al., Eq. (7), as quoted in [4]) is γ_i/F_i + γ_j/F_j ≤ γ_i + γ_j.

**Known** (in the exact model unless marked):
- [1, 2]: Σ_i γ_i(F_i − 1) ≥ 0 for every unit-birth network.
- [2]: rings with monotone f_i and an even number of decreasing links have F_i ≥ 1 for every i ([2, Thm 3], under [2, Assumption 2.1]).
- [4], not peer reviewed: the pairwise form holds for every ring length, but only in the linear-noise approximation (LNA).
- Exact model, rings of length n ≥ 3 not covered by [2] (odd number of decreasing links, or non-monotone f_i): open, as far as we found (search log in the project files).

## 2. Information flows

For a species s and a set U of other species such that f_s depends only on x_U, let p(a,u) be the stationary law of (x_s, x_U), and q_a(u) = p(u | x_s = a). Define the production part of the information flow:

  İ⁺_s(U) = Σ_{a,u} f_s(u) p(a,u) log[ q_{a+1}(u) / q_a(u) ].

This is the contribution of the births of x_s to d/dt I(x_s; x_U). When f_s does not depend only on x_U (as for l_s({t}) in §4), replace f_s(u) by E[f_s | x_s = a, x_U = u].

**Inequality (RKH⁺).** F_s − 1 ≥ τ_s · İ⁺_s(U).

The derivation in [1, Appendix B, Eqs. (20)–(25)] bounds the production part by Cov(f_s, x_s)/(τ_s⟨f_s⟩) = (F_s − 1)/τ_s, and shows that the degradation part is ≤ 0. We use only the production bound. [C: [1, Eqs. (20)–(25)], made rigorous in [2, Thm 1(2), §4.2]. The proof uses only that f_s is a function of x_U and the flux balance of the marginal of x_s, so it holds for every such U, in particular U = {r}; [1] and [2] state it for U = all other species. Checked numerically on every ring below; the truncated model satisfies it only up to the truncation error.]

## 3. Reduction [P, given RKH⁺]

**Lemma C (candidate).** For every link r → s → t of a ring (s regulated by r, t by s):

  İ⁺_s({r}) + İ⁺_t({s}) ≥ 0.

If Lemma C holds, then RKH⁺ for s and for t gives γ_s(F_s − 1) + γ_t(F_t − 1) ≥ 0. So two neighbours cannot both be sub-Poisson. For n = 3 every pair is a pair of neighbours, so Lemma C would prove the conjecture for three-node rings. For n ≥ 4, pairs that are not neighbours would still need an argument.

## 4. The natural lemma is false

The identity l_s({t}) + l_t({s}) = 0 holds exactly, where l is the total (production plus degradation) flow: I(x_s; x_t) changes only when x_s or x_t jumps. Together with RKH for t, it suggests:

**Lemma A.** F_s ≥ 1 + τ_s · l_s({t}), with t the species that s regulates.

Lemma A held in every ring we tried with at most 10 molecules per species. **It is false in general.**

Counterexample: n = 3, f_i(x) = max(0, m_i/τ_i + g_i (x − m_{i−1})), with
- τ = (18.875, 0.131, 1.431)
- g = (0.075, −0.874, 1.868)
- m = (8.34, 4.46, 4.63)

Results:
- F = (0.83693, 1.02187, 1.43927).
- F_0 − 1 − τ_0 l_0({1}) = −0.1062.
- The pair bound itself holds: γ_0(F_0−1) + γ_1(F_1−1) = +0.158.
- Lemma C also holds here: İ⁺_0({2}) + İ⁺_1({0}) = +0.0729.

[computed; state spaces up to 51 × 37 × 53; values stable to 10⁻⁹. An independent reviewer reproduced the numbers with separate code and a Gillespie simulation, F_0 = 0.8382 ± 0.0008.]

We found failures only at moderate copy numbers (means ≈ 4–9); our tests with at most 10 molecules per species missed it.

On this ring Lemma B (§7) also fails in the exact model: l_0({2}) + l_1({0}) = −0.0117 + 0.0030 = −0.0087.

## 5. Evidence for Lemma C [computed]

- 330 link pairs from random negative three-node rings. Lifetimes range from 0.05 to 20 and means up to 8; the draws favour rings whose LNA has a sub-Poisson component. Truncation mass is below 10⁻⁵. Minimum of İ⁺_s + İ⁺_t: +1.2·10⁻⁴, attained in near-Poisson rings (F ≈ 1), so it does not measure how close a violation is (`lemmaC_exact_runs.txt`; the seeds of those runs were not recorded, `lemmaC_exact.py SEED 15` reproduces the kind of run, and the script does not itself enforce the 10⁻⁵ truncation filter).
- The independent reviewer: about 615 adjacent pairs from about 200 random rings with at least one negative link. Minimum +0.0008.
- The reviewer's targeted searches (Nelder–Mead and hill-climbing on the normalised ratio J = (İ⁺_s+İ⁺_t)/(|İ⁺_s|+|İ⁺_t|)): best J = 0.117 (truncated linear rates, weak coupling), 0.21 (arbitrary tabulated f, means ≤ 2), 0.55 (sigmoid rates). No J < 0.
- **Weakest point.** In the LNA form, J gets as low as about 0.05 at the edge of the box τ ∈ [0.05, 20] under extreme time-scale separation, and tends to 0 in degenerate limits. The exact model has been tested there only weakly (7 runs, see below; the LNA's worst points need gains so large that the truncation max(0,·) is active and the LNA no longer applies). This is the kind of regime where Lemma A's failure was first missed.
- Extreme time-scale separation, exact model (`lemmaC_separation.py`, runs in `lemmaC_separation_runs.txt`): one species with τ = 0.05, the others τ up to 20 (ratio up to 400), means 2–8, Nelder–Mead on J. Only 7 runs passed the truncation filter in the time available; best J = +0.58. A weak test, but no violation.
- Four-node rings, exact: 448 adjacent pairs with means ≤ 1, no violation, but no F below 0.99 (a very weak test).

## 6. Large-copy-number limit [formal computation, G]

Let C be the LNA covariance, β_s = C_{sr}/C_{ss} and σ_s² = C_{rr} − C_{sr}²/C_{ss}. Expanding log q_{a+1}/q_a to second order, with f_s linearised, gives

  τ_s İ⁺_s → (1 − 1/F_s) − ½ m_s β_s²/σ_s².

The first term comes from the Lyapunov equation, A_{sr}C_{sr} = γ_s(C_{ss} − m_s). So in this limit Lemma C implies, for adjacent pairs, a **strengthened** form of the pairwise inequality γ_s/F_s + γ_t/F_t ≤ γ_s + γ_t ([4, Eq. (4)] proves a different strengthening, not compared here):
- the pairwise form is proved in the LNA in [4];
- the strengthening is the extra −½ m β²/σ² terms.

Checks:
- The strengthened inequality holds on 708,768 random LNA pairs of three-node rings (`lemmaC_lna.py`), and on 311,228 pairs of four-node rings (reviewer).
- On one ring, exact values are within 4 % (λ = 1) and 2 % (λ = 2) of the limit (`lemmaC_limit.py`); this is not a convergence rate.
- We have no LNA proof of the strengthened form for unequal lifetimes or n ≥ 4 (for general lifetimes the numerator has degree 39 and 9,206 terms; we did not reach a certificate).

**Equal lifetimes [P, LNA form only].** For n = 3 and τ_0 = τ_1 = τ_2, the strengthened inequality T_s + T_t > 0 (T_k = γ_k[(1 − 1/F_k) − ½ m_k β_k²/σ_k²], the right-hand side of the limit above) holds on the whole stable region, for every gain. Proof: `lemmaC_lna_equal_lifetimes.py`. After time scaling γ_i = 1, with normalised gains and WLOG h_0, h_2 > 0, h_1 = −p/(h_0 h_2), stability is 0 < p < 8. The script factors T_0 + T_1 exactly, substitutes p = 8t/(1+t), reads the sign of every factor from its coefficients, and certifies the one mixed factor (288 terms, 2 negative coefficients) by two disjoint AM–GM pairs with exact integers. By rotation this covers every pair. This is a statement about the LNA limit only; it says nothing about the exact model, and unequal lifetimes remain unproved (the general numerator has degree 39 and 9,206 terms). The inequality is strict, but its infimum is 0 (decoupling limit h → 0, p → 0). It proves neither Lemma C in the exact model nor the conjecture; the unstrengthened pairwise form is already proved in the LNA by [4]. An independent reviewer redid every step with separate code (sign reduction, stability, factor signs, the exact AM–GM margins) and checked 800,000 random stable points, recomputing every small value in exact rationals; all positive.

## 7. Also checked [computed]

- No three-node ring with two sub-Poisson components. We tested up to 10 molecules per species, and also near the LNA boundary (means 1–8).
- Closed routes:
  - "conditional flow ≥ 0": it takes negative values;
  - "Lemma B", l_s({r}) + l_{s+1}({s}) ≥ 0: it fails in the LNA limit and in the exact model (§4).

## References
[1] J. Ripsman, B. Kell, A. Hilfinger, arXiv:2512.20887 (2025). Read.
[2] D. F. Anderson, arXiv:2605.15401 (2026). Read: Section 5 and the statements.
[3] D. F. Anderson, arXiv:2607.20823 (2026). Read: discussion.
[4] LUOLINGc325/EDGE-Public, papers/cyclic-feedback-pairwise-noise, v2, 29 Nov 2026. Read; not peer reviewed.
Related: NetRxn/SK_EFT_Hawking issue #929 (30 Dec 2026). It proposes global bounds through marginal laws; it treats neither rings nor pairs.

## Reproduce (numpy, scipy)
- `python3 lemmaA_counterexample.py 40 32 35`: Lemma A counterexample.
- `python3 lemmaC_exact.py SEED 40`: random rings; prints İ⁺_s + İ⁺_t, the pair score, and the RKH⁺ margins.
- `python3 lemmaC_lna.py`: LNA form.
- `python3 lemmaC_limit.py 1` (then 2): comparison with the limit.
- `python3 lemmaC_lna_equal_lifetimes.py`: exact certificate for equal lifetimes (about 10 min).
- `python3 lemmaC_separation.py SEED 2 8 100`: exact search at extreme time-scale separation.
