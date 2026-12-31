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

**Theorem 3 [P].** Let F be an IPR fullerene without symmetry with d(F) = 2. Then every ψ of Theorem 2 reverses orientation and has order 2 or 6. It gives a near-mirror if and only if its order is 2.

**Reading.** Order 6 corresponds to a cage that would have a 3-fold axis and a perpendicular mirror plane. Three flippable bonds cross this plane. Two are set one way and the third the other way: no symmetry is left, but turning by a third of a turn while passing through the mirror changes only one bond. The theorem applies to the four cages. For depth 2, it says that this is the only way to escape the conjecture. The conjecture therefore conflates "hidden symmetry" and "hidden mirror": the hidden symmetry can be a rotation-reflection.

**Not settled.** The case d(F) = 3. Theorem 3 for fullerenes that are not IPR (see the remark at the end of § 6). The smallest counterexample: it has between 120 and 128 atoms, the lower bound coming from Pastorek's verification. [G] There are counterexamples of arbitrarily large size.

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
Recall: F is IPR and asymmetric, and ψ : F_e → F is an isomorphism. The order of ψ is its order as a permutation of the atoms; it is also its order as a permutation of the faces.

**Plan.** We pass to the dual (6.1). We remove the edges that ψ moves in a chain; what remains, T', is preserved by ψ. We show that T' is connected (6.3), so that ψ behaves like an ordinary symmetry of T', of order 2m with m = 1, 3 or 5 (6.4). Then we exclude m = 5 (6.5).

### 6.1 Setting

**Facts used.** (a) The dual T of F is a *simple* triangulation of the sphere (two faces of F have at most one common bond). Its vertices are the faces of F, their degrees are 5 or 6, with twelve vertices of degree 5; its triangles are the atoms. IPR means: no two vertices of degree 5 are adjacent; then F has at least 60 atoms, so T has at least 32 vertices. (b) Whitney: an isomorphism between 3-connected plane graphs respects the faces. (c) An automorphism of a connected map on the sphere (connected plane graph) that preserves orientation and fixes a dart is the identity; an automorphism that preserves orientation and is not the identity fixes exactly two cells (vertices, edges or faces), and its nontrivial powers fix the same ones. We call it a "rotation". (d) An automorphism that reverses orientation, has square 1 and fixes a point is a reflection: its fixed points form a circle.

**Flip.** Let AB be the edge of T dual to e, and ABC, ABD its two triangles. A, B, C, D are distinct. The flip replaces AB by CD and gives T_e, the dual of F_e. Since F_e is a fullerene, T_e is simple, so CD is not an edge of T. The degrees being 5 or 6 before and after, A and B have degree 6 in T, C and D degree 5. By (b), ψ gives an isomorphism of maps T_e → T, realised by a homeomorphism h of the sphere. T_e and T have the same vertices.

**Chain of chords.** Put g_0 = CD and g_k = ψ^k(g_0). An edge of T other than AB is also an edge of T_e, so its image is an edge of T. The g_k with k ≥ 1 therefore remain edges of T as long as AB has not been met. AB is met: otherwise the sequence would repeat, g_i = g_j with 1 ≤ i < j, and g_0 = g_{j−i} would be an edge of T. Let M ≥ 1 be the first index with g_M = AB. The pairs g_0, …, g_M are all different. (1)

Put T' = T − {g_1, …, g_M} = T_e − {g_0, …, g_{M−1}}. So h preserves T'. We call *chords* the edges g_1, …, g_M of T, and *regions* the faces of T' that contain chords. All other faces of T' are triangles.

**The regions.** The edges CD and AB are in the same region, R_0. Since h sends g_k to g_{k+1}, it permutes the regions in a single cycle R_0 → R_1 → … → R_{r−1} → R_0, and each contains c = M/r chords. Put η = h^r. It preserves each region. In R_0, it sends g_0 → g_r → g_{2r} → … → g_{cr} = AB. The chords of R_0 in T_e are all the terms of this sequence except the last, those of T all the terms except the first. (2)

T' is not assumed connected. The boundary of a region may a priori pass through the same vertex several times: we therefore speak of *corners* (positions on the boundary), not of vertices.

