/-
A second graph of the same order: Lean 4 / Mathlib v4.27.0 check of the combinatorial core of note.md.
`main_explicit` is Theorem 1' without the words "NP-hard" and "polynomial time": for each exact-cover
instance, the explicit graph `build` has properties 1-3, and its assembling pot realizes a non-isomorphic graph of the same order iff an exact cover exists.
Not checked here: NP-completeness of the starting problems, the running time of the construction,
Corollary 2, membership in NP, and everything in section 2. The synchronizing graph is a circular ladder for every q
(for q = 1 its rails are double edges; the note uses K_4 there).
-/
import Mathlib
open Finset

set_option linter.unusedSectionVars false
set_option linter.unusedSimpArgs false

namespace FlexTile

/-- A finite graph (loops and multiple edges allowed) with a labeling: edge `e` carries the
cohesive end `(lab e, true)` at `src e` and the complementary end `(lab e, false)` at `tgt e`. -/
structure LGraph (Λ : Type) where
  V : Type
  E : Type
  [fV : Fintype V]
  [dV : DecidableEq V]
  [fE : Fintype E]
  [dE : DecidableEq E]
  src : E → V
  tgt : E → V
  lab : E → Λ

attribute [instance] LGraph.fV LGraph.dV LGraph.fE LGraph.dE

namespace LGraph
variable {Λ : Type}

/-- The tile at a vertex: the multiset of its cohesive ends. -/
def tile (G : LGraph Λ) (v : G.V) : Multiset (Λ × Bool) :=
  (univ.filter (fun e => G.src e = v)).val.map (fun e => (G.lab e, true)) +
  (univ.filter (fun e => G.tgt e = v)).val.map (fun e => (G.lab e, false))

/-- The assembling pot: the set of tiles that occur in `G`. -/
def pot (G : LGraph Λ) : Set (Multiset (Λ × Bool)) := Set.range G.tile

/-- `H` (with its labeling) uses only tiles of `P`. -/
def UsesOnly (H : LGraph Λ) (P : Set (Multiset (Λ × Bool))) : Prop := ∀ v, H.tile v ∈ P

def order (G : LGraph Λ) : ℕ := Fintype.card G.V

/-- Isomorphism of the underlying graphs; labels and directions are ignored. -/
def Iso {Λ' : Type} (G : LGraph Λ) (H : LGraph Λ') : Prop :=
  ∃ (f : G.V ≃ H.V) (g : G.E ≃ H.E), ∀ e, s(H.src (g e), H.tgt (g e)) = s(f (G.src e), f (G.tgt e))

def Adj (G : LGraph Λ) (v w : G.V) : Prop := ∃ e, s(G.src e, G.tgt e) = s(v, w)

def Simple (G : LGraph Λ) : Prop :=
  (∀ e, G.src e ≠ G.tgt e) ∧ ∀ e e', s(G.src e, G.tgt e) = s(G.src e', G.tgt e') → e = e'

def Connected (G : LGraph Λ) : Prop := ∀ v w, Relation.EqvGen G.Adj v w

variable [DecidableEq Λ]

theorem count_true (G : LGraph Λ) (v : G.V) (a : Λ) :
    (G.tile v).count (a, true) = ∑ e, if G.src e = v ∧ G.lab e = a then 1 else 0 := by
  rw [tile, Multiset.count_add, Multiset.count_map, Multiset.count_map]
  rw [← Finset.card_filter]
  simp only [← Finset.filter_val, Finset.card_val, Finset.filter_filter]
  simp [eq_comm (a := a)]

theorem count_false (G : LGraph Λ) (v : G.V) (a : Λ) :
    (G.tile v).count (a, false) = ∑ e, if G.tgt e = v ∧ G.lab e = a then 1 else 0 := by
  rw [tile, Multiset.count_add, Multiset.count_map, Multiset.count_map]
  rw [← Finset.card_filter]
  simp only [← Finset.filter_val, Finset.card_val, Finset.filter_filter]
  simp [eq_comm (a := a)]

theorem mem_true (G : LGraph Λ) (v : G.V) (a : Λ) :
    (a, true) ∈ G.tile v ↔ ∃ e, G.src e = v ∧ G.lab e = a := by
  simp [tile, Multiset.mem_add, Multiset.mem_map]

theorem mem_false (G : LGraph Λ) (v : G.V) (a : Λ) :
    (a, false) ∈ G.tile v ↔ ∃ e, G.tgt e = v ∧ G.lab e = a := by
  simp [tile, Multiset.mem_add, Multiset.mem_map]

/-- Every label occurs as often as its complement. -/
theorem balance (H : LGraph Λ) (a : Λ) :
    ∑ v, (H.tile v).count (a, true) = ∑ v, (H.tile v).count (a, false) := by
  simp only [count_true, count_false]
  rw [Finset.sum_comm, Finset.sum_comm (s := (univ : Finset H.V))]
  refine Finset.sum_congr rfl fun e _ => ?_
  by_cases h : H.lab e = a <;> simp [h]

/-- If in `G` the source of an edge depends only on its label, and an edge is determined by
label and target, then `G` is the only graph with its numbers of tiles. -/
theorem iso_of_tiles (G H : LGraph Λ)
    (hA : ∀ e e', G.lab e = G.lab e' → G.src e = G.src e')
    (hB : ∀ e e', G.lab e = G.lab e' → G.tgt e = G.tgt e' → e = e')
    (f : H.V ≃ G.V) (hf : ∀ v, H.tile v = G.tile (f v)) : H.Iso G := by
  have h1 : ∀ e : H.E, ∃ e' : G.E, G.tgt e' = f (H.tgt e) ∧ G.lab e' = H.lab e := by
    intro e
    have : (H.lab e, false) ∈ H.tile (H.tgt e) := (mem_false _ _ _).2 ⟨e, rfl, rfl⟩
    rw [hf] at this; exact (mem_false _ _ _).1 this
  choose g hg1 hg2 using h1
  have hsrc : ∀ e, G.src (g e) = f (H.src e) := by
    intro e
    have : (H.lab e, true) ∈ H.tile (H.src e) := (mem_true _ _ _).2 ⟨e, rfl, rfl⟩
    rw [hf] at this
    obtain ⟨e'', h1, h2⟩ := (mem_true _ _ _).1 this
    rw [← h1]; exact hA _ _ ((hg2 e).trans h2.symm)
  have hinj : Function.Injective g := by
    intro e1 e2 h
    have hl : H.lab e1 = H.lab e2 := by rw [← hg2, ← hg2, h]
    have ht : H.tgt e1 = H.tgt e2 := f.injective (by rw [← hg1, ← hg1, h])
    have hc := congrArg (Multiset.count (H.lab e1, false)) (hf (H.tgt e1))
    rw [count_false, count_false, ← Finset.card_filter, ← Finset.card_filter] at hc
    have hle : (univ.filter fun e => G.tgt e = f (H.tgt e1) ∧ G.lab e = H.lab e1).card ≤ 1 := by
      rw [Finset.card_le_one]
      intro a ha b hb
      simp only [mem_filter, mem_univ, true_and] at ha hb
      exact hB _ _ (ha.2.trans hb.2.symm) (ha.1.trans hb.1.symm)
    rw [← hc, Finset.card_le_one] at hle
    exact hle e1 (by simp) e2 (by simp [hl, ht])
  have hsurj : Function.Surjective g := by
    intro e'
    have : (G.lab e', false) ∈ G.tile (f (f.symm (G.tgt e'))) :=
      (mem_false _ _ _).2 ⟨e', by simp, rfl⟩
    rw [← hf] at this
    obtain ⟨e, h1, h2⟩ := (mem_false _ _ _).1 this
    exact ⟨e, hB _ _ ((hg2 e).trans h2) (by rw [hg1, h1]; simp)⟩
  exact ⟨f, Equiv.ofBijective g ⟨hinj, hsurj⟩, fun e => by simp [hsrc, hg1]⟩

def HasTwins (G : LGraph Λ) : Prop := ∃ v w, v ≠ w ∧ ∀ z, G.Adj v z ↔ G.Adj w z

theorem Iso.adj {G H : LGraph Λ} {f : G.V ≃ H.V} {g : G.E ≃ H.E}
    (h : ∀ e, s(H.src (g e), H.tgt (g e)) = s(f (G.src e), f (G.tgt e))) (v w : G.V) :
    H.Adj (f v) (f w) ↔ G.Adj v w := by
  have key : ∀ e, s(H.src (g e), H.tgt (g e)) = s(f v, f w) ↔ s(G.src e, G.tgt e) = s(v, w) := by
    intro e; rw [h]; simp [Sym2.eq_iff]
  constructor
  · rintro ⟨e, he⟩
    exact ⟨g.symm e, (key _).1 (by simpa using he)⟩
  · rintro ⟨e, he⟩; exact ⟨g e, (key _).2 he⟩

theorem HasTwins.of_iso {G H : LGraph Λ} (h : G.Iso H) (ht : G.HasTwins) : H.HasTwins := by
  obtain ⟨f, g, h⟩ := h
  obtain ⟨v, w, hne, hz⟩ := ht
  refine ⟨f v, f w, fun h => hne (f.injective h), fun z => ?_⟩
  obtain ⟨z, rfl⟩ := f.surjective z
  rw [Iso.adj h, Iso.adj h]; exact hz z

end LGraph

/-! ### From a system of equations to a graph -/
section Build
variable {U : Type} [Fintype U] [DecidableEq U] {l : ℕ}

abbrev Lab (l : ℕ) := Fin (l + 1) ⊕ Fin (l + 1) ⊕ Fin l

