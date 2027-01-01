# Cyclic feeding at siphon faces: Conjecture 3.7 of arXiv 2611.21420 proved for linear feeding, and its exit clause restated

Cyrus White (whiteshade15), 1 January 2027.

The search, proofs, programs and text were produced with an AI system (Claude) and checked by a separate AI reviewer and by programs. No human has checked the proofs yet.

**Limits, read first.**
- This is a research note. It has not been peer reviewed.
- Result A is a narrow, technical point. It shows that the *exit clause* of Conjecture 3.7, read literally, is false, because the hypothesis on the self-exiting set E* is empty when E* = ∅. The exit in our example has a zero rate, which the paper says it excludes "for simplicity", and it is not transversal in the sense of the paper's Definition 3.4. Conjecture 3.7 with a transversal exit is not affected. Result A says the exit hypothesis must be restated; it is not evidence against the content of the conjecture.
- Result B proves the conjecture, with a corrected exit hypothesis, only for networks **without hyperedge feeds**. In those networks every feeding cycle goes through a slow edge. Cycles through hyperedges, the second mechanism named by the authors, remain **open**.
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

**Theorem B.** Assume (S1), (S2), s(0) < 0, hypothesis (L), and entry values as in Theorem 3.5. The feeding relation may be cyclic. Let ψ be the least solution of (3). Then:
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

**Preliminaries** [C]. The equation for Z_C in the proof of Theorem 3.5 and the "internally comparable" estimate z_j ≤ Z_C / c (j ∈ C) do not use acyclicity. Under (L), they give

  ε Z_C' ≤ (s_C(u_0(τ)) + e(τ)) Z_C + Σ_{feeds D→C} (K κ_r / c) Z_D.   (★)

Here:
- κ_r ≤ K for fast feeds and κ_r ≤ Kε for slow feeds;
- e(τ) = K(ε + |z(τ)|₁ + |u(τ) − u_0(τ)|) collects three terms: the O(|z|₁ + ε) terms, including ε(Dℓ_C·f)·z; the terms with a siphon reactant in C, which are O(ε) Z_C for linear slow ones and O(|z|₁) Z_C for nonlinear ones, whatever (L) says; and the change of s_C along u.
- (L) only serves to exclude hyperedge feeds. Consumption terms are nonpositive and are dropped.

The right side of (★) is linear in Z with nonnegative off-diagonal coefficients. So the comparison principle for cooperative linear differential inequalities applies: if W ≥ 0 satisfies ε W' ≥ (right side of (★) with W in place of Z) and W(0) > Z(0), then Z ≤ W.

*Proof of the comparison, first-touching time.* Suppose Z_C(τ*) = W_C(τ*) at a first time τ*, with Z ≤ W on [0, τ*]. Then at τ*, ε(Z_C − W_C)' ≤ (right side of (★) at Z) − (right side at W) − (slack) W_C < 0. The off-diagonal terms are monotone, and the slack 2δ − O(ε^m) is positive (see below). That contradicts Z_C − W_C reaching 0 from below. Dini derivatives suffice here.

**A priori smallness of z.**
- On [0, τ_1]: s(0) < 0 gives p > 0 with p^T Λ(u_in) < 0, namely p^T = 1^T(−Λ(u_in))^{−1}. For ρ and τ_1 small this yields |z(τ)|₁ ≤ Cρ e^{−cτ/ε}, so ∫_0^{τ_1} |z|₁ ≤ Cρε.
- On [τ_1, τ_ex − η]: max_C ψ_C ≤ −c_1 < 0, because ψ < 0 on (0, τ_ex) and ψ is continuous.
- The bound Z ≤ W below then gives |z|₁ ≤ e^{−c_1/(2ε)} there.
- Bootstrap. Let J be the set of τ ≤ τ_ex − η such that, on [0, τ], ∫_0^τ |z|₁ ≤ Mρε and |z|₁ ≤ 2Kρ. J is closed and contains [0, τ_1]. On J, the comparison gives ∫|z|₁ ≤ Cρε + e^{−c_1/(3ε)} and |z|₁ ≤ Kρ, which for M = 2C and small ε improves both constants. So J is open in [0, τ_ex − η], hence equal to it.
- So ∫_0^{τ_ex−η} |z|₁ = O(ρε). By Gronwall, |u − u_0| = O(ε), hence ∫ e(τ) dτ = O(ε).