**Convention.** Order, rotation, reflection and fixed point always refer to the map automorphism that h, or one of its powers, induces on a piece (a connected component) of T' that it preserves. This automorphism has finite order, and facts (c) and (d) apply to it. The homeomorphism h itself is not assumed to have finite order.

### 6.2 If R_0 is a disc, it has a single chord

R_0 is a polygon with c + 3 corners, triangulated by its c chords, and η acts on these corners by a rotation or a reflection of the polygon. By (2), all the chords of R_0, in T as in T_e, cut the boundary into pieces of the same lengths. If c ≥ 2, a triangulation of a polygon has a chord that cuts off a single corner (length 2); so all the chords do the same. Two chords that do not cross cut off two non-adjacent corners, so 2c ≤ c + 3 and c ≤ 3.

- **c = 3.** The three chords form a triangle in a hexagon. Flipping one of them gives a chord of length 3: excluded.
- **c = 2.** R_0 is a pentagon and its two chords start from the same corner. The five diagonals of the pentagon form a cycle, in which two diagonals are neighbours when they do not cross; g_0, g_r, g_{2r} are consecutive in it and η advances by one step, so η is a rotation of order 5 of the pentagon. If two corners were the same vertex, all five would be (5 is prime) and T would have a loop. The five corners are therefore five vertices, of the same degree d in T'. The chords of R_0 add 2, 1, 1, 0, 0 to them.
  - If no other region touches these vertices, two degrees of T differ by 2: impossible with 5 and 6.
  - Otherwise r ≥ 2. T' is connected, since all the regions are discs, images of R_0. η is a rotation of T' that fixes all the regions: r = 2, by (c). The corners of R_1 = h(R_0) also form an orbit of η, since η commutes with h. They are not disjoint from those of R_0: they are the same. The boundary of R_1 is then a pentagon preserved by η on the same five vertices, without crossing and outside R_0: a diagonal would cross its image under η, so it is the boundary of R_0, since T is simple. T would have 5 vertices: impossible.

So c = 1. R_0 is the quadrilateral ACBD.

### 6.3 R_0 is a disc

Suppose the contrary. The boundary of R_0 has b ≥ 2 components, and each belongs to a different connected component of T' (a *piece*). Such a boundary can be an isolated vertex (length 0). If L is the sum of the lengths, counting the sides of the triangles of R_0 and the Euler characteristic 2 − b gives

 c = L + 3b − 6. (3)

**Each chord joins two different boundaries, and so does g_0.** If a chord has both ends on the same boundary, it separates R_0. Since η goes from one to the next by (2), all of them would separate it; no chord would join two boundaries, and R_0 cut along its chords would not be made of triangles. (4)

**Remark (R).** If η preserves no boundary of R_0, then r = 1. Indeed, if r ≥ 2, R_1 is on the side of a single boundary of R_0; η preserves R_0 and R_1, hence this boundary. For b = 2, if η exchanges the two boundaries, it preserves neither.

**Case b ≥ 3.** The dual of R_0 (one point per triangle, one link per chord) is connected, none of its links disconnects it by (4), and it has b − 1 ≥ 2 independent cycles. So one of its points has three links: a triangle has three chords as sides, and by (4) three boundaries are joined pairwise. Let Γ be the graph whose points are the boundaries and whose links are the images under the powers of η of the pair of boundaries joined by g_0. It contains all the pairs of boundaries joined by a chord; so it is connected (R_0 is connected and its chords cut it into triangles) and contains a triangle. A cyclic group acts on it with a single orbit of links. If there were two orbits of points, Γ would be bipartite, without a triangle. So η rotates the b boundaries, the links join i to i + s modulo b with s coprime to b, and a triangle forces 3s ≡ 0. So b = 3 and η rotates the three boundaries. By (R), r = 1; T' has three pieces, images of one another, with the same boundary length ℓ. By (3), M = c = 3ℓ + 3. Let ω be the order of h³ on a piece; it is the same for all three, so ψ^{3ω} fixes all the vertices, and (1) gives M + 1 ≤ 3ω, so ω ≥ ℓ + 2. But h³ preserves the boundary of the piece: if ℓ = 0, ω = 1; otherwise ω divides ℓ (rotation) or 2 (reflection). Impossible.

