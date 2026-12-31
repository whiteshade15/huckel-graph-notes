import Mathlib

/-! Two pieces of the note "Orders of regular signed nut graphs".
1. `schur_kernel`: the algebraic principle behind operations J and D.
2. `induction_scheme`: Section 5, i.e. any set of pairs (degree, order) that contains the
   base pairs and is closed under the moves J, D, F contains every admissible pair.
The constructions on graphs and the finite data are NOT formalised here (see verify.py). -/

open Matrix

theorem schur_kernel {n m : Type*} [Fintype n] [Fintype m] [DecidableEq m]
    (A : Matrix n n ℚ) (C : Matrix n m ℚ) (N : Matrix m m ℚ) (hN : IsUnit N.det)
    (h : C * N⁻¹ * Cᵀ = 0) (x : n → ℚ) (y : m → ℚ) :
    (fromBlocks A C Cᵀ N) *ᵥ (Sum.elim x y) = 0 ↔
      A *ᵥ x = 0 ∧ y = -(N⁻¹ *ᵥ (Cᵀ *ᵥ x)) := by
  have key : C *ᵥ (N⁻¹ *ᵥ (Cᵀ *ᵥ x)) = 0 := by
    rw [mulVec_mulVec, mulVec_mulVec, h, zero_mulVec]
  rw [fromBlocks_mulVec]
  have split : (Sum.elim (A *ᵥ (Sum.elim x y ∘ Sum.inl) + C *ᵥ (Sum.elim x y ∘ Sum.inr))
      (Cᵀ *ᵥ (Sum.elim x y ∘ Sum.inl) + N *ᵥ (Sum.elim x y ∘ Sum.inr)) = 0) ↔
      (A *ᵥ x + C *ᵥ y = 0 ∧ Cᵀ *ᵥ x + N *ᵥ y = 0) := by
    constructor
    · intro H
      exact ⟨funext fun i => congrFun H (Sum.inl i), funext fun i => congrFun H (Sum.inr i)⟩
    · rintro ⟨H1, H2⟩
      funext i
      cases i with
      | inl i => exact congrFun H1 i
      | inr i => exact congrFun H2 i
  rw [split]
  constructor
  · rintro ⟨h1, h2⟩
    have hy : y = -(N⁻¹ *ᵥ (Cᵀ *ᵥ x)) := by
      have h3 : N *ᵥ y = -(Cᵀ *ᵥ x) := by
        rw [add_comm] at h2; exact eq_neg_of_add_eq_zero_left h2
      have h4 : N⁻¹ *ᵥ (N *ᵥ y) = y := by
        rw [mulVec_mulVec, nonsing_inv_mul N hN, one_mulVec]
      rw [← h4, h3, mulVec_neg]
    refine ⟨?_, hy⟩
    rw [hy, mulVec_neg, key, neg_zero, add_zero] at h1
    exact h1
  · rintro ⟨h1, hy⟩
    subst hy
    refine ⟨by rw [mulVec_neg, key, h1]; simp, ?_⟩
    rw [mulVec_neg, mulVec_mulVec, mul_nonsing_inv N hN, one_mulVec, add_neg_cancel]

/-- Admissible pairs (degree d, order n). -/
def Adm (d n : ℕ) : Prop :=
  (d = 4 ∧ (n = 5 ∨ 7 ≤ n)) ∨ (d = 5 ∧ 10 ≤ n ∧ n % 2 = 0) ∨
  (6 ≤ d ∧ d % 4 = 0 ∧ d + 1 ≤ n) ∨ (6 ≤ d ∧ d % 4 = 2 ∧ d + 2 ≤ n) ∨
  (6 ≤ d ∧ d % 2 = 1 ∧ d + 3 ≤ n ∧ n % 2 = 0)

/-- Sizes m of the available J blocks, for a complement degree δ. -/
def JSize (δ m : ℕ) : Prop :=
  (δ = 0 ∧ m = 4) ∨ (δ = 1 ∧ m = 6) ∨ (δ % 4 = 2 ∧ m = δ + 2) ∨
  (4 ≤ δ ∧ δ % 4 = 0 ∧ m = δ + 4) ∨ (3 ≤ δ ∧ δ % 2 = 1 ∧ m = δ + 3)

set_option maxHeartbeats 2000000 in
theorem choose_J (d n : ℕ) (h : Adm d n) (hd : 12 ≤ d) (hJ : n ≤ d + 2 ∨ n + 7 ≤ 2 * d) :
    ∃ e δ m, 4 ≤ e ∧ 1 ≤ m ∧ JSize δ m ∧ Adm e (e + 1 + δ) ∧ d = e + m ∧ n = e + 1 + δ + m := by
  obtain ⟨δ, rfl⟩ : ∃ δ, n = d + 1 + δ := ⟨n - (d + 1), by unfold Adm at h; rcases h with h | h | h | h | h <;> omega⟩
  have hp : (d % 4 = 0) ∨ (d % 4 = 2 ∧ 1 ≤ δ) ∨ (d % 2 = 1 ∧ 2 ≤ δ ∧ δ % 2 = 0) := by
    unfold Adm at h
    rcases h with h | h | h | h | h <;> omega
  clear h
  by_cases h0 : δ = 0
  · exact ⟨d - 4, δ, 4, by omega, by omega, by unfold JSize; omega, by unfold Adm; omega, by omega, by omega⟩
  by_cases h1 : δ = 1
  · exact ⟨d - 6, δ, 6, by omega, by omega, by unfold JSize; omega, by unfold Adm; omega, by omega, by omega⟩
  by_cases h2 : δ % 4 = 2
  · exact ⟨d - (δ + 2), δ, δ + 2, by omega, by omega, by unfold JSize; omega, by unfold Adm; omega, by omega, by omega⟩
  by_cases h3 : δ % 4 = 0
  · exact ⟨d - (δ + 4), δ, δ + 4, by omega, by omega, by unfold JSize; omega, by unfold Adm; omega, by omega, by omega⟩
  · exact ⟨d - (δ + 3), δ, δ + 3, by omega, by omega, by unfold JSize; omega, by unfold Adm; omega, by omega, by omega⟩

