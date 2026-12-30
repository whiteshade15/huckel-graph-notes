/-
A counterexample to Conjecture 1 of arXiv:2609.02585, checked by the Lean 4 kernel.
Plain Lean 4 core, no Mathlib, no `sorry`, no `native_decide`.

Atoms are 0..127. `nb x i` (i taken mod 3) is the i-th neighbour of x, in cyclic order.
-/
set_option maxRecDepth 100000

structure Region where
  root : Nat
  mask : Nat
  menu : List (List Nat × List Nat)
  surv : List (Nat × Nat × List (Nat × (List Nat × List Nat)))

def T : Nat := 2861902602676053011480098707608605240474446638929257556082916112955373355781090001111878157584369743349083851429999527081397722745601908589252689712507595348599972735057528013357650695918191966143450290435137035867225749249402378229500142559304243818124697547612711695056257951211231963823394809484114403137467240263929700859957504300049571950841760105164564032421419618817367521629495167642032433112876749059877824698698493792235724503471362858819910960676144757444153916286094929790622030143838623745133763854560943874819561999446304144622977192081632937623072031186319352502721340939537671066128483888472630529474788509655836017373387849340818143640649831081522604726847429282478541856666444128262012990461159947114190122777257767553034298242415413060399031778290506929717185751948859792654970363725845809947442059887049606660224722736904554591875171103562300059617854767879349524188200854779207791159286707021431244654849
def phiTable : Nat := 48646075609352038674614432937070397132064473962833186769343890221733528208707114143946550606103603137936994471809112256405042787463788876609545697987696473730252870194425671905528398391073712088045614465877103350036704103042859903401406960430008640982823112450396287591111889237017992057009402924945359005552
def regions : List Region := [
  ⟨28, 297757699038497103782737206591981928928,
   [([1, 2, 2], [2, 2]), ([0, 1, 0, 0, 1], [0, 1, 1, 0]), ([0, 2, 2, 2, 2], [1, 1, 2, 1])],
   [(80, 2, [(255243172362008278321502154101759180928, ([0, 1, 1, 1], [1, 2, 1, 0, 0, 0])), (298422150777069288394894713987476242432, ([0, 2, 1, 2, 2, 2, 2], [2, 2])), (298248127702674035415906495706809032720, ([1], [2, 0, 0, 2, 2, 0, 0, 2, 0, 2]))])]⟩,
  ⟨38, 4694809915941328485910842933032394240,
   [([2, 0, 2, 1], [2, 2, 2]), ([0, 1, 0, 0, 1], [0, 1, 1, 0]), ([0, 0, 1, 2, 2], [0, 0, 2, 2])],
   [(39, 2, [(10011072861809590015442157769393831936, ([0, 0, 2, 2], [1, 2, 2, 2, 2])), (4113272667698083049162250310968936448, ([0, 0, 1, 2, 1, 0, 0, 0], [0, 1, 1, 1])), (46406153182826428488461361681800207, ([2, 2], [0, 1, 1, 0, 1, 0, 1, 2, 1, 2, 2]))])]⟩,
  ⟨84, 31902778967329577196884855563292246016,
   [([2, 0, 1, 1], [2, 1, 2]), ([1, 1, 1, 2], [1, 2, 2]), ([0, 0, 1, 0, 0], [0, 0, 0, 0])],
   [(27, 2, [(127938194594940729904781717222052593664, ([2, 0, 1, 0], [0, 1, 1, 2, 1])), (31984566516405064817082358584894298114, ([0, 0, 0, 0, 2, 0, 0, 0], [1, 1, 1, 1])), (170217708017151756834457658905895421, ([1, 1, 1], [0, 0, 1, 0, 1, 1, 0, 1, 1, 1, 1])), (2030207630541326386514090809968623616, ([1, 1, 0, 1], [1, 2, 2, 1, 2, 0, 0, 0, 0, 1, 1, 1, 1])), (213177779361989916109383556992216391760, ([], [0, 0, 1, 1, 1, 2, 0, 1, 1, 1, 2]))]), (33, 2, [(5316911983782240629398479036773040128, ([0, 1, 1], [2, 0, 1, 0, 1, 0])), (31985205412307579835477340886455032834, ([1, 1, 1], [0, 0, 0, 0, 2, 0, 0, 0, 2])), (175259575353877504557734583087407229, ([1, 2, 2, 1, 2, 0], [0, 0, 1, 0, 1, 1, 0, 1, 1])), (2030207630541326386514090809968623616, ([1, 2, 2, 1, 2, 0, 0, 0, 0, 1, 1, 1, 1], [1, 1, 0, 1]))])]⟩,
  ⟨16, 4726207085843064538507261169709342689,
   [([0, 1, 1, 1, 2], [1, 1, 1, 1]), ([1, 2, 1, 1, 2], [1, 2, 2, 0]), ([0, 0, 0, 2, 1], [0, 0, 2, 2])],
   [(71, 2, [(4673311512489736922741017290905994208, ([0, 0, 0, 2], [1, 2, 2, 0, 1, 2, 0, 2])), (302420381617417934365213227416514192352, ([0, 0, 0, 2, 2, 2, 2, 0], [1, 2, 2, 0])), (2804813879386314930172993887764155648, ([], [1, 1, 1, 1, 1, 0, 2, 0, 2, 1, 2]))])]⟩,
  ⟨91, 5273425853877554404850588496953344,
   [([0, 2, 2], [2, 2]), ([1, 0, 1, 2, 1, 1], [1, 1, 1, 0, 0]), ([0, 2, 0, 2, 0, 1], [0, 0, 0, 0, 0]), ([2, 1, 0, 2, 2], [1, 1, 2, 1, 1])],
   [(3, 2, [(264788541555443504803295338201088, ([1, 0, 1, 2, 1], [0, 0, 0, 0, 0, 1, 0, 1])), (61647069020361814952385431207936, ([1, 0, 1, 1, 2, 0, 1], [0, 2, 0, 2, 0])), (507618133979273134352442698135240712, ([0], [2, 1, 0, 0, 0, 0, 0, 1, 1, 1, 1]))])]⟩,
  ⟨71, 10633834099935027250028087835466137600,
   [([0, 1, 2, 1, 2], [1, 1, 2, 1]), ([1, 2, 1, 1, 1], [1, 2, 2, 0]), ([0, 0, 2, 2, 2], [2, 2, 2, 2])],
   [(13, 2, [(21271547889838325453619292338439323648, ([0, 0, 2, 2], [1, 1, 2, 1, 0, 0, 0, 1])), (16033820366356559353458961504406601728, ([0, 1, 1, 1], [1, 2, 1, 1, 0, 1, 1])), (4683702822834261944857853565553672320, ([1, 2, 1, 1], [0, 0, 0, 0, 0, 0, 0, 2, 2, 1, 1, 2, 1])), (255211782857908523819877386677821374464, ([1, 1, 2], [1, 2, 1, 1, 0, 1, 1, 2, 1, 0, 0]))]), (16, 2, [(20281249459191668299276484608, ([0, 0, 0, 0, 0, 0, 2], [0, 0, 0, 0, 2, 2])), (21271547889838325453619292338439323648, ([1, 1, 2, 1, 0, 0, 0, 1], [0, 0, 2, 2])), (2030202528350905088865169533386686464, ([0], [2, 1, 2, 0, 0, 0, 0, 1, 1, 1, 1]))])]⟩,
  ⟨117, 319517073709445509774350110044965625886,
   [([1, 0, 0, 2], [1, 2, 0]), ([0, 0, 0, 0, 1], [0, 0, 2, 0]), ([2, 0, 1, 2, 1, 1], [2, 1, 2, 0, 0])],
   [(59, 0, [(298248127702674035489711486400022454272, ([2, 1, 2, 0, 0], [0, 0, 2, 0, 2])), (298248127702672297658845790372731297792, ([2, 1, 2, 0, 0, 1], [0, 0, 2, 0])), (507556359262575705042218102091153416, ([1], [0, 2, 0, 2, 2, 1, 2, 1, 0, 2, 0]))])]⟩,
  ⟨93, 5273426448912196013522681671450624,
   [([0, 2, 2], [2, 2]), ([1, 0, 1, 2, 1, 1], [1, 1, 1, 0, 0]), ([0, 2, 0, 2, 0, 1], [0, 0, 0, 0, 0]), ([2, 1, 0, 2, 2], [1, 1, 2, 2, 1])],
   [(3, 2, [(982778188556201037659902168006656, ([0, 0, 0, 0, 0, 1, 0, 1], [1, 0, 1, 2, 1])), (7319199323471168463882327949312, ([0, 2, 0, 2, 0], [1, 0, 1, 1, 2, 1, 0])), (507556359262575705042218102091153416, ([0], [1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1]))])]⟩]
