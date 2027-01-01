# Cyclic feeding at siphon faces: Conjecture 3.7 of arXiv 2611.21420 settled, with its exit clause restated

Cyrus White (whiteshade15), 1 January 2027.

The search, proofs, programs and text were produced with an AI system (Claude) and checked by separate AI reviewers and by programs. No human has checked the proofs yet.

**Limits, read first.**
- This is a research note. It has not been peer reviewed, and no human has checked the proofs yet.
- **Restated exit hypothesis.** Everything below proves Conjecture 3.7 with its exit clause read as "τ_ex < T and **s_C(τ_ex) > 0 for at least one C ∈ E**". The literal clause ("for every C ∈ E*") is vacuous when E* = ∅, which cyclic feeding allows. Result A shows that the literal clause is then false. Its counterexample has a zero exit rate, which the paper excludes "for simplicity", and it is not transversal in the sense of the paper's Definition 3.4. Result A says the exit hypothesis must be restated; it is not evidence against the content of the conjecture.
- With that reading, the conjecture is proved in all cases, in four steps:
  - Result B, §3: networks without hyperedge feeds.
  - Result C, §4.1–4.4: cycles through hyperedges whose species start below level 0.
  - Theorem D, §4.5: the start at level 0, the paper's model case, and entries of size e^{−M/ε} with M → ∞.
- Two separate AI referees reviewed the whole chain. They found no error, and their gaps are fixed below. The comparison inequality (★) and the a priori bounds are re-derived in full in §3.3 from the paper's setting. So is the internal comparability used by the lower bounds (§3.4).
- The error order O(ε log 1/ε) of the paper's §8 is not addressed.
- Tags: [P] proved here; [C] quoted from the source after reading it; [N] numerical check only.

## 1. The question

Beldiman and Halanay, *Siphon faces in slow–fast mass-action networks*, arXiv:2611.21420v1 (16 Nov 2026), study a siphon Σ of fast species whose invariant face loses transverse stability along the slow flow. We use their notation throughout [C]:
- siphon matrix Λ(u);
- components: the strongly connected components of the fast edges;
- feeds, with weights y_r^Σ;
- levels ψ_C, entry values a_C;
- tropical recursion (3);
- exit time τ_ex, exiting set E, self-exiting set E*.

**Theorem 3.5** [C] treats the case where the feeding relation is acyclic. Under (S1), (S2) and s(0) < 0, with entry values ε log(ℓ_C·z_C(0)) → a_C and max a_C = 0, it states:
- ε log(ℓ_C(u)·z_C) → ψ_C uniformly on [θ, τ_ex − η];
- "If moreover τ_ex < T and s_C(τ_ex) > 0 for every C ∈ E\*, … then τ_ε → τ_ex and u(τ_ε) → u_0(τ_ex)."

**Conjecture 3.7 (Cyclic feeding)** [C]: "Theorem 3.5 holds without the acyclicity assumption, with ψ the least solution of (3)." The authors call it the main open problem of the paper (§1 and §8).

With acyclic feeding, E* is never empty. With cyclic feeding it can be. The clause "s_C(τ_ex) > 0 for every C ∈ E\*" then holds vacuously, so the literal conjecture asserts exit convergence with no condition on the exit.

## 2. Result A [P]: the exit clause of the literal conjecture is false

**Network T.**
- Siphon Σ = {X1, X2}; one slow species U; T = 5.
- Fast reactions, rate constants in brackets: X1+U → 2X1+U [4], X1+2U → 2U [1], X1 → 0 [2], X1 → X2 [1], X2 → 0 [10].
- Slow reactions: 0 → U [1], X2 → X1+X2 [1].

**The hypotheses hold.**
- (S1): every reaction that produces X1 or X2 has X1 or X2 among its reactants.
- (S2): no fast reaction changes U.
- On the face, u' = 1 and u(0) = 0, so u_0(τ) = τ.
- The siphon matrix is Λ(u) = [[g(u), 0], [1, −10]], with g(u) = 4u − u² − 3 = −(u−1)(u−3).
- s(0) = max(−3, −10) < 0.
- Components {X1} and {X2}.
- Feeds: X1 → X2 is a fast edge, a feed of {X2}. X2 → X1+X2 is a slow edge, a feed of {X1}. So feeding is **cyclic**.

**The exact equations** [P]. The network is linear in z, so these hold exactly, not as approximations:

  ε z1' = g(τ) z1 + ε z2,   ε z2' = z1 − 10 z2.

**Least solution of (3)** [P]. Write Ψ(τ) = ∫_0^τ g = −(τ/3)(τ−3)².
- Every solution has ψ1 ≥ a1 + Ψ = Ψ.
- Hence ψ2(τ) ≥ sup_{σ≤τ} [Ψ(σ) − 10(τ−σ)] = Ψ(τ). The supremum sits at σ = τ because Ψ' = g ≥ −8 > −10 on [0, 5].
- (Ψ, Ψ) satisfies (3): the slow feed offers ψ2(σ) + Ψ(σ, τ) = Ψ(τ).
- So ψ1 = ψ2 = Ψ is the least solution.

It follows that:
- τ_ex = 3 < T, because Ψ < 0 on (0, 3) and Ψ(3) = 0;
- E = {X1, X2}, because both levels vanish at τ = 3;
- each exiting component is fed from the other, so **E\* = ∅**, and the hypothesis on E* holds vacuously.

**Entry.** Take z(0) = (ερ, 0). Then a1 = lim ε log(ερ) = 0 and a2 = −∞, so max a_C = 0 as the theorem requires.

**No exit** [P]. Put α = ε and V = z1 + α z2. Then

  ε V' = (g + α) z1 + (ε − 10α) z2 = (g + α) z1 − 9α z2 ≤ (g + α) V.

The inequality holds because g + α ≥ −9 on [0, 5], so −9α z2 ≤ (g + α) α z2. Therefore:
- V(τ) ≤ ερ e^{Ψ(τ)/ε + τ} ≤ ερ e^5, so z1 ≤ ερ e^5;
- from ε z2' = z1 − 10 z2 and z2(0) = 0, we get z2 ≤ sup z1 / 10;
- so |z(τ)|₁ ≤ 1.1 e^5 ερ < ρ on [0, 5] once ε < 1/(1.1 e^5).

The trajectory never reaches |z|₁ = ρ on [τ_0, T]: τ_ε does not exist, so it cannot tend to τ_ex = 3. The level statement (convergence to ψ) is not contradicted; only the exit clause fails.

Here u_in = 0 lies on the boundary of the orthant, while the paper states the sign pattern of Λ for u > 0. This does not matter, because u enters only the diagonal of Λ. Shifting the time origin to u_in = 0.1 changes nothing in the argument.

**Numerical check** [N]. Script [src/tangence.py](src/tangence.py), output [src/tangence_sortie.txt](src/tangence_sortie.txt). With entry ερ there is no exit for ε = 0.05 … 0.005. With entry (ρ, 0), of the same logarithmic size 0, the trajectory exits at τ_ε = 2.858, 2.911, 2.937, 2.955 → 3. The referee's independent code reproduced these values. It also found that entry (0.6ρ, 0), an entry of order one, gives no exit for any ε tested. The limiting prefactor is about e^{0.40}, so a trajectory exits only if its entry is at least about 0.67ρ. So when the exiting rate vanishes, whether the trajectory exits at all depends on prefactors invisible on the logarithmic scale.

