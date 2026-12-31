# Adversarial review of note.md (30 December 2026)

*Note added after the review: the file MainExplicit.lean named below was merged into lean/SecondStructure.lean, and all points marked "to fix" were applied.*

**Verdict.** No fatal error. The proof is correct and it proves the published conjecture. Two things matter most: (1) a half-page proof of the bare conjecture exists (section 3), so the note's real added value is the restricted form; (2) the only external dependency, RX3C, can be removed (section 2). Nothing here was checked by a second human or a proof assistant.

## 1. Ranked findings

### Fatal
None.

### To fix
1. **RX3C rests on an unread source.** Sentence: "RX3C is NP-complete: T. F. Gonzalez, Theoretical Computer Science 38 (1985) 293–306 [S]." Later papers define it differently: arXiv 2302.11291 says "multiset H", arXiv 1606.03366 says "collection" and points to Gonzalez, Theorem A.1. The note's sentence "the same multiset convention" is true of 2302.11291 only; Gonzalez's own convention was not seen. *Fix:* add section 2 below. It proves the exactly-three version from ordinary X3C, with no repeated triples, so both conventions are covered.
2. **The bare conjecture has a much shorter proof.** Sentence: "Theorem 1 [P]. The conjecture is true. …" followed by one long construction. A reader will see the 49-unknown system as necessary; it is not. *Fix:* give section 3 below as the proof of the conjecture and of Corollary 2, and present the present construction as the strengthening (simple graph, degree at most 4, all tiles different). Say plainly that the difficulty is modest.
3. **Prior-work statement.** Sentence: "the journal version … could not be opened." A search lists a copy in the University of Amsterdam repository (pure.uva.nl, file 241155889). It was blocked by this session's network settings, so I did not read it. *Fix:* open it in a browser before publishing and check that the conjecture is still stated as open there.
4. **Empty and trivial cases.** Sentence: "given 3q elements and a list of 3q triples". *Fix:* write "q ≥ 1", and in section 1 "graphs have at least one vertex" (Lemma 4(a) uses it only inside the proof).

### Optional
5. Sentence: "If γ = 1, no triple contains any element among the chosen ones, so no triple is chosen". Garbled. *Fix:* "If γ = 1, no element lies in a chosen triple, so no triple is chosen."
6. Sentence: "Given a graph G and a labeling λ". The conjecture speaks of "an assembling pot for a graph G". *Fix:* add "The pot alone is enough as input here: G is the only graph that uses each tile exactly once. So the result does not depend on whether G, λ, the pot, or several of them are given." Tile multiplicities are at most 3, so unary or binary encoding makes no difference.
7. Sentence: "We do not claim that the general problem is in NP". True, but more can be said: under condition 1 (degree at most 4) the problem **is** in NP. The certificate is H with its labeling; H has degree at most 4, and isomorphism of bounded-degree graphs is polynomial (Luks 1982 [S]). So the restricted problem is NP-complete, and Corollary 2 is coNP-complete on labelings with that degree bound.
8. Lemma 4(c): the twin argument is correct but dense. A shorter ordering: Q-neighbour or not separates S from the rest; S-neighbour or not separates E from Q; then compare inside each class.
9. Section 5: the tests compare compositions and twins; they never assemble graphs from tiles or run an isomorphism test. *Fix:* cite relecture/verif.py for that.
10. Section 5, "106 instances": random instances with q ≥ 2 only. All 7 instances with q = 2 (up to renaming) are now covered in verif.txt.

## 2. Text to add: "exactly three" from ordinary X3C [P]

X3C: 3q elements, a set of triples, is there an exact cover? NP-complete (it contains 3-dimensional matching, Karp 1972). We build an equivalent instance with every element in exactly three triples and no repeated triple.

*Step 1, at most three.* Let x lie in d ≥ 4 triples. Replace x by copies x_1, …, x_d, one in each of these triples. Add new elements a_j, b_j and triples {x_j, a_j, b_j}, {a_j, b_j, x_{j+1}} for 1 ≤ j < d. In an exact cover, a_j and b_j are covered by exactly one of these two triples. So the d − 1 pairs cover d − 1 different copies, and exactly one copy x_i is left to its original triple. Any i is possible: use x_j for j < i and x_{j+1} for j ≥ i. Hence covers correspond one to one. The number of elements grows by 3(d − 1). A copy lies in at most three triples, a_j and b_j in two.

*Step 2, exactly three.* Say x is missing 3 − occ(x) occurrences. With 3n' elements and m triples, 9n' − 3m occurrences are missing in total, a multiple of 3. Group them in threes x, y, z (repeats allowed). For each group add new elements a, b, c and triples {x,a,b}, {y,a,c}, {z,b,c}, {a,b,c}. Every occurrence count is now 3, and no triple is repeated, even if x = y = z. If an exact cover used one of the first three triples, say {x,a,b}, then c would be uncovered, since every triple containing c meets {a,b}. So it uses {a,b,c}, and the rest is an exact cover of the old instance. ∎