def root0 : Nat := 36
def order0 : List (Nat × Nat × List Nat × List Nat) :=
  [(37, 36, [], []), (47, 37, [], [36]), (83, 47, [], [37]), (78, 36, [83], [37]), (69, 78, [], [36, 83]), (68, 69, [], [78]), (99, 68, [], [69]), (87, 83, [99], [47, 78]), (88, 87, [], [83, 99]), (59, 88, [], [87]), (48, 47, [59], [37, 83]), (93, 88, [], [59, 87]), (98, 93, [99], [88]), (97, 98, [], [93, 99]), (92, 97, [], [98]), (67, 68, [92], [69, 99]), (56, 67, [], [68, 92]), (57, 56, [], [67]), (70, 57, [69], [56]), (77, 70, [], [57, 69]), (35, 36, [77], [37, 78]), (34, 35, [], [36, 77]), (33, 34, [], [35]), (38, 33, [37], [34]), (50, 38, [], [33, 37]), (49, 48, [50], [47, 59]), (121, 34, [], [33, 35]), (120, 77, [121], [35, 70]), (119, 120, [], [77, 121]), (58, 119, [57], [120]), (45, 58, [], [119, 57]), (44, 45, [], [58]), (55, 44, [56], [45]), (86, 55, [], [44, 56]), (91, 86, [92], [55]), (104, 91, [], [86, 92]), (103, 104, [], [91]), (112, 97, [103], [92, 98]), (100, 112, [], [97, 103]), (94, 100, [93], [112]), (71, 94, [], [100, 93]), (60, 59, [71], [48, 88]), (61, 60, [], [59, 71]), (62, 49, [61], [48, 50]), (105, 104, [], [91, 103]), (85, 86, [105], [55, 91]), (82, 85, [], [86, 105]), (43, 44, [82], [45, 55]), (31, 43, [], [44, 82]), (30, 31, [], [43]), (76, 30, [82], [31]), (65, 76, [], [30, 82]), (64, 65, [105], [76]), (63, 64, [], [65, 105]), (96, 63, [103], [64]), (95, 96, [], [63, 103]), (101, 95, [100], [96]), (102, 101, [], [95, 100]), (72, 71, [102], [60, 94]), (73, 72, [], [71, 102]), (74, 61, [73], [60, 62]), (89, 102, [], [72, 101]), (90, 95, [89], [96, 101]), (51, 90, [], [95, 89]), (52, 51, [63], [90]), (53, 52, [], [51, 63]), (66, 53, [65], [52]), (75, 66, [], [53, 65]), (29, 30, [75], [31, 76]), (84, 89, [], [90, 102]), (80, 73, [84], [72, 74]), (81, 80, [], [73, 84]), (79, 74, [81], [61, 73]), (123, 79, [], [74, 81]), (122, 62, [123], [49, 61]), (116, 122, [], [62, 123]), (115, 50, [116], [38, 49]), (109, 115, [], [50, 116]), (108, 109, [33], [115]), (18, 108, [], [109, 33]), (17, 18, [121], [108]), (16, 17, [], [18, 121]), (114, 16, [119], [17]), (113, 114, [], [16, 119]), (46, 113, [45], [114]), (32, 46, [31], [113, 45]), (27, 32, [], [46, 31]), (28, 27, [29], [32]), (127, 28, [], [27, 29]), (126, 75, [127], [29, 66]), (125, 126, [], [75, 127]), (54, 125, [53], [126]), (41, 54, [], [125, 53]), (40, 41, [51], [54]), (39, 40, [84], [41, 51]), (25, 39, [], [40, 84]), (24, 25, [81], [39]), (23, 24, [], [25, 81]), (124, 23, [123], [24]), (20, 124, [], [23, 123]), (19, 20, [116], [124]), (12, 19, [], [20, 116]), (11, 12, [109], [19]), (10, 11, [18], [12, 109]), (9, 10, [], [11, 18]), (8, 9, [16], [10]), (7, 8, [], [9, 16]), (107, 7, [113], [8]), (106, 107, [27], [7, 113]), (15, 106, [], [107, 27]), (6, 7, [15], [8, 107]), (14, 15, [127], [6, 106]), (13, 14, [], [15, 127]), (118, 13, [125], [14]), (117, 118, [], [13, 125]), (42, 117, [41], [118]), (26, 42, [25], [117, 41]), (22, 23, [26], [24, 124]), (110, 22, [], [23, 26]), (111, 117, [110], [42, 118]), (21, 110, [20], [111, 22]), (2, 21, [], [110, 20]), (3, 2, [111], [21]), (4, 3, [13], [2, 111]), (5, 6, [4], [7, 15]), (0, 9, [5], [10, 8]), (1, 0, [2, 12], [9, 5])]

