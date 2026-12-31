import Mathlib

/-!
Lemme 1 de la note (inégalité) : si des entiers n₁,…,n_m valent chacun au plus q et ont pour
somme N, alors Σ nᵢ log nᵢ ≤ ⌊N/q⌋·q log q + r log r, avec r = N mod q.
Comme H = log N − (1/N) Σ nᵢ log nᵢ (à un facteur log 2 près), c'est H(n) ≥ H(q,…,q,r).
-/

open Real

noncomputable def g (x : ℝ) : ℝ := x * Real.log x

noncomputable def F (q N : ℕ) : ℝ := ((N / q : ℕ) : ℝ) * g q + g ((N % q : ℕ) : ℝ)

lemma g_zero : g 0 = 0 := by simp [g]

/-- Deux points : pousser vers les extrémités augmente la somme (convexité de x log x). -/
lemma two_point {lo a b hi : ℝ} (h0 : 0 ≤ lo) (hla : lo ≤ a) (hah : a ≤ hi)
    (hlb : lo ≤ b) (hbh : b ≤ hi) (hs : a + b = lo + hi) :
    g a + g b ≤ g lo + g hi := by
  rcases eq_or_lt_of_le (hla.trans hah) with heq | hlt
  · have ha : a = lo := by linarith
    have hb : b = lo := by linarith
    rw [ha, hb, ← heq]
  · have hc := Real.convexOn_mul_log
    set θ := (hi - a) / (hi - lo) with hθ
    have hd : 0 < hi - lo := by linarith
    have hθ0 : 0 ≤ θ := div_nonneg (by linarith) hd.le
    have hθ1 : θ ≤ 1 := (div_le_one hd).2 (by linarith)
    have hlo : lo ∈ Set.Ici (0:ℝ) := h0
    have hhi : hi ∈ Set.Ici (0:ℝ) := by simp; linarith
    have ea : θ • lo + (1 - θ) • hi = a := by
      simp only [smul_eq_mul, hθ]; field_simp; ring
    have eb : (1 - θ) • lo + θ • hi = b := by
      simp only [smul_eq_mul, hθ]; rw [show b = lo + hi - a by linarith]; field_simp; ring
    have h1 := hc.2 hlo hhi hθ0 (by linarith : (0:ℝ) ≤ 1 - θ) (by ring)
    have h2 := hc.2 hlo hhi (by linarith : (0:ℝ) ≤ 1 - θ) hθ0 (by ring)
    rw [ea] at h1; rw [eb] at h2
    simp only [smul_eq_mul] at h1 h2
    unfold g; nlinarith [h1, h2]

/-- Une étape de la récurrence : ajouter une valeur a ≤ q. -/
lemma step (q a M : ℕ) (hq : 0 < q) (ha : a ≤ q) :
    g a + F q M ≤ F q (a + M) := by
  unfold F
  have hr : M % q < q := Nat.mod_lt _ hq
  have hM : M % q + q * (M / q) = M := Nat.mod_add_div M q
  by_cases hc : a + M % q < q
  · have hdm : (a + M) / q = M / q ∧ (a + M) % q = a + M % q :=
      (Nat.div_mod_unique hq).2 ⟨by omega, hc⟩
    rw [hdm.1, hdm.2]
    have := two_point (lo := 0) (a := (a:ℝ)) (b := ((M % q : ℕ):ℝ)) (hi := ((a + M % q : ℕ) : ℝ))
      le_rfl (by positivity) (by push_cast; linarith [(Nat.cast_nonneg (M % q) : (0:ℝ) ≤ _)])
      (by positivity) (by push_cast; linarith [(Nat.cast_nonneg a : (0:ℝ) ≤ _)]) (by push_cast; ring)
    rw [g_zero] at this; linarith
  · have hdm : (a + M) / q = M / q + 1 ∧ (a + M) % q = a + M % q - q :=
      (Nat.div_mod_unique hq).2
        ⟨by rw [Nat.mul_add, Nat.mul_one]; generalize M % q = r at hM hc hr ⊢; omega, by omega⟩
    rw [hdm.1, hdm.2]
    have hsub : ((a + M % q - q : ℕ) : ℝ) = (a:ℝ) + ((M % q : ℕ):ℝ) - q := by
      rw [Nat.cast_sub (by omega)]; push_cast; ring
    have hrq : ((M % q : ℕ):ℝ) ≤ q := by exact_mod_cast hr.le
    have haq : (a:ℝ) ≤ q := by exact_mod_cast ha
    have hge : (q:ℝ) ≤ (a:ℝ) + ((M % q : ℕ):ℝ) := by exact_mod_cast (by omega : q ≤ a + M % q)
    have := two_point (lo := (a:ℝ) + ((M % q : ℕ):ℝ) - q) (a := (a:ℝ)) (b := ((M % q : ℕ):ℝ))
      (hi := (q:ℝ)) (by linarith) (by linarith) haq (by linarith) hrq (by ring)
    rw [hsub]; push_cast; linarith

/-- Lemme 1 (inégalité). -/
theorem majorisation (q : ℕ) (hq : 0 < q) (l : List ℕ) (h : ∀ x ∈ l, x ≤ q) :
    (l.map (fun x : ℕ => g x)).sum ≤ F q l.sum := by
  induction l with
  | nil => simp [F, g_zero]
  | cons a t ih =>
    simp only [List.map_cons, List.sum_cons]
    have ht : ∀ x ∈ t, x ≤ q := fun x hx => h x (List.mem_cons_of_mem a hx)
    have := step q a t.sum hq (h a (List.mem_cons_self))
    linarith [ih ht]

#print axioms majorisation