**Why.** At τ_ex = 3 the rate max(s1, s2) = g(3) = 0 vanishes. More than that, Ψ ≤ 0 on all of [0, T], with a double zero at 3, so max ψ never becomes positive: even on the logarithmic scale the prediction is "touch 0, then decay". For acyclic feeding, the condition on E* forbids this. For cyclic feeding it forbids nothing. The paper itself says that "zero rates at the exit are excluded for simplicity" (after Definition 3.4) [C]. The literal conjecture does not exclude them.

**Corrected hypothesis** (used in Result B): τ_ex < T and **s_C(τ_ex) > 0 for at least one C ∈ E**.
- It is implied by transversality in the sense of Definition 3.4. Under (L), Definition 3.4 transversality even forces E* ≠ ∅: if every C ∈ E had s_C(τ_ex) < 0, every near-optimal path into E would have negative value at τ_ex.
- When E* ≠ ∅ it is weaker than the paper's condition.
- It is not sharp. The proof works unchanged with "Ψ_C(τ_ex, τ_ex + h) > 0 for all small h > 0, for some C ∈ E".

## 3. Result B [P]: the conjecture holds for linear feeding

**Hypothesis (L).** No feed of any component is a hyperedge. Equivalently, every reaction with at least two siphon molecules among its reactants that produces a species of a component C has a siphon reactant in C. All feeds are then edges of the siphon graph, fast or slow.

**Theorem B.** Assume (S1), (S2), (O), s(0) < 0, hypothesis (L), and entry values as in Theorem 3.5. The feeding relation may be cyclic. Let ψ be the least solution of (3). Then:
1. ε log(ℓ_C(u(τ))·z_C(τ)) → ψ_C(τ) uniformly on [θ, τ_ex − η], for every η > 0 and 0 < θ < τ_ex − η. It holds on [0, τ_ex − η] if a_C ≥ F_C(ψ(0)) for every C.
2. If τ_ex < T and s_C(τ_ex) > 0 for some C ∈ E, then τ_ε → τ_ex and u(τ_ε) → u_0(τ_ex), for every fixed ρ ≤ ρ_0.

### 3.1 The least solution is a path value, and it is Lipschitz

Under (L), F_C(ψ) = max over feeds D → C of ψ_D. Define the **path value**

  P_C(τ) = sup { a_{D_0} + Σ_{i=0}^{k} Ψ_{D_i}(σ_i, σ_{i+1}) },

with the supremum over:
- feed paths D_0 → D_1 → … → D_k = C, of any length k ≥ 0, repetitions allowed;
- times 0 = σ_0 ≤ σ_1 ≤ … ≤ σ_{k+1} = τ.

*P is the least solution* [P]:
- Splitting a path at its last switch gives P_C = max{a_C + Ψ_C(0, τ), sup_σ [max_{D→C} P_D(σ) + Ψ_C(σ, τ)]}. So P solves (3).
- If ψ solves (3), induction on the path length k shows that every path value is ≤ ψ_C(τ): the case k = 0 is the entry term, and the step is the feed term of (3). So P ≤ ψ.

*Lipschitz* [P]. Let K ≥ max |s_C| on [0, T].
- Extending a path by staying in C gives P_C(τ+h) ≥ P_C(τ) − Kh.
- Conversely, take a path ending in C at τ+h, and let D be its component at time τ. D reaches C by a feed path, so P_C(τ) ≥ P_D(τ) by switching at the same instant. The path gains at most Kh after τ. So P_C(τ+h) ≤ P_C(τ) + Kh.
- Components that cannot be reached from one with a_D > −∞ have P = −∞ throughout.

*Corollary.* P_C ≥ P_D whenever D reaches C, so all components in one strongly connected class of the feeding relation have equal ψ. This is the claim of the paper that "the least solution grows at the largest of the rates on the cycle", made precise for linear feeding.

### 3.2 Potentials: every feeding cycle contains a slow edge

**Lemma 1** [P]. Under (L), every cycle of the feeding relation contains a slow edge.

*Proof.* Suppose C_1 → C_2 → … → C_1 were a cycle of fast edges. Inside each component the species are strongly connected by fast edges. Joining the edges of the cycle through these internal paths puts all the species of C_1, …, C_r in one strongly connected set of fast edges. That contradicts their being distinct components. ∎

**Lemma 2** [P]. Let N be the number of components and 0 < m < 1/N. There are reals π_C such that:
- π_C − π_D ≥ m for every fast feed D → C;
- π_C − π_D ≥ m − 1 for every slow feed D → C.

*Proof.* Give each fast feed the weight m and each slow feed the weight m − 1. By Lemma 1, a cycle with f fast and s ≥ 1 slow edges has total weight (f+s)m − s ≤ Nm − 1 < 0. With no positive cycle, the longest-path potential π_C = max over paths ending at C of the path weight (the empty path counts as 0) is finite. It satisfies the inequalities. ∎

### 3.3 Upper bound [P]

Write Z_C = ℓ_C(u)·z_C and φ_C = ε log Z_C.

**The comparison inequality (★)** [P]. It is re-derived here from the setting of the source, without using the proof of Theorem 3.5. Its hypotheses are (S1), (S2), ε ≤ ε_0, and |z|₁ ≤ 1 with u in a compact neighbourhood 𝒦 of the orbit u_0([0, T]).

**Standing assumption (O).** The coefficients of the fast edges of Λ stay positive along u_0([0, T]); for instance u_0(τ) > 0 componentwise. Then 𝒦 can be taken with the same property.
- The source states the sign pattern of Λ(u) for u > 0 and uses (O) tacitly in its proofs of Theorems 3.1 and 3.5.
- (O) gives irreducibility of each Λ_CC(u) on 𝒦 and a lower bound a_0 > 0 for the fast-edge rates there.
- In Result A, u_in = 0, but the components are single species and the only off-diagonal coefficient is the constant rate of X1 → X2, so (O) holds there too.

The bootstrap below guarantees |z|₁ ≤ 1 and u ∈ 𝒦.

*Setting* [C, §2 of the source]. εx' = N_0 v(x) + ε N_1 v(x), with mass-action rates v; z = x_Σ, and u the other species. By (S1), every term of the rows i ∈ Σ has a siphon species among its reactants. By (S2), u' = f(u, z, ε) with f smooth. Λ(u) collects the fast reactions with exactly one siphon molecule among their reactants. Its diagonal block Λ_CC(u) is irreducible, with Perron root s_C(u) and left Perron vector ℓ_C(u), normalised so that ℓ_C·1 = 1. By (O), Λ_CC(u) is irreducible on 𝒦, so the root s_C(u) is simple, so ℓ_C and s_C are smooth, and ℓ_C ≥ c·1 for some c > 0.