/-! ## Statement -/

def nb (x i : Nat) : Nat := (T >>> (8 * (3 * x + i % 3))) % 256

def Adj (x y : Nat) : Prop := nb x 0 = y ∨ nb x 1 = y ∨ nb x 2 = y

instance (x y : Nat) : Decidable (Adj x y) := by unfold Adj; infer_instance

/-- x is an atom that is not deleted -/
def Dom (s t x : Nat) : Prop := x < 128 ∧ x ≠ s ∧ x ≠ t

instance (s t x : Nat) : Decidable (Dom s t x) := by unfold Dom; infer_instance

/-- `f` is an isomorphism from F - {s,t} onto an induced subgraph of F
(if s = t, only one atom is deleted). -/
structure PartialAut (s t : Nat) (f : Nat → Nat) : Prop where
  maps : ∀ x, Dom s t x → f x < 128
  inj : ∀ x y, Dom s t x → Dom s t y → f x = f y → x = y
  adj : ∀ x y, Dom s t x → Dom s t y → (Adj x y ↔ Adj (f x) (f y))

/-- Definition 3 of the paper: self-inverse where this makes sense, and the cyclic order of the
neighbours is reversed at every atom whose three neighbours are kept. -/
structure NearMirror (s t : Nat) (f : Nat → Nat) : Prop extends PartialAut s t f where
  selfInv : ∀ x, Dom s t x → Dom s t (f x) → f (f x) = x
  rev : ∀ x, Dom s t x → (∀ i, i < 3 → Dom s t (nb x i)) →
    ∃ j, j < 3 ∧ ∀ i, i < 3 → f (nb x i) = nb (f x) (j + 2 * i)