**Case b = 2, η exchanges the two boundaries.** By (R), r = 1. The two pieces have the same ℓ, and M = c = 2ℓ, so ℓ ≥ 1. As above, with ω the order of h² on a piece, 2ℓ + 1 ≤ 2ω, so ω ≥ ℓ + 1. But h² preserves orientation: ω divides ℓ. Impossible.

**Case b = 2, η keeps each boundary.** Write ℓ1 and ℓ2 for the lengths; c = ℓ1 + ℓ2.

*(i) η preserves orientation, and ℓ1, ℓ2 ≥ 2.* If η reverses orientation, it acts on each boundary by a reflection or fixes the isolated vertex; so η²(g_0) = g_0 and (1) gives c ≤ 1. But T is simple, so a length is 0 or at least 2, and c ≥ 1: impossible. If ℓ1 = 0, boundary 1 is a vertex and all the chords start from it, so it is A or B, say A; then C and D, neighbours of B on boundary 2, are on the same boundary, against (4).

*(ii) The boundaries.* A triangle of R_0 has exactly one side on the boundary and two chords: with a single chord, that chord would separate R_0, against (4); three chords would need three boundaries. So every corner receives at least one chord of T (otherwise its two boundary sides would be in the same triangle). By (2), the ends of the chords on a given boundary are in a single orbit of η. So η rotates the corners of boundary i, transitively, with order ℓ_i. In the contour of a connected plane graph not reduced to a point, at least one vertex appears only once; hence all do. The boundary is therefore a simple cycle, or a single edge traversed in both directions (ℓ_i = 2).

*(iii) The word of the ring.* The c triangles form a ring. Write 1 or 2 for the boundary that carries the side of each: this is a circular word w, with ℓ1 letters 1 and ℓ2 letters 2. Number the chords of T from 0 to c − 1 around the ring, with AB at 0, and let w_i be the letter between chords i and i + 1. Since CD joins the two boundaries, the flip exchanges the different letters w_{−1} and w_0 and changes nothing else. η advances by s positions. It goes from position 0 (g_0) to position 0 (AB), passing once through all the others, so s is coprime to c. Moreover w_{i+s} = w_i except if i = −1 or 0, and w_s = w_{−1}, w_{s−1} = w_0. Following s, 2s, 3s, …, cs = 0, the letter therefore stays w_{−1} up to position −1, then w_0 until the end. So the positions of one letter form a progression s, 2s, …, ks = −1. So s·ℓ1 ≡ ±1 (mod c), and **gcd(ℓ1, ℓ2) = 1**. Since s is fixed up to sign by ℓ1, and −s gives the same progression read backwards, w is unique up to rotation. The map i → s − 1 − i preserves the progression: **w is equal to its mirror image**. (5)

*(iv) A chain of at most three pieces.* Join each piece to the regions it touches: on the sphere, this gives a tree in which each region has two neighbours. So it is a tree whose points are the pieces and whose links are the regions. h acts on it transitively on the links: each link touches a leaf, so it is a star. If r ≥ 3, let T_0 be the central piece; η acts on it by a nontrivial rotation (of order ≥ 2 on the boundary facing R_0) and fixes the r faces of T_0 that contain the regions: against (c). So r ≤ 2. Every region has at least one *end*, a piece that is a leaf; take it as boundary 1 of R_0, with ℓ = ℓ1.

*(v) The ends.* Let K be an end. If ℓ = 2, K is an edge. Otherwise K is a triangulated disc, bounded by a simple cycle u_1, …, u_ℓ, and η is a rotation of it, transitive on the boundary. So all the u_i have the same degree δ in K, and the nontrivial powers of η fix only one cell of K, its centre. The boundary receives c > ℓ chord ends, at least one per vertex, so at least two for one of them: δ ≤ 4.
 - δ = 2: K is a triangle, ℓ = 3.
 - δ = 3: the triangles resting on the boundary edges all have the same apex; K is a wheel, with a centre of degree ℓ, so ℓ = 5 or 6.
 - δ = 4 is impossible. Let v_i be the third vertex of the triangle resting on u_i u_{i+1}; u_i is joined to v_{i−1} and v_i, which are different and adjacent. The v_i are not on the boundary (a diagonal of the boundary would cross its image under rotation) and are not all equal, so none is the centre: they are ℓ distinct vertices, in one orbit, and form a simple cycle that bounds a smaller disc, in which their degree δ' is their degree in T minus 2, that is 3 or 4. If δ' = 3, the v_i all have degree 5 and are adjacent: against IPR. If δ' = 4, start again in the smaller disc. This cannot go on forever.

 So K is an edge, a triangle, or a vertex of degree ℓ = 5 or 6 surrounded by its neighbours.