/-- `inc u` lists the three equations that contain the unknown `u`. The graph `build inc r` has
`r u` vertices `S u`, and vertices `E i`, `Q i` for each equation. -/
def build (inc : U → Fin 3 → Fin (l + 1)) (r : U → ℕ) : LGraph (Lab l) where
  V := (Σ u, Fin (r u)) ⊕ Fin (l + 1) ⊕ Fin (l + 1)
  E := ((Σ u, Fin (r u)) × Fin 3) ⊕ Fin (l + 1) ⊕ Fin l
  src := Sum.elim (fun p => .inr (.inl (inc p.1.1 p.2)))
    (Sum.elim (fun i => .inr (.inl i)) (fun i => .inr (.inr i.castSucc)))
  tgt := Sum.elim (fun p => .inl p.1)
    (Sum.elim (fun i => .inr (.inr i)) (fun i => .inr (.inr i.succ)))
  lab := Sum.elim (fun p => .inl (inc p.1.1 p.2))
    (Sum.elim (fun i => .inr (.inl i)) (fun i => .inr (.inr i)))

/-- number of occurrences of `u` in equation `i` -/
def occ (inc : U → Fin 3 → Fin (l + 1)) (u : U) (i : Fin (l + 1)) : ℕ :=
  (univ.filter fun k => inc u k = i).card

/-- `r` solves the system: in each equation the sum of the unknowns is the number of terms. -/
def Sol (inc : U → Fin 3 → Fin (l + 1)) (r : U → ℕ) : Prop :=
  ∀ i, ∑ u, r u * occ inc u i = ∑ u, occ inc u i

variable (inc : U → Fin 3 → Fin (l + 1))

/-- number of ends `(a, b)` at the three kinds of vertices -/
def cS (u : U) : Lab l × Bool → ℕ
  | (.inl i, false) => occ inc u i
  | _ => 0
def cE (d : ℕ) (j : Fin (l + 1)) : Lab l × Bool → ℕ
  | (.inl i, true) => if i = j then d else 0
  | (.inr (.inl i), true) => if i = j then 1 else 0
  | _ => 0
def cQ (j : Fin (l + 1)) : Lab l × Bool → ℕ
  | (.inr (.inl i), false) => if i = j then 1 else 0
  | (.inr (.inr i), true) => if i.castSucc = j then 1 else 0
  | (.inr (.inr i), false) => if i.succ = j then 1 else 0
  | _ => 0

theorem sumE (r : U → ℕ) (F : (build inc r).E → ℕ) :
    ∑ e, F e = (∑ u, ∑ x : Fin (r u), ∑ k : Fin 3, F (.inl (⟨u, x⟩, k)))
      + (∑ i : Fin (l + 1), F (.inr (.inl i)) + ∑ i : Fin l, F (.inr (.inr i))) := by
  have : ∑ e, F e = ∑ e : ((Σ u, Fin (r u)) × Fin 3) ⊕ Fin (l + 1) ⊕ Fin l, F e := rfl
  rw [this, Fintype.sum_sum_type, Fintype.sum_sum_type, Fintype.sum_prod_type, Fintype.sum_sigma]

theorem occ_eq (u : U) (i : Fin (l + 1)) : occ inc u i = ∑ k, if inc u k = i then 1 else 0 := by
  rw [occ, Finset.card_filter]

theorem count_S (r : U → ℕ) (p : Σ u, Fin (r u)) (a : Lab l × Bool) :
    Multiset.count a ((build inc r).tile (.inl p)) = cS inc p.1 a := by
  obtain ⟨a, b⟩ := a
  obtain ⟨u, x⟩ := p
  cases b
  · rw [LGraph.count_false, sumE]
    rcases a with i | i | i
    · simp only [build, Sum.elim_inl, Sum.elim_inr, cS, occ_eq, Sum.inl.injEq, reduceCtorEq,
        false_and, if_false, Finset.sum_const_zero, add_zero]
      rw [Finset.sum_eq_single u, Finset.sum_eq_single x]
      · simp
      · intro y _ hy; simp [hy]
      · simp
      · intro u' _ hu'; simp [hu']
      · simp
    · simp [build, cS]
    · simp [build, cS]
  · rw [LGraph.count_true, sumE]
    rcases a with i | i | i <;> simp [build, cS]

theorem count_E (r : U → ℕ) (j : Fin (l + 1)) (a : Lab l × Bool) :
    Multiset.count a ((build inc r).tile (.inr (.inl j))) = cE (∑ u, r u * occ inc u j) j a := by
  obtain ⟨a, b⟩ := a
  cases b
  · rw [LGraph.count_false, sumE]
    rcases a with i | i | i <;> simp [build, cE]
  · rw [LGraph.count_true, sumE]
    rcases a with i | i | i
    · by_cases h : i = j
      · subst h; simp [build, cE, occ]
      · have : ∀ x, x = j → ¬ x = i := fun x hx hx' => h (hx'.symm.trans hx)
        simp +contextual [build, cE, h, this]
    · by_cases h : i = j
      · subst h; simp [build, cE]
      · have : ∀ x, x = j → ¬ x = i := fun x hx hx' => h (hx'.symm.trans hx)
        simp +contextual [build, cE, h, this, Ne.symm h]
    · simp [build, cE]

theorem count_Q (r : U → ℕ) (j : Fin (l + 1)) (a : Lab l × Bool) :
    Multiset.count a ((build inc r).tile (.inr (.inr j))) = cQ j a := by
  obtain ⟨a, b⟩ := a
  have aux : ∀ (m : ℕ) (f : Fin m → Fin (l + 1)) (i : Fin m),
      (∑ x, if f x = j ∧ x = i then 1 else 0) = if f i = j then 1 else 0 := by
    intro m f i
    rw [Finset.sum_eq_single i]
    · simp
    · intro y _ hy; simp [hy]
    · simp
  cases b
  · rw [LGraph.count_false, sumE]
    rcases a with i | i | i
    · simp [build, cQ]
    · simpa [build, cQ] using aux _ id i
    · simpa [build, cQ] using aux _ Fin.succ i
  · rw [LGraph.count_true, sumE]
    rcases a with i | i | i
    · simp [build, cQ]
    · simp [build, cQ]
    · simpa [build, cQ] using aux _ Fin.castSucc i

theorem sum_occ (u : U) : ∑ i, occ inc u i = 3 := by
  simp only [occ, Finset.card_filter]
  rw [Finset.sum_comm]; simp

theorem Sol.sum_eq {r : U → ℕ} {h : ℕ}
    (hr : ∀ i, ∑ u, r u * occ inc u i = h * ∑ u, occ inc u i) :
    ∑ u, r u = h * Fintype.card U := by
  have : ∑ i, ∑ u, r u * occ inc u i = ∑ i, h * ∑ u, occ inc u i :=
    Finset.sum_congr rfl fun i _ => hr i
  rw [← Finset.mul_sum, Finset.sum_comm, Finset.sum_comm (s := univ) (t := univ) (f := fun i u => occ inc u i)] at this
  simp only [← Finset.mul_sum, sum_occ, Finset.sum_const, Finset.card_univ, smul_eq_mul] at this
  rw [← Finset.sum_mul] at this
  nlinarith

theorem build_uses {r : U → ℕ} (hr : Sol inc r) :
    (build inc r).UsesOnly (build inc fun _ => 1).pot := by
  rintro (p | j | j)
  · exact ⟨.inl ⟨p.1, 0⟩, Multiset.ext.2 fun a => by rw [count_S, count_S]⟩
  · exact ⟨.inr (.inl j), Multiset.ext.2 fun a => by rw [count_E, count_E, hr j]; simp⟩
  · exact ⟨.inr (.inr j), Multiset.ext.2 fun a => by rw [count_Q, count_Q]⟩

theorem order_build (r : U → ℕ) : (build inc r).order = ∑ u, r u + 2 * (l + 1) := by
  simp [LGraph.order, build]; ring

/-- Lemma 4 (a), (b): counting tiles in an arbitrary graph realized by the pot. -/
theorem realized {H : LGraph (Lab l)} (hH : H.UsesOnly (build inc fun _ => 1).pot) :
    ∃ (τ : H.V → (build inc fun _ => 1).V) (h : ℕ),
      (∀ v, H.tile v = (build inc fun _ => 1).tile (τ v)) ∧
      (∀ i, ∑ u, (univ.filter fun v => τ v = .inl ⟨u, 0⟩).card * occ inc u i
        = h * ∑ u, occ inc u i) ∧
      (∀ j, (univ.filter fun v => τ v = .inr j).card = h) ∧
      H.order = h * (build inc fun _ => 1).order := by
  choose τ hτ using hH
  let R : (build inc fun _ => 1).V → ℕ := fun t => (univ.filter fun v => τ v = t).card
  have fib : ∀ F : (build inc fun _ => 1).V → ℕ, ∑ v, F (τ v) = ∑ t, R t * F t := by
    intro F
    rw [← Finset.sum_fiberwise_of_maps_to (s := univ) (t := univ) (g := τ) (fun _ _ => mem_univ _)]
    refine Finset.sum_congr rfl fun t _ => ?_
    rw [Finset.sum_congr rfl (g := fun _ => F t) (fun v hv => by rw [(mem_filter.1 hv).2])]
    simp [R]
  have bal : ∀ a, ∑ t, R t * ((build inc fun _ => 1).tile t).count (a, true)
      = ∑ t, R t * ((build inc fun _ => 1).tile t).count (a, false) := by
    intro a
    rw [← fib fun t => ((build inc fun _ => 1).tile t).count (a, true),
      ← fib fun t => ((build inc fun _ => 1).tile t).count (a, false)]
    simp only [hτ]; exact H.balance a
  have spl : ∀ F : (build inc fun _ => 1).V → ℕ, ∑ t, F t
      = ∑ u, F (.inl ⟨u, 0⟩) + (∑ j, F (.inr (.inl j)) + ∑ j, F (.inr (.inr j))) := by
    intro F
    have : ∑ t, F t = ∑ t : (Σ _ : U, Fin 1) ⊕ Fin (l + 1) ⊕ Fin (l + 1), F t := rfl
    rw [this, Fintype.sum_sum_type, Fintype.sum_sum_type, Fintype.sum_sigma]; simp
  have hc : ∀ i, R (.inr (.inl i)) = R (.inr (.inr i)) := by
    intro i
    have := bal (.inr (.inl i))
    rw [spl, spl] at this
    simpa [count_S, count_E, count_Q, cS, cE, cQ] using this
  have hp : ∀ i : Fin l, R (.inr (.inr i.castSucc)) = R (.inr (.inr i.succ)) := by
    intro i
    have := bal (.inr (.inr i))
    rw [spl, spl] at this
    simpa [count_S, count_E, count_Q, cS, cE, cQ] using this
  have hQ : ∀ i, R (.inr (.inr i)) = R (.inr (.inr 0)) := by
    intro i
    induction i using Fin.induction with
    | zero => rfl
    | succ i ih => rw [← hp, ih]
  set h := R (.inr (.inr 0)) with hh
  have hx : ∀ i, ∑ u, R (.inl ⟨u, 0⟩) * occ inc u i = h * ∑ u, occ inc u i := by
    intro i
    have := bal (.inl i)
    rw [spl, spl] at this
    simp [count_S, count_E, count_Q, cS, cE, cQ, hc, hQ] at this
    exact this.symm
  refine ⟨τ, h, fun v => (hτ v).symm, hx, ?_, ?_⟩
  · rintro (j | j)
    · exact (hc j).trans (hQ j)
    · exact hQ j
  · have h1 : H.order = ∑ t, R t := by
      have := fib fun _ => 1
      simpa [LGraph.order] using this
    rw [h1, spl, Sol.sum_eq inc hx, order_build]
    simp only [hc, hQ]; simp; ring