/-! ## Finite checks -/

def allB : Nat → (Nat → Bool) → Bool
  | 0, _ => true
  | n + 1, p => p n && allB n p

theorem allB_spec {n : Nat} {p : Nat → Bool} (h : allB n p = true) : ∀ x, x < n → p x = true := by
  induction n with
  | zero => intro x hx; omega
  | succ n ih =>
    simp [allB] at h
    intro x hx
    by_cases e : x = n
    · subst e; exact h.1
    · exact ih h.2 x (by omega)

def idx (x y : Nat) : Nat := if nb x 0 = y then 0 else if nb x 1 = y then 1 else 2

def basic : Bool := allB 128 fun x => allB 3 fun i =>
  decide (nb x i < 128) && decide (nb x i ≠ x) && decide (idx x (nb x i) = i) &&
  decide (nb (nb x i) (idx (nb x i) x) = x)

theorem basic_ok : basic = true := by decide +kernel

theorem basic' {x i : Nat} (hx : x < 128) (hi : i < 3) :
    nb x i < 128 ∧ nb x i ≠ x ∧ idx x (nb x i) = i ∧ nb (nb x i) (idx (nb x i) x) = x := by
  have h := allB_spec (allB_spec basic_ok x hx) i hi
  simp only [Bool.and_eq_true, decide_eq_true_eq] at h
  exact ⟨h.1.1.1, h.1.1.2, h.1.2, h.2⟩

theorem nb_mod (x i : Nat) : nb x (i % 3) = nb x i := by simp [nb]

theorem idx_lt (x y : Nat) : idx x y < 3 := by unfold idx; split; omega; split <;> omega

/-! ## Following a map that reverses orientation -/

def step (s : Nat × Nat × Nat) (k : Nat) : Nat × Nat × Nat :=
  let x := nb s.1 k
  let y := nb s.2.1 (s.2.2 + 2 * k)
  (x, y, (idx y s.2.1 + idx x s.1) % 3)

def run (s : Nat × Nat × Nat) (w : List Nat) : Nat × Nat × Nat := w.foldl step s

def good (m x : Nat) : Bool :=
  m.testBit x && m.testBit (nb x 0) && m.testBit (nb x 1) && m.testBit (nb x 2)

def okWalk (m : Nat) : Nat → List Nat → Bool
  | x, [] => good m x
  | x, k :: w => good m x && decide (k < 3) && okWalk m (nb x k) w

def avoid (m s t : Nat) : Bool := !m.testBit s && !m.testBit t

def Inner (s t x : Nat) : Prop := Dom s t x ∧ ∀ i, i < 3 → Dom s t (nb x i)

