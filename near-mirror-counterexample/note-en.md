# The "near-mirror" conjecture is false: a fullerene with 128 atoms
Cyrus White (whiteshade15), 30 December 2026. English translation of [note.md](note.md).
Status labels: [P] proved here, by exact computation where needed; [C] cited and read; [S] assumed, or source read only in part; [G] conjectured.

> **Reservations.** We do not claim that this result is new. Proofs, programs and reviews were produced with the help of an AI; no specialist has reviewed them. Of one Zenodo record of December 2026 on the same conjecture, only the abstract was read (§ 2).

## 1. Question
A fullerene is a 3-connected cubic plane graph whose faces are pentagons and hexagons. We also call it a *cage*; atoms are vertices and bonds are edges. It is "IPR" if no two pentagons touch. A *partial automorphism* of F is an isomorphism φ between two induced subgraphs F − S and F − S', with |S| = |S'| = k, its *deficiency*. The *depth* d(F) is the smallest deficiency of a partial automorphism other than a restriction of the identity.

φ is a *near-mirror* (Pastorek's Definition 3) if φ(φ(x)) = x whenever x and φ(x) are in its domain, and if it reverses the cyclic order of the neighbours of every atom whose three neighbours are in the domain.

**Pastorek's Conjecture 1** ([arXiv:2609.02585](https://arxiv.org/abs/2609.02585), Section 7) [C]. If F is an IPR fullerene without symmetry and d(F) ∈ {2, 3}, then d(F) is realised by a near-mirror. The author verified it on the 727 cages concerned, up to 118 atoms.

## 2. State of the art
- [C] Pastorek, arXiv:2609.02585: the conjecture, its verifications, and d(F) ∈ {0, 2, 3, 4}.
- [C, PDF read, archive not read] H. C. Jung, Zenodo 24980896 (9 December 2026 version of 24714172): in 43 cages, the 39 partial automorphisms of deficiency 2 delete the same pair on both sides and are orientation-reversing involutions. Section 5 asks whether a map between two different pairs can reverse orientation without being an involution, and whether every cage of depth 2 has exactly three deleted pairs that give near-mirrors. The cages of Theorem 1 answer yes to the first question and no to the second.
- [S, abstract only] Zenodo 24778735 (3 December 2026): cuts after deletion of three atoms; says that the conjecture remains open in general.
- [S, automatic summary] arXiv:2612.05515, co-written by the author of the conjecture, on the depth of graphs in general: does not seem to discuss fullerenes.
- Searched on 30 December 2026, without finding a refutation: OpenAlex (5 phrasings), extended web search (2), GitHub issues (4) and GitHub repositories (3).

## 3. Results
**Theorem 1 [P, by exact computation].** Conjecture 1 is false. There is an IPR fullerene with 128 atoms, without symmetry, with d(F) = 2, none of whose partial automorphisms of deficiency 2 is a near-mirror. It has exactly six nontrivial partial automorphisms of deficiency 2. All are restrictions of φ or φ⁻¹ for one and the same permutation φ of order 6 of the atoms, except that two of the six agree with φ or φ⁻¹ only up to exchanging the images of two adjacent atoms (the exchange of p and q in Theorem 2). Four examples are given: two with 128 atoms and two with 198 atoms.

**Flip.** Let e = pq be a bond of a fullerene, a and x the other neighbours of p, b and y those of q, in the cyclic order a, x, b, y around e. The *flip* of e (Stone-Wales transformation) joins p to x and b, and q to y and a. The resulting graph is written F_e.

**Theorem 2 [P].** Let F be a fullerene without symmetry, IPR or not. Then d(F) = 2 if and only if F_e is isomorphic to F for some bond e. Moreover, every nontrivial partial automorphism of deficiency 2 is the restriction of an isomorphism ψ : F_e → F, up to exchanging the names p and q in F_e, and the deleted atoms are {p, q}, {a, b} or {x, y}.

The *side faces* of a bond are the two faces that contain it; its *end faces* are the two other faces that contain one of its endpoints. A bond is *flippable* if its two side faces are hexagons and its two end faces are pentagons. This is necessary for F_e to be a fullerene.

**Theorem 3 [P].** Let F be an IPR fullerene without symmetry with d(F) = 2. Assume (H): no face of F is a side face or an end face of two different flippable bonds. Then every ψ of Theorem 2 reverses orientation and has order 2, 6 or 10. It gives a near-mirror if and only if its order is 2.

**Reading.** Order 6 corresponds to a cage that would have a 3-fold axis and a perpendicular mirror plane. Three flippable bonds cross this plane. Two are set one way and the third the other way: no symmetry is left, but turning by a third of a turn while passing through the mirror changes only one bond. Hypothesis (H) is true for the two cages with 198 atoms. It is false for the two cages with 128 atoms: Theorem 3 does not apply to them, and order 6 is observed there by computation. The conjecture therefore conflates "hidden symmetry" and "hidden mirror": the hidden symmetry can be a rotation-reflection.

**Not settled.** The case d(F) = 3. Theorem 3 without hypothesis (H). Order 10: no example found. The smallest counterexample: it has between 120 and 128 atoms, the lower bound coming from Pastorek's verification. [G] There are counterexamples of arbitrarily large size.

## 4. Proof of Theorem 1
`scripts/verif.py` (standard library only) reads the list of neighbours and the list of faces, then checks:
1. the graph is cubic, 3-connected (all deletions of 1 or 2 atoms), and the faces make it a sphere with 12 pentagons, no two of which share an atom, the other faces being hexagons;
2. the only automorphism of the abstract graph is the identity;
3. there is no nontrivial partial automorphism of deficiency 1;
4. all isomorphisms F − S → F − S', for all pairs S and S', by exhaustive backtracking on the abstract graph, without using the plane embedding or Theorem 2. Neighbourhood colours serve only to discard impossible pairs. Six nontrivial ones remain;
5. for each of them, φ(φ(x)) ≠ x for 122 atoms (cages with 128 atoms), whereas the cyclic order is reversed everywhere. ∎

**Check in Lean.** The core of Theorem 1 is verified in Lean, not the whole refutation. The file `lean/NearMirror.lean` makes the Lean 4 kernel check, for the first cage with 128 atoms, with no added library, no `sorry` and no `native_decide`:
- the only symmetry of the abstract graph is the identity;
- there is a nontrivial partial automorphism after deletion of two atoms;
- there is no near-mirror after deletion of one or two atoms;
- the faces traced around the atoms have 5 or 6 sides, each atom is on at most one pentagon, and 60 atoms are on a pentagon.

Lean does not verify connectivity or 3-connectivity, nor the step from these faces to planarity (Euler's formula, 128 − 192 + 66 = 2), nor the absence of a nontrivial partial automorphism of deficiency 1 (checked by `verif.py`, and excluded by Pastorek's Theorem 4). It verifies neither the three other cages nor Theorems 2 and 3. The only axioms used are `propext` and `Quot.sound`, which are part of Lean.

## 5. Proof of Theorem 2
We use the following: F has girth 5; it is cyclically 5-edge-connected (every cut with a cycle on both sides has at least 5 edges); two distinct faces have either nothing or one edge in common, so two non-adjacent atoms lie together on at most one face (*). These three facts are stated by Pastorek (Section 5 and Observation 4) [C].

**Easy direction.** If ψ : F_e → F is an isomorphism, then F_e − {p, q} = F − {p, q}, so ψ restricts to a partial automorphism of deficiency 2. If it were trivial, ψ would fix all atoms except p and q. Then F and F_e would have the same bonds up to exchanging p and q, which is false because {a, x} is neither {x, b} nor {a, y}. So d(F) ≤ 2, and d(F) ≥ 2 by Pastorek (Theorem 4) [C].

**Hard direction.** Let φ : F − S → F − S' be nontrivial, |S| = 2, G = F − S. Build F' by adding to G two atoms, joined to each other and to G as S' is to F − S', through φ. Then φ extends to an isomorphism ψ : F' → F, and F' is a fullerene. If F' = F (up to exchanging the two added atoms), ψ is a nontrivial automorphism of F, which is excluded. So F' ≠ F.

*The embedding of G is unique.* Let Ĝ be the cubic graph obtained from G by removing an atom of degree 1, if there is one, then suppressing the atoms of degree 2. This is possible: G has no cycle made only of atoms of degree 2. These atoms are neighbours of a deleted atom; two neighbours of the same deleted atom are not joined (girth 5), so such a cycle would alternate between neighbours of the first and neighbours of the second. It would contain, in a row, a neighbour of the first, a neighbour of the second and another neighbour of the first; with the first deleted atom, this makes a cycle of length 4, impossible. If an atom c of degree 1 was removed, its neighbour z also gets degree 2, but z is adjacent to no other atom of degree 2 (this would give a cycle of length 4 through c), so the argument holds. If Ĝ had a cut of at most two edges, each side would contain a cycle: a side with w vertices and at most two outgoing edges has at least (3w − 2)/2 internal edges, hence at least w if w ≥ 2; and if w = 1, parity forces a loop. Lift it to a cut of G of at most two edges, then put the atoms of S back. If they are not adjacent, each goes to the side where it has more neighbours, and adds at most one edge. If they are adjacent, put them together on the side that contains at least two of their four other neighbours, which adds at most two edges. The cut of F has at most four edges, with a cycle on each side: impossible. So Ĝ is 3-edge-connected and cubic, hence simple and 3-connected, and its embedding is unique up to reflection (Whitney). So is that of G, except for the place of the atom of degree 1.

The type of S' is that of S (number of edges and degrees of G).

*Case I: S = {p, q}, adjacent.* The four neighbours a, x, b, y are distinct (girth 5) and lie in this order on the boundary of a face T of G, the hole. In F', the two added atoms are adjacent, hence in the same face of G, which contains a, x, b, y. It is T: another face of G is a face of F, and would contain a and x, already together on a face through p, against (*). In T, two joined pairs do not cross: the partition is {a, x | b, y}, which gives F back, or {x, b | y, a}, which gives F_e.

*Case II: S = {a, b}, not adjacent and with no common neighbour.* Write a1, a2, a3 and b1, b2, b3 for their neighbours, u and v for the added atoms. Since F' ≠ F, we may assume that u is joined to a1, a2 and b1, and v to a3, b2 and b3. By (*), u is in a face of G that is not a face of F and contains a1 and a2.

- *II.1: a and b have no common face.* The holes T_a and T_b are distinct. We show that u is in T_a (likewise, v is in T_b). Otherwise u is in T_b, so a1 and a2 are on faces R1 and R2 of F that contain b. Let Q be the face that contains a1, a and a2. If R1 = R2, this face and Q contradict (*). Otherwise R1, R2 and Q touch pairwise, so they have a common atom w (Pastorek, Observation 4(b)). The atom b is not on Q, so w is the other end of the bond common to R1 and R2. Moreover, Q and R1 have a bond in common, which contains a1 and w; Q and R2 have a bond in common, which contains a2 and w. (We have w ≠ a1 and w ≠ a2: otherwise a1 and a2 would be on one same face R1 or R2, excluded above.) Then a, a1, w, a2 is a cycle of length 4, impossible.
 So u is in T_a and v is in T_b. The boundary of T_a is made of three arcs, between a1 and a2, a2 and a3, a3 and a1, of length 3 or 4 (the face minus two). The atom b1 is on one of them. If it is between a1 and a2, it cuts an arc of length at most 4 into two pieces; one has length at most 2, and closes with u a cycle of length at most 4, impossible. If it is between a2 and a3 (the other case is symmetric), the arc from a2 to b1 has length at least 3, hence exactly 3, and b1 is adjacent to a3. Put p = a3 and q = b1. Then F' is obtained from F by replacing the bonds ap and bq with bp and aq. Since a and b have no common face, they are opposite in the cyclic order a, x, b, y around pq: F' is the flip of pq, and S = {a, b}.
- *II.2: a and b have a common face R.* It is unique by (*). Having neither a bond nor a common neighbour, a and b are opposite in a hexagon. We renumber their neighbours so that R = a, a2, b2, b, b3, a3. There is a single hole, whose six atoms are in the order a1, a2, b2, b1, b3, a3. The atoms u and v are both in it, without crossing: each is joined to three consecutive atoms. Apart from F, there remain {a1, a2, b2} and {a2, b2, b1} with their complements. Both contain a2 and b2, which are adjacent, and this gives a triangle: impossible.

*Case III: S = {a, b} with a common neighbour c.* It is unique (girth 5). Let z be its third neighbour, a1, a2 and b1, b2 the other neighbours of a and b. In G, c has degree 1; in F', it is therefore joined to u and v. The atoms c, u, v are together in a face of G − c that contains z, a1, a2, b1, b2. It is the hole of {a, b, c}, by (*) with a1 and a2. It carries these atoms in the order z, a1, a2, b2, b1. The tree formed by c, u, v is drawn without crossing in this hole, so the two atoms joined to u are consecutive in this order, z being set aside as an endpoint, and so are those joined to v: only the partition {a1, a2 | b2, b1} fits, because the two others contain a1 with b1 or b2, and these pairs are not consecutive. So F' = F, excluded.

In all cases F' = F_e, and S is {p, q}, {a, b} or, exchanging the roles, {x, y}. ∎

## 6. Proof of Theorem 3
Let ψ : F_e → F. It is an isomorphism of 3-connected plane graphs, hence of maps. Write C, D for the end pentagons of e, and A, B for its side hexagons. The flip changes only their sizes: in F_e, A and B are pentagons, C and D are hexagons. In F_e, the bond pq therefore has C and D as sides and A and B as ends: it is still flippable. (F_e is an IPR fullerene, since it is isomorphic to F.)

**Remark.** Two different flippable bonds have no common atom: if they share p, the end face of one at p is a side face of the other, hence both a pentagon and a hexagon.

**Sequence of images.** Let V_i = ψ^i({p, q}) and let m ≥ 1 be the smallest integer such that V_m = V_0. We show that for 1 ≤ i ≤ m, V_i is a flippable bond of F. For i = 1, it is the image of a flippable bond of F_e. Suppose it holds for i < m. Then V_i ≠ V_0, so V_i is disjoint from {p, q} and it is also a bond of F_e. By (H), none of its side or end faces is A, B, C or D; these faces therefore have the same size in F_e. So V_i is flippable in F_e, and V_{i+1} is flippable in F.

**Contraction.** The bonds V_0, …, V_{m−1} are pairwise disjoint (they are different: if V_i = V_j with i < j < m, then V_{j−i} = V_0). Contract them in F: this gives a map M with m vertices w_i of degree 4. The same contraction in F_e also gives M. So ψ induces an automorphism σ of the map M, with σ(w_i) = w_{i+1} and σ(w_{m−1}) = w_0. At w_i, F chooses one of the two non-crossing partitions of the four half-edges into pairs. F and F_e make the same choice except at w_0. So σ^m exchanges the two partitions at w_0, and likewise at each w_i. Then σ^{2m} respects all the choices of F: it is an automorphism of F, hence the identity.

**Orientation.** σ^m fixes w_0, exchanges the two partitions and satisfies (σ^m)² = 1. On the four half-edges in cyclic order, a rotation by a quarter turn has order 4 and a half turn respects the partitions. So σ^m reverses orientation. Hence σ reverses it too, and m is odd. The order of σ divides 2m, is not a divisor of m since σ^m ≠ 1, and is a multiple of m because of the cycle of the w_i: it is 2m. The order of ψ on the atoms is also 2m. Indeed, ψ and σ act in the same way on the atoms outside the V_i. For the endpoints of V_0: σ^m is a reflection that exchanges the two partitions at w_0, so it fixes two opposite half-edges and exchanges the two others. If it fixes those of a and b, ψ^m exchanges p and q; if it fixes those of x and y, ψ^m fixes p and q. In both cases ψ^{2m} fixes p and q, and hence also, applying ψ, the atoms of each V_i.

**Values of m.** Each V_i, 0 ≤ i < m, has two end pentagons; by (H), they are all different. (The two end faces of one bond are distinct.) So 2m ≤ 12 and m ∈ {1, 3, 5}.

**Near-mirror.** If m = 1, ψ² = 1 and ψ reverses orientation: its restriction is a near-mirror. (If S = {x, y}, p and q must also be exchanged; since ψ preserves {p, q}, this exchange commutes with ψ, and the resulting map is still an orientation-reversing involution.) If m ≥ 3, suppose that the partial automorphism φ : F − S → F − S' given by ψ is a near-mirror. By Theorem 2, φ agrees with ψ except perhaps at p and q, whose images may be exchanged. Then ψ²(z) = z for every atom z unless z or ψ(z) is in S ∪ {p, q}, so there are at most eight exceptions. Discard the atoms of the V_i (at most 10), the exceptions (at most 8) and their neighbours (at most 24), at most 42 atoms in all. F has at least 60, since no two of its 12 pentagons share an atom. So there remains an atom of M that σ² fixes together with its three bonds, and σ² respects orientation: σ² = 1, against m ≥ 3. ∎

## 7. How the cages were found
`scripts/recherche.py` builds cages with a 3-fold axis by a three-armed winding (four orbits of pentagons), flips one bond, and looks for the flips that give the same cage back. The winding does not produce all cages with a 3-fold axis: the absence of an example at a given size proves nothing. From 60 to 270 atoms, it gives counterexamples at 128, 198, 206, 230 and 254 atoms only; those at 206, 230 and 254 atoms were not checked with `verif.py`. `scripts/construit.py` rebuilds the four files.

## 8. Dependencies and fragile points
- Theorem 1 depends only on Pastorek's Definition 3 and on the verification program.
- Theorems 2 and 3 depend on the three facts cited at the start of § 5, and on Whitney's theorem.
- Most fragile point: priority, because only the abstract of one Zenodo record was read.
- What would change our mind: a near-mirror of deficiency 2 in one of the four cages.

## 9. Separate review
A separate agent (`relecture/RAPPORT.md`, in French) redid Theorem 1 with another program: same results on the four cages, and the same program does find six near-mirrors on a control cage with 98 atoms. It compared Theorems 2 and 3 with an exhaustive search: all fullerenes with 20 to 50 atoms and all IPR cages with 60 to 96 atoms, full agreement. It found a gap in case II.1, an imprecision in Theorem 2 and the failure of (H) at 128 atoms, corrected here. Its report also proposes a proof of Theorem 3 without (H), which would exclude order 10; it has not yet been reviewed and is not claimed here.

## 10. Running the checks
`cd scripts && python3 verif.py cage128A.json cage128B.json cage198A.json cage198B.json`, compare with `sortie-attendue.txt` (about two minutes). `python3 ordre.py` checks the form of the six automorphisms and the order 6 (Theorem 1); compare its output with `ordre-attendu.txt`: in the first list, four zero differences and two differences of two atoms. For Lean: `lean lean/NearMirror.lean` with version 4.24.0 (about one minute).

`verif.py` prints in French: "asymetrique : seul automorphisme = identite" means that the identity is the only automorphism; "deficience 2 : 6 automorphismes partiels non triviaux" means six nontrivial partial automorphisms of deficiency 2; "auto-inverse" means self-inverse; "atomes ou phi(phi(x))!=x : 122" counts the atoms with φ(φ(x)) ≠ x; "interieurs renverses 120 / 120" gives, among the atoms with all three neighbours in the domain, the number whose cyclic order is reversed, then their total; "fixes" counts the fixed atoms; "ECHEC" (not expected) means that a check failed; "presque-miroirs" means near-mirrors; "CONTRE-EXEMPLE CONFIRME" means counterexample confirmed.