*(vi) r = 1 is impossible*: T would have two ends as its only pieces, hence at most 14 vertices.

*(vii) r = 2.* The pieces are K, T_0 and K* = h(K); h exchanges R_0 and R_1 and preserves T_0. Write ℓ0 for the length of the two boundaries Z and Z* of T_0. In T, each boundary of R_0 contains a vertex of degree 6 (A or B) and one of degree 5 (C or D), by (4). So if ℓ = 5, the centre of K, of degree 5, has a neighbour of degree 5: against IPR. Count the chord ends on the boundary of K, which number ℓ + ℓ0, writing j for the number of vertices of degree 5 on this boundary:
 - edge: j = 1, 4 + 5 = 2 + ℓ0, so ℓ0 = 7;
 - triangle: j = 1, 3 + 4 + 4 = 3 + ℓ0, so ℓ0 = 8;
 - wheel with 6 spokes: 1 ≤ j ≤ 3 and 18 − j = 6 + ℓ0, so ℓ0 = 12 − j.

 If Z and Z* have a common vertex, they have the same vertices, since these are orbits of η. An edge of Z* not in Z would be a diagonal of Z and would cross its image under η; so Z* = Z = T_0, and T has at most 7 + 11 + 7 vertices: impossible. So Z and Z* are disjoint. The vertices of Z all have the same degree δ0 in T_0. Let P0 be the number of those that have degree 5 in T. Counting the chords gives ℓ + ℓ0 = ℓ0(6 − δ0) − P0, and IPR gives P0 ≤ ℓ0/2. Since 0 < ℓ < ℓ0, we get 0 < ℓ0(5 − δ0) < 3ℓ0/2, so δ0 = 4, P0 = ℓ0 − ℓ and ℓ0 ≤ 2ℓ. This excludes the edge (7 > 4) and the triangle (8 > 6). For the wheel, gcd(6, 12 − j) = 1 forces j = 1: **ℓ = 6, ℓ0 = 11, P0 = 5**.

*(viii) The tube and the half-turn.* On the side of K, we have counted 1 + 5 = 6 vertices of degree 5; likewise on the side of K*. All the other vertices have degree 6. Peel T_0 starting from Z as in (v): degree 4 on the boundary, a rotation of order 11 that fixes no vertex of T_0, since its two fixed cells are the faces that contain R_0 and R_1 (iv). An edge of T_0 between two vertices of Z is drawn in the disc bounded by Z that contains T_0, R_1 and K*. If it is not in Z, it crosses its image under the rotation by one step, since T is simple. The same holds for Z*. As soon as one v_i is on Z*, all are, and the edges v_i v_{i+1} are then those of Z*. Otherwise they have degree 6 and we continue. So we find successive cycles of 11 vertices, of degree 6, up to Z*. So T_0 is a straight tube: its vertices are (t, i), 0 ≤ t ≤ k, i modulo 11, and (t, i) is adjacent to (t, i ± 1), (t + 1, i) and (t + 1, i + 1). For every a modulo 11, D_a : (t, i) → (k − t, a − i) is an automorphism of T_0, of square 1, that preserves orientation and exchanges Z and Z*.
 Let Δ be the union of K and of R_0 triangulated as in T, and Δ* that of K* and R_1. The words of R_0 and of R_1 are given by (5): they are equal, up to rotation, in both reading directions (the flip changes this word only by a rotation). The wheels have all the symmetries of the hexagon. So there is an isomorphism f : Δ → Δ* that preserves orientation. It sends Z to Z* as some D_a does. The map equal to f on Δ, to D_a on T_0 and to f⁻¹ on Δ* is consistent, since D_a has square 1. It is an automorphism of T other than the identity, hence a symmetry of F: excluded. ∎

