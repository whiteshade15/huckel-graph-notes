
/-! Exemples : la classe n'est pas vide.  Ce fichier se colle a la suite de Volcano.lean (voir lean.sh). -/
namespace Volcano

/-- Volcan simple : etape 0 `* → A` (constante e^x), etape 1 `A → *` (constante e^{-x}), irreversibles. -/
noncomputable def ex1 : Mech (Fin 2) (Fin 2) where
  a := fun i j => if i = j then 1 else 0
  b := fun i j => if i = j then 0 else 1
  σ := fun _ => 1
  s := fun _ => 1
  S := 1
  A := fun _ => 1
  B := fun _ => 0
  α := ![1, -1]
  β := fun _ => 0

lemma ex1_single : ex1.Single (fun _ => 1) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> simp [ex1, Fin.sum_univ_two]

noncomputable def ex1r (x : ℝ) : ℝ := 1 / (exp x + exp (-x))

lemma ex1_steady (x : ℝ) : ex1.Steady x ![ex1r x * exp (-x), ex1r x * exp x] (ex1r x) := by
  have hp : 0 < exp x + exp (-x) := by positivity
  have hr : 0 < ex1r x := by unfold ex1r; positivity
  have e : exp x * exp (-x) = 1 := by rw [← exp_add]; simp
  refine ⟨?_, hr, ?_, ?_⟩
  · intro j; fin_cases j <;> simp <;> positivity
  · intro i
    fin_cases i
    · simp [Mech.F, Mech.R, ex1, Fin.prod_univ_two]; linear_combination ex1r x * e
    · simp [Mech.F, Mech.R, ex1, Fin.prod_univ_two]; linear_combination ex1r x * e
  · simp only [ex1, Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one, one_mul]
    unfold ex1r; field_simp; ring

/-- Le theoreme principal s'applique donc, sur tout `ℝ`, a une vraie courbe en volcan. -/
theorem ex1_concave : ConcaveOn ℝ Set.univ fun x => log (ex1r x) :=
  log_rate_concave ex1_single convex_univ fun x _ => ex1_steady x

/-- Adsorption dissociative reversible : `2* ⇌ 2A`, `A ⇌ *`, σ = (1, 2), θ = (1,1), r = 1. -/
noncomputable def ex2 : Mech (Fin 2) (Fin 2) where
  a := ![![2, 0], ![0, 1]]
  b := ![![0, 2], ![1, 0]]
  σ := ![1, 2]
  s := fun _ => 1
  S := 2
  A := ![2, 3]
  B := fun _ => 1
  α := fun _ => 0
  β := fun _ => 0

lemma ex2_single : ex2.Single ![2, 1] := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> intro i <;> fin_cases i <;>
    simp [ex2, Fin.sum_univ_two]

lemma ex2_steady (x : ℝ) : ex2.Steady x (fun _ => 1) 1 := by
  refine ⟨fun _ => one_pos, one_pos, ?_, ?_⟩
  · intro i; fin_cases i <;> simp [Mech.F, Mech.R, ex2] <;> norm_num
  · simp [ex2]

end Volcano
#print axioms Volcano.ex1_concave
#print axioms Volcano.ex2_steady
#print axioms Volcano.ex2_single
#check @Volcano.log_rate_concave