*Derivation.* Fix a component C. Then

  εZ_C' = ℓ_C·(εz_C') + ε (Dℓ_C(u) u')·z_C,

and εz_i' = Σ_r n_{ri} κ_r(u) z^{y_r} for i ∈ C, where n_{ri} is the net change of X_i in reaction r. κ_r carries the u-monomial, and a factor ε when r is slow. Since z ≥ 0 and ℓ_C ≥ c·1, we have z_j ≤ Z_C/c for j ∈ C. Sort the reactions r with n_{r,C} ≠ 0 by their siphon reactants:
1. *Fast, exactly one siphon molecule, lying in C.* These terms are exactly Λ_CC(u) z_C, and ℓ_C Λ_CC(u) z_C = s_C(u) Z_C.
2. *Slow, exactly one siphon molecule, lying in C.* Each term is at most εK z_j ≤ (εK/c) Z_C in absolute value.
3. *At least two siphon molecules, at least one X_j in C.* Write the term as κ_r z^{y_r − e_j} · z_j. Its absolute value is at most K|z|₁ z_j ≤ (K/c)|z|₁ Z_C, since |z|₁ ≤ 1. Its sign does not matter.
4. *Siphon reactants, none in C.* Such a reaction consumes no species of C, so n_{r,C} ≥ 0, and it produces a species of C: it is a **feed** of C in the sense of the source. Its contribution is κ_r (ℓ_C·n_{r,C}) z^{y_r^Σ} ≥ 0, with coefficient ≤ K (fast) or ≤ Kε (slow). Moreover z^{y_r^Σ} ≤ Π_j (Z_{c(j)}/c)^{y_j}: this is Z_D/c for a linear feed from D, and a product for a hyperedge.
5. *No siphon reactant.* There is no such term, by (S1).

The last term of the derivative is at most ε K |u'| |z_C| ≤ (εK/c) Z_C, with |u'| ≤ K by (S2). Finally, |s_C(u) − s_C(u_0(τ))| ≤ K|u − u_0| by smoothness. So, for all τ while the hypotheses hold,

  ε Z_C' ≤ (s_C(u_0(τ)) + e(τ)) Z_C + Σ_{feeds r of C} Kκ_r Π_j (Z_{c(j)}/c)^{y_j},   (★)

with e(τ) = K(ε + |z(τ)|₁ + |u(τ) − u_0(τ)|), κ_r ≤ K for fast feeds and κ_r ≤ Kε for slow feeds. K is a constant of the network and of 𝒦.
- Under (L), all feeds are linear and the sum is Σ_{feeds D→C} (Kκ_r/c) Z_D.
- In §4 and §4.5 the hyperedge terms are kept.
- Nothing in this derivation uses acyclicity.

It agrees with the equation the source writes for Z_C in the proof of its Theorem 3.5 [C], with an inequality in place of the factor (1 + O(|z|₁)). The source's derivation is a short sketch ("As in the proof of Theorem 3.1"), and the one above fills in the five cases.

The right side of (★) is nondecreasing in each Z_D, D ≠ C (quasi-monotone); under (L) it is linear. So the comparison principle for cooperative differential inequalities applies: if W ≥ 0 satisfies ε W' ≥ (right side of (★) with W in place of Z) and W(0) > Z(0), then Z ≤ W.

*Proof of the comparison, first-touching time.* Suppose Z_C(τ*) = W_C(τ*) at a first time τ*, with Z ≤ W on [0, τ*]. Then at τ*, ε(Z_C − W_C)' ≤ (right side of (★) at Z) − (right side at W) − (slack) W_C < 0. The off-diagonal terms are monotone, and the slack 2δ − O(ε) − O(ε^m) is positive (see below). That contradicts Z_C − W_C reaching 0 from below. Dini derivatives suffice here.

**A priori smallness of z.**
- On [0, τ_1] [P]. Let ϖ = 1^T(−Λ(u_in))^{−1}. It is positive, because Λ(u_in) is a Hurwitz Metzler matrix (s(0) < 0), and it satisfies ϖΛ(u_in) = −1^T [C, §3.3 of the source].
  - By (S1), εz' = M(u, z, ε) z with M(u, 0, 0) = Λ(u). The entries of M are polynomial, so |M − Λ(u_in)| ≤ K(|u − u_in| + |z|₁ + ε) entrywise.
  - Hence ε(ϖ·z)' ≤ −|z|₁ + K'(|u − u_in| + |z|₁ + ε)|z|₁.
  - For τ ≤ τ_1 we have |u − u_in| ≤ Kτ_1. With τ_1, ρ_0 and ε small, this is ≤ −|z|₁/2 ≤ −(ϖ·z)/(2 max ϖ), as long as |z|₁ ≤ 2Kρ.
  - So ϖ·z decays like e^{−cτ/ε}, which gives |z(τ)|₁ ≤ Cρ e^{−cτ/ε} and ∫_0^{τ_1} |z|₁ ≤ Cρε.
- On [τ_1, τ_ex − η]: max_C ψ_C ≤ −c_1 < 0, because ψ < 0 on (0, τ_ex) and ψ is continuous.
- The bound Z ≤ W below then gives |z|₁ ≤ e^{−c_1/(2ε)} there.
- Bootstrap. Let J be the set of τ ≤ τ_ex − η such that, on [0, τ], ∫_0^τ |z|₁ ≤ Mρε, |z|₁ ≤ 2Kρ and |u − u_0| ≤ Mε. Here K ≥ max ϖ/min ϖ. The Gronwall estimate below needs only ∫|z|₁ ≤ Mρε, so it runs inside J and keeps u in 𝒦. J is closed and contains [0, τ_1]. On J, the comparison gives ∫|z|₁ ≤ Cρε + e^{−c_1/(3ε)} and |z|₁ ≤ Kρ, which for M = 2C and small ε improves both constants. So J is open in [0, τ_ex − η], hence equal to it.
- So ∫_0^{τ_ex−η} |z|₁ = O(ρε). Since u' = f(u, z, ε) and u_0' = f(u_0, 0, 0), we get |(u − u_0)'| ≤ L_f|u − u_0| + K(|z|₁ + ε). By Gronwall, |u − u_0| = O(ε); in particular u stays in 𝒦, and ∫ e(τ) dτ = O(ε).

**Supersolution.** Fix β > 0 and δ > 0 with β + 2δT < c_1/4. Put L = log(1/ε) and

  v_C(τ) = ψ_C(τ) + β + 2δτ + K∫_0^τ |z(σ)|₁ dσ,   w_C = v_C + εLπ_C,   W_C = e^{w_C/ε} = e^{v_C/ε} ε^{−π_C}.

The added integral is the same for every C and is O(ρε) by the a priori bound, so it does not change the limit.

Check the differential inequality, with Dini derivatives:
- w_C' = v_C' ≥ s_C + 2δ + K|z|₁, because ψ_C − Ψ_C(0, ·) is nondecreasing for every solution of (3). Here ψ is Lipschitz (§3.1), so it is differentiable almost everywhere and absolutely continuous.
- For a feed D → C, pointwise ψ_C(τ) ≥ F_C(ψ(τ)) ≥ ψ_D(τ) (take σ = τ in (3)). Since v_D − v_C = ψ_D − ψ_C, the relative feed term satisfies (Kκ_r/c) W_D/W_C ≤ (Kκ_r/c) ε^{π_C − π_D}.
- By Lemma 2 this is ≤ (K²/c) ε^m for fast feeds, and ≤ (K²/c) ε · ε^{m−1} = (K²/c) ε^m for slow feeds.
- So ε W_C' − (right side of (★)) ≥ W_C (2δ + K|z|₁ − e(τ) − N_r(K²/c) ε^m) ≥ 0 for small ε (N_r is the largest number of feed reactions into one component), since e(τ) − K|z|₁ = K(ε + |u − u_0|) = O(ε).
- Entries a_C = −∞: replace every such a_C by −M, run the argument (all levels are then finite), and let M → ∞. The least solution depends monotonically and continuously on these entries through the path formula of §3.1.

At τ = 0, w_C(0) ≥ a_C + β − εL max|π| > φ_C(0) for small ε, by the uniform entry assumption (this is trivial if a_C = −∞).

Therefore φ_C ≤ ψ_C + β + 2δT + εL max|π| + O(ρε) on [0, τ_ex − η]. Since β and δ are arbitrary, **φ_C ≤ ψ_C + o(1) uniformly on [0, τ_ex − η]**.

### 3.4 Lower bound [P]

Fix one path D_0 → … → D_k = C with its times σ_i. Along it, the lower half of the proof of Theorem 3.5 applies word for word, by induction on i. The path, unrolled, is acyclic. It uses:
- R_C ≥ c κ_r z_j and z_j(τ) ≥ c_2 Z_{D}(τ − ε) (internal comparability, valid without acyclicity);
  - *Proof of internal comparability* [P], following the source [C, proof of Theorem 3.5]. Write the equations of the species of D as εz_D' = A_D(τ) z_D + q_D(τ):
    - q_D ≥ 0 collects the production terms whose siphon reactants all lie outside D.
    - A_D collects every other term. A consumption term of X_i is written −(κz^{y−e_i}) z_i, and a production term with a reactant X_j ∈ D is written (κz^{y−e_j}) z_j.
    - So A_D is Metzler. On {|z|₁ ≤ Kρ} its entries are bounded by K_1, and (A_D)_{ij} ≥ a_0 > 0 on the fast edges X_j → X_i inside D.
    - Then A_D ≥ a_0 B_D − K_1 I entrywise, where B_D is the irreducible adjacency matrix of the fast edges of D. By comparison for linear cooperative systems, the propagator over a fast time 1 satisfies Φ_D(τ, τ − ε) ≥ e^{−K_1} e^{a_0 B_D} ≥ c_2·11^T.
    - Since q_D ≥ 0, z_D(τ) ≥ Φ_D z_D(τ − ε) ≥ c_2 (1·z_D(τ − ε)) 1 ≥ c_2 Z_D(τ − ε) 1, because ℓ_D·1 = 1.
    - Nothing here uses acyclicity or the absence of hyperedges.
- ε Z' ≥ (s_C − e) Z with ∫ e = O(ε);
- Laplace's principle, where a slow feed's extra factor ε costs only ε log ε → 0.

This gives φ_C(τ) ≥ (value of the path at τ) − o(1), uniformly for τ in [θ, τ_ex − η] ∩ [σ_k, ·].

The induction runs over path steps, not over components as in the paper. The differences are:
- components may repeat along the path;
- segments may have zero length;
- switches may happen near time 0.

Each switch at a time σ_i is replaced by a switch at a nearby time where the feeder's lower bound already holds. This costs ω(δ') + o(1), with ω a modulus of continuity of the path value. A first switch σ_1 < θ' is moved to θ', which is why the bound holds on [θ, ·] rather than [0, ·].