theorem inner_of_good {m s t x : Nat} (hx : x < 128) (hg : good m x = true)
    (ha : avoid m s t = true) : Inner s t x := by
  simp only [good, avoid, Bool.and_eq_true, Bool.not_eq_true'] at hg ha
  have key : ∀ y, m.testBit y = true → y ≠ s ∧ y ≠ t := by
    intro y hy
    constructor
    · intro e; subst e; rw [ha.1] at hy; cases hy
    · intro e; subst e; rw [ha.2] at hy; cases hy
  refine ⟨⟨hx, key x hg.1.1.1⟩, fun i hi => ⟨(basic' hx hi).1, ?_⟩⟩
  have : i = 0 ∨ i = 1 ∨ i = 2 := by omega
  rcases this with e | e | e <;> subst e
  · exact key _ hg.1.1.2
  · exact key _ hg.1.2
  · exact key _ hg.2

/-- the state (x, y, j) records f x = y and the image of the three neighbours -/
def St (s t : Nat) (f : Nat → Nat) (q : Nat × Nat × Nat) : Prop :=
  Inner s t q.1 ∧ f q.1 = q.2.1 ∧ ∀ i, i < 3 → f (nb q.1 i) = nb q.2.1 (q.2.2 + 2 * i)

theorem step_inv {s t : Nat} {f : Nat → Nat} (H : NearMirror s t f) {q : Nat × Nat × Nat}
    (h : St s t f q) {k : Nat} (hk : k < 3) (hi : Inner s t (nb q.1 k)) :
    St s t f (step q k) := by
  obtain ⟨x, y, j⟩ := q
  obtain ⟨h1, h2, h3⟩ := h
  simp only at h1 h2 h3 hi
  have hx : x < 128 := h1.1.1
  have e2 := h3 k hk
  obtain ⟨j', hj', hr⟩ := H.rev _ hi.1 hi.2
  have hb := idx_lt (nb x k) x
  have back := (basic' hx hk).2.2.2
  have r1 := hr _ hb
  rw [back, h2, e2] at r1
  have hy2 : nb y (j + 2 * k) < 128 := by rw [← e2]; exact H.maps _ hi.1
  have r2 : idx (nb y (j + 2 * k)) y = (j' + 2 * idx (nb x k) x) % 3 := by
    have h7 := (basic' hy2 (i := (j' + 2 * idx (nb x k) x) % 3) (by omega)).2.2.1
    rw [nb_mod (nb y (j + 2 * k)) (j' + 2 * idx (nb x k) x)] at h7
    rwa [← r1] at h7
  refine ⟨hi, e2, fun i hi' => ?_⟩
  have : (idx (nb y (j + 2 * k)) y + idx (nb x k) x) % 3 = j' := by omega
  show f (nb (nb x k) i) = nb (nb y (j + 2 * k)) ((idx (nb y (j + 2 * k)) y + idx (nb x k) x) % 3 + 2 * i)
  rw [this, ← e2]; exact hr i hi'

theorem run_inv {s t m : Nat} {f : Nat → Nat} (H : NearMirror s t f) (ha : avoid m s t = true) :
    ∀ (w : List Nat) (q : Nat × Nat × Nat), St s t f q → okWalk m q.1 w = true →
      St s t f (run q w)
  | [], _, h, _ => h
  | k :: w, q, h, hw => by
    simp only [okWalk, Bool.and_eq_true, decide_eq_true_eq] at hw
    have hk := hw.1.2
    have hx' : nb q.1 k < 128 := (basic' h.1.1.1 hk).1
    have hg : good m (nb q.1 k) = true := by
      cases w <;> simp only [okWalk, Bool.and_eq_true] at hw
      · exact hw.2
      · exact hw.2.1.1
    exact run_inv H ha w (step q k) (step_inv H h hk (inner_of_good hx' hg ha)) hw.2

def contra (p q : Nat × Nat × Nat) : Bool :=
  (decide (p.1 = q.1) && decide (p.2.1 ≠ q.2.1)) ||
  (decide (p.2.1 = q.1) && decide (q.2.1 ≠ p.1)) ||
  (decide (p.2.1 = q.2.1) && decide (p.1 ≠ q.1))

theorem contra_false {s t : Nat} {f : Nat → Nat} (H : NearMirror s t f) {p q : Nat × Nat × Nat}
    (hp : St s t f p) (hq : St s t f q) (h : contra p q = true) : False := by
  simp only [contra, Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq] at h
  rcases h with (⟨a, b⟩ | ⟨a, b⟩) | ⟨a, b⟩
  · apply b; rw [← hp.2.1, ← hq.2.1, a]
  · apply b
    have := H.selfInv p.1 hp.1.1 (by rw [hp.2.1, a]; exact hq.1.1)
    rw [hp.2.1, a, hq.2.1] at this; exact this
  · exact b (H.inj _ _ hp.1.1 hq.1.1 (by rw [hp.2.1, hq.2.1, a]))

/-! ## No near-mirror with at most two deleted atoms -/

def pairOk (m r : Nat) (c : List Nat × List Nat) : Bool := okWalk m r c.1 && okWalk m r c.2

def hits (r w j : Nat) (c : List Nat × List Nat) : Bool :=
  contra (run (r, w, j) c.1) (run (r, w, j) c.2)

def regionOk (R : Region) : Bool :=
  decide (R.root < 128) && good R.mask R.root &&
  R.menu.all (pairOk R.mask R.root) &&
  R.surv.all (fun v => v.2.2.all fun c => pairOk c.1 R.root c.2 && hits R.root v.1 v.2.1 c.2) &&
  allB 128 fun w => allB 3 fun j =>
    R.menu.any (hits R.root w j) || R.surv.any fun v => decide (v.1 = w) && decide (v.2.1 = j)

def cover : Bool := allB 128 fun s => allB 128 fun t =>
  regions.any fun R => avoid R.mask s t && R.surv.all fun v => v.2.2.any fun c => avoid c.1 s t

theorem regions_ok : regions.all regionOk = true := by decide +kernel
theorem cover_ok : cover = true := by decide +kernel

theorem pair_false {s t m r w j : Nat} {f : Nat → Nat} (H : NearMirror s t f)
    (h0 : St s t f (r, w, j)) {c : List Nat × List Nat} (ha : avoid m s t = true)
    (hp : pairOk m r c = true) (hh : hits r w j c = true) : False := by
  simp only [pairOk, Bool.and_eq_true] at hp
  exact contra_false H (run_inv H ha c.1 _ h0 hp.1) (run_inv H ha c.2 _ h0 hp.2) hh

theorem no_near_mirror_lt (s t : Nat) (hs : s < 128) (ht : t < 128) (f : Nat → Nat) :
    ¬ NearMirror s t f := by
  intro H
  have hc := allB_spec (allB_spec cover_ok s hs) t ht
  obtain ⟨R, hR, hc⟩ := List.any_eq_true.1 hc
  have hr := List.all_eq_true.1 regions_ok R hR
  simp only [regionOk, Bool.and_eq_true, decide_eq_true_eq] at hr hc
  obtain ⟨⟨⟨⟨r1, r2⟩, r3⟩, r4⟩, r5⟩ := hr
  have hin := inner_of_good r1 r2 hc.1
  obtain ⟨j, hj, hrev⟩ := H.rev _ hin.1 hin.2
  have h0 : St s t f (R.root, f R.root, j) := ⟨hin, rfl, hrev⟩
  have h5 := allB_spec (allB_spec r5 (f R.root) (H.maps _ hin.1)) j hj
  rw [Bool.or_eq_true] at h5
  rcases h5 with h | h
  · obtain ⟨c, hc1, hc2⟩ := List.any_eq_true.1 h
    exact pair_false H h0 hc.1 (List.all_eq_true.1 r3 c hc1) hc2
  · obtain ⟨v, hv1, hv2⟩ := List.any_eq_true.1 h
    simp only [Bool.and_eq_true, decide_eq_true_eq] at hv2
    obtain ⟨c, hc1, hc2⟩ := List.any_eq_true.1 (List.all_eq_true.1 hc.2 v hv1)
    have := List.all_eq_true.1 (List.all_eq_true.1 r4 v hv1) c hc1
    simp only [Bool.and_eq_true] at this
    rw [hv2.1, hv2.2] at this
    exact pair_false H h0 hc2 this.1 this.2

/-! ## F has no symmetry -/

/-- a symmetry of the abstract graph (no assumption on orientation) -/
structure Aut (f : Nat → Nat) : Prop where
  maps : ∀ x, x < 128 → f x < 128
  inj : ∀ x y, x < 128 → y < 128 → f x = f y → x = y
  adj : ∀ x y, x < 128 → y < 128 → Adj x y → Adj (f x) (f y)

def upd (a : Nat → Nat) (v c : Nat) : Nat → Nat := fun x => if x = v then c else a x

def srch : List (Nat × Nat × List Nat × List Nat) → (Nat → Nat) → Bool
  | [], a => allB 128 fun x => decide (a x = x)
  | (v, p, b, u) :: l, a => allB 3 fun k =>
      let c := nb (a p) k
      !(b.all (fun y => decide (Adj (a y) c)) && u.all (fun y => decide (a y ≠ c))) ||
        srch l (upd a v c)

def validOrder : List (Nat × Nat × List Nat × List Nat) → List Nat → Bool
  | [], as => allB 128 fun x => as.contains x
  | (v, p, b, u) :: l, as => decide (v < 128) && as.contains p && decide (Adj p v) &&
      b.all (fun y => as.contains y && decide (Adj y v)) &&
      u.all (fun y => as.contains y && decide (y ≠ v)) && validOrder l (v :: as)

theorem srch_sound {f : Nat → Nat} (H : Aut f) :
    ∀ (l : List (Nat × Nat × List Nat × List Nat)) (as : List Nat) (a : Nat → Nat),
      (∀ x, x ∈ as → x < 128 ∧ f x = a x) → validOrder l as = true → srch l a = true →
      ∀ x, x < 128 → f x = x
  | [], as, a, h, hv, hs, x, hx => by
    have h1 := allB_spec hv x hx
    have h2 := allB_spec hs x hx
    simp only [List.contains_iff_mem, decide_eq_true_eq] at h1 h2
    rw [(h x h1).2, h2]
  | (v, p, b, u) :: l, as, a, h, hv, hs, x, hx => by
    simp only [validOrder, Bool.and_eq_true, decide_eq_true_eq, List.contains_iff_mem] at hv
    obtain ⟨⟨⟨⟨⟨v1, v2⟩, v3⟩, v4⟩, v5⟩, v6⟩ := hv
    have hp := h p v2
    have hadj := H.adj p v hp.1 v1 v3
    rw [hp.2] at hadj
    have : ∃ k, k < 3 ∧ nb (a p) k = f v := by
      rcases hadj with e | e | e
      · exact ⟨0, by omega, e⟩
      · exact ⟨1, by omega, e⟩
      · exact ⟨2, by omega, e⟩
    obtain ⟨k, hk, ek⟩ := this
    have hs' := allB_spec hs k hk
    simp only [ek] at hs'
    have c1 : b.all (fun y => decide (Adj (a y) (f v))) = true := by
      rw [List.all_eq_true]; intro y hy
      have := List.all_eq_true.1 v4 y hy
      simp only [Bool.and_eq_true, decide_eq_true_eq, List.contains_iff_mem] at this
      have hy' := h y this.1
      rw [decide_eq_true_eq, ← hy'.2]; exact H.adj _ _ hy'.1 v1 this.2
    have c2 : u.all (fun y => decide (a y ≠ f v)) = true := by
      rw [List.all_eq_true]; intro y hy
      have := List.all_eq_true.1 v5 y hy
      simp only [Bool.and_eq_true, decide_eq_true_eq, List.contains_iff_mem] at this
      have hy' := h y this.1
      rw [decide_eq_true_eq, ← hy'.2]; intro e; exact this.2 (H.inj _ _ hy'.1 v1 e)
    rw [c1, c2] at hs'
    simp only [Bool.and_self, Bool.not_true, Bool.false_or] at hs'
    refine srch_sound H l (v :: as) (upd a v (f v)) ?_ v6 hs' x hx
    intro z hz
    by_cases e : z = v
    · subst e; exact ⟨v1, by simp [upd]⟩
    · have hz' : z ∈ as := by
        rcases List.mem_cons.1 hz with h' | h'
        · exact absurd h' e
        · exact h'
      exact ⟨(h z hz').1, by simp [upd, e, (h z hz').2]⟩

theorem order_ok : validOrder order0 [root0] = true := by decide +kernel
theorem srch_ok : (allB 128 fun w => srch order0 (fun _ => w)) = true := by decide +kernel

theorem asymmetric (f : Nat → Nat) (H : Aut f) : ∀ x, x < 128 → f x = x := by
  have hr : root0 < 128 := by decide
  refine srch_sound H order0 [root0] (fun _ => f root0) ?_ order_ok
    (allB_spec srch_ok _ (H.maps _ hr))
  intro x hx
  have : x = root0 := by simpa using hx
  subst this; exact ⟨hr, rfl⟩

/-! ## A nontrivial partial automorphism with two deleted atoms -/

def phi (x : Nat) : Nat := (phiTable >>> (8 * x)) % 256

def phiOk : Bool := allB 128 fun x => !decide (Dom 29 30 x) ||
  (decide (phi x < 128) && decide (phi x ≠ 35) && decide (phi x ≠ 36) && decide (phi x ≠ x) &&
   allB 128 fun y => !decide (Dom 29 30 y) ||
     ((decide (Adj x y) == decide (Adj (phi x) (phi y))) && (decide (x = y) || decide (phi x ≠ phi y))))

theorem phi_ok : phiOk = true := by decide +kernel

theorem phi_partial : PartialAut 29 30 phi ∧
    ∀ x, Dom 29 30 x → phi x ≠ x ∧ phi x ≠ 35 ∧ phi x ≠ 36 := by
  have key : ∀ x, Dom 29 30 x → (((phi x < 128 ∧ phi x ≠ 35) ∧ phi x ≠ 36) ∧ phi x ≠ x) ∧
      ∀ y, Dom 29 30 y → (Adj x y ↔ Adj (phi x) (phi y)) ∧ (x = y ∨ phi x ≠ phi y) := by
    intro x hx
    have h := allB_spec phi_ok x hx.1
    simp only [hx, decide_true, Bool.not_true, Bool.false_or, Bool.and_eq_true,
      decide_eq_true_eq] at h
    refine ⟨h.1, fun y hy => ?_⟩
    have h2 := allB_spec h.2 y hy.1
    simp only [hy, decide_true, Bool.not_true, Bool.false_or, Bool.and_eq_true, Bool.or_eq_true,
      decide_eq_true_eq, beq_iff_eq, decide_eq_decide] at h2
    exact h2
  refine ⟨⟨fun x hx => (key x hx).1.1.1.1, fun x y hx hy e => ?_, fun x y hx hy => ((key x hx).2 y hy).1⟩,
    fun x hx => ⟨(key x hx).1.2, (key x hx).1.1.1.2, (key x hx).1.1.2⟩⟩
  rcases ((key x hx).2 y hy).2 with h | h
  · exact h
  · exact absurd e h

/-! ## F is an isolated-pentagon map with 12 pentagons and 54 hexagons
The face to one side of the dart (x, i) is followed with `turn`. -/

def turn (d : Nat × Nat) : Nat × Nat := (nb d.1 d.2, (idx (nb d.1 d.2) d.1 + 1) % 3)

/-- length of the face of a dart: 5, 6, or 0 if neither -/
def faceLen (d : Nat × Nat) : Nat :=
  let d1 := turn d; let d2 := turn d1; let d3 := turn d2; let d4 := turn d3; let d5 := turn d4
  if d1 = d ∨ d2 = d ∨ d3 = d ∨ d4 = d then 0 else if d5 = d then 5 else if turn d5 = d then 6 else 0

def countB : Nat → (Nat → Bool) → Nat
  | 0, _ => 0
  | n + 1, p => (if p n then 1 else 0) + countB n p

/-- every face has 5 or 6 sides; each atom is on at most one pentagon; exactly 60 atoms are on a
pentagon, so there are 60/5 = 12 pentagons and (384 - 60)/6 = 54 hexagons, and
V - E + F = 128 - 192 + 66 = 2 -/
theorem faces_ok :
    (allB 128 fun x => allB 3 fun i => faceLen (x, i) == 5 || faceLen (x, i) == 6) = true ∧
    (allB 128 fun x => decide (countB 3 (fun i => faceLen (x, i) == 5) ≤ 1)) = true ∧
    countB 128 (fun x => countB 3 (fun i => faceLen (x, i) == 5) == 1) = 60 := by
  decide +kernel

/-! ## Conclusion -/

theorem no_near_mirror (s t : Nat) (hs : s < 128) (ht : t < 128) :
    ¬ ∃ f, NearMirror s t f := fun ⟨f, h⟩ => no_near_mirror_lt s t hs ht f h

/-- F has no symmetry, has a nontrivial partial automorphism with two deleted atoms, and has no
near-mirror with one or two deleted atoms. -/
theorem counterexample :
    (∀ f, Aut f → ∀ x, x < 128 → f x = x) ∧
    (∃ f, PartialAut 29 30 f ∧ ∀ x, Dom 29 30 x → f x ≠ x) ∧
    (∀ s t, s < 128 → t < 128 → ¬ ∃ f, NearMirror s t f) :=
  ⟨asymmetric, ⟨phi, phi_partial.1, fun x hx => (phi_partial.2 x hx).1⟩, no_near_mirror⟩

#print axioms counterexample
#print axioms faces_ok