theorem tile_card (G : LGraph (Lab l)) (v : G.V) :
    Multiset.card (G.tile v) = (univ.filter fun e => G.src e = v).card
      + (univ.filter fun e => G.tgt e = v).card := by
  simp only [LGraph.tile, Multiset.card_add, Multiset.card_map, Finset.card_val]

variable (hinj : ∀ u, Function.Injective (inc u))
  (huniq : ∀ u u', Set.range (inc u) = Set.range (inc u') → u = u')

theorem adj_SE (r : U → ℕ) (p : Σ u, Fin (r u)) (z) :
    (build inc r).Adj (.inl p) z ↔ ∃ k, z = .inr (.inl (inc p.1 k)) := by
  constructor
  · rintro ⟨(⟨p', k⟩ | i | i), he⟩
    · simp [build, Sym2.eq_iff] at he
      obtain ⟨h1, rfl⟩ := he; exact ⟨k, h1.symm⟩
    · simp [build, Sym2.eq_iff] at he
    · simp [build, Sym2.eq_iff] at he
  · rintro ⟨k, rfl⟩
    exact ⟨.inl (p, k), by simp [build, Sym2.eq_iff]⟩

theorem adj_SE' (r : U → ℕ) (p : Σ u, Fin (r u)) (i) :
    (build inc r).Adj (.inl p) (.inr (.inl i)) ↔ i ∈ Set.range (inc p.1) := by
  rw [adj_SE]
  constructor
  · rintro ⟨k, hk⟩; exact ⟨k, (Sum.inl.inj (Sum.inr.inj hk)).symm⟩
  · rintro ⟨k, rfl⟩; exact ⟨k, rfl⟩

theorem adj_SQ (r : U → ℕ) (p : Σ u, Fin (r u)) (i) :
    ¬ (build inc r).Adj (.inl p) (.inr (.inr i)) := by
  rw [adj_SE]
  rintro ⟨k, hk⟩; cases hk

theorem adj_EQ (r : U → ℕ) (i j) :
    (build inc r).Adj (.inr (.inl i)) (.inr (.inr j)) ↔ i = j := by
  constructor
  · rintro ⟨(⟨p', k⟩ | i | i), he⟩
    · simp [build, Sym2.eq_iff] at he
    · simp [build, Sym2.eq_iff] at he
      exact he.1.symm.trans he.2
    · simp [build, Sym2.eq_iff] at he
  · rintro rfl
    exact ⟨.inr (.inl i), by simp [build]⟩

theorem adj_QE (r : U → ℕ) (i j) :
    (build inc r).Adj (.inr (.inr j)) (.inr (.inl i)) ↔ i = j := by
  rw [← adj_EQ inc r i j]
  constructor <;> rintro ⟨e, he⟩ <;> exact ⟨e, he.trans Sym2.eq_swap⟩

theorem adj_EE (r : U → ℕ) (i j) :
    ¬ (build inc r).Adj (.inr (.inl i)) (.inr (.inl j)) := by
  rintro ⟨(⟨p', k⟩ | i | i), he⟩ <;> simp [build, Sym2.eq_iff] at he

include hinj in
theorem SQ_aux (v : (Σ _ : U, Fin 1)) (j)
    (hz : ∀ z, (build inc fun _ => 1).Adj (.inl v) z ↔ (build inc fun _ => 1).Adj (.inr (.inr j)) z) :
    False := by
  have h2 : ∀ k, inc v.1 k = j := fun k =>
    (adj_QE inc _ _ _).1 ((hz (.inr (.inl (inc v.1 k)))).1 ((adj_SE inc _ _ _).2 ⟨k, rfl⟩))
  exact absurd (hinj v.1 ((h2 0).trans (h2 1).symm)) (by decide)

include hinj huniq in
/-- Lemma 4 (c), first half. -/
theorem no_twins : ¬ (build inc fun _ => 1).HasTwins := by
  rintro ⟨v, w, hne, hz⟩
  rcases v with v | i | i <;> rcases w with w | j | j
  · apply hne
    obtain ⟨u, x⟩ := v
    obtain ⟨u', x'⟩ := w
    have : u = u' := by
      apply huniq; ext i
      have := hz (.inr (.inl i))
      rwa [adj_SE', adj_SE'] at this
    subst this; rw [Subsingleton.elim x x']
  · have := (hz (.inr (.inr j))).2 ((adj_EQ inc _ _ _).2 rfl)
    exact adj_SQ inc _ _ _ this
  · exact SQ_aux inc hinj v j hz
  · have := (hz (.inr (.inr i))).1 ((adj_EQ inc _ _ _).2 rfl)
    exact adj_SQ inc _ _ _ this
  · have := (hz (.inr (.inr i))).1 ((adj_EQ inc _ _ _).2 rfl)
    rw [adj_EQ] at this; exact hne (by rw [this])
  · exact adj_EE inc _ _ _ ((hz (.inr (.inl j))).2 ((adj_QE inc _ _ _).2 rfl))
  · exact SQ_aux inc hinj w i fun z => (hz z).symm
  · exact adj_EE inc _ _ _ ((hz (.inr (.inl i))).1 ((adj_QE inc _ _ _).2 rfl))
  · have := (hz (.inr (.inl i))).1 ((adj_QE inc _ _ _).2 rfl)
    rw [adj_QE] at this; exact hne (by rw [this])

/-- Lemma 4 (c), second half. -/
theorem twins {r : U → ℕ} (u : U) (h : 2 ≤ r u) : (build inc r).HasTwins := by
  refine ⟨.inl ⟨u, ⟨0, by omega⟩⟩, .inl ⟨u, ⟨1, by omega⟩⟩, ?_, fun z => ?_⟩
  · intro h
    have := Sum.inl.inj h
    simp at this
  · rw [adj_SE, adj_SE]

include hinj huniq in
/-- Lemma 4: a second graph of the same order exists iff the system has a second solution. -/
theorem second_graph_iff :
    (∃ H : LGraph (Lab l), H.UsesOnly (build inc fun _ => 1).pot ∧
      H.order = (build inc fun _ => 1).order ∧ ¬ (build inc fun _ => 1).Iso H) ↔
    ∃ r : U → ℕ, Sol inc r ∧ r ≠ fun _ => 1 := by
  constructor
  · rintro ⟨H, hH, ho, hiso⟩
    obtain ⟨τ, h, h1, h2, h3, h4⟩ := realized inc hH
    have hpos : 0 < (build inc fun _ => 1).order := by rw [order_build]; omega
    have hh : h = 1 := by
      rw [ho] at h4
      exact (Nat.eq_of_mul_eq_mul_right hpos (by rw [one_mul]; exact h4)).symm
    subst hh
    refine ⟨fun u => (univ.filter fun v => τ v = .inl ⟨u, 0⟩).card,
      fun i => (h2 i).trans (one_mul _), fun hr => hiso ?_⟩
    have hbij : Function.Bijective τ := by
      have hf : ∀ t, (univ.filter fun v => τ v = t).card = 1 := by
        rintro (⟨u, x⟩ | j)
        · rw [Subsingleton.elim x 0]; exact congrFun hr u
        · exact h3 j
      constructor
      · intro a b hab
        obtain ⟨c, hc⟩ := Finset.card_eq_one.1 (hf (τ b))
        have ha : a ∈ ({c} : Finset _) := hc ▸ by simp [hab]
        have hb : b ∈ ({c} : Finset _) := hc ▸ by simp
        rw [Finset.mem_singleton.1 ha, Finset.mem_singleton.1 hb]
      · intro t
        obtain ⟨c, hc⟩ := Finset.card_eq_one.1 (hf t)
        have : c ∈ univ.filter fun v => τ v = t := hc ▸ Finset.mem_singleton_self c
        exact ⟨c, (mem_filter.1 this).2⟩
    have hI := LGraph.iso_of_tiles (build inc fun _ => 1) H ?_ ?_ (Equiv.ofBijective τ hbij) h1
    · obtain ⟨f, g, hfg⟩ := hI
      refine ⟨f.symm, g.symm, fun e => ?_⟩
      have := congrArg (Sym2.map f.symm) (hfg (g.symm e))
      simpa using this.symm
    · rintro (⟨p, k⟩ | i | i) (⟨p', k'⟩ | i' | i') he
      · exact congrArg (fun i => Sum.inr (Sum.inl i)) (Sum.inl.inj he)
      · cases he
      · cases he
      · cases he
      · exact congrArg (fun i => Sum.inr (Sum.inl i)) (Sum.inl.inj (Sum.inr.inj he))
      · cases he
      · cases he
      · cases he
      · exact congrArg (fun i : Fin l => Sum.inr (Sum.inr i.castSucc)) (Sum.inr.inj (Sum.inr.inj he))
    · rintro (⟨p, k⟩ | i | i) (⟨p', k'⟩ | i' | i') he ht
      · obtain rfl : p = p' := Sum.inl.inj ht
        have hk : k = k' := hinj _ (Sum.inl.inj he)
        rw [hk]
      · cases he
      · cases he
      · cases he
      · rw [Sum.inl.inj (Sum.inr.inj he)]
      · cases he
      · cases he
      · cases he
      · rw [Sum.inr.inj (Sum.inr.inj he)]
  · rintro ⟨r, hr, hne⟩
    have hs : ∑ u, r u = Fintype.card U := by
      simpa using Sol.sum_eq inc (h := 1) (fun i => (hr i).trans (one_mul _).symm)
    refine ⟨build inc r, build_uses inc hr, ?_, fun hiso => ?_⟩
    · rw [order_build, order_build, hs]; simp
    · have : ∃ u, 2 ≤ r u := by
        by_contra hcon
        push_neg at hcon
        apply hne
        have hle : ∀ u ∈ (univ : Finset U), r u ≤ 1 := fun u _ => by have := hcon u; omega
        have := (Finset.sum_eq_sum_iff_of_le hle).1 (by simpa using hs)
        exact funext fun u => this u (mem_univ u)
      obtain ⟨u, hu⟩ := this
      obtain ⟨f, g, hfg⟩ := hiso
      refine no_twins inc hinj huniq (LGraph.HasTwins.of_iso ⟨f.symm, g.symm, fun e => ?_⟩ (twins inc u hu))
      have := congrArg (Sym2.map f.symm) (hfg (g.symm e))
      simpa using this.symm

/-- Lemma 4 (a): nothing smaller. -/
theorem nothing_smaller {H : LGraph (Lab l)} (hH : H.UsesOnly (build inc fun _ => 1).pot)
    [Nonempty H.V] : (build inc fun _ => 1).order ≤ H.order := by
  obtain ⟨τ, h, -, -, -, h4⟩ := realized inc hH
  have : 0 < H.order := Fintype.card_pos
  rw [h4] at this ⊢
  exact Nat.le_mul_of_pos_left _ (Nat.pos_of_mul_pos_right this)

include huniq in
theorem tiles_distinct : Function.Injective (build inc fun _ => 1).tile := by
  intro v w h
  have hc := fun a => congrArg (Multiset.count a) h
  rcases v with ⟨u, x⟩ | i | i <;> rcases w with ⟨u', x'⟩ | j | j
  · have : u = u' := by
      apply huniq; ext i
      have h0 := hc (.inl i, false)
      rw [count_S, count_S] at h0
      simp only [cS, occ] at h0
      have e : ∀ u, i ∈ Set.range (inc u) ↔ 0 < (univ.filter fun k => inc u k = i).card := by
        intro u; rw [Finset.card_pos]
        exact ⟨fun ⟨k, hk⟩ => ⟨k, by simp [hk]⟩, fun ⟨k, hk⟩ => ⟨k, (mem_filter.1 hk).2⟩⟩
      rw [e, e, h0]
    subst this; rw [Subsingleton.elim x x']
  · have := hc (.inr (.inl j), true); rw [count_S, count_E] at this; simp [cS, cE] at this
  · have := hc (.inr (.inl j), false); rw [count_S, count_Q] at this; simp [cS, cQ] at this
  · have := hc (.inr (.inl i), true); rw [count_S, count_E] at this; simp [cS, cE] at this
  · have := hc (.inr (.inl i), true); rw [count_E, count_E] at this
    simp [cE] at this; rw [this]
  · have := hc (.inr (.inl i), true); rw [count_E, count_Q] at this; simp [cE, cQ] at this
  · have := hc (.inr (.inl i), false); rw [count_S, count_Q] at this; simp [cS, cQ] at this
  · have := hc (.inr (.inl j), true); rw [count_E, count_Q] at this; simp [cE, cQ] at this
  · have := hc (.inr (.inl i), false); rw [count_Q, count_Q] at this
    simp [cQ] at this; rw [this]

include hinj in
theorem build_simple (r : U → ℕ) : (build inc r).Simple := by
  constructor
  · rintro (⟨p, k⟩ | i | i) <;> simp [build, Fin.ext_iff]
  · rintro (⟨p, k⟩ | i | i) (⟨p', k'⟩ | i' | i') he
    · simp only [build, Sum.elim_inl, Sum.elim_inr, Sym2.eq_iff, Sum.inl.injEq, Sum.inr.injEq, reduceCtorEq,
        and_false, false_and, or_false] at he
      obtain ⟨h1, rfl⟩ := he; rw [hinj _ h1]
    all_goals simp [build, Sym2.eq_iff] at he
    · rw [he]
    · rcases he with he | he
      · rw [he]
      · have h1 := congrArg Fin.val he.1
        have h2 := congrArg Fin.val he.2
        simp at h1 h2; omega

theorem build_connected (r : U → ℕ) : (build inc r).Connected := by
  have hQ : ∀ i, Relation.EqvGen (build inc r).Adj (.inr (.inr i)) (.inr (.inr 0)) := by
    intro i
    induction i using Fin.induction with
    | zero => exact .refl _
    | succ i ih =>
      exact .trans _ _ _ (.symm _ _ (.rel _ _ ⟨.inr (.inr i), rfl⟩)) ih
  have hE : ∀ i, Relation.EqvGen (build inc r).Adj (.inr (.inl i)) (.inr (.inr 0)) := fun i =>
    .trans _ _ _ (.rel _ _ ((adj_EQ inc r i i).2 rfl)) (hQ i)
  have hall : ∀ v, Relation.EqvGen (build inc r).Adj v (.inr (.inr 0)) := by
    rintro (p | i | i)
    · exact .trans _ _ _ (.rel _ _ ((adj_SE inc r p _).2 ⟨0, rfl⟩)) (hE _)
    · exact hE i
    · exact hQ i
  exact fun v w => .trans _ _ _ (hall v) (.symm _ _ (hall w))

/-- Each vertex has at most `d + 1` arms (and at most 3 for the `S` and `Q` vertices). -/
theorem degree_le {d : ℕ} (hd : 2 ≤ d) (hs : ∀ i, ∑ u, occ inc u i ≤ d) (v) :
    Multiset.card ((build inc fun _ => 1).tile v) ≤ d + 1 := by
  rw [tile_card, Finset.card_filter, Finset.card_filter, sumE, sumE]
  have one : ∀ (m : ℕ) (f : Fin m → Fin (l + 1)) (_ : Function.Injective f) (i),
      (∑ x, if f x = i then 1 else 0) ≤ 1 := by
    intro m f hf i
    rw [← Finset.card_filter, Finset.card_le_one]
    intro a ha b hb; simp at ha hb; exact hf (ha.trans hb.symm)
  rcases v with ⟨u, x⟩ | i | i
  · simp only [build, Sum.elim_inl, Sum.elim_inr, Sum.inl.injEq, reduceCtorEq, if_false,
      Finset.sum_const_zero, add_zero, zero_add]
    rw [Finset.sum_eq_single u]
    · simp [Subsingleton.elim _ x]; omega
    · intro u' _ hu'; simp [hu']
    · simp
  · have := hs i
    simp only [occ_eq] at this
    simp [build] at this ⊢
    omega
  · have h1 := one _ Fin.castSucc (Fin.castSucc_injective l) i
    have h2 := one _ Fin.succ (Fin.succ_injective l) i
    simp [build] at h1 h2 ⊢
    omega

end Build
end FlexTile

namespace FlexTile
open Finset

/-! ### From exact cover to a system of equations -/

/-- An instance: `n` elements, `n` triples `T s`, each element in exactly three triples. -/
structure Inst (n : ℕ) where
  T : Fin n → Fin 3 → Fin n
  inj : ∀ s, Function.Injective (T s)
  three : ∀ i, (univ.filter fun s => ∃ j, T s j = i).card = 3

/-- Some set of triples covers each element exactly once. -/
def Inst.ExactCover {n : ℕ} (I : Inst n) : Prop :=
  ∃ C : Finset (Fin n), ∀ i, ∃! s, s ∈ C ∧ ∃ j, I.T s j = i

inductive Unk (n r : ℕ)
  | W (s : Fin n) | N (s : Fin n) (c : Bool) (j : Fin 3) | P (s : Fin n) (c : Bool)
  | u (c : Bool) (i : Fin n) | v (c : Bool) (i : Fin n) | g (c : Bool) (i : Fin n)
  | m (x : Fin r × Bool)
  deriving DecidableEq, Fintype

inductive Eqn (n : ℕ)
  | EW (s : Fin n) (k : Fin 3) | EP (s : Fin n) (c : Bool) (j : Fin 3)
  | E1 (c : Bool) (i : Fin n) | E2 (c : Bool) (i : Fin n) (b : Bool) | E3 (c : Bool) (i : Fin n)
  | EK (c : Bool) (i : Fin n) (b : Bool)
  deriving DecidableEq, Fintype

section Red
variable {n r : ℕ}

/-- Auxiliary bijections: `o` numbers the three occurrences of each element, `φ` matches the
unknowns `g` with the edges of the circular ladder (rails `inl (j, b)`, rungs `inr j`). -/
structure Data (I : Inst n) (r : ℕ) where
  o : Fin n × Fin 3 ≃ Fin n × Fin 3
  ho : ∀ s j, (o (s, j)).1 = I.T s j
  φ : Bool × Fin n ≃ (Fin r × Bool) ⊕ Fin r

variable {I : Inst n}

theorem exists_data (I : Inst n) (h : 3 * r = 2 * n) : Nonempty (Data I r) := by
  have hc : ∀ i, Fintype.card {p : Fin n × Fin 3 // I.T p.1 p.2 = i} = Fintype.card (Fin 3) := by
    intro i
    rw [Fintype.card_fin, Fintype.card_subtype]
    refine Eq.trans ?_ (I.three i)
    refine Finset.card_bij (fun p _ => p.1) ?_ ?_ ?_
    · intro p hp; simp at hp ⊢; exact ⟨_, hp⟩
    · rintro ⟨s, j⟩ h1 ⟨s', j'⟩ h2 (rfl : s = s')
      simp at h1 h2; rw [I.inj s (h1.trans h2.symm)]
    · intro s hs; simp at hs; obtain ⟨j, hj⟩ := hs
      exact ⟨(s, j), by simp [hj], rfl⟩
  let e := fun i => Fintype.equivOfCardEq (hc i)
  refine ⟨⟨(Equiv.sigmaFiberEquiv fun p : Fin n × Fin 3 => I.T p.1 p.2).symm.trans
    ((Equiv.sigmaCongrRight e).trans (Equiv.sigmaEquivProd _ _)), fun s j => rfl,
    Fintype.equivOfCardEq ?_⟩⟩
  simp; omega

/-- which of the three equations `EW s k` contains `N s c j` -/
def row : Bool → Fin 3 → Fin 3
  | false, 0 => 0 | false, 1 => 0 | false, 2 => 1
  | true, 0 => 1 | true, 1 => 2 | true, 2 => 2

/-- the element equation that contains the `k`-th occurrence of `i` -/
def elt (c : Bool) : Fin n × Fin 3 → Eqn n
  | (i, 0) => .E1 c i | (i, 1) => .E1 c i | (i, 2) => .E3 c i

/-- the edges at a vertex of the ladder, with the end where they meet it -/
def dart (x : Fin r × Bool) : Fin 3 → ((Fin r × Bool) ⊕ Fin r) × Bool
  | 0 => (.inl x, false) | 1 => (.inl ((finRotate r).symm x.1, x.2), true) | 2 => (.inr x.1, x.2)

/-- the end of an edge of the ladder -/
def fin' : ((Fin r × Bool) ⊕ Fin r) × Bool → Fin r × Bool
  | (.inl x, false) => x | (.inl x, true) => (finRotate r x.1, x.2) | (.inr j, b) => (j, b)
def slot : ((Fin r × Bool) ⊕ Fin r) × Bool → Fin 3
  | (.inl _, false) => 0 | (.inl _, true) => 1 | (.inr _, _) => 2

def Data.edgeEq (D : Data I r) (p : ((Fin r × Bool) ⊕ Fin r) × Bool) : Eqn n :=
  .EK (D.φ.symm p.1).1 (D.φ.symm p.1).2 p.2

/-- the three equations containing each unknown -/
def Data.inc (D : Data I r) : Unk n r → Fin 3 → Eqn n
  | .W s, k => .EW s k
  | .N s c j, 0 => .EW s (row c j)
  | .N s c j, 1 => .EP s c j
  | .N s c j, 2 => elt c (D.o (s, j))
  | .P s c, k => .EP s c k
  | .u c i, 0 => .E1 c i
  | .u c i, 1 => .E2 c i false
  | .u c i, 2 => .E2 c i true
  | .v c i, 0 => .E3 c i
  | .v c i, 1 => .E2 c i false
  | .v c i, 2 => .E2 c i true
  | .g c i, 0 => .E3 c i
  | .g c i, 1 => .EK c i false
  | .g c i, 2 => .EK c i true
  | .m x, k => D.edgeEq (dart x k)

theorem elt_ne (c) (p : Fin n × Fin 3) : (∀ s k, elt c p ≠ .EW s k) ∧ (∀ s d j, elt c p ≠ .EP s d j)
    ∧ (∀ d i b, elt c p ≠ .E2 d i b) ∧ (∀ d i b, elt c p ≠ .EK d i b) := by
  obtain ⟨i, k⟩ := p
  fin_cases k <;> simp [elt]

theorem inc_inj (D : Data I r) (u) : Function.Injective (D.inc u) := by
  intro k k' h
  cases u with
  | W s => simpa [Data.inc] using h
  | P s c => simpa [Data.inc] using h
  | N s c j =>
    have := elt_ne c (D.o (s, j))
    fin_cases k <;> fin_cases k' <;> simp [Data.inc] at h ⊢
    · exact this.1 _ _ h.symm
    · exact this.2.1 _ _ _ h.symm
    · exact this.1 _ _ h
    · exact this.2.1 _ _ _ h
  | u c i => fin_cases k <;> fin_cases k' <;> simp [Data.inc] at h ⊢
  | v c i => fin_cases k <;> fin_cases k' <;> simp [Data.inc] at h ⊢
  | g c i => fin_cases k <;> fin_cases k' <;> simp [Data.inc] at h ⊢
  | m x =>
    simp only [Data.inc, Data.edgeEq, Eqn.EK.injEq] at h
    have h1 : (dart x k).1 = (dart x k').1 := D.φ.symm.injective (Prod.ext h.1 h.2.1)
    have h2 := h.2.2
    fin_cases k <;> fin_cases k' <;> simp [dart] at h1 h2 ⊢

theorem fin'_dart (x : Fin r × Bool) (k) : fin' (dart x k) = x := by
  obtain ⟨j, b⟩ := x
  fin_cases k <;> simp [dart, fin']

theorem slot_dart (x : Fin r × Bool) (k) : slot (dart x k) = k := by
  fin_cases k <;> simp [dart, slot]

theorem dart_fin' (p : ((Fin r × Bool) ⊕ Fin r) × Bool) : dart (fin' p) (slot p) = p := by
  obtain ⟨⟨j, b⟩ | j, c⟩ := p <;> cases c <;> simp [dart, fin', slot]

theorem edgeEq_inj (D : Data I r) : Function.Injective D.edgeEq := by
  intro p p' h
  simp only [Data.edgeEq, Eqn.EK.injEq] at h
  exact Prod.ext (D.φ.symm.injective (Prod.ext h.1 h.2.1)) h.2.2

theorem inc_uniq (D : Data I r) (u u') (h : Set.range (D.inc u) = Set.range (D.inc u')) :
    u = u' := by
  have H : ∀ e, (∃ k, D.inc u k = e) → ∃ k, D.inc u' k = e := fun e he => by
    have : e ∈ Set.range (D.inc u') := h ▸ he
    exact this
  have H' : ∀ e, (∃ k, D.inc u' k = e) → ∃ k, D.inc u k = e := fun e he => by
    have : e ∈ Set.range (D.inc u) := h ▸ he
    exact this
  clear h
  -- which unknowns have an equation of a given shape
  have w : ∀ u s, (∃ k, D.inc u k = .EW s 0) → (∃ k, D.inc u k = .EW s 1) → u = .W s := by
    rintro u s ⟨k, hk⟩ ⟨k', hk'⟩
    cases u with
    | N s' c j =>
      have := (elt_ne c (D.o (s', j))).1
      fin_cases k <;> simp [Data.inc, this] at hk
      fin_cases k' <;> simp [Data.inc, this] at hk'
      rw [hk.2] at hk'; simp at hk'
    | W s' => simp [Data.inc] at hk; rw [hk.1]
    | _ => fin_cases k <;> simp [Data.inc, Data.edgeEq] at hk
  have n1 : ∀ u s c j, (∃ k, D.inc u k = .EP s c j) → u = .N s c j ∨ u = .P s c := by
    rintro u s c j ⟨k, hk⟩
    cases u with
    | N s' c' j' =>
      have := (elt_ne c' (D.o (s', j'))).2.1
      fin_cases k <;> simp [Data.inc, this] at hk
      left; rw [hk.1, hk.2.1, hk.2.2]
    | P s' c' => simp [Data.inc] at hk; right; rw [hk.1, hk.2.1]
    | _ => fin_cases k <;> simp [Data.inc, Data.edgeEq] at hk
  have n2 : ∀ u c i, (∃ k, D.inc u k = .E2 c i false) → u = .u c i ∨ u = .v c i := by
    rintro u c i ⟨k, hk⟩
    cases u with
    | N s' c' j' =>
      have := (elt_ne c' (D.o (s', j'))).2.2.1
      fin_cases k <;> simp [Data.inc, this] at hk
    | u c' i' => fin_cases k <;> simp [Data.inc] at hk; left; rw [hk.1, hk.2]
    | v c' i' => fin_cases k <;> simp [Data.inc] at hk; right; rw [hk.1, hk.2]
    | _ => fin_cases k <;> simp [Data.inc, Data.edgeEq] at hk
  have n3 : ∀ u c i, (∃ k, D.inc u k = .EK c i false) → u = .g c i ∨ ∃ y, u = .m y := by
    rintro u c i ⟨k, hk⟩
    cases u with
    | N s' c' j' =>
      have := (elt_ne c' (D.o (s', j'))).2.2.2
      fin_cases k <;> simp [Data.inc, this] at hk
    | g c' i' => fin_cases k <;> simp [Data.inc] at hk; left; rw [hk.1, hk.2]
    | m y => exact .inr ⟨y, rfl⟩
    | _ => fin_cases k <;> simp [Data.inc] at hk
  cases u with
  | W s => exact (w u' s (H _ ⟨0, rfl⟩) (H _ ⟨1, rfl⟩)).symm
  | N s c j =>
    rcases n1 u' s c j (H _ ⟨1, rfl⟩) with h | h
    · exact h.symm
    · subst h
      obtain ⟨k, hk⟩ := H _ ⟨0, rfl⟩
      simp [Data.inc] at hk
  | P s c =>
    rcases n1 u' s c 0 (H _ ⟨0, rfl⟩) with h | h
    · rcases n1 u' s c 1 (H _ ⟨1, rfl⟩) with h' | h'
      · rw [h] at h'; simp at h'
      · exact h'.symm
    · exact h.symm
  | u c i =>
    rcases n2 u' c i (H _ ⟨1, rfl⟩) with h | h
    · exact h.symm
    · subst h
      obtain ⟨k, hk⟩ := H _ ⟨0, rfl⟩
      fin_cases k <;> simp [Data.inc] at hk
  | v c i =>
    rcases n2 u' c i (H _ ⟨1, rfl⟩) with h | h
    · subst h
      obtain ⟨k, hk⟩ := H _ ⟨0, rfl⟩
      fin_cases k <;> simp [Data.inc] at hk
    · exact h.symm
  | g c i =>
    rcases n3 u' c i (H _ ⟨1, rfl⟩) with h | ⟨y, h⟩
    · exact h.symm
    · subst h
      obtain ⟨k, hk⟩ := H _ ⟨0, rfl⟩
      simp [Data.inc, Data.edgeEq] at hk
  | m x =>
    obtain ⟨k, hk⟩ := H _ ⟨0, rfl⟩
    cases u' with
    | m x' =>
      have := edgeEq_inj D hk
      rw [← fin'_dart x 0, ← this, fin'_dart]
    | N s' c' j' =>
      have := (elt_ne c' (D.o (s', j'))).2.2.2
      fin_cases k <;> simp [Data.inc, Data.edgeEq, this] at hk
    | g c i =>
      obtain ⟨k, hk⟩ := H' _ ⟨0, rfl⟩
      simp [Data.inc, Data.edgeEq] at hk
    | _ => fin_cases k <;> simp [Data.inc, Data.edgeEq] at hk

/-- sum over the terms of an equation -/
def Data.lhs (D : Data I r) (x : Unk n r → ℕ) (e : Eqn n) : ℕ :=
  ∑ p : Unk n r × Fin 3, if D.inc p.1 p.2 = e then x p.1 else 0

theorem lhs_of (D : Data I r) (x : Unk n r → ℕ) (e : Eqn n) (S : Finset (Unk n r × Fin 3))
    (h : ∀ p, D.inc p.1 p.2 = e ↔ p ∈ S) : D.lhs x e = ∑ p ∈ S, x p.1 := by
  simp only [Data.lhs, h]; simp

/-- the unknown `N` that stands for the `k`-th occurrence of element `i` -/
def Data.occN (D : Data I r) (c : Bool) (i : Fin n) (k : Fin 3) : Unk n r :=
  .N (D.o.symm (i, k)).1 c (D.o.symm (i, k)).2

theorem occN_eq (D : Data I r) (s c' j c i k) :
    Unk.N s c' j = D.occN c i k ↔ c' = c ∧ D.o (s, j) = (i, k) := by
  rw [Data.occN, Unk.N.injEq, ← Equiv.eq_symm_apply, Prod.ext_iff]; tauto

theorem occN_ne (D : Data I r) (c i) {k k' : Fin 3} (h : k ≠ k') : D.occN c i k ≠ D.occN c i k' := by
  intro e
  have := (occN_eq D _ _ _ _ _ _).1 e
  simp at this; exact h this

theorem elt_E1 (c c' i) (p : Fin n × Fin 3) :
    elt c' p = .E1 c i ↔ (c' = c ∧ p = (i, 0)) ∨ (c' = c ∧ p = (i, 1)) := by
  obtain ⟨i', k⟩ := p; fin_cases k <;> simp [elt]

theorem elt_E3 (c c' i) (p : Fin n × Fin 3) :
    elt c' p = .E3 c i ↔ (c' = c ∧ p = (i, 2)) := by
  obtain ⟨i', k⟩ := p; fin_cases k <;> simp [elt]

section Lhs
variable (D : Data I r) (x : Unk n r → ℕ)

theorem lhs_W0 (s) : D.lhs x (.EW s 0) = x (.W s) + (x (.N s false 0) + x (.N s false 1)) := by
  rw [lhs_of D x _ {(.W s, 0), (.N s false 0, 0), (.N s false 1, 0)}]
  · simp
  · rintro ⟨u, k⟩
    have := fun c p => (elt_ne (n := n) c p).1
    cases u with
    | N s' c j => cases c <;> fin_cases j <;> fin_cases k <;> simp [Data.inc, row, this]
    | _ => fin_cases k <;> simp [Data.inc, Data.edgeEq]
theorem lhs_W1 (s) : D.lhs x (.EW s 1) = x (.W s) + (x (.N s false 2) + x (.N s true 0)) := by
  rw [lhs_of D x _ {(.W s, 1), (.N s false 2, 0), (.N s true 0, 0)}]
  · simp
  · rintro ⟨u, k⟩
    have := fun c p => (elt_ne (n := n) c p).1
    cases u with
    | N s' c j => cases c <;> fin_cases j <;> fin_cases k <;> simp [Data.inc, row, this]
    | _ => fin_cases k <;> simp [Data.inc, Data.edgeEq]
theorem lhs_W2 (s) : D.lhs x (.EW s 2) = x (.W s) + (x (.N s true 1) + x (.N s true 2)) := by
  rw [lhs_of D x _ {(.W s, 2), (.N s true 1, 0), (.N s true 2, 0)}]
  · simp
  · rintro ⟨u, k⟩
    have := fun c p => (elt_ne (n := n) c p).1
    cases u with
    | N s' c j => cases c <;> fin_cases j <;> fin_cases k <;> simp [Data.inc, row, this]
    | _ => fin_cases k <;> simp [Data.inc, Data.edgeEq]
theorem lhs_P (s c j) : D.lhs x (.EP s c j) = x (.P s c) + x (.N s c j) := by
  rw [lhs_of D x _ {(.P s c, j), (.N s c j, 1)}]
  · simp
  · rintro ⟨u, k⟩
    have := fun c p => (elt_ne (n := n) c p).2.1
    cases u with
    | P s' c' => simp [Data.inc]; tauto
    | _ => fin_cases k <;> simp [Data.inc, Data.edgeEq, this]
theorem lhs_1 (c i) : D.lhs x (.E1 c i) = x (D.occN c i 0) + (x (D.occN c i 1) + x (.u c i)) := by
  rw [lhs_of D x _ {(D.occN c i 0, 2), (D.occN c i 1, 2), (.u c i, 0)}]
  · rw [Finset.sum_insert, Finset.sum_insert, Finset.sum_singleton]
    · simp
    · have := occN_ne D c i (k := 0) (k' := 1) (by decide)
      simp [this]
  · rintro ⟨u, k⟩
    cases u with
    | N s c' j => fin_cases k <;> simp [Data.inc, elt_E1, occN_eq]
    | _ => fin_cases k <;> simp [Data.inc, Data.edgeEq, Data.occN]
theorem lhs_2 (c i b) : D.lhs x (.E2 c i b) = x (.u c i) + x (.v c i) := by
  have := fun c p => (elt_ne (n := n) c p).2.2.1
  cases b
  · rw [lhs_of D x _ {(.u c i, 1), (.v c i, 1)}]
    · simp
    · rintro ⟨u, k⟩
      cases u <;> fin_cases k <;> simp [Data.inc, Data.edgeEq, this]
  · rw [lhs_of D x _ {(.u c i, 2), (.v c i, 2)}]
    · simp
    · rintro ⟨u, k⟩
      cases u <;> fin_cases k <;> simp [Data.inc, Data.edgeEq, this]
theorem lhs_3 (c i) : D.lhs x (.E3 c i) = x (.v c i) + (x (D.occN c i 2) + x (.g c i)) := by
  rw [lhs_of D x _ {(.v c i, 0), (D.occN c i 2, 2), (.g c i, 0)}]
  · simp
  · rintro ⟨u, k⟩
    cases u with
    | N s c' j => fin_cases k <;> simp [Data.inc, elt_E3, occN_eq]
    | _ => fin_cases k <;> simp [Data.inc, Data.edgeEq, Data.occN]
theorem edgeEq_iff (p c i b) : D.edgeEq p = .EK c i b ↔ p = (D.φ (c, i), b) := by
  obtain ⟨e, b'⟩ := p
  simp only [Data.edgeEq, Eqn.EK.injEq, Prod.mk.injEq]
  rw [← Equiv.symm_apply_eq, Prod.ext_iff]; tauto
theorem lhs_K (c i b) : D.lhs x (.EK c i b) = x (.g c i) + x (.m (fin' (D.φ (c, i), b))) := by
  have := fun c p => (elt_ne (n := n) c p).2.2.2
  rw [lhs_of D x _ {(.g c i, if b then 2 else 1),
    (.m (fin' (D.φ (c, i), b)), slot (D.φ (c, i), b))}]
  · simp
  · rintro ⟨u, k⟩
    cases u with
    | m y =>
      simp only [Data.inc, edgeEq_iff, mem_insert, mem_singleton, Prod.mk.injEq, reduceCtorEq,
        false_and, false_or, Unk.m.injEq]
      constructor
      · intro h; rw [← h, fin'_dart, slot_dart]; exact ⟨rfl, rfl⟩
      · rintro ⟨rfl, rfl⟩; exact dart_fin' _
    | g c' i' => cases b <;> fin_cases k <;> simp [Data.inc]
    | _ => fin_cases k <;> simp [Data.inc, this]
end Lhs

/-- a function constant along the edges of the ladder is constant -/
theorem ladder_const (f : Fin r × Bool → ℕ) (h1 : ∀ j b, f (j, b) = f (finRotate r j, b))
    (h2 : ∀ j, f (j, false) = f (j, true)) (x y) : f x = f y := by
  have key : ∀ b, ∀ m (hm : m < r) (h0 : 0 < r), f (⟨m, hm⟩, b) = f (⟨0, h0⟩, b) := by
    intro b m
    induction m with
    | zero => intros; rfl
    | succ m ih =>
      intro hm h0
      obtain ⟨r', rfl⟩ : ∃ r', r = r' + 1 := ⟨r - 1, by omega⟩
      rw [← ih (by omega) h0, h1 ⟨m, by omega⟩ b, finRotate_of_lt (by omega)]
  have hb : ∀ j b, f (j, b) = f (j, false) := by
    intro j b; cases b
    · rfl
    · exact (h2 j).symm
  obtain ⟨⟨a, ha⟩, b⟩ := x
  obtain ⟨⟨a', ha'⟩, b'⟩ := y
  rw [hb, hb ⟨a', ha'⟩ b', key _ a ha (by omega), key _ a' ha' (by omega)]

/-- Lemma 3 (c). -/
theorem system_iff (D : Data I r) (hn : 0 < n) (hr : 0 < r) :
    (∃ x : Unk n r → ℕ, (∀ e, D.lhs x e = D.lhs (fun _ => 1) e) ∧ x ≠ fun _ => 1) ↔
      I.ExactCover := by
  constructor
  · rintro ⟨x, hx, hne⟩
    have a0 := fun s => hx (.EW s 0)
    have a1 := fun s => hx (.EW s 1)
    have a2 := fun s => hx (.EW s 2)
    have p := fun s c j => hx (.EP s c j)
    have q1 := fun c i => hx (.E1 c i)
    have q2 := fun c i => hx (.E2 c i false)
    have q3 := fun c i => hx (.E3 c i)
    have qk := fun c i b => hx (.EK c i b)
    simp only [lhs_W0, lhs_W1, lhs_W2, lhs_P, lhs_1, lhs_2, lhs_3, lhs_K] at a0 a1 a2 p q1 q2 q3 qk
    let α : Fin n → ℕ := fun s => x (.N s false 0)
    have hN : ∀ s c j, x (.N s c j) = α s := by
      intro s c j
      have := a0 s; have := a1 s; have := a2 s
      have := p s false 0; have := p s false 1; have := p s false 2
      have := p s true 0; have := p s true 1; have := p s true 2
      cases c <;> fin_cases j <;> simp only [α] <;> simp at * <;> omega
    have hW : ∀ s, x (.W s) + 2 * α s = 3 := by
      intro s; have := a0 s; rw [hN, hN] at this; omega
    have hP : ∀ s c, x (.P s c) + α s = 2 := by
      intro s c; have := p s c 0; rw [hN] at this; omega
    let β : Bool → Fin n → Fin 3 → ℕ := fun c i k => α (D.o.symm (i, k)).1
    have ho : ∀ c i k, x (D.occN c i k) = β c i k := fun c i k => hN _ _ _
    simp only [ho] at q1 q3
    have hm : ∀ y y', x (.m y) = x (.m y') := by
      refine ladder_const (fun y => x (.m y)) ?_ ?_
      · intro j b
        have h0 := qk (D.φ.symm (.inl (j, b))).1 (D.φ.symm (.inl (j, b))).2 false
        have h1 := qk (D.φ.symm (.inl (j, b))).1 (D.φ.symm (.inl (j, b))).2 true
        simp [fin'] at h0 h1
        show x _ = x _
        omega
      · intro j
        have h0 := qk (D.φ.symm (.inr j)).1 (D.φ.symm (.inr j)).2 false
        have h1 := qk (D.φ.symm (.inr j)).1 (D.φ.symm (.inr j)).2 true
        simp [fin'] at h0 h1
        show x _ = x _
        omega
    let y0 : Fin r × Bool := (⟨0, hr⟩, false)
    have hg : ∀ c i, x (.g c i) + x (.m y0) = 2 := by
      intro c i; have := qk c i false; rw [hm _ y0] at this; exact this
    have hsum : ∀ c i, x (.g c i) + (β c i 0 + β c i 1 + β c i 2) = 4 := by
      intro c i; have := q1 c i; have := q2 c i; have := q3 c i; omega
    have hα : ∀ s, α s ≤ 1 := fun s => by have := hW s; omega
    have hβ : ∀ c i k, β c i k ≤ 1 := fun c i k => hα _
    have occ_of : ∀ s, ∀ j c, β c (I.T s j) (D.o (s, j)).2 = α s := by
      intro s j c
      have : (I.T s j, (D.o (s, j)).2) = D.o (s, j) := Prod.ext (D.ho s j).symm rfl
      simp only [β, this, Equiv.symm_apply_apply]
    have hmem : ∀ i k, ∃ j, I.T (D.o.symm (i, k)).1 j = i := by
      intro i k
      refine ⟨(D.o.symm (i, k)).2, ?_⟩
      rw [← D.ho]; simp
    have hcase : x (.m y0) = 1 ∨ x (.m y0) = 0 := by
      have h1 := hg false ⟨0, hn⟩
      have h2 := hsum false ⟨0, hn⟩
      have := hβ false ⟨0, hn⟩ 0; have := hβ false ⟨0, hn⟩ 1; have := hβ false ⟨0, hn⟩ 2
      omega
    rcases hcase with h | h
    · -- no triple is chosen
      exfalso; apply hne
      have hα1 : ∀ s, α s = 1 := by
        intro s
        rw [← occ_of s 0 false]
        have h1 := hg false (I.T s 0)
        have h2 := hsum false (I.T s 0)
        have := hβ false (I.T s 0) 0; have := hβ false (I.T s 0) 1; have := hβ false (I.T s 0) 2
        generalize (D.o (s, 0)).2 = k
        fin_cases k <;> simp <;> omega
      have hβ1 : ∀ c i k, β c i k = 1 := fun c i k => hα1 _
      funext u
      cases u with
      | W s => have := hW s; have := hα1 s; omega
      | N s c j => rw [hN, hα1]
      | P s c => have := hP s c; have := hα1 s; omega
      | u c i => have := q1 c i; simp only [hβ1] at this; omega
      | v c i => have := q1 c i; have := q2 c i; simp only [hβ1] at *; omega
      | g c i => have := hg c i; omega
      | m y => rw [hm y y0, h]
    · refine ⟨univ.filter fun s => α s = 0, fun i => ?_⟩
      have h1 := hg false i
      have h2 := hsum false i
      have b0 := hβ false i 0; have b1 := hβ false i 1; have b2 := hβ false i 2
      have hu : ∃ k, β false i k = 0 ∧ ∀ k', β false i k' = 0 → k' = k := by
        have : β false i 0 + β false i 1 + β false i 2 = 2 := by omega
        rcases Nat.eq_zero_or_pos (β false i 0) with z | z
        · refine ⟨0, z, fun k' hk' => ?_⟩
          fin_cases k' <;> simp at hk' ⊢ <;> omega
        · rcases Nat.eq_zero_or_pos (β false i 1) with z' | z'
          · refine ⟨1, z', fun k' hk' => ?_⟩
            fin_cases k' <;> simp at hk' ⊢ <;> omega
          · refine ⟨2, by omega, fun k' hk' => ?_⟩
            fin_cases k' <;> simp at hk' ⊢ <;> omega
      obtain ⟨k, hk, huk⟩ := hu
      refine ⟨(D.o.symm (i, k)).1, ⟨by simpa using hk, hmem i k⟩, ?_⟩
      rintro s ⟨hs, j, rfl⟩
      simp only [mem_filter, mem_univ, true_and] at hs
      have := huk (D.o (s, j)).2 (by rw [occ_of s j false]; exact hs)
      rw [← this]
      have : (I.T s j, (D.o (s, j)).2) = D.o (s, j) := Prod.ext (D.ho s j).symm rfl
      rw [this]; simp
  · rintro ⟨C, hC⟩
    let α : Fin n → ℕ := fun s => if s ∈ C then 0 else 1
    have hα : ∀ s, α s ≤ 1 := fun s => by simp only [α]; split_ifs <;> omega
    let β : Fin n → Fin 3 → ℕ := fun i k => α (D.o.symm (i, k)).1
    have hβ : ∀ i k, β i k ≤ 1 := fun i k => hα _
    have hsum : ∀ i, β i 0 + β i 1 + β i 2 = 2 := by
      intro i
      obtain ⟨s, ⟨hs, j, hj⟩, hu⟩ := hC i
      have hk : ∀ k, β i k = if k = (D.o (s, j)).2 then 0 else 1 := by
        intro k
        have hT : ∃ j', I.T (D.o.symm (i, k)).1 j' = i :=
          ⟨(D.o.symm (i, k)).2, by rw [← D.ho]; simp⟩
        by_cases hm : (D.o.symm (i, k)).1 ∈ C
        · have h1 := hu _ ⟨hm, hT⟩
          obtain ⟨j', hj'⟩ := hT
          have h2 : I.T (D.o.symm (i, k)).1 (D.o.symm (i, k)).2 = i := by rw [← D.ho]; simp
          have h3 : (D.o.symm (i, k)).2 = j := I.inj s (by rw [hj]; rw [h1] at h2; exact h2)
          have h4 : D.o.symm (i, k) = (s, j) := Prod.ext h1 h3
          have h5 : (D.o (s, j)).2 = k := by rw [← h4]; simp
          simp [β, α, hm, h5]
        · have : k ≠ (D.o (s, j)).2 := by
            rintro rfl
            apply hm
            have : (i, (D.o (s, j)).2) = D.o (s, j) := Prod.ext (by rw [D.ho, hj]) rfl
            rw [this]; simpa using hs
          simp [β, α, hm, this]
      rw [hk, hk, hk]
      generalize (D.o (s, j)).2 = k
      fin_cases k <;> simp
    let x : Unk n r → ℕ := fun
      | .W s => 3 - 2 * α s
      | .N s _ _ => α s
      | .P s _ => 2 - α s
      | .u _ i => 3 - β i 0 - β i 1
      | .v _ i => β i 0 + β i 1 - 1
      | .g _ _ => 2
      | .m _ => 0
    refine ⟨x, ?_, ?_⟩
    · have ho : ∀ c i k, x (D.occN c i k) = β i k := fun c i k => rfl
      intro e
      cases e with
      | EW s k =>
        have := hα s
        fin_cases k
        · show D.lhs x (.EW s 0) = D.lhs _ (.EW s 0)
          rw [lhs_W0, lhs_W0]; simp only [x]; omega
        · show D.lhs x (.EW s 1) = D.lhs _ (.EW s 1)
          rw [lhs_W1, lhs_W1]; simp only [x]; omega
        · show D.lhs x (.EW s 2) = D.lhs _ (.EW s 2)
          rw [lhs_W2, lhs_W2]; simp only [x]; omega
      | EP s c j => have := hα s; rw [lhs_P, lhs_P]; simp only [x]; omega
      | E1 c i =>
        have := hβ i 0; have := hβ i 1
        rw [lhs_1, lhs_1, ho, ho]; simp only [x]; omega
      | E2 c i b =>
        have := hβ i 0; have := hβ i 1; have := hβ i 2; have := hsum i
        rw [lhs_2, lhs_2]; simp only [x]; omega
      | E3 c i =>
        have := hβ i 0; have := hβ i 1; have := hβ i 2; have := hsum i
        rw [lhs_3, lhs_3, ho]; simp only [x]; omega
      | EK c i b => rw [lhs_K, lhs_K]; simp only [x]
    · intro h
      have := congrFun h (.g false ⟨0, hn⟩)
      simp [x] at this

end Red

/-! ### Main theorem -/

/-- Theorem 1' for the explicit graph `build` of section 4, for every instance with `3 q` elements
(`q ≥ 1`), every numbering `ε` of the equations and every choice `D` of the auxiliary bijections. -/
theorem main_explicit {q l : ℕ} (hq : 0 < q) (I : Inst (3 * q)) (D : Data I (2 * q))
    (ε : Eqn (3 * q) ≃ Fin (l + 1)) :
    let G : LGraph (Lab l) := build (fun u k => ε (D.inc u k)) (fun _ => 1);
      G.Simple ∧ G.Connected ∧ (∀ v, Multiset.card (G.tile v) ≤ 4) ∧
      Function.Injective G.tile ∧ G.order = 175 * q ∧
      (∀ H : LGraph (Lab l), H.UsesOnly G.pot → Nonempty H.V → G.order ≤ H.order) ∧
      ((∃ H : LGraph (Lab l), H.UsesOnly G.pot ∧ H.order = G.order ∧ ¬ G.Iso H) ↔
        I.ExactCover) := by
  intro G
  have hE : Fintype.card (Eqn (3 * q)) = 63 * q := by
    let f : Eqn (3 * q) ≃ (Fin (3*q) × Fin 3) ⊕ (Fin (3*q) × Bool × Fin 3) ⊕ (Bool × Fin (3*q)) ⊕
        (Bool × Fin (3*q) × Bool) ⊕ (Bool × Fin (3*q)) ⊕ (Bool × Fin (3*q) × Bool) :=
      { toFun := fun
          | .EW s k => .inl (s, k) | .EP s c j => .inr (.inl (s, c, j))
          | .E1 c i => .inr (.inr (.inl (c, i))) | .E2 c i b => .inr (.inr (.inr (.inl (c, i, b))))
          | .E3 c i => .inr (.inr (.inr (.inr (.inl (c, i)))))
          | .EK c i b => .inr (.inr (.inr (.inr (.inr (c, i, b)))))
        invFun := fun
          | .inl (s, k) => .EW s k | .inr (.inl (s, c, j)) => .EP s c j
          | .inr (.inr (.inl (c, i))) => .E1 c i | .inr (.inr (.inr (.inl (c, i, b)))) => .E2 c i b
          | .inr (.inr (.inr (.inr (.inl (c, i))))) => .E3 c i
          | .inr (.inr (.inr (.inr (.inr (c, i, b))))) => .EK c i b
        left_inv := by intro e; cases e <;> rfl
        right_inv := by rintro (_ | _ | _ | _ | _ | _) <;> rfl }
    rw [Fintype.card_congr f]
    simp only [Fintype.card_sum, Fintype.card_prod, Fintype.card_fin, Fintype.card_bool]
    ring
  have hU : Fintype.card (Unk (3 * q) (2 * q)) = 49 * q := by
    let f : Unk (3 * q) (2 * q) ≃ Fin (3*q) ⊕ (Fin (3*q) × Bool × Fin 3) ⊕ (Fin (3*q) × Bool) ⊕
        (Bool × Fin (3*q)) ⊕ (Bool × Fin (3*q)) ⊕ (Bool × Fin (3*q)) ⊕ (Fin (2*q) × Bool) :=
      { toFun := fun
          | .W s => .inl s | .N s c j => .inr (.inl (s, c, j)) | .P s c => .inr (.inr (.inl (s, c)))
          | .u c i => .inr (.inr (.inr (.inl (c, i)))) | .v c i => .inr (.inr (.inr (.inr (.inl (c, i)))))
          | .g c i => .inr (.inr (.inr (.inr (.inr (.inl (c, i))))))
          | .m x => .inr (.inr (.inr (.inr (.inr (.inr x)))))
        invFun := fun
          | .inl s => .W s | .inr (.inl (s, c, j)) => .N s c j | .inr (.inr (.inl (s, c))) => .P s c
          | .inr (.inr (.inr (.inl (c, i)))) => .u c i | .inr (.inr (.inr (.inr (.inl (c, i))))) => .v c i
          | .inr (.inr (.inr (.inr (.inr (.inl (c, i)))))) => .g c i
          | .inr (.inr (.inr (.inr (.inr (.inr x))))) => .m x
        left_inv := by intro e; cases e <;> rfl
        right_inv := by rintro (_ | _ | _ | _ | _ | _ | _) <;> rfl }
    rw [Fintype.card_congr f]
    simp only [Fintype.card_sum, Fintype.card_prod, Fintype.card_fin, Fintype.card_bool]
    ring
  have hl : 63 * q = l + 1 := by rw [← hE, Fintype.card_congr ε, Fintype.card_fin]
  let inc : Unk (3 * q) (2 * q) → Fin 3 → Fin (l + 1) := fun u k => ε (D.inc u k)
  have hinj : ∀ u, Function.Injective (inc u) := fun u => ε.injective.comp (inc_inj D u)
  have huniq : ∀ u u', Set.range (inc u) = Set.range (inc u') → u = u' := by
    intro u u' h
    apply inc_uniq D
    have e : ∀ u, Set.range (inc u) = ε '' Set.range (D.inc u) := fun u => Set.range_comp ε (D.inc u)
    rw [e, e] at h
    exact ε.injective.image_injective h
  have hlhs : ∀ (x : Unk (3 * q) (2 * q) → ℕ) e, ∑ u, x u * occ inc u (ε e) = D.lhs x e := by
    intro x e
    rw [Data.lhs, Fintype.sum_prod_type]
    refine Finset.sum_congr rfl fun u _ => ?_
    rw [occ_eq, Finset.mul_sum]
    refine Finset.sum_congr rfl fun k _ => ?_
    simp [inc]
  have hsol : ∀ x, Sol inc x ↔ ∀ e, D.lhs x e = D.lhs (fun _ => 1) e := by
    intro x
    rw [Sol, ε.surjective.forall]
    refine forall_congr' fun e => ?_
    rw [hlhs, ← hlhs (fun _ => 1)]; simp
  refine ⟨build_simple inc hinj _, build_connected inc _, ?_,
    tiles_distinct inc huniq, ?_, fun H hH _ => nothing_smaller inc hH, ?_⟩
  · refine degree_le inc (d := 3) (by norm_num) fun i => ?_
    obtain ⟨e, rfl⟩ := ε.surjective i
    have := hlhs (fun _ => 1) e
    simp only [one_mul] at this
    rw [this]
    cases e with
    | EW s k =>
      fin_cases k
      · exact (lhs_W0 D _ s).le
      · exact (lhs_W1 D _ s).le
      · exact (lhs_W2 D _ s).le
    | EP s c j => rw [lhs_P]; norm_num
    | E1 c i => rw [lhs_1]
    | E2 c i b => rw [lhs_2]; norm_num
    | E3 c i => rw [lhs_3]
    | EK c i b => rw [lhs_K]; norm_num
  · rw [order_build]; simp [hU]; omega
  · rw [second_graph_iff inc hinj huniq, ← system_iff D (by omega) (by omega)]
    simp only [hsol]

/-- Such auxiliary choices exist, so every instance has such a graph. -/
theorem main {q : ℕ} (hq : 0 < q) (I : Inst (3 * q)) :
    ∃ (l : ℕ) (G : LGraph (Lab l)),
      G.Simple ∧ G.Connected ∧ (∀ v, Multiset.card (G.tile v) ≤ 4) ∧
      Function.Injective G.tile ∧ G.order = 175 * q ∧
      (∀ H : LGraph (Lab l), H.UsesOnly G.pot → Nonempty H.V → G.order ≤ H.order) ∧
      ((∃ H : LGraph (Lab l), H.UsesOnly G.pot ∧ H.order = G.order ∧ ¬ G.Iso H) ↔
        I.ExactCover) := by
  obtain ⟨D⟩ := exists_data I (r := 2 * q) (by ring)
  have : 0 < Fintype.card (Eqn (3 * q)) := Fintype.card_pos_iff.2 ⟨.EW ⟨0, by omega⟩ 0⟩
  obtain ⟨l, hl⟩ : ∃ l, Fintype.card (Eqn (3 * q)) = l + 1 := ⟨_, (Nat.succ_pred_eq_of_pos this).symm⟩
  exact ⟨l, _, main_explicit hq I D (Fintype.equivFinOfCardEq hl)⟩

/-! ### The definitions are not vacuous: one instance with a cover, one without -/

def I1 : Inst (3*1) := { T := fun _ => ![0,1,2], inj := by decide, three := by decide }
example : I1.ExactCover := ⟨{0}, by unfold ExistsUnique; decide⟩
def I2 : Inst (3*2) where
  T := ![![0,1,2],![0,1,3],![0,4,5],![1,4,5],![2,3,4],![2,3,5]]
  inj := by decide
  three := by decide
set_option maxRecDepth 100000 in
example : ¬ I2.ExactCover := by unfold Inst.ExactCover ExistsUnique; decide +kernel

end FlexTile

#print axioms FlexTile.main_explicit
#print axioms FlexTile.main