set_option maxHeartbeats 2000000 in
theorem choose_D (d n : ℕ) (h : Adm d n) (hd : 12 ≤ d) (h1 : d + 3 ≤ n) (h2 : 2 * d ≤ n + 6)
    (h3 : n ≤ 3 * d + 1) (h14 : ¬ (d = 14 ∧ n = 43)) (h15 : ¬ (d = 15 ∧ n = 46)) :
    ∃ e k j s, 4 ≤ e ∧ 1 ≤ j ∧ 2 ≤ s ∧ s ≤ 14 ∧ k + s = 2 * e + 8 * j ∧ Adm e k ∧
      d = e + 4 * j ∧ n = k + 8 * j := by
  have hp : d % 2 = 0 ∨ n % 2 = 0 := by unfold Adm at h; omega
  clear h
  by_cases hc : n ≤ 2 * d + 6
  · exact ⟨d - 4, n - 8, 1, 2 * d + 8 - n, by omega, by omega, by omega, by omega, by omega,
      by unfold Adm; omega, by omega, by omega⟩
  · obtain ⟨j, hj⟩ : ∃ j, j = (n - 2 * d + 9) / 8 := ⟨_, rfl⟩
    have a1 : n + 2 ≤ 2 * d + 8 * j := by omega
    have a2 : 2 * d + 8 * j ≤ n + 9 := by omega
    clear hj
    have a3 : 4 * j + 4 ≤ d := by omega
    exact ⟨d - 4 * j, n - 8 * j, j, 2 * d + 8 * j - n, by omega, by omega, by omega, by omega,
      by omega, by unfold Adm; omega, by omega, by omega⟩

theorem induction_scheme (P : ℕ → ℕ → Prop)
    (base : ∀ d n, 4 ≤ d → d ≤ 11 → Adm d n → ¬ (2 * d ≤ n ∧ Adm d (n - 2 * d)) → P d n)
    (b14 : P 14 43) (b15 : P 15 46)
    (F : ∀ d n, 4 ≤ d → P d n → P d (n + 2 * d))
    (J : ∀ d δ m, 4 ≤ d → JSize δ m → P d (d + 1 + δ) → P (d + m) (d + 1 + δ + m))
    -- j copies of the D block with w₁ + w₂ = s, applied to a pair with n = 2d + 8j - s
    (D : ∀ d n j s, 4 ≤ d → 12 ≤ d + 4 * j → 1 ≤ j → 2 ≤ s → s ≤ 14 → n + s = 2 * d + 8 * j →
      P d n → P (d + 4 * j) (n + 8 * j)) :
    ∀ d n, Adm d n → P d n := by
  intro d
  induction d using Nat.strong_induction_on with
  | _ d ihd =>
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ihn =>
  intro h
  have hd4 : 4 ≤ d := by unfold Adm at h; omega
  by_cases hF : 2 * d ≤ n ∧ Adm d (n - 2 * d)
  · have := F d (n - 2 * d) hd4 (ihn (n - 2 * d) (by omega) hF.2)
    rwa [Nat.sub_add_cancel hF.1] at this
  by_cases h11 : d ≤ 11
  · exact base d n hd4 h11 h hF
  by_cases h14 : d = 14 ∧ n = 43
  · obtain ⟨rfl, rfl⟩ := h14; exact b14
  by_cases h15 : d = 15 ∧ n = 46
  · obtain ⟨rfl, rfl⟩ := h15; exact b15
  have hn1 : d + 1 ≤ n := by unfold Adm at h; omega
  have hn2 : n ≤ 3 * d + 1 := by
    by_contra hc
    exact hF ⟨by omega, by unfold Adm at h ⊢; omega⟩
  by_cases hJ : n ≤ d + 2 ∨ n + 7 ≤ 2 * d
  · obtain ⟨e, δ, m, he, hm1, hm, hA, rfl, rfl⟩ := choose_J d n h (by omega) hJ
    exact J e δ m he hm (ihd e (by omega) _ hA)
  · obtain ⟨e, k, j, s, he, hj, hs2, hs14, hs, hA, rfl, rfl⟩ :=
      choose_D d n h (by omega) (by omega) (by omega) hn2 h14 h15
    exact D e k j s he (by omega) hj hs2 hs14 hs (ihd e (by omega) _ hA)

#print axioms schur_kernel
#print axioms induction_scheme