**Supersolution.** Fix β > 0 and δ > 0 with β + 2δT < c_1/4. Put L = log(1/ε) and

  v_C(τ) = ψ_C(τ) + β + 2δτ + K∫_0^τ |z(σ)|₁ dσ,   w_C = v_C + εLπ_C,   W_C = e^{w_C/ε} = e^{v_C/ε} ε^{−π_C}.

The added integral is the same for every C and is O(ρε) by the a priori bound, so it does not change the limit.

Check the differential inequality, with Dini derivatives:
- w_C' = v_C' ≥ s_C + 2δ + K|z|₁, because ψ_C − Ψ_C(0, ·) is nondecreasing for every solution of (3). Here ψ is Lipschitz (§3.1), so it is differentiable almost everywhere and absolutely continuous.
- For a feed D → C, pointwise ψ_C(τ) ≥ F_C(ψ(τ)) ≥ ψ_D(τ) (take σ = τ in (3)). Since v_D − v_C = ψ_D − ψ_C, the relative feed term satisfies (Kκ_r/c) W_D/W_C ≤ (Kκ_r/c) ε^{π_C − π_D}.
- By Lemma 2 this is ≤ (K²/c) ε^m for fast feeds, and ≤ (K²/c) ε · ε^{m−1} = (K²/c) ε^m for slow feeds.
- So ε W_C' − (right side of (★)) ≥ W_C (2δ + K|z|₁ − e(τ) − N(K²/c) ε^m) ≥ 0 for small ε, since e(τ) − K|z|₁ = K(ε + |u − u_0|) = O(ε).
- Entries a_C = −∞: replace every such a_C by −M, run the argument (all levels are then finite), and let M → ∞. The least solution depends monotonically and continuously on these entries through the path formula of §3.1.

At τ = 0, w_C(0) ≥ a_C + β − εL max|π| > φ_C(0) for small ε, by the uniform entry assumption (this is trivial if a_C = −∞).

Therefore φ_C ≤ ψ_C + β + 2δT + εL max|π| + O(ρε) on [0, τ_ex − η]. Since β and δ are arbitrary, **φ_C ≤ ψ_C + o(1) uniformly on [0, τ_ex − η]**.

### 3.4 Lower bound [P]

Fix one path D_0 → … → D_k = C with its times σ_i. Along it, the lower half of the proof of Theorem 3.5 applies word for word, by induction on i. The path, unrolled, is acyclic. It uses:
- R_C ≥ κ_r z_j and z_j(τ) ≥ c_1 Z_{D}(τ − ε) (internal comparability, valid without acyclicity);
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

## 4. What remains open

- **Cycles through hyperedges** (weight |y| ≥ 2). The potential argument of §3.3 fails there. A level shift ζ is multiplied by |y| along a hyperedge, so a supersolution needs either strict slack in ψ (available at levels ≤ −c) or a multiplicative shift. Near level 0 the log scale cannot exclude the spurious solutions that the authors mention, so finite-ρ information is needed.
- **Whether the corrected exit hypothesis is the right one** in the presence of hyperedges.
- **The error order** O(ε log 1/ε) (§8 of the source), not addressed here.

## 5. Prior-art search

This search was done on 1 Jan 2027 and repeated just before publication (15:28 UTC). It found no answer. The places consulted were:
- extended web search;
- GitHub code, issues and pull requests;
- OpenAlex (one citing work: H. Lu, *Mode transfer and entry–exit laws…*, Zenodo 10.5281/zenodo.25675370, which treats linear coupled systems and states it does not solve the nonlinear network problem);
- Zenodo, partly (some queries rate-limited);
- zbMATH Open;
- isitsolved.com (no entry);
- hexagonmath.org;
- the repositories FlareZ123/sniper, blakestone-x/math and Infinilux/xiaoti-kuangzuo.

An empty search is not a proof of novelty.

## 6. Review

A separate agent refereed this note adversarially, at high effort. It:
- found no mathematical error;
- re-derived (★) term by term;
- reproduced the numbers with its own code.

Its gaps and wording points (framing of Result A, first-touching argument, bootstrap set, path induction, exit quantifiers) are fixed above.

## 7. Most fragile points

- §3.3 relies on (★). That in turn relies on the paper's derivation of the Z_C equation and on internal comparability, which we checked do not use acyclicity but did not re-derive in full.
- The bootstrap in §3.3 and the path induction in §3.4 are written at the level of detail of the paper's proofs of Theorems 3.1 and 3.5, not line by line.
- The exit in §3.5 entangles the quantifiers ρ_0, η, h and s_0; the referee judged it the most fragile step.
