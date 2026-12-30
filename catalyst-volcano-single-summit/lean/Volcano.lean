/-
  Single-route mean-field surface kinetics: the steady-state rate is log-concave.
  Lean 4.27.0, Mathlib v4.27.0.  Check: `lake env lean Volcano.lean` in a Mathlib checkout.
-/
import Mathlib

open Finset Real

set_option linter.unusedSectionVars false

namespace Volcano

variable {ι J : Type*} [Fintype ι] [Fintype J]

/-- Mechanism with log-linear constants: `kf i = A i * exp (α i * x)`, `kb i = B i * exp (β i * x)`.
`a i j`, `b i j`: number of species `j` consumed by step `i` forwards / backwards.
`σ i`: stoichiometric number; `s j`: number of sites used by species `j`; `S`: number of sites. -/
structure Mech (ι J : Type*) where
  a : ι → J → ℕ
  b : ι → J → ℕ
  σ : ι → ℝ
  s : J → ℝ
  S : ℝ
  A : ι → ℝ
  B : ι → ℝ
  α : ι → ℝ
  β : ι → ℝ

/-- Forward rate of step `i`. -/
noncomputable def Mech.F (M : Mech ι J) (x : ℝ) (θ : J → ℝ) (i : ι) : ℝ :=
  M.A i * exp (M.α i * x) * ∏ j, θ j ^ M.a i j

/-- Backward rate of step `i`. -/
noncomputable def Mech.R (M : Mech ι J) (x : ℝ) (θ : J → ℝ) (i : ι) : ℝ :=
  M.B i * exp (M.β i * x) * ∏ j, θ j ^ M.b i j

/-- Positive steady state with rate `r > 0` at descriptor value `x`. -/
structure Mech.Steady (M : Mech ι J) (x : ℝ) (θ : J → ℝ) (r : ℝ) : Prop where
  θpos : ∀ j, 0 < θ j
  rpos : 0 < r
  bal : ∀ i, M.F x θ i - M.R x θ i = M.σ i * r
  site : ∑ j, M.s j * θ j = M.S

/-- The relaxed (convex) constraints. -/
structure Mech.Feas (M : Mech ι J) (x : ℝ) (θ : J → ℝ) (r : ℝ) : Prop where
  θpos : ∀ j, 0 < θ j
  rpos : 0 < r
  ineq : ∀ i, M.σ i * r + M.R x θ i ≤ M.F x θ i
  eq : ∀ i, M.σ i = 0 → M.R x θ i = M.F x θ i
  site : ∑ j, M.s j * θ j ≤ M.S

/-- First-order multipliers.  `μ i * σ i * r` is the degree of rate control of step `i`. -/
structure Mech.Mult (M : Mech ι J) (x : ℝ) (θ : J → ℝ) (μ : ι → ℝ) (lam : ℝ) : Prop where
  stat : ∀ j, ∑ i, μ i * (M.F x θ i * M.a i j - M.R x θ i * M.b i j) = lam * (M.s j * θ j)
  norm : 0 < ∑ i, μ i * M.σ i
  lam_nonneg : 0 ≤ lam
  μ_nonneg : ∀ i, 0 < M.σ i → 0 ≤ μ i

lemma prod_eq_exp {θ : J → ℝ} (h : ∀ j, 0 < θ j) (n : J → ℕ) :
    ∏ j, θ j ^ n j = exp (∑ j, (n j : ℝ) * log (θ j)) := by
  rw [exp_sum]
  refine prod_congr rfl fun j _ => ?_
  rw [mul_comm, exp_mul, exp_log (h j), rpow_natCast]

lemma Mech.F_eq (M : Mech ι J) (x : ℝ) {θ : J → ℝ} (h : ∀ j, 0 < θ j) (i : ι) :
    M.F x θ i = M.A i * exp (M.α i * x + ∑ j, (M.a i j : ℝ) * log (θ j)) := by
  rw [Mech.F, prod_eq_exp h, exp_add]; ring

lemma Mech.R_eq (M : Mech ι J) (x : ℝ) {θ : J → ℝ} (h : ∀ j, 0 < θ j) (i : ι) :
    M.R x θ i = M.B i * exp (M.β i * x + ∑ j, (M.b i j : ℝ) * log (θ j)) := by
  rw [Mech.R, prod_eq_exp h, exp_add]; ring