If one prefers to quote Garey and Johnson [SP2] (at most three occurrences; quoted from memory, not re-read), step 2 alone is enough.

## 3. Short proof of the conjecture, straight from X3C [P]

Take X3C with q ≥ 2, elements 1..3q, different triples T_1, …, T_m, and let d_i be the number of triples containing i. Tiles:

- M = {x_i repeated d_i + 1 times for each i, t_s three times for each s, f repeated 2q + 2 times};
- T_s = {t̂_s, t̂_s, x̂_i for i in T_s}; N_s = {t̂_s};
- Z = {x̂_1, …, x̂_{3q}, f̂ repeated q + 1 times}; F = {f̂}.

G uses M, Z, every T_s and every N_s once, and F q + 1 times. All labels balance; G is connected and has N = 2m + q + 3 vertices.

*Orders.* Let a realized graph use M exactly k times. The balances are 2T_s + N_s = 3k, (q+1)Z + F = (2q+2)k, and Σ_{s∋i} T_s + Z = (d_i+1)k. Summing the last over i gives ΣT_s + qZ = (m+q)k. So the order is k + (3mk − ΣT_s) + Z + (2q+2)k − (q+1)Z = kN. Every tile other than M has only hatted arms, so k ≥ 1. Nothing is smaller than G.

*Order N.* Now k = 1, so T_s is 0 or 1 and Z ≤ 2. The number of s with i ∈ T_s and T_s = 0 is Z − 1 for every i. Z = 0 is impossible. Z = 1 gives T_s = 1 for all s, which is G (all arms go to M, so the graph is determined). Z = 2 says exactly that the unused T_s form an exact cover, and each exact cover arises. In that case there are m + 2q vertices of degree 1, against m + q + 1 in G; these differ as q ≥ 2, so the graph is not isomorphic to G. ∎

This proves the conjecture and Corollary 2 without RX3C. It does **not** give a simple graph, bounded degree or different tiles for all vertices. (q = 1 must be excluded: the two graphs are then isomorphic, which the script confirms.)

## 4. What was attacked and held

- **Statement against source.** The quotation is exact. "Realizes" is P_λ(H) ⊆ P (Definition 1.8), so H need not use every tile, as the note says. Theorems 2.1 and 2.3 are described correctly. Corollary 2 matches Scenario 3 (section 1.3).
- **Loops, multigraphs, disconnected graphs.** Lemma 4(a) uses only label counts, so it covers them. No tile has both a and â, so loops cannot occur; S_v has its arms in three different equations, so double edges cannot occur.
- **Lemma 3.** (a), (b), (c) correct, both directions. The solutions correspond one to one to the covers, plus all ones.
- **Counts.** 9·3q + 3·6q + 4q = 49q; 9·3q + 4·6q + 12q = 63q; 49q + 126q = 175q; labels 63q + 63q + (63q − 1) = 189q − 1. Check: Σ|e_i| = 63q + 60q + 24q = 147q = 3·49q.
- **Degenerate cases.** q = 1 (three equal triples, always yes) works. Repeated triples work. L ≥ 2 always.
- **Lemma 4.** (a), (b), (c) correct. Remarks correct.
- **Not trivially true.** The hard part is that every tile must already appear in G. The usual "cheating tile plus padding" argument fails for that reason; section 3 gets round it.

## 5. Program

`python3 verif.py > verif.txt` (about 4.5 minutes, networkx only; reduction.py is not imported, no integer solver). All checks pass.

- All solutions of the system, by own backtracking, for 32 instances: q = 1, all 7 instances with q = 2, and random ones with q = 3, 4, 5. Number of solutions = 1 + number of covers, and the covers read off are the right ones.
- Exact certificate for each instance that order = N × (uses of Q_1). This implies Lemma 4(a).
- Exhaustive bond-by-bond assembly from one tile, using only "a meets â", at order ≤ N: one instance with q = 1 and four with q = 2. The complete graphs all have order N. There are 1 + (number of covers) compositions, and graphs not isomorphic to G exist exactly when there is a cover. The isomorphism test is Weisfeiler-Leman, then VF2 when hashes agree.
- Section 2: 1500 random X3C instances, same number of covers before and after.
- Section 3: 400 random instances, plus bond-by-bond assembly on three.

Limits: small sizes only. The bond-by-bond search discards partial assemblies that provably need more than N tiles; that bound comes from the tile definitions, not from the note's equations.

## 6. Citation and prior proofs

- Gonzalez 1985 was not read. Support found: arXiv 2302.11291 (multiset, "NP-hard [45]"); arXiv 1606.03366 ("Theorem A.1"); a web post (dobranow.ski, "RX3C is NP-complete") that credits Gonzalez, notes his use of an unpublished result quoted by Garey and Johnson, and gives a separate proof with the same two-step plan as section 2. Credit it if section 2 is used. I wrote section 2 after seeing a summary of that post, not its full text.
- Web searches, and the text of arXiv 2203.07343, 2210.15295, 2302.13014, 2310.04398, 2408.00192 and 2502.03716 (searched by keyword, not read in full): no proof of the conjecture found. This does not prove there is none.

