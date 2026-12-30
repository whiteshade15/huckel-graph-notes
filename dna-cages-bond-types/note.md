# DNA cages in the flexible tile model: 13 bond types for the dodecahedron, 39 for the 60-vertex cage

Cyrus White (whiteshade15), 30 December 2026. Found and written with the help of an AI system (Claude). Not peer reviewed.

Labels: **[P]** proved here (text or exact program), **[C]** cited, source read, **[S]** not verified. The original French version is `note-fr.md`.

**Modest novelty.** For the dodecahedron the published bound is B₃ ≥ 10, but a general theorem of Baek et al. already gives 12. What is added is the exact value 13.

## 1. Question

Flexible tile model (Ellis-Monaghan and coauthors; definitions as in Almodóvar et al., arXiv 2108.00035). A branched DNA molecule is a *tile*: the list of the cohesive ends of its arms, written a, â, b, b̂, …; a sticks only to â. A set of tiles (a *pot*), each available in any number, *realises* a graph if a tile can be placed at each vertex so that each edge joins an end and its complement. Loops and multiple edges are allowed in what forms.

*Scenario 3*: the pot realises G, no smaller graph, and no graph of the same order that is not isomorphic to G. B₃(G) is the least number of bond-edge types (a/â counts for one), T₃(G) the least number of tile types.

For the dodecahedron, Almodóvar et al. give T₃ = 20 and B₃ ≥ 10 [C, figure 13].

## 2. Results

**Theorem 1 [P].** B₃(dodecahedron) = 13. Moreover [P, by computer] there are exactly 14 optimal labelings, up to the 120 symmetries (reflections included), renaming of the labels and exchange a↔â; 28 if only rotations are allowed. All use 20 tiles, so each also attains T₃.

An optimal pot (vertices of `networkx.dodecahedral_graph`; "s→t" means end a at s and â at t):

a: 0→1, 0→10; b: 0→19, 3→19; c: 1→2, 1→8; d: 2→3, 2→6; e: 3→4, 5→4, 17→4; f: 5→6, 5→15; g: 6→7, 8→7; h: 7→14, 13→14, 15→14; i: 8→9, 10→9, 13→9; j: 10→11, 12→11; k: 11→18, 17→18, 19→18; l: 12→13, 12→16; m: 15→16, 17→16.

**Theorem 2 [P, by computer only].** B₃(truncated icosahedron) = 39. This is the 60-vertex cage with the shape of C60.

## 3. Dodecahedron: 12 types are not enough

Steps (i) and (ii) are the argument of Baek et al. (arXiv 2502.03716, Prop. 2.1 and Theorem 2.1) applied to the dodecahedron; only step (iii) is specific to this note.

**(i) A label is a star.** If two disjoint edges u→v and x→y have the same label, they can be reconnected as u→y, x→v. None of these exchanges gives back the dodecahedron (checked on all pairs, `dodeca_preuve.py`). If v = x, the reconnection gives a loop. So two edges with the same label start from the same vertex or end at the same vertex. Three or more pairwise incident edges form a star or a triangle, and the dodecahedron has no triangle. So each label has a *centre*, common to all its edges.

**(ii) At least 12 centres.** The centres meet all edges, so the other vertices form an independent set. The dodecahedron has none of size 9 (checked). So with at most 12 labels there are exactly 12 centres, one label for each centre, and an independent set I of 8 vertices.

**(iii) Doubling a tetrahedron.** There are 5 independent sets of size 8: the vertex sets of the inscribed cubes. Each of the 12 other vertices c has exactly two neighbours in I, which are the ends of an edge of the cube, and each edge of the cube is obtained once (checked). An edge between c and I has the label of centre c, as its other end is not a centre. Colour the vertices of the cube black and white, neighbours having different colours. Take each centre tile once, each black tile twice, and no white tile: 12 + 8 = 20 tiles. For the label of centre c, the two edges towards I needed one black and one white vertex; they now find two copies of the black one. The edges between centres do not change. So everything sticks.

The graph obtained has 20 vertices. The two copies of a black vertex have the same three neighbours, so it contains a 4-cycle, and the dodecahedron has none. If it were not connected, a component would have fewer than 20 vertices, which is also forbidden. So the pot violates Scenario 3, whatever the orientation of the edges between centres. ∎