lemma Mech.Steady.feas {M : Mech ι J} {x : ℝ} {θ : J → ℝ} {r : ℝ} (h : M.Steady x θ r) :
    M.Feas x θ r where
  θpos := h.θpos
  rpos := h.rpos
  ineq i := by linarith [h.bal i]
  eq i hi := by have := h.bal i; rw [hi] at this; linarith
  site := h.site.le

/-- Theorem 1, "if": multipliers of the right sign make a steady state globally optimal. -/
theorem Mech.Steady.optimal {M : Mech ι J} (hB : ∀ i, 0 ≤ M.B i) (hσ : ∀ i, 0 ≤ M.σ i)
    (hs : ∀ j, 0 < M.s j) {x : ℝ} {θ θ' : J → ℝ} {r r' : ℝ} (h : M.Steady x θ r)
    {μ : ι → ℝ} {lam : ℝ} (hm : M.Mult x θ μ lam) (h' : M.Feas x θ' r') : r' ≤ r := by
  set d : J → ℝ := fun j => log (θ' j) - log (θ j) with hd
  set δ := log r' - log r with hδ
  have hr' : r' = r * exp δ := by
    rw [hδ, exp_sub, exp_log h'.rpos, exp_log h.rpos]; field_simp [h.rpos.ne']
  have hθ' : ∀ j, θ' j = θ j * exp (d j) := fun j => by
    rw [hd]; simp only; rw [exp_sub, exp_log (h'.θpos j), exp_log (h.θpos j)]
    field_simp [(h.θpos j).ne']
  have hF : ∀ i, M.F x θ' i = M.F x θ i * exp (∑ j, (M.a i j : ℝ) * d j) := fun i => by
    rw [M.F_eq x h'.θpos, M.F_eq x h.θpos, mul_assoc, ← exp_add]
    congr 2; rw [add_assoc, ← sum_add_distrib]; congr 1
    exact sum_congr rfl fun j _ => by rw [hd]; ring
  have hR : ∀ i, M.R x θ' i = M.R x θ i * exp (∑ j, (M.b i j : ℝ) * d j) := fun i => by
    rw [M.R_eq x h'.θpos, M.R_eq x h.θpos, mul_assoc, ← exp_add]
    congr 2; rw [add_assoc, ← sum_add_distrib]; congr 1
    exact sum_congr rfl fun j _ => by rw [hd]; ring
  have hRn : ∀ i, 0 ≤ M.R x θ i := fun i => by
    rw [M.R_eq x h.θpos]; exact mul_nonneg (hB i) (exp_pos _).le
  -- linearised constraint of each step
  have key : ∀ i, μ i * (M.σ i * r * δ) ≤
      μ i * (M.F x θ i * (∑ j, (M.a i j : ℝ) * d j) - M.R x θ i * (∑ j, (M.b i j : ℝ) * d j)) := by
    intro i
    set P := ∑ j, (M.a i j : ℝ) * d j
    set Q := ∑ j, (M.b i j : ℝ) * d j
    have hb := h.bal i
    have hr := h.rpos
    rcases (hσ i).eq_or_lt with h0 | h0
    · have e := h'.eq i h0.symm
      rw [hF, hR] at e
      have hFR : M.F x θ i = M.R x θ i := by rw [← h0] at hb; linarith
      rw [hFR] at e
      have : M.R x θ i * P - M.R x θ i * Q = 0 := by
        rcases eq_or_ne (M.R x θ i) 0 with hz | hz
        · rw [hz]; ring
        · have hQP : Q = P := exp_injective (mul_left_cancel₀ hz e)
          rw [hQP]; ring
      rw [hFR, this, ← h0]; simp
    · refine mul_le_mul_of_nonneg_left ?_ (hm.μ_nonneg i h0)
      have e := h'.ineq i
      rw [hF, hR, hr'] at e
      have e2 : M.σ i * r * exp (δ - P) + M.R x θ i * exp (Q - P) ≤ M.F x θ i := by
        have := mul_le_mul_of_nonneg_right e (exp_pos (-P)).le
        have l1 : exp (δ - P) = exp δ * exp (-P) := by rw [← exp_add]; ring_nf
        have l2 : exp (Q - P) = exp Q * exp (-P) := by rw [← exp_add]; ring_nf
        have l3 : exp P * exp (-P) = 1 := by rw [← exp_add]; simp
        rw [l1, l2]
        calc _ = (M.σ i * (r * exp δ) + M.R x θ i * exp Q) * exp (-P) := by ring
          _ ≤ M.F x θ i * exp P * exp (-P) := this
          _ = M.F x θ i := by rw [mul_assoc, l3, mul_one]
      have t1 := mul_le_mul_of_nonneg_left (add_one_le_exp (δ - P)) (mul_pos h0 hr).le
      have t2 := mul_le_mul_of_nonneg_left (add_one_le_exp (Q - P)) (hRn i)
      have hFe : M.F x θ i = M.σ i * r + M.R x θ i := by linarith
      rw [hFe] at e2 ⊢
      nlinarith
  have sum1 := sum_le_sum fun i (_ : i ∈ (univ : Finset ι)) => key i
  have lhs : ∑ i, μ i * (M.σ i * r * δ) = (∑ i, μ i * M.σ i) * (r * δ) := by
    rw [sum_mul]; exact sum_congr rfl fun i _ => by ring
  have rhs : ∑ i, μ i * (M.F x θ i * (∑ j, (M.a i j : ℝ) * d j) -
      M.R x θ i * (∑ j, (M.b i j : ℝ) * d j)) = lam * ∑ j, M.s j * θ j * d j := by
    calc _ = ∑ i, ∑ j, μ i * (M.F x θ i * M.a i j - M.R x θ i * M.b i j) * d j := by
          refine sum_congr rfl fun i _ => ?_
          rw [mul_sum, mul_sum, ← sum_sub_distrib, mul_sum]
          exact sum_congr rfl fun j _ => by ring
      _ = ∑ j, (∑ i, μ i * (M.F x θ i * M.a i j - M.R x θ i * M.b i j)) * d j := by
          rw [sum_comm]; exact sum_congr rfl fun j _ => by rw [sum_mul]
      _ = _ := by
          rw [mul_sum]; exact sum_congr rfl fun j _ => by rw [hm.stat j]; ring
  have site : ∑ j, M.s j * θ j * d j ≤ 0 := by
    have : ∑ j, M.s j * θ j * d j ≤ ∑ j, (M.s j * θ' j - M.s j * θ j) := by
      refine sum_le_sum fun j _ => ?_
      rw [hθ' j]
      have := mul_le_mul_of_nonneg_left (add_one_le_exp (d j)) (mul_pos (hs j) (h.θpos j)).le
      nlinarith
    rw [sum_sub_distrib, h.site] at this
    linarith [h'.site]
  rw [lhs, rhs] at sum1
  have h1 : (∑ i, μ i * M.σ i) * (r * δ) ≤ 0 :=
    sum1.trans (mul_nonpos_of_nonneg_of_nonpos hm.lam_nonneg site)
  have h2 : r * δ ≤ 0 := by
    by_contra hc; push_neg at hc; exact absurd (mul_pos hm.norm hc) (not_lt.mpr h1)
  have h3 : δ ≤ 0 := by
    by_contra hc; push_neg at hc; exact absurd (mul_pos h.rpos hc) (not_lt.mpr h2)
  exact (log_le_log_iff h'.rpos h.rpos).1 (by linarith)

/-- Weighted geometric mean. -/
noncomputable def gm (p q u v : ℝ) : ℝ := exp (p * log u + q * log v)

lemma exp_conv {p q : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) (hpq : p + q = 1) (y z : ℝ) :
    exp (p * y + q * z) ≤ p * exp y + q * exp z := by
  have := convexOn_exp.2 (Set.mem_univ y) (Set.mem_univ z) hp hq hpq
  simpa [smul_eq_mul] using this

/-- Theorem 1, joint convexity: feasible points combine geometrically. -/
theorem Mech.Feas.comb {M : Mech ι J} (hA : ∀ i, 0 < M.A i) (hB : ∀ i, 0 ≤ M.B i)
    (hσ : ∀ i, 0 ≤ M.σ i) (hs : ∀ j, 0 < M.s j) {x y : ℝ} {θ η : J → ℝ} {r q : ℝ}
    (h : M.Feas x θ r) (h' : M.Feas y η q) {p t : ℝ} (hp : 0 ≤ p) (ht : 0 ≤ t) (hpt : p + t = 1) :
    M.Feas (p * x + t * y) (fun j => gm p t (θ j) (η j)) (gm p t r q) := by
  have pos : ∀ j, 0 < gm p t (θ j) (η j) := fun j => exp_pos _
  -- exponents
  let f : ι → ℝ := fun i => M.α i * x + ∑ j, (M.a i j : ℝ) * log (θ j)
  let f' : ι → ℝ := fun i => M.α i * y + ∑ j, (M.a i j : ℝ) * log (η j)
  let g : ι → ℝ := fun i => M.β i * x + ∑ j, (M.b i j : ℝ) * log (θ j)
  let g' : ι → ℝ := fun i => M.β i * y + ∑ j, (M.b i j : ℝ) * log (η j)
  have aff : ∀ (c : ℝ) (n : J → ℕ), c * (p * x + t * y) +
      ∑ j, (n j : ℝ) * log (gm p t (θ j) (η j)) =
      p * (c * x + ∑ j, (n j : ℝ) * log (θ j)) + t * (c * y + ∑ j, (n j : ℝ) * log (η j)) := by
    intro c n
    simp only [gm, log_exp, mul_add, mul_sum, sum_add_distrib]
    have e1 : ∀ j, (n j : ℝ) * (p * log (θ j)) = p * ((n j : ℝ) * log (θ j)) := fun j => by ring
    have e2 : ∀ j, (n j : ℝ) * (t * log (η j)) = t * ((n j : ℝ) * log (η j)) := fun j => by ring
    simp only [e1, e2]; ring
  have F0 : ∀ i, M.F x θ i = M.A i * exp (f i) := fun i => M.F_eq x h.θpos i
  have F1 : ∀ i, M.F y η i = M.A i * exp (f' i) := fun i => M.F_eq y h'.θpos i
  have R0 : ∀ i, M.R x θ i = M.B i * exp (g i) := fun i => M.R_eq x h.θpos i
  have R1 : ∀ i, M.R y η i = M.B i * exp (g' i) := fun i => M.R_eq y h'.θpos i
  have Fc : ∀ i, M.F (p * x + t * y) (fun j => gm p t (θ j) (η j)) i =
      M.A i * exp (p * f i + t * f' i) := fun i => by rw [M.F_eq _ pos, aff]
  have Rc : ∀ i, M.R (p * x + t * y) (fun j => gm p t (θ j) (η j)) i =
      M.B i * exp (p * g i + t * g' i) := fun i => by rw [M.R_eq _ pos, aff]
  -- normalised constraint
  have nrm : ∀ {ρ F G : ℝ} (i : ι), M.σ i * exp ρ + M.B i * exp G ≤ M.A i * exp F →
      M.σ i * exp (ρ - F) + M.B i * exp (G - F) ≤ M.A i := by
    intro ρ F G i hh
    have := mul_le_mul_of_nonneg_right hh (exp_pos (-F)).le
    have l3 : exp F * exp (-F) = 1 := by rw [← exp_add]; simp
    rw [sub_eq_add_neg, sub_eq_add_neg, exp_add, exp_add]
    calc _ = (M.σ i * exp ρ + M.B i * exp G) * exp (-F) := by ring
      _ ≤ M.A i * exp F * exp (-F) := this
      _ = M.A i := by rw [mul_assoc, l3, mul_one]
  refine ⟨pos, exp_pos _, fun i => ?_, fun i hi => ?_, ?_⟩
  · rw [Fc, Rc, gm]
    have c0 := h.ineq i
    have c1 := h'.ineq i
    rw [F0, R0, ← exp_log h.rpos] at c0
    rw [F1, R1, ← exp_log h'.rpos] at c1
    have n0 := nrm i c0
    have n1 := nrm i c1
    have m1 := mul_le_mul_of_nonneg_left
      (exp_conv hp ht hpt (log r - f i) (log q - f' i)) (hσ i)
    have m2 := mul_le_mul_of_nonneg_left (exp_conv hp ht hpt (g i - f i) (g' i - f' i)) (hB i)
    have tot : M.σ i * exp (p * (log r - f i) + t * (log q - f' i)) +
        M.B i * exp (p * (g i - f i) + t * (g' i - f' i)) ≤ M.A i := by
      have w0 := mul_le_mul_of_nonneg_left n0 hp
      have w1 := mul_le_mul_of_nonneg_left n1 ht
      have : p * M.A i + t * M.A i = M.A i := by rw [← add_mul, hpt, one_mul]
      nlinarith
    have := mul_le_mul_of_nonneg_right tot (exp_pos (p * f i + t * f' i)).le
    calc _ = (M.σ i * exp (p * (log r - f i) + t * (log q - f' i)) +
        M.B i * exp (p * (g i - f i) + t * (g' i - f' i))) * exp (p * f i + t * f' i) := by
          rw [add_mul, mul_assoc, mul_assoc, ← exp_add, ← exp_add]; ring_nf
      _ ≤ _ := this
  · rw [Fc, Rc]
    have c0 := h.eq i hi
    have c1 := h'.eq i hi
    rw [F0, R0] at c0
    rw [F1, R1] at c1
    have hBi : 0 < M.B i := by
      rcases (hB i).eq_or_lt with hz | hz
      · rw [← hz, zero_mul] at c0; exact absurd c0 (mul_pos (hA i) (exp_pos _)).ne
      · exact hz
    have l0 := congrArg log c0
    have l1 := congrArg log c1
    rw [log_mul hBi.ne' (exp_ne_zero _), log_mul (hA i).ne' (exp_ne_zero _), log_exp, log_exp]
      at l0 l1
    rw [← exp_log hBi, ← exp_log (hA i), ← exp_add, ← exp_add]
    congr 1
    have : t = 1 - p := by linarith
    subst this
    linear_combination p * l0 + (1 - p) * l1
  · have : ∀ j, M.s j * gm p t (θ j) (η j) ≤ p * (M.s j * θ j) + t * (M.s j * η j) := fun j => by
      have := exp_conv hp ht hpt (log (θ j)) (log (η j))
      rw [exp_log (h.θpos j), exp_log (h'.θpos j)] at this
      have := mul_le_mul_of_nonneg_left this (hs j).le
      rw [gm]; nlinarith
    calc _ ≤ ∑ j, (p * (M.s j * θ j) + t * (M.s j * η j)) := sum_le_sum fun j _ => this j
      _ = p * ∑ j, M.s j * θ j + t * ∑ j, M.s j * η j := by
          rw [sum_add_distrib, mul_sum, mul_sum]
      _ ≤ p * M.S + t * M.S := add_le_add (mul_le_mul_of_nonneg_left h.site hp)
          (mul_le_mul_of_nonneg_left h'.site ht)
      _ = M.S := by rw [← add_mul, hpt, one_mul]

/-- Class of Theorem 2 (without inhibitors): step `i` consumes only species `i`, `m i` copies. -/
structure Mech.Single [DecidableEq ι] (M : Mech ι ι) (m : ι → ℕ) : Prop where
  hA : ∀ i, 0 < M.A i
  hB : ∀ i, 0 ≤ M.B i
  hσ : ∀ i, 0 < M.σ i
  hs : ∀ i, 0 < M.s i
  hm : ∀ i, 0 < m i
  cons : ∀ i j, M.a i j = if i = j then m i else 0
  sites : ∀ i, ∑ j, M.s j * M.b i j = M.s i * m i

/-- Sign lemma for column-dominant matrices of M type. -/
lemma sign_lemma {c s : ι → ℝ} {p : ι → ι → ℝ} (hs : ∀ i, 0 < s i)
    (hp : ∀ i j, 0 ≤ p i j) (dom : ∀ i, ∑ j, s j * p i j < s i * c i) {μ w : ι → ℝ}
    (hw : ∀ j, 0 ≤ w j) (h : ∀ j, μ j * c j - ∑ i, μ i * p i j = w j) : ∀ i, 0 ≤ μ i := by
  classical
  by_contra hc
  push_neg at hc
  obtain ⟨i0, hi0⟩ := hc
  set P := univ.filter fun i => μ i < 0 with hP
  have memP : ∀ i, i ∈ P ↔ μ i < 0 := fun i => by simp [hP]
  have h1 : 0 ≤ ∑ j ∈ P, s j * (μ j * c j - ∑ i, μ i * p i j) :=
    sum_nonneg fun j _ => by rw [h j]; exact mul_nonneg (hs j).le (hw j)
  have h2 : ∑ j ∈ P, s j * (μ j * c j - ∑ i, μ i * p i j) =
      ∑ j ∈ P, μ j * (s j * c j) - ∑ i, μ i * ∑ j ∈ P, s j * p i j := by
    simp only [mul_sub, sum_sub_distrib, mul_sum]
    congr 1
    · exact sum_congr rfl fun j _ => by ring
    · rw [sum_comm]; exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by ring
  have h3 : ∑ i ∈ P, μ i * ∑ j ∈ P, s j * p i j ≤ ∑ i, μ i * ∑ j ∈ P, s j * p i j := by
    refine sum_le_sum_of_subset_of_nonneg (subset_univ _) fun i _ hi => ?_
    rw [memP, not_lt] at hi
    exact mul_nonneg hi (sum_nonneg fun j _ => mul_nonneg (hs j).le (hp i j))
  have h4 : ∑ j ∈ P, μ j * (s j * c j) < ∑ i ∈ P, μ i * ∑ j ∈ P, s j * p i j := by
    refine sum_lt_sum_of_nonempty ⟨i0, (memP i0).2 hi0⟩ fun i hi => ?_
    have : ∑ j ∈ P, s j * p i j ≤ ∑ j, s j * p i j :=
      sum_le_sum_of_subset_of_nonneg (subset_univ _) fun j _ _ => mul_nonneg (hs j).le (hp i j)
    exact mul_lt_mul_of_neg_left (this.trans_lt (dom i)) ((memP i).1 hi)
  linarith

/-- In the class of Theorem 2 every steady state has multipliers of the right sign. -/
theorem Mech.Single.mult [DecidableEq ι] [Nonempty ι] {M : Mech ι ι} {m : ι → ℕ} (hM : M.Single m)
    {x : ℝ} {θ : ι → ℝ} {r : ℝ} (h : M.Steady x θ r) :
    ∃ μ, M.Mult x θ μ 1 ∧ ∀ i, 0 < μ i := by
  have hRn : ∀ i, 0 ≤ M.R x θ i := fun i =>
    mul_nonneg (mul_nonneg (hM.hB i) (exp_pos _).le) (prod_nonneg fun j _ => (pow_pos (h.θpos j) _).le)
  have hFR : ∀ i, M.R x θ i < M.F x θ i := fun i => by
    have := h.bal i; have := mul_pos (hM.hσ i) h.rpos; linarith
  have mpos : ∀ i, (0 : ℝ) < m i := fun i => by exact_mod_cast hM.hm i
  set c : ι → ℝ := fun i => M.F x θ i * m i with hc
  set p : ι → ι → ℝ := fun i j => M.R x θ i * M.b i j with hp
  have cpos : ∀ i, 0 < c i := fun i => mul_pos ((hRn i).trans_lt (hFR i)) (mpos i)
  have pn : ∀ i j, 0 ≤ p i j := fun i j => mul_nonneg (hRn i) (Nat.cast_nonneg _)
  have dom : ∀ i, ∑ j, M.s j * p i j < M.s i * c i := fun i => by
    have : ∑ j, M.s j * p i j = M.R x θ i * (M.s i * m i) := by
      rw [← hM.sites i, mul_sum]; exact sum_congr rfl fun j _ => by rw [hp]; ring
    rw [this, hc]
    have := mul_lt_mul_of_pos_right (hFR i) (mul_pos (hM.hs i) (mpos i))
    simp only; linarith
  -- the linear map is injective, hence surjective
  let L : (ι → ℝ) →ₗ[ℝ] (ι → ℝ) :=
    { toFun := fun μ j => μ j * c j - ∑ i, μ i * p i j
      map_add' := fun u v => by
        ext j; simp only [Pi.add_apply, add_mul, sum_add_distrib]; ring
      map_smul' := fun k u => by
        ext j; simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply, mul_sub, mul_sum]
        congr 1
        · ring
        · exact sum_congr rfl fun i _ => by ring }
  have Lapp : ∀ μ j, L μ j = μ j * c j - ∑ i, μ i * p i j := fun _ _ => rfl
  have inj : Function.Injective L := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro μ hμ
    have p1 := sign_lemma hM.hs pn dom (μ := μ) (w := 0) (fun _ => le_rfl)
      fun j => by rw [← Lapp, hμ]
    have p2 := sign_lemma hM.hs pn dom (μ := -μ) (w := 0) (fun _ => le_rfl)
      fun j => by rw [← Lapp, map_neg, hμ, neg_zero]
    ext i; have a1 := p1 i; have a2 := p2 i
    simp only [Pi.neg_apply] at a2; simp only [Pi.zero_apply]; linarith
  obtain ⟨μ, hμ⟩ := LinearMap.surjective_of_injective inj fun j => M.s j * θ j
  have wpos : ∀ j, 0 < M.s j * θ j := fun j => mul_pos (hM.hs j) (h.θpos j)
  have eqn : ∀ j, μ j * c j - ∑ i, μ i * p i j = M.s j * θ j := fun j => by rw [← Lapp, hμ]
  have nn := sign_lemma hM.hs pn dom (fun j => (wpos j).le) eqn
  have ps : ∀ i, 0 < μ i := fun i => by
    have e := eqn i
    have : 0 ≤ ∑ k, μ k * p k i := sum_nonneg fun k _ => mul_nonneg (nn k) (pn k i)
    have : 0 < μ i * c i := by linarith [wpos i]
    exact (pos_iff_pos_of_mul_pos this).2 (cpos i)
  refine ⟨μ, ⟨fun j => ?_, ?_, zero_le_one, fun i _ => nn i⟩, ps⟩
  · rw [one_mul, ← eqn j]
    simp only [mul_sub, sum_sub_distrib]
    congr 1
    · rw [sum_eq_single j]
      · rw [hM.cons]; simp [hc]
      · intro i _ hij; rw [hM.cons]; simp [hij]
      · simp
  · exact sum_pos (fun i _ => mul_pos (ps i) (hM.hσ i)) univ_nonempty

/-- General statement: along a log-linear descriptor, a steady state with non-negative degrees of
rate control lies above the chord joining any two steady states on either side. -/
theorem chord {M : Mech ι J} (hA : ∀ i, 0 < M.A i) (hB : ∀ i, 0 ≤ M.B i)
    (hσ : ∀ i, 0 ≤ M.σ i) (hs : ∀ j, 0 < M.s j) {x y : ℝ} {θ η ζ : J → ℝ} {r q z : ℝ}
    (h : M.Steady x θ r) (h' : M.Steady y η q) {p t : ℝ} (hp : 0 ≤ p) (ht : 0 ≤ t)
    (hpt : p + t = 1) (hz : M.Steady (p * x + t * y) ζ z) {μ : ι → ℝ} {lam : ℝ}
    (hm : M.Mult (p * x + t * y) ζ μ lam) : p * log r + t * log q ≤ log z := by
  have := hz.optimal hB hσ hs hm (h.feas.comb hA hB hσ hs h'.feas hp ht hpt)
  have := log_le_log (exp_pos _) this
  rwa [log_exp] at this

/-- **Main theorem.**  In the class of Theorem 2, if `r x` is the rate of some positive steady state
for every `x` in a convex set `I`, then `log r` is concave on `I`: a volcano has one summit. -/
theorem log_rate_concave [DecidableEq ι] [Nonempty ι] {M : Mech ι ι} {m : ι → ℕ}
    (hM : M.Single m) {I : Set ℝ} (hI : Convex ℝ I) {r : ℝ → ℝ} {θ : ℝ → ι → ℝ}
    (h : ∀ x ∈ I, M.Steady x (θ x) (r x)) : ConcaveOn ℝ I fun x => log (r x) := by
  refine ⟨hI, fun x hx y hy p t hp ht hpt => ?_⟩
  have hz := h _ (hI hx hy hp ht hpt)
  simp only [smul_eq_mul] at hz ⊢
  obtain ⟨μ, hm, -⟩ := hM.mult hz
  exact chord hM.hA hM.hB (fun i => (hM.hσ i).le) hM.hs (h x hx) (h y hy) hp ht hpt hz hm

/-- In that class all steady states have the same rate. -/
theorem rate_unique [DecidableEq ι] [Nonempty ι] {M : Mech ι ι} {m : ι → ℕ} (hM : M.Single m)
    {x : ℝ} {θ η : ι → ℝ} {r q : ℝ} (h : M.Steady x θ r) (h' : M.Steady x η q) : r = q := by
  obtain ⟨μ, hm, -⟩ := hM.mult h
  obtain ⟨ν, hn, -⟩ := hM.mult h'
  have hσ := fun i => (hM.hσ i).le
  exact le_antisymm (h'.optimal hM.hB hσ hM.hs hn h.feas) (h.optimal hM.hB hσ hM.hs hm h'.feas)

end Volcano

#print axioms Volcano.log_rate_concave
#print axioms Volcano.rate_unique
#print axioms Volcano.chord