Uniformity over all paths:
- For a grid τ_j with spacing β/(2K), pick finitely many paths whose values at τ_j exceed P_C(τ_j) − β/2.
- Between grid points, P_C is K-Lipschitz (§3.1) and φ_C(τ + h) ≥ φ_C(τ) − Kh − o(1).

Hence **φ_C ≥ ψ_C − 3β/2 − o(1) on [θ, τ_ex − η]**, for every β.

On [0, τ_ex − η] the same holds when a_C ≥ F_C(ψ(0)) for all C. Then P_C(τ) = max(a_C + Ψ_C(0, τ), values of paths that switch after time 0), and the first term needs no switch.

Together with §3.3, this proves part 1.

### 3.5 Exit [P]

- *No early exit.* By the upper bound, φ_C ≤ −c_1/2 on [τ_0, τ_ex − η], so τ_ε ≥ τ_ex − η.
- *Exit by τ_ex + h.* Take C ∈ E with s_C(τ_ex) = 2s_0 > 0, and small h > 0 with s_C ≥ s_0 on [τ_ex − η, τ_ex + h]. Then ψ_C(τ_ex + h) ≥ Ψ_C(τ_ex, τ_ex + h) ≥ s_0 h.
- At τ_ex − η the lower bound of §3.4 gives φ_C(τ_ex − η) ≥ ψ_C(τ_ex − η) − o(1) ≥ −Kη − o(1), since ψ_C(τ_ex) = 0 and ψ_C is K-Lipschitz.
- From then on, use C's own block, as the paper does. While τ ≤ τ_ε we have |z|₁ ≤ ρ, and |u − u_0| ≤ C(ε + ρ(η + h)). So the feed term R_C ≥ 0 can be dropped, and ε Z_C' ≥ (s_C − K'(ρ + ε + η + h)) Z_C ≥ (s_0/2) Z_C on [τ_ex − η, τ_ex + h], once K'(ρ_0 + η + h) < s_0/4 and ε is small.
- Choose η < s_0 h/(4K). Then φ_C(τ_ex + h) ≥ −Kη + (s_0/2)(h + η) − o(1) ≥ s_0 h/4 − o(1) > ε log ρ for small ε. So τ_ε ≤ τ_ex + h.
- As η and h are arbitrary, τ_ε → τ_ex.
- u(τ_ε) → u_0(τ_ex) follows by Gronwall, since ∫_0^{τ_ε} |z|₁ ≤ O(ρε) + ρ(η + h).

This proves part 2. ∎

**Numerical check** [N]. Script [src/boucle_lente.py](src/boucle_lente.py), output [src/boucle_lente_sortie.txt](src/boucle_lente_sortie.txt).
- Network: s_1 = u − 3, s_2 = −1, a fast edge X1 → X2 and a slow edge X2 → X1.
- The least solution gives τ_ex = 3 + √5 = 5.2361.
- Simulated τ_ε for ε = 0.05 … 0.0025: 5.149, 5.197, 5.215, 5.225, 5.230. The errors fall between O(ε) and O(ε log 1/ε): err/ε rises from 1.75 to 2.4.
- Without the slow edge the feeding is acyclic, the exit is at 6, and the simulation gives 5.996 … 5.9998.
- The referee's independent simulations agree on two more cyclic networks:
  - a 3-cycle with two fast edges and one slow edge: predicted 5.364, simulated 5.354 → 5.360;
  - two slow edges with E* = ∅ and s_2(τ_ex) > 0: predicted 2.537, simulated 2.722 → 2.570.

## 4. Result C [P]: hyperedge cycles, when the cycle starts below level 0

**Setting.** Drop hypothesis (L). Call a feeding cycle *hyperedge cycle* if one of its feeds is a hyperedge (a feed with |y_r^Σ| ≥ 2). Let H be the set of components that lie on a hyperedge cycle or contain a siphon reactant of a hyperedge lying on such a cycle. Write Y = max_r |y_r^Σ| and N for the number of components.

**Hypothesis (H0).** ψ_C(0) < 0 for every C ∈ H. For instance, all components of H have entry values a_C < 0 and are not fed at level 0 at τ = 0.

**Hypothesis (H1).** z_C(0) = 0 for every component C with ψ_C ≡ −∞. Such components form a siphon: a feed into one of them has a siphon reactant in another, since otherwise its offering would be finite. So z stays 0 there, and they can be discarded. All other components have ψ_C finite on [0, T]. (H1) avoids an entry that is positive but of size e^{−M/ε} with M → ∞. Step 0 of §4.5 removes (H1); (H0) is removed there too.

**Theorem C.** Under (S1), (S2), (O), s(0) < 0, (H0) and (H1), with entries as in Theorem 3.5 and ψ the least solution of (3), parts 1 and 2 of Theorem B hold (part 1 on [0, τ_ex − η] if a_C ≥ F_C(ψ(0)) for all C, otherwise on [θ, τ_ex − η]).

Throughout, J = [0, τ_ex − η], K ≥ max|s_C|, and the margin of Lemma 3 is called c_H, to keep it apart from the constant c of the Perron vectors. The least solution satisfies ψ ≤ 0 on [0, τ_ex): ψ(0) ≤ 0, and max_C ψ_C < 0 on (0, τ_ex) by the definition of τ_ex, once ψ is known to be continuous (Lemma 4). Spurious solutions need not satisfy this.

### 4.1 Cycle margin

**Lemma 3** [P]. Assume ψ is continuous (Lemma 4). There is c_H > 0 such that −ψ_C ≥ c_H on J for every C ∈ H, and for every hyperedge cycle C_0 → C_1 → … → C_k = C_0, with feeds r_i and pointwise gaps g_i(τ) = ψ_{C_{i+1}}(τ) − y_{r_i}·ψ(τ) ≥ 0, some i has g_i(τ) ≥ γ_1 := c_H/(N Y^N), at every τ ∈ J.

*Proof.* The first claim follows from (H0), ψ < 0 on (0, τ_ex) and compactness. Write n_i ≥ 1 for the number of siphon molecules of the *component* C_i among the reactants of r_i (summed over its species) and O_i ≤ 0 for the contribution of the other siphon reactants. Then ψ_{C_{i+1}} = n_i ψ_{C_i} + O_i + g_i. Going once around the cycle (a simple cycle, k ≤ N), with n = Π n_i and weights w_i = Π_{j>i} n_j ≤ Y^N,

  (1 − n) ψ_{C_0} = Σ_i w_i (O_i + g_i).

If n ≥ 2, Σ w_i g_i = (n − 1)(−ψ_{C_0}) − Σ w_i O_i ≥ c_H. If n = 1, every feed of the cycle has multiplicity 1 in its cycle reactant; the hyperedge of the cycle then has another siphon reactant E ∈ H, so O_i ≤ ψ_E ≤ −c_H and again Σ w_i g_i ≥ c_H. In both cases some w_i g_i ≥ c_H/k, so g_i ≥ c_H/(N Y^N). A closed walk through a hyperedge contains a simple cycle through it, so simple cycles suffice. A gap is +∞ when a reactant has ψ = −∞. ∎

### 4.2 Regularity of the least solution

**Lemma 4** [P]. Each finite component ψ_C of the least solution is Lipschitz on [0, τ_ex), with constant Λ_L = (Y^N + 1) K. (Each ψ_C is either ≡ −∞ or finite throughout.)

*Proof.*
- *Lower bound.* ψ_C − Ψ_C(0, ·) is nondecreasing, so ψ_C(τ + h) ≥ ψ_C(τ) − Kh.
- *No jump from the left.* Let ℓ = lim_{σ↑τ*} ψ(σ) (the limit exists since ψ_C + Kσ is nondecreasing). By continuity of F and ψ_C(σ) ≥ F_C(ψ(σ)), ℓ ≥ F(ℓ). The least solution is the supremum of the Kleene iterates T^k(⊥), each continuous and ≤ ψ; by induction T^k(⊥)(τ*) ≤ max(ℓ, F(T^{k−1}(⊥)(τ*))) ≤ max(ℓ, F(ℓ)) = ℓ. So ψ(τ*) ≤ ℓ, and ψ(τ*) ≥ ℓ holds since ψ + K· is nondecreasing.
- *Right derivative.* Fix τ ∈ J. Call a feed *tight at τ* if its gap at τ is 0. By Lemma 3 (used here only at the single time τ, where it needs no continuity), the tight feeds contain no hyperedge cycle. So the system λ_C ≥ K, λ_C ≥ λ_D (tight linear feed D → C), λ_C ≥ y_r·λ (tight hyperedge r into C) has a finite least solution, with λ ≤ Y^N K (its cycles are linear, with gain 1 and no offset, and a chain through the acyclic hyperedges multiplies by at most Y each time, at most N times). Put u_C(σ) = ψ_C(σ) for σ ≤ τ and u_C(σ) = ψ_C(τ) + λ_C(σ − τ) for σ ∈ [τ, τ + t_0]. For t_0 small (depending on τ), loose feeds keep a positive gap and tight ones are satisfied by the choice of λ, so u is a pre-fixed point of (3) on [0, τ + t_0] (u_C − Ψ_C nondecreasing, u_C ≥ F_C(u) pointwise, u_C(0) ≥ a_C). The least solution lies below every pre-fixed point, so ψ_C(τ + t) ≤ ψ_C(τ) + Y^N K t for t ≤ t_0.
- A function g = ψ_C + K· that is nondecreasing, has no jump from the left and satisfies D^+ g ≤ Y^N K + K everywhere is Lipschitz with that constant.
- The pointwise use of Lemma 3 needs ψ_C(τ) < 0 for C ∈ H. Near τ = 0 this follows from Step 1(b) of §4.5: ψ ≤ ψ̄ − (s_0/2)τ. After that, a continuation argument works. The supremum of the interval where ψ is continuous cannot be below τ_ex, because of the absence of left jumps, the definition of τ_ex and the right-derivative bound at that point. ∎

### 4.3 Upper bound [P]

Fix β > 0 and δ > 0. By Lemma 4 the gaps of all feeds are uniformly continuous on J: take h > 0 such that every gap varies by less than γ_1/2 on any interval of length h. Cut J into intervals I_j = [τ_j, τ_{j+1}] of length h; their number n_J = ⌈|J|/h⌉ does not depend on β, δ or ε.

On I_j, call a feed *loose* if its gap is ≥ γ_1/2 on all of I_j, and *tight* otherwise. By Lemma 3 applied at τ_j, every hyperedge cycle has a feed with gap ≥ γ_1 at τ_j, hence loose on I_j. So the tight feeds on I_j contain no hyperedge cycle.

Define vectors ζ^{(j)} ≥ 0 recursively, with ζ^{(−1)} = β·1: ζ^{(j)} is the least solution of

  ζ_C ≥ ζ^{(j−1)}_C + 2δh,  ζ_C ≥ ζ_D (tight linear feed D → C on I_j),  ζ_C ≥ y_r·ζ + 2β (tight hyperedge r into C on I_j).

As in Lemma 4, m_j := max ζ^{(j)} ≤ A (m_{j−1} + 2δh + 2β) with A = 2Y^N. So max_j (m_j + 2δh) ≤ (3A)^{n_J + 1}(β + δ h) =: B(β, δ) → 0 as β, δ → 0. Choose β, δ so small that B ≤ γ_1/(4Y) and 2Yδh ≤ β.

On I_j put ζ_C(τ) = ζ^{(j)}_C + 2δ(τ − τ_j) and v = ψ + ζ + K∫_0^τ |z|₁ (the last term common to all C, as in §3.3). Then on I_j:
- tight linear feed: v_C − v_D = (ψ_C − ψ_D) + (ζ_C − ζ_D) ≥ 0;
- loose linear feed: ψ_C − ψ_D ≥ γ_1/2 ≥ B ≥ ζ_D − ζ_C, so v_C ≥ v_D;
- tight hyperedge: v_C − y·v = g + ζ^{(j)}_C − y·ζ^{(j)} − (|y| − 1)(2δ(τ − τ_j) + K∫|z|₁) ≥ 2β − 2Yδh − O(ρε) ≥ β/2;
- loose hyperedge: v_C − y·v ≥ γ_1/2 − Y B − O(ρε) ≥ β/2 for small ε (shrinking β if needed);
- v − Ψ^{+2δ}(0, ·) is nondecreasing inside each I_j, and v jumps *up* at each τ_j (ζ^{(j)} ≥ ζ^{(j−1)} + 2δh);
- v_C(0) ≥ a_C + β.

Now take W_C = exp((v_C + ε log(1/ε) π_C)/ε), with potentials π as in Lemma 2 for the linear feeds only (their cycles are the linear ones, each containing a slow edge, as in Lemma 1). In the comparison inequality (★), now with the hyperedge terms Kκ_r Π_j (Z_{c(j)}/c)^{y_j} added (still quasi-monotone):
- linear feeds contribute at most (K²/c) ε^m relative to W_C, as in §3.3;
- a hyperedge contributes at most Kκ c^{−Y} exp((y·v − v_C)/ε) ε^{−O(1)} ≤ e^{−β/(3ε)} relative to W_C;
- the rate condition holds as in §3.3; at the jump times W only increases, which preserves Z ≤ W.

So ℓ·z ≤ W componentwise on J, by the first-touching argument restarted on each I_j, and φ_C ≤ ψ_C + B(β, δ) + o(1), uniformly on J. Since β, δ are arbitrary, φ ≤ ψ + o(1) on J.

### 4.4 Lower bound and exit [P]

The least solution is the increasing limit of the Kleene iterates T^k(⊥), which are continuous; ψ is continuous (Lemma 4), so by Dini the convergence is uniform on J. Each iterate is a finite maximum, over tree shapes, of a supremum over switching times, where a tree shape is a finite derivation tree (a node is a feed, a hyperedge node has one child per siphon reactant molecule). Along one tree the lower half of the proof of Theorem 3.5 applies node by node: at a hyperedge node, R_C ≥ κ_r Π_j z_j^{y_j} ≥ c κ_r Π_j (c_2 Z_{c(j)}(τ − ε))^{y_j}, and Laplace's principle gives the sum of the children's levels. Uniformity over trees uses a grid and the Lipschitz bound, as in §3.4. The exit argument of §3.5 uses only the upper bound on J and the own-block growth of one C ∈ E, so it is unchanged, except that the Lipschitz constant K there becomes Λ_L (Lemma 4 holds on [0, τ_ex) with a constant independent of η). So take η < s_0 h/(4Λ_L). ∎

### 4.5 Start at level 0: removing (H0) and (H1) [P]

**Theorem D.** Assume (S1), (S2), (O), s(0) < 0 and entries as in Theorem 3.5: ε log Z_C(0) → a_C ∈ [−∞, 0], max a_C = 0, |z(0)|₁ ≤ ρ ≤ ρ_0. Let ψ be the least solution of (3). Then parts 1 and 2 of Theorem B hold, with no hypothesis on the feeds: no (L), no (H0), no (H1).

Together with Result A, this settles Conjecture 3.7, provided its exit clause is read as "s_C(τ_ex) > 0 for some C ∈ E".

The proof first shows, in a layer [0, θ_1], that φ ≤ (1 − λ)ψ + o(1). The offset λ|ψ| is *multiplicative*: it vanishes at level 0, and it is compatible with hyperedges, because y·((1 − λ)ψ) = (1 − λ) y·ψ. At θ_1 every level is already below 0, so (H0) holds from θ_1 on, and §4.3 takes over with an additive offset β. The layer has length θ_1, fixed before λ; §4.3 only needs β small for the problem restarted at θ_1. So λ can be chosen after θ_1. That breaks the circle described by the referee of §4.

**Notation.**
- ψ̄ is the least fixed point of ψ̄_C = max(a_C, F_C(ψ̄)), where F_C(ψ) is ψ_D for a linear feed D → C and y_r·ψ for a hyperedge r.
- The source writes s_C(τ) = s(Λ_CC(u_0(τ))) for the Perron root of block C, and s(τ) = max_C s_C(τ), and assumes s(0) < 0 [C]. So s_0 := −max_C s_C(0) > 0.
- Fix θ_1 > 0 with s_C(u_0(τ)) ≤ −s_0/2 on [0, θ_1] for all C.

**Step 0: reduction to finite levels** [P]. Let S = {C : ψ_C ≡ −∞}.
- A component's level is finite at some time if and only if it is finite at time 0. The reason is that finiteness spreads along feeds at the instant σ = τ.
- So S is closed under being fed: a linear feed into S comes from S, and a hyperedge into S has a siphon reactant in S.
- Replace a_C by −M_S on S, and call the new least solution ψ^M ≥ ψ. M_S is fixed before λ in the order of constants below. Then the following χ is a pre-fixed point of (3) on [0, τ_ex − η], for M_S > KT + max_{C∉S} sup|ψ_C|:
  - χ = ψ off S;
  - χ_C(τ) = −M_S + Kτ on S.
- Proof that χ is a pre-fixed point:
  - On S, every feed has a reactant in S, with the other reactants ≤ 0, so it offers at most −M_S + Kσ + K(τ − σ).
  - Off S, a feed with a reactant in S offers at most −M_S + KT, which is less than ψ_C(τ). Any other feed satisfies (3) already.
- Hence ψ^M = ψ off S, and ψ^M ≤ −M_S + KT on S. The exit time τ_ex is the same for both problems.
- The upper bound uses only limsup ε log Z_C(0) ≤ a_C. Under that assumption the problem with entries −M_S on S has the same data. So the upper bound for finite entries gives φ ≤ ψ + o(1) off S and φ_C ≤ −M_S + KT + o(1) on S, for every M_S.
- The lower bound concerns only components off S.
- So from now on every ψ̄_C is finite. This removes (H1).

**Step 1: the least solution near τ = 0** [P].
- (a) ψ(0) = ψ̄. Equation (3) is causal, and at τ = 0 it reduces to the fixed-point equation, so ψ(0) ≥ ψ̄. Equality follows from (b), which gives a pre-fixed point equal to ψ̄ at τ = 0.
- (b) ψ ≤ ψ̄ − (s_0/2)τ on [0, θ_1]. To see this, check that χ = ψ̄ − (s_0/2)τ is a pre-fixed point on [0, θ_1], using Ψ_C(σ, τ) ≤ −(s_0/2)(τ − σ):
  - entry term: a_C + Ψ_C(0, τ) ≤ ψ̄_C − (s_0/2)τ;
  - linear feed: ψ̄_D − (s_0/2)σ − (s_0/2)(τ − σ) ≤ ψ̄_C − (s_0/2)τ;
  - hyperedge: y·ψ̄ − |y|(s_0/2)σ − (s_0/2)(τ − σ) ≤ ψ̄_C − (s_0/2)τ.
  
  In particular, every finite level is < 0 on (0, θ_1]. With the definition of τ_ex, it is < 0 on (0, τ_ex).
- (c) Pointwise, for every τ, ψ_C(τ) ≥ ψ_D(τ) for a linear feed and ψ_C(τ) ≥ y·ψ(τ) for a hyperedge: take σ = τ in (3). Moreover, ψ_C − Ψ_C(0, ·) is nondecreasing, so D_+ψ_C ≥ s_C everywhere, in the Dini sense.
- (d) **Lemma 4 holds without (H0).** Its proof uses Lemma 3 only at single times τ > 0, where it needs ψ_C(τ) < 0 for C ∈ H; this is (b). At τ = 0, (a) and (b) give ψ(h) − ψ(0) ≤ 0. So ψ is Λ_L-Lipschitz on [0, τ_ex).
- (e) **Restart.** For θ < τ_ex, the restriction of ψ to [θ, T] is the least solution of (3) started at θ with entries ψ(θ).
  - It is a solution. Indeed Ψ_C(σ, τ) = Ψ_C(σ, θ) + Ψ_C(θ, τ), so all terms of (3) with σ ≤ θ collapse into ψ_C(θ) + Ψ_C(θ, τ).
  - It is the least one. Let ψ' be the least restarted solution, so ψ' ≤ ψ. Then ψ on [0, θ] followed by ψ' on [θ, T] solves (3) on [0, T], so it is ≥ ψ.

**Step 2: fast layer [0, εT_1]** [P]. We work with (★) as in §4.3, including the hyperedge terms Kκ_r Π_j (Z_{c(j)}/c)^{y_j}.
- The fast linear feeds between distinct components form a directed acyclic graph, since components are the strongly connected classes of fast edges.
- Let ht(C) be the height of C in this graph. For 0 < ϑ_0 ≤ 1 put ṽ_C = ϑ_0^{−ht(C)} ∈ [1, ϑ_0^{−N}]. Then ṽ_D/ṽ_C ≤ ϑ_0 for every fast linear feed D → C.
- Put W⁰_C = ρ c_0 ṽ_C exp(((1 − λ/2)ψ̄_C − μτ + K∫_0^τ |z|₁)/ε), with μ = s_0/4 and c_0 ≥ 2 max|ℓ_C|.
- Relative to W⁰_C, with μ = s_0/4:
  - A fast linear feed contributes ≤ (K²/c) ϑ_0, since ψ̄_D ≤ ψ̄_C.
  - A slow linear feed contributes ≤ (K²/c) ε ϑ_0^{−N}.
  - A hyperedge contributes ≤ Kκ c^{−Y} (ρc_0)^{|y|−1} ϑ_0^{−NY} e^{(|y|−1)KMρ}. This uses y·ψ̄ ≤ ψ̄_C and ∫|z|₁ ≤ Mρε (a priori bound, §3.3).
  - The term e(τ) − K|z|₁ is O(ε).
- Choose ϑ_0 with N_r(K²/c)ϑ_0 ≤ s_0/16, then ρ_0 so small that the hyperedge terms add up to ≤ s_0/16, then ε small. Then εW⁰' ≥ (right side of (★)) on [0, εT_1], because −μ ≥ −s_0/2 + 3s_0/16 + O(ε).
- ϑ_0 and ρ_0 depend only on the network and s_0, not on λ.
- *Initial data.* If a_C < 0, then Z_C(0) ≤ e^{(a_C + o(1))/ε} < ρ e^{(1−λ/2)a_C/ε} for small ε. If a_C = 0, then Z_C(0) ≤ max|ℓ| ρ. In both cases Z(0) < W⁰(0), since ψ̄ ≥ a.
- The first-touching argument of §3.3 then gives Z ≤ W⁰ on [0, εT_1]. In particular Z_C(εT_1) ≤ ρ c_0 ϑ_0^{−N} e^{KMρ} e^{−μT_1} e^{(1−λ/2)ψ̄_C/ε}.

**Step 3: layer [εT_1, θ_1], multiplicative offset** [P].
- Put χ_C(τ) = (1 − λ)ψ_C(τ − εT_1) + K∫_0^τ |z|₁ and W_C = ρ' v_C e^{χ_C/ε}, with v_C = ϑ^{−ht(C)}.
- *Rate.* By (c), χ_C' ≥ (1 − λ) s_C(τ − εT_1) + K|z|₁ almost everywhere. Since s_C ≤ −s_0/2 there, (1 − λ)s_C = s_C − λ s_C ≥ s_C + λ s_0/2. Replacing s_C(τ − εT_1) by s_C(τ) costs o(1), by uniform continuity of s_C ∘ u_0. So the slack is at least λ s_0/2 − o(1).
- *Feeds,* relative to W_C, using (c) at the time τ − εT_1:
  - A fast linear feed contributes ≤ (K²/c)(v_D/v_C) e^{(1−λ)(ψ_D − ψ_C)/ε} ≤ (K²/c) ϑ.
  - A slow linear feed contributes ≤ (K²/c) ε ϑ^{−N}.
  - A hyperedge contributes ≤ Kκ c^{−Y} ρ'^{|y|−1} ϑ^{−NY} e^{(|y|−1)KMρ}, since (1 − λ)(y·ψ − ψ_C) ≤ 0.
- Choose ϑ with N_r(K²/c)ϑ ≤ λ s_0/16, then ρ' with the hyperedge terms ≤ λ s_0/16, then ε small. The rate inequality holds with slack ≥ λ s_0/4.
- *No potentials are needed here.* The constant ratios ϑ suffice, because the slack λ s_0/4 is present at every time of the layer, including at τ = εT_1. This is what the ε^{−π} prefactors of §4.3 could not provide near τ = 0.
- *Start.* W_C(εT_1) ≥ ρ' e^{(1−λ)ψ̄_C/ε} ≥ ρ' e^{(1−λ/2)ψ̄_C/ε}, since ψ̄ ≤ 0 and v ≥ 1. Choose T_1 so large that ρ c_0 ϑ_0^{−N} e^{KMρ} e^{−μT_1} < ρ'. Step 2 then gives Z(εT_1) < W(εT_1).
- So Z ≤ W on [εT_1, θ_1], and there φ_C ≤ (1 − λ)ψ_C(τ − εT_1) + ε log(ρ' ϑ^{−N}) + O(ρε) ≤ ψ_C(τ) + λM_1 + Λ_L εT_1 + o(1), where M_1 = max over *all* components of the problem with entries −M_S on S of sup_{[0, τ_ex)} |ψ^M_C|, so M_1 ≥ M_S. The hand-off at θ_1 needs the bound on every component.
- On [0, εT_1], Step 2 gives φ_C ≤ (1 − λ/2)ψ̄_C + o(1) ≤ ψ_C(τ) + λM_1 + Λ_L εT_1 + o(1).

**Step 4: from θ_1 on** [P].
- By (b), (d) and (e), the problem restarted at θ_1 with entries ψ(θ_1) satisfies (H0), with margin c_H' = min over [θ_1, τ_ex − η] of −max_C ψ_C > 0. Its least solution is ψ.
- §4.3 applies on J' = [θ_1, τ_ex − η], with the start v_C(θ_1) = ψ_C(θ_1) + β + K∫_0^{θ_1}|z|₁. Its constants γ_1, h, n_J and the admissible β depend on θ_1 and η, but not on λ.
- Given β and δ admissible for J', take λ ≤ β/(2M_1). Step 3 gives φ(θ_1) ≤ ψ(θ_1) + β/2 + o(1). Potentials π ≥ 0 only enlarge W. So Z(θ_1) < W(θ_1) for small ε.
- §4.3 gives φ ≤ ψ + B(β, δ) + o(1) on J'.
- Together with Step 3, φ ≤ ψ + max(B(β, δ), β) + o(1) on [0, τ_ex − η]. Since β and δ are arbitrary, **φ ≤ ψ + o(1) uniformly on [0, τ_ex − η]**.

**A priori bootstrap.** Steps 2 and 3 use ∫_0^τ|z|₁ ≤ Mρε and |z|₁ ≤ 2Kρ. This closes exactly as in §3.3. The set of times up to which both bounds hold is closed and contains [0, εT_1], and Steps 2 to 4 improve both constants, so it is open.

**Step 5: lower bound and exit** [P]. §4.4 used (H0) only through Lemma 4, which holds by Step 1(d). The exit argument of §3.5 uses the upper bound on J and the Lipschitz constant Λ_L. ∎

**Order of the constants:**
1. θ_1 from s_0, and M_S (Step 0);
2. η (exit), then β and δ from §4.3 on J';
3. λ ≤ β/(2M_1);
4. ϑ, then ρ', then T_1;
5. ε small.

ρ_0 and ϑ_0 are fixed once and for all, from the network and s_0.

**Numerical check at level 0** [N]. Script [src/niveau_zero.py](src/niveau_zero.py), output [src/niveau_zero_sortie.txt](src/niveau_zero_sortie.txt). The network is the one of [src/hyper_boucle.py](src/hyper_boucle.py), with both entries at level 0 (z_1(0) = z_2(0) = ρ = 0.01), and ε going down from 0.02 to 0.000625. The gap τ_ε − τ_ex is:

| c_2 | h | τ_ex | gap, ε = 0.02 → 0.000625 |
|---|---|---|---|
| 0.5 | 1 | 5.2362 | +0.0063, +0.0016, 0.0000, −0.0005, −0.0005, −0.0004 |
| 1 | 1 | 5.8285 | +0.0046, +0.0010, −0.0002, −0.0004, −0.0004, −0.0004 |
| 0.2 | 10 | 4.4968 | −0.0301, −0.0173, −0.0098, −0.0055, −0.0031, −0.0018 |

- In the third case the gap halves with ε.
- In the first two cases, the residual −0.0004 is of the order of the grid step of the least-solution computation (1.75·10⁻⁴) and does not grow as ε decreases.
- No gap persists.

The referee of §4 had also run independent simulations before Theorem D was proved. (Kleene iteration on a grid, and LSODA in log coordinates) with every entry at level 0, where (H0) fails. The networks were:
- X1→X2, X1→X3, X2+X3→X1;
- 2X1→X2, 3X2→X1;
- a fast edge X1→X2, a slow edge X2→X3, and the hyperedge 2X3→X1.

In every case the simulated exit time tended to the least-solution prediction, for example 4.5408, 4.5059, 4.4984 → 4.4967. This remained true on our network with h up to 100 and entry prefactors down to 10⁻⁸.

## 5. What remains open

- **A human, peer-level check** of the whole chain, above all (★) and the bootstrap.
- **Whether the corrected exit hypothesis is the right one** in the presence of hyperedges.
- **The error order** O(ε log 1/ε) (§8 of the source), not addressed here.

## 6. Prior-art search

This search is recorded in the working file `huitieme/anteriorite.md` of the project. It was done on 1 Jan 2027 and found no answer. The places consulted were:
- extended web search;
- GitHub code, issues and pull requests;
- OpenAlex (one citing work: H. Lu, *Mode transfer and entry–exit laws…*, Zenodo 10.5281/zenodo.25675370, which treats linear coupled systems and states it does not solve the nonlinear network problem);
- Zenodo, partly (some queries rate-limited);
- zbMATH Open;
- isitsolved.com (no entry);
- hexagonmath.org;
- the repositories FlareZ123/sniper, blakestone-x/math and Infinilux/xiaoti-kuangzuo.

An empty search is not a proof of novelty.

## 7. Review

A separate agent refereed this note adversarially, at high effort. It:
- found no mathematical error;
- re-derived (★) term by term;
- reproduced the numbers with its own code.

Its gaps and wording points (framing of Result A, first-touching argument, bootstrap set, path induction, exit quantifiers) are fixed above.

A second referee, also separate and at high effort, reviewed §4 (Result C) alone:
- It found no error in Lemmas 3–4 or §4.3–4.4.
- It found one gap, entries of size e^{−M/ε} with M → ∞. This is now excluded by (H1), with its fix sketched.
- It corrected the constants and the description of the blocking point in §4.5.
- Its independent simulations found no counterexample.

A fourth referee, separate and at high effort, checked the re-derivation of (★), of the a priori bounds and of internal comparability against the source. It found no error. It asked for two repairs, both made above: stating assumption (O), which the source uses tacitly, and running Gronwall inside the bootstrap set.

A third referee, separate and at high effort, who had not proposed the route of §4.5, then reviewed the whole chain, §2–§4.5:
- It found no error.
- It found four small gaps, all fixed above:
  - the constant M_1 must cover every component;
  - Step 1(a) needs (b);
  - the bootstrap must be restated for Theorem D;
  - a sentence of §4.2 was wrong as written.
- Its own simulations, with every entry at level 0, used three networks with a hyperedge cycle that is tight at τ = 0, and ε down to 2.5·10⁻⁴. The gap τ_ε − τ_ex went to 0 in every case, for example +0.139, +0.0056, +0.0013.
- Its verdict is that, with the restated exit clause, the conjecture is proved in all cases, subject to a human check.

## 8. Most fragile points

- §3.3 relies on (★), now re-derived in full (§3.3, five cases) from the setting (S1), (S2). The lower bounds (§3.4, §4.4) use internal comparability, z_j(τ) ≥ c_2 Z_C(τ − ε), now also re-derived (§3.4). What remains taken from the source is its setting (§2) and Laplace's principle along a single path, which is classical.
- The bootstrap in §3.3 and the path induction in §3.4 are written at the level of detail of the paper's proofs of Theorems 3.1 and 3.5, not line by line.
- The exit in §3.5 entangles the quantifiers ρ_0, η, h and s_0; the referee judged it the most fragile step.
- For Results C and D: the bootstrap with hyperedge terms and the level-0 start is argued as in §3.3, not written line by line for each step.
- In Theorem D, the hand-off at θ_1 from the multiplicative offset to §4.3; the third referee judged it the most delicate link.