## 4. Dodecahedron: 13 types are enough

Take the pot of section 2. Let r_v be the number of copies of the tile of vertex v in an assembly of N tiles, N ≤ 20. Write x₃, x₆, x₈, x₁₀, x₁₃, x₁₅, x₁₇ for the numbers of the 7 vertices that are not centres. The balance of the 13 labels gives (r₁₈ is not needed)

- r₂ = (x₃+x₆)/2, r₅ = (x₆+x₁₅)/2, r₇ = (x₆+x₈)/2, r₁₆ = (x₁₅+x₁₇)/2,
- r₁ = (x₃+x₆+2x₈)/4, r₀ = (x₃+x₆+2x₈+4x₁₀)/8, r₁₂ = (2x₁₃+x₁₅+x₁₇)/4, r₁₁ = (4x₁₀+2x₁₃+x₁₅+x₁₇)/8,
- r₉ = (x₈+x₁₀+x₁₃)/3, r₄ = (2x₃+x₆+x₁₅+2x₁₇)/6, r₁₄ = (x₆+x₈+2x₁₃+2x₁₅)/6, r₁₉ = (9x₃+x₆+2x₈+4x₁₀)/16,
- 24N = 71x₃ + 79x₆ + 70x₈ + 68x₁₀ + 60x₁₃ + 70x₁₅ + 62x₁₇ ≤ 480.

All these numbers are integers. The first line shows that x₃, x₆, x₈, x₁₅, x₁₇ have the same parity.

**Odd.** All equal to 1, they cost 352. Raising one to 3 costs at least 140 more (too much), except x₁₇: total 476, so x₁₀ = x₁₃ = 0 and r₉ = 1/3, impossible. All equal to 1: r₀ and r₁₂ integers force x₁₀ and x₁₃ odd, so 24N ≥ 480, with equality only if everything is 1.

**All zero.** r₁₉: 4 | x₁₀; r₁₄: 3 | x₁₃; then r₁₁: 4 | x₁₃. So 12 | x₁₃, and x₁₃ = 0 (12·60 > 480). Then r₉: 3 | x₁₀, so 12 | x₁₀ and x₁₀ = 0: empty assembly.

**Even, not all zero.** Put x = 2y for these five. Cost: 142y₃ + 158y₆ + 140y₈ + 140y₁₅ + 124y₁₇ + 68x₁₀ + 60x₁₃ ≤ 480. Conditions: y₃ ≡ y₆ (mod 2) by r₁; 2y₃+y₆+y₁₅+2y₁₇ ≡ 0 (mod 3) by r₄; 9y₃+y₆+2y₈+2x₁₀ ≡ 0 (mod 8) by r₁₉; x₁₃+y₁₅+y₁₇ even by r₁₂; 2x₁₀+x₁₃+y₁₅+y₁₇ ≡ 0 (mod 4) by r₁₁; y₆+y₈+x₁₃+2y₁₅ ≡ 0 (mod 3) by r₁₄; 2y₈+x₁₀+x₁₃ ≡ 0 (mod 3) by r₉.

- (y₃,y₆) = (1,1), cost 300: at most one other y equals 1; r₄ gives y₁₅ = y₁₇ = 0; r₁₉ gives y₈+x₁₀ ≡ 3 (mod 4), too expensive.
- (2,0), cost 284: r₄ forces y₁₇ = 1, then r₁₉ forces x₁₀ ≥ 3, too expensive. (0,2), cost 316: r₄ forces y₁₅ = 1, then x₁₀ ≥ 3, too expensive.
- (0,0): r₄ gives y₁₅ ≡ y₁₇ (mod 3) and r₁₉ gives x₁₀ ≡ −y₈ (mod 4).
  - (y₁₅,y₁₇) = (0,0): y₈ = 1 gives x₁₀ = 3, then x₁₃ ≡ 1 by r₉ and ≡ 2 by r₁₄ (mod 3); y₈ = 2 gives x₁₀ = 2, x₁₃ ≤ 1, so x₁₃ = 0 by r₉, contradicted by r₁₄; y₈ = 3 gives x₁₀ ≥ 1, too expensive.
  - (1,1): y₈ = 0 gives x₁₀ = 0, x₁₃ ∈ {0, 3} by r₉, x₁₃ = 0 by r₁₂, contradicted by r₁₁; y₈ = 1 gives x₁₀ ≥ 3, too expensive.
  - (3,0) or (0,3): y₈ = 0, x₁₀ = 0, x₁₃ = 0 by r₁₄, contradicted by r₁₂.