### 6.4 Orientation and order

So all the regions are discs: T' is connected, c = 1, r = M; write m for this number. Each R_j is a quadrilateral formed by the two triangles that border a chord. These two triangles are the atoms of V_j = ψ^j({p, q}), since h sends the triangles of T_e to those of T. **The pairs V_0, …, V_{m−1} are therefore disjoint, and V_m = V_0.**

Let τ be the automorphism of the map T' given by ψ, and μ = τ^m. It preserves each R_j and acts there in the same way up to a change of names (conjugation by τ^j). In R_0 it sends CD to AB, so it exchanges the two diagonals. It is not a quarter turn: μ² would be a half turn in each R_j, would therefore preserve all the chords of T, and would be a nontrivial symmetry of F. So μ is the reflection of the quadrilateral in the line that joins the midpoints of two opposite sides. Thus μ reverses orientation and μ² = 1. So τ = ψ **reverses orientation and m is odd**. The order of τ divides 2m, does not divide m, and is a multiple of m (cycle of the R_j): it is 2m.

If m ≥ 3, ρ = τ² is a rotation of T' of order m. It fixes exactly two cells. These are not edges (m is odd) nor R_j's (it permutes them in a single cycle). So they are triangles, and then m = 3, or vertices whose degree in T' is a multiple of m, and this degree is between 1 and 6. So **m ∈ {1, 3, 5}**.

**On the atoms, the order of ψ is also 2m.** Outside the V_j, an atom is a triangle of T' and ψ acts on it as τ does; and ψ^m preserves each pair V_j, so ψ^{2m} fixes its two atoms. So ψ^{2m} = 1. If ψ^k = 1, the V_j force m to divide k. It remains to see that ψ^m ≠ 1. Otherwise μ would preserve each triangle of T'. Such a triangle would have a vertex x fixed by μ, the two others being exchanged; x is not a corner of an R_j (μ moves all these corners), so at least five triangles of T' surround x, all preserved; but a reflection preserves at most two of them. So T' would have no triangle and F would have 2m ≤ 10 atoms: impossible. All this remains true if the names p and q are exchanged in F_e.

**On the faces,** ψ^{2m} = τ^{2m} = 1. If ψ^k fixes all the faces, then g_k = g_0; by (1), k ≥ m + 1 or k = 0. A divisor of 2m greater than m is 2m.

### 6.5 m = 5 is impossible

Suppose m = 5. Give each triangle of T' sides of length 1, and each R_j the shape of a square of side 1: τ becomes an isometry. ρ fixes two vertices N and S, of degree 5 in T'. τ exchanges them: otherwise τ, which reverses orientation, would act on the five edges at N by a reflection, and τ² = 1. So μ = τ⁵ exchanges them too. μ is a reflection, whose circle E cuts each of the five R_j along the segment that joins the midpoints of two opposite sides, and separates the sphere into two halves, one containing N and the other S.

Orient E. Write NO_j, NE_j for the corners of R_j on the side of N, in this direction, and SO_j = μ(NO_j), SE_j = μ(NE_j). (O stands for west.) The chord of R_j in T is NO–SE (sign +) or NE–SO (sign −). Since τ = μρ⁻², τ keeps the direction of E and exchanges north and south: it exchanges + and −. In T_e, only the sign of R_0 is changed. Since ψ sends T_e to T, the signs of R_0, R_1, R_2, R_3, R_4 in T are a, a, −a, a, −a. (6)

**1. N is not a corner.** Otherwise, by ρ, it is the same corner (NO or NE) of all five R_j, and (6) gives it 2 or 3 chords: degree 7 or more. So N and S have no chord and have degree 5 in T.

**2. The ten vertices NO_j, NE_j are distinct.** The NO_j are an orbit of ρ of five vertices, and so are the NE_j. If these orbits coincide, NO_j = NE_{j+k} for a fixed k, nonzero modulo 5 (the indices following the order of the R_j on E). This vertex receives one chord if R_j is + and one if R_{j+k} is −. The signs not being constant and 5 being prime, one of these vertices receives two and another none. They have the same degree in T': impossible with 5 and 6.