## 7. Most fragile point

In the mathematics: Lemma 3(b), since it guarantees both different tiles and no twins in G; it held in every test. For publication: novelty, because the short proof shows the result is within easy reach, and the journal version has not been read.

# Second pass (31 December 2026): revised note.md, README.md, lean/SecondStructure.lean

**Verdict.** No fatal error and no false theorem. The file compiles (19 s, Mathlib v4.27.0 checkout); axioms printed: propext, Classical.choice, Quot.sound; no `sorry`. The Lean definitions match the note and the source. One real weakness: the statement of `main` is weaker than what its proof gives (finding 1).

## Ranked findings

### To fix
1. **`main` only says that some G exists for each instance.** Read alone, "∃ l G, … (second graph ↔ ExactCover)" does not say that G is built from the instance in a uniform way. It could be met by choosing one graph when a cover exists and another when it does not. So it does not carry the reduction. The proof does use the explicit graph `build …`. *Fix:* state the theorem for that graph. I did this in `relecture/MainExplicit.lean`, theorem `main_explicit`: for **every** numbering ε of the equations and every choice D of the auxiliary bijections, `build (fun u k => ε (D.inc u k)) (fun _ => 1)` has all the properties. Same proof, three small edits; it compiles with the same three axioms. Otherwise add to section 6: "The statement of `main` asserts existence only; that G is the explicit graph of section 4 is seen in the definition `build`, not in the statement."
2. **README overclaims Lean.** "Lean 4 proof of the construction (everything except NP-completeness of the starting problem and running time)". The short proof is not covered either. *Fix:* "Lean 4 proof of the correctness of the construction for the restricted version; not covered: NP-completeness of the starting problems, running time, the short proof."
3. **Section 6, list of what is not verified.** It omits Corollary 2, the reduction from X3C to RX3C, and the remark on NP membership. *Fix:* add them.
4. **Header of SecondStructure.lean.** "`main` is Theorem 1 without the words …" is outdated: it is Theorem 1'.
5. **Section 2, "one vertex of very large degree".** There are two: M, and Z with degree 4q + 1. Also M and Z are joined by many edges, not double ones. *Fix:* "Here G has multiple edges, two vertices of very large degree, and q + 1 equal tiles F."

### Optional
6. Section 2, "With 3n elements and m triples". Say why the number is still a multiple of 3: the first step adds 3(d − 1) elements for each x.
7. Section 2, "We may assume q ≥ 2". Add "(q = 1 is decided directly)".
8. Lemma 4(c), "E_i is adjacent to Q_i; if Q_j were its twin, …". The first clause is not used; delete it. The new argument is correct in every case, j = i included.
9. "The pot alone is enough as input for Theorem 1'". Correct. It also holds for Theorem 1 if N is given with the pot.
10. ETAT.md still says that the review is in progress and lists Lean as future work.

## Checked and correct
- Section 2, short proof: balances, order kN, cases Z = 0, 1, 2, and the count of m + 2q against m + q + 1 vertices of degree 1.
- Section 2, X3C to RX3C: both steps, elements in no triple, several modified elements in one triple, no repeated triple.
- Remark on NP: right for tiles with at most four arms. The labeling bounds the degree of H, and multiple edges and loops can be removed by subdivision before the isomorphism test. Luks 1982 was not re-read.
- Sections 5 and 7: figures agree with teste.txt and verif.txt.

## Lean definitions against the source
- `LGraph`: loops and multiple edges allowed; `src` carries the un-hatted end and `tgt` the hatted one, as in Definition 1.6. A loop puts both ends in the tile of its vertex, as in Definition 1.7.
- `tile`, `pot`, `UsesOnly`: Definitions 1.7 and 1.8. H need not use every tile. The condition that each label has its complement holds automatically for a pot made from a graph.
- `Iso`: a bijection on vertices and one on edges, ignoring labels and direction. This is multigraph isomorphism and is symmetric, so the direction `G.Iso H` does not matter.
- `Simple`, `Connected`: standard. The empty graph would count as connected, but G has order 175q > 0. H empty is excluded where needed.
- No loss from the types. H carries labels of `Lab l`, but `UsesOnly` allows only labels of G anyway. Vertex and edge types are in `Type`; every finite graph has a copy there.
- `Inst`: a list of n triples with repeats allowed, three different elements each, exactly three triples per element: RX3C with repeats. `ExactCover` is right.
- No vacuity: `Inst` is inhabited, with a "yes" instance (q = 1) and a "no" instance (q = 2), both checked in Lean in MainExplicit.lean.
- "At most 4 arms" is what is proved; "maximum degree 4" in the note is the same since some E_i has 4 arms.
- The q = 1 remark in section 6 is right: parallel rails still give different equations, so Lemma 3 holds.

I judged definitions and statements, not the proof script, which the Lean kernel checks.

**Most fragile point now:** the unread journal version for novelty; for the formal part, finding 1.