- The other (y₃,y₆) of equal parity cost too much.

So there is no assembly of fewer than 20 tiles, and the only one with 20 uses each tile once. Each label then has all its identical ends of one side on a single tile, so the gluing is unique and gives the dodecahedron. ∎

**The count of 14.** `dodeca_tous.py` tests the 579 candidate labelings with at most 13 labels (an exact integer solver for small realisations, all reconnections with 20 vertices). The value 13 also comes out of a different method (`pot.py`), an optimisation over all possible edge classes with cuts, which recovers six published values: tetrahedron 3, cube 5, octahedron 4, icosahedron 9, cuboctahedron 8, truncated tetrahedron 8 (`controle.txt`).

## 5. The 60-vertex cage

*Upper bound.* An explicit labeling with 39 types (`c60_39.txt`), checked with another solver (`verif_c60.py`) and by an integer enumeration without solver (`relecture/c60_haut_verif.cpp`).

*Lower bound.* The graph is "unswappable" (none of the reconnections of two disjoint edges gives it back; checked in `unswappable.py`), so each label is a star, and it has no independent set of size 25 (12 disjoint pentagons, at most 2 vertices in each), so B₃ ≥ 36 by Theorem 2.1 of Baek et al. With K labels there are at most K centres, so at least 60 − K vertices are not centres, and they form an independent set. The cases of 36, 37 and 38 types are excluded by enumerating the independent sets of size 22 to 24, then refuting each case by an assembly of fewer than 60 tiles. Two distinct search programs, without solver, reach this conclusion: `relecture/c60_min.cpp` (output `relecture/c60_38.txt`) and `c60_bas.sh` (output `c60_bas.txt`). They are not fully independent: the second uses the list of independent sets of the first, whose completeness it checks by a separate count, and its 39 forbidden assemblies, which it checks one by one. A third program, with a solver, gives only B₃ ≥ 38 (`c60.txt`).

## 6. What was known

- [C] Almodóvar, Ellis-Monaghan, Harsy, Johnson, Sorrells, arXiv 2108.00035 (Natural Computing, 2024): B₃ ≥ 10 and T₃ = 20 for the dodecahedron. In the text extracted from the published version the entry is still 10, but the sign in front of it is illegible.
- [C] Baek et al., arXiv 2502.03716: B₃ is at least the size of a minimum vertex cover for "unswappable" graphs. This already gives 12 for the dodecahedron, and their Theorem 3.2 gives B₃ ≤ 16. They do not treat the dodecahedron itself.
- [C] Ferrari, Pasotti, Traetta, arXiv 2210.15295: the conjecture of Almodóvar et al. on the cube is refuted. Nothing new here on the cube.
- [C] Ashworth et al., arXiv 2408.00192: Scenario 2 for the dodecahedron (T₂ = 4, 3 bond types).
- [C] Merrithew and Sorrells, arXiv 2504.01968: six Archimedean solids; they report that Archimedean graphs of order greater than 24 had not been studied. We found no value for the truncated icosahedron.
- [S] Two Zenodo deposits (24914911 and 24913761) on some Archimedean solids, according to their titles, were removed on 18 December 2026. We could not read them.
- Also searched on 30 December 2026: OpenAlex, Zenodo, the web, GitHub code and issues. This is not a proof of novelty.

## 7. Checks and limits

- A separate review by another instance of the AI system redid everything with its own programs and without solver (`relecture/`): 13, 579 candidates and 14 labelings for the dodecahedron, there also without assuming that labels are stars, and 39 for the 60-vertex cage, where the star property follows from the graph being unswappable. The hand proof of section 4 comes from that review. No human specialist has checked this work.
- Weakest point: Theorem 2 rests entirely on computation.
- The model is combinatorial and ideal: perfectly flexible arms, no energy, no mismatches. Nothing is claimed about laboratory assembly.

## Reproduce

    pip install networkx ortools highspy     # and a C++ compiler
    bash lance.sh                            # main checks, about 4 minutes; expected outputs in the .txt files