**3. The degrees.** In the orbit of the NO_j, all have the same degree in T' and some have a chord, others not. So this degree is 5; likewise for the NE_j, and in the south. Each R_j has two corners without a chord, of degree 5 in T: this makes 10 pentagons, plus N and S, hence 12. **All the other vertices have degree 6**, and have no chord.

**4. The shape of the northern half.** Let P be the northern half without the R_j. By 2, the R_j have no common point, so P is a disc. By 3, P is flat except at N, where the total angle is 5 × 60° = 300°. Following its boundary with P on the left, we read five times the same sequence (by ρ): at NO_j, interior angle 4 × 60° = 240°; side NO_j NE_j, of length 1; at NE_j, 240°; a half-side, down to E; a right angle; a segment of E, of length L > 0 (by 2); a right angle; a half-side, up to the next NO.

 *P depends only on L.* Unroll P around N in the complex plane, with NO at 0 and NE at u = e^{iπ/6}. The next directions are −30°, 60°, 150°, so the next NO is u + L e^{iπ/3}. Going from one period to the next is the rotation by 60° about the image z of N, so z = i + L e^{2iπ/3}. Seen from z, the angle of the moving boundary point increases strictly: the cross product of (point − z) with the direction of travel is constant on each piece and equals √3/2 + L, L/2, 3/2 + L√3/2 and L/2. Let d be the unrolling, defined on the cover of P minus N, with d(N) = z. Going once around N amounts to a rotation about z. The vector field V = d − z is therefore well defined on P up to this rotation of the chart, and continuous; it vanishes at N, and at the other points of P sent to z, if there are any. The cross product above is strictly positive and P is to the left of the boundary: so V points strictly out of P along each piece of the boundary, and on both sides of each corner. Start from a point of P and follow −V: the unrolled path goes in a straight line towards z, and the path cannot leave P. So it tends to a zero of V. The points that tend to a given zero form an open set. P is connected and is the disjoint union of these open sets: there is only one zero, N. Every point of P other than N is therefore at the end of a unique straight segment starting from N and contained in P. It is determined by the direction of this segment at N (300° of directions) and by its length. Since V points strictly outward at the boundary, each direction meets the boundary exactly once. So P is isometric to the region r ≤ f(θ) of the flat cone C of angle 300°, where r = f(θ) is the boundary, traversed only once.

 *P has reflections.* The period "half-side, L, half-side, side" reads the same in both directions. So, for each j, P has a reflection s_j, which passes through N and the midpoint of NO_j NE_j and exchanges these two corners.

 *s_j preserves the drawing of T'.* In the unrolling, the triangles of T' (or their halves, at the boundary E) are placed step by step on the triangular lattice generated by the side [0, u]. The reflection in the perpendicular bisector of this side preserves this lattice, and it preserves the boundary of P. So s_j sends edges to edges and vertices to vertices.

**5. The symmetry.** Extend s_j to the south by μ s_j μ; the two agree on E, since μ fixes E. With the exchange of the corners of each R_i, we get an automorphism of T' that reverses orientation. Composed with μ, it gives a half-turn D_j that exchanges NO with SE and NE with SO, and reverses the order of the R_i on E around R_j. So D_j sends a + chord to a + diagonal, and − to −. Take j = 3. Since τ shifts the R_i by a constant step on E, D_3 exchanges R_i and R_{6−i}: R_2 with R_4 (signs −a, −a), R_0 with R_1 (signs a, a). By (6), D_3 preserves all the chords of T. It is a symmetry of F other than the identity: contradiction. ∎

So m ∈ {1, 3}, and the order 2m is 2 or 6.

### 6.6 Near-mirrors

Let φ be a partial automorphism coming from ψ. By Theorem 2, it deletes a set S of two atoms and is equal to ψ elsewhere, possibly after exchanging the names p and q in F_e, which changes neither the order nor the orientation (6.4).

- **Order 2.** Let ψ' be equal to ψ, or to ψ after exchanging p and q, such that φ = ψ' outside S. By 6.4, ψ' is also an involution, so φ(φ(x)) = x whenever x and φ(x) are in the domain. A kept atom whose three neighbours are kept is not touched by the flip: if S = {p, q}, it is not a, x, b or y; if S = {a, b} or {x, y}, it is not p or q, and the neighbours of p and q still present keep their neighbours, with the chosen names. Its cyclic order is therefore the same in F and F_e, and ψ' reverses it. So φ is a near-mirror.
- **Order 6.** If φ were a near-mirror, we would have ψ²(x) = x for every atom x, unless x or ψ(x) is in S ∪ {p, q}, hence at most eight exceptions. Outside the six atoms of the V_j, ψ² acts as the rotation ρ, which fixes at most two triangles. F would have at most 8 + 6 + 2 = 16 atoms: impossible. ∎

**Remark.** The IPR hypothesis is used only in 6.3 (v) to (vii), when T' is not connected. The other parts hold for every fullerene without symmetry: if T' is connected, the order is 2 or 6.

## 7. How the cages were found
`scripts/recherche.py` builds cages with a 3-fold axis by a three-armed winding (four orbits of pentagons), flips one bond, and looks for the flips that give the same cage back. The winding does not produce all cages with a 3-fold axis: the absence of an example at a given size proves nothing. From 60 to 270 atoms, it gives counterexamples at 128, 198, 206, 230 and 254 atoms only; those at 206, 230 and 254 atoms were not checked with `verif.py`. `scripts/construit.py` rebuilds the four files.

## 8. Dependencies and fragile points
- Theorem 1 depends only on Pastorek's Definition 3 and on the verification program.
- Theorems 2 and 3 depend on the three facts cited at the start of § 5, and on Whitney's theorem. Theorem 3 also depends on facts (c) and (d) of § 6.1 about rotations and reflections of maps on the sphere, cited without proof.
- Most fragile point: priority, because only the abstract of one Zenodo record was read.
- What would change our mind: a near-mirror of deficiency 2 in one of the four cages.

## 9. Separate review
A separate agent (`relecture/RAPPORT.md`, in French) redid Theorem 1 with another program: same results on the four cages, and the same program does find six near-mirrors on a control cage with 98 atoms. It compared Theorem 2 and a first version of Theorem 3 with an exhaustive search: all fullerenes with 20 to 50 atoms and all IPR cages with 60 to 96 atoms, full agreement. It found a gap in case II.1, an imprecision in Theorem 2 and a hypothesis that is false at 128 atoms in the first version of Theorem 3, corrected here. It proposed the proof without this hypothesis.

A second agent (`relecture2/`, in French) checked and completed this proof. A third (`relecture3/`, in French) attacked the completed version: it found one step asserted without proof in § 6.5 (4) and some details to add, all included here, and no false conclusion. The third agent's program tested all fullerenes without symmetry with 20 to 56 atoms: none is IPR and only order 2 appears there. Both agents also tested the four cages, and symmetric cages built on purpose for the cases of §§ 6.3 and 6.5. The passage added in § 6.5 (4) was written by the third agent; only the agent that wrote this note has reviewed it. Nothing is verified in Lean for Theorems 2 and 3.

## 10. Running the checks
`cd scripts && python3 verif.py cage128A.json cage128B.json cage198A.json cage198B.json`, compare with `sortie-attendue.txt` (about two minutes). `python3 ordre.py` checks the form of the six automorphisms and the order 6 (Theorem 1); compare its output with `ordre-attendu.txt`: in the first list, four zero differences and two differences of two atoms. For Lean: `lean lean/NearMirror.lean` with version 4.24.0 (about one minute).

`verif.py` prints in French: "asymetrique : seul automorphisme = identite" means that the identity is the only automorphism; "deficience 2 : 6 automorphismes partiels non triviaux" means six nontrivial partial automorphisms of deficiency 2; "auto-inverse" means self-inverse; "atomes ou phi(phi(x))!=x : 122" counts the atoms with φ(φ(x)) ≠ x; "interieurs renverses 120 / 120" gives, among the atoms with all three neighbours in the domain, the number whose cyclic order is reversed, then their total; "fixes" counts the fixed atoms; "ECHEC" (not expected) means that a check failed; "presque-miroirs" means near-mirrors; "CONTRE-EXEMPLE CONFIRME" means counterexample confirmed.
