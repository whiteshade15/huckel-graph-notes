# Hückel graphs and related notes

Cyrus White (whiteshade15), December 2026.

Five short notes on Hückel theory and molecular graphs. **They are not peer reviewed. The searches, proofs, programs and texts were produced with an AI system (Claude) and checked by separate AI reviewers and by programs. No human has checked the proofs yet.** Each note says which prior work we could not read. We do not claim priority.

| Folder | Content |
|---|---|
| [regular-nut-graphs](regular-nut-graphs/note.md) | A proof of Conjecture 45 of N. Bašić and P. W. Fowler (arXiv:2610.15679): the bipartite edge frustrations of d-regular nut graphs, for every d ≥ 3 |
| [signed-nut-orders](signed-nut-orders/note.md) | Questions 23 and 24 of N. Bašić, P. W. Fowler, T. Pisanski and I. Sciriha (arXiv:2009.09018): for every degree at least 6, which orders admit a regular unbalanced signed nut graph. Algebraic principle and induction checked in Lean |
| [odd-insulators](odd-insulators/note.md) | Answers to Questions 1 and 2, and part of Question 3, of A. Birkinshaw, P. W. Fowler, J. Goedgebeur and J. Jooken (arXiv:2409.13518): chemical ipso omni-insulators of every odd order ≥ 47, and a graph of odd order (81) isomorphic with its conduction graph. Short article: [PDF](odd-insulators/odd-omni-insulators.pdf) |
| [smallest-homo-lumo-gap](smallest-homo-lumo-gap/note.md) | The smallest HOMO–LUMO gap with one Kekulé structure and at most three neighbours per atom. A bounded-degree version of a theorem of S. Barik, S. Fallat and D. Mondal (2026), whose full text we could not read |
| [negative-bond-orders](negative-bond-orders/note.md) | How negative the Hückel bond order of two bonded atoms can be in the ground state |
| [benzenoid-bond-orders](benzenoid-bond-orders/note.md) | Every bond of every benzenoid, whatever its size, has a Hückel bond order between 0.325 and 0.83 (computer-assisted, exact certificates). The true limits are not known |

One note on local order in liquids and crystals. The same warnings apply.

| Folder | Content |
|---|---|
| [icosahedral-extracopularity](icosahedral-extracopularity/note.md) | A computer-assisted proof of the conjecture of J. Çamkıran, F. Parsch and G. D. Hibbard (arXiv:2602.10779): among k ≤ 12 bonds of equal length in three dimensions, the extracopularity parameter is largest for the regular icosahedron, which is the only maximizer (uniqueness via a theorem of Shinohara). SAT certificates checked with DRAT, and an independent enumeration with nauty. Short article: [PDF](icosahedral-extracopularity/icosahedral-extracopularity.pdf) |

One note on planar graphs with two prescribed degrees. The same warnings apply.

| Folder | Content |
|---|---|
| [planar-biregular-cages](planar-biregular-cages/README.md) | Exact values np({5,m};3) = 18, 20, 22, 24, 25, 26 for m = 8..13, closing the open range of Theorem 13 of Araujo-Pardo, Barrera-Cruz and García-Colín (arXiv:1811.07449). Exhaustive search with plantri; an independent reviewer's programs agree. |

Four further notes, on crystals and lattice polymers. Full texts in French, with an English summary in each folder. The same warnings apply.

| Folder | Content |
|---|---|
| [clathrate-homonuclear-bonds](clathrate-homonuclear-bonds) | The smallest number of bonds between like atoms in a type I clathrate with two species: 17 per cell in general, 20 at the composition 27:19 |
| [graphene-fragments](graphene-fragments) | The exact number of graphene fragments of N atoms with the most bonds |
| [graphene-polymers](graphene-polymers) | The largest number of contacts of a chain or ring polymer on the honeycomb lattice |
| [cubic-lattice-rings](cubic-lattice-rings) | The largest number of contacts of a ring polymer on the cubic lattice |
| [near-mirror-counterexample](near-mirror-counterexample) | A 128-atom fullerene that contradicts Conjecture 1 of J. Pastorek (arXiv:2609.02585) on hidden near-mirror symmetries. Core checked in Lean |
| [zeolite-aluminium-limits](zeolite-aluminium-limits) | The largest aluminium content of 23 zeolite frameworks when no ring of five holds two aluminium atoms |

Four older notes. Each one starts with what is already known, what is not proved and what has not been checked.

| Folder | Content |
|---|---|
| [trinajstic-critical-exponents](trinajstic-critical-exponents/note.md) | Explicit bounds for the exponent up to which the star minimises the general Trinajstić index of trees, and computed values for n ≤ 26. The limit itself was already known |
| [cubic-graphs-minimum-wiener](cubic-graphs-minimum-wiener/note.md) | Upper bounds for the smallest Wiener index of cubic graphs on 40, 42, 44 and 46 vertices. Not proved minimal; the values for 40 and 42 were already known |
| [kekulean-benzenoid-counts](kekulean-benzenoid-counts/note.md) | Counts of Kekulean benzenoids by number of internal vertices, up to 16 hexagons. Not claimed as new |
| [average-kissing-number-second-proof](average-kissing-number-second-proof/note.md) | A second proof that the average kissing number in dimension three is at least 12.616859. The bound was first proved by D. Yanitski |

Four further notes, on kinetics and thermodynamics. Full texts in French. The same warnings apply.

| Folder | Content |
|---|---|
| [robustness-reverse-reactions](robustness-reverse-reactions/note.md) | Questions 3 and 1 of S. Peng, C. Deng, Y. Zou and R. Li (arXiv:2612.01996) on concentration robustness with weak reverse reactions: every positive rational exponent occurs with at most two molecules per complex; stable steady states can stay far from the robust value. An earlier, withdrawn Zenodo record appears to answer question 1 |
| [titration-buffer-maxima](titration-buffer-maxima/note.md) | A solution with N binding sites has at most N buffer maxima. A short corollary of a known theorem (Carnicer, Goodman and Peña, 1995) |
| [heat-capacity-peaks](heat-capacity-peaks/note.md) | How many peaks the heat capacity of a system with n + 1 energy levels can have. Partial: at most 2 for three levels, at most 2n − 1 for equally spaced levels; the general case is open |
| [co-dependent-consortia](co-dependent-consortia/note.md) | The question left open by M. Függer, T. Nowak and N. Vincent (arXiv:2612.37104): with an external supply, n co-dependent strains can do with n − 1 mediators, but only for exactly tuned constants |

Four further notes, on chemical equations, cubic graphs, alkanes and DNA cages. The same warnings apply.

| Folder | Content |
|---|---|
| [chemical-equation-coefficients](chemical-equation-coefficients) | The largest coefficient in a uniquely balanced chemical equation, with a limit on the subscripts, on the number of atoms per molecule, or with fixed valences (three notes) |
| [minimum-paths-cubic-graphs](minimum-paths-cubic-graphs) | The exact minimum number of paths in a connected cubic graph, and all minimisers, a question left open by S. Cambie (arXiv:2608.23542). The proof relies on one exhaustive table |
| [alkanes-spectral-twins](alkanes-spectral-twins) | Almost all alkanes have isomers with the same graph spectra. Low novelty: B. D. McKay (1977) had the exchange behind it and the result for trees |
| [dna-cages-bond-types](dna-cages-bond-types) | In the flexible tile model of DNA self-assembly, the dodecahedron needs exactly 13 bond types (at least 12 was already known to follow from a published theorem), and the truncated icosahedron 39 (by computer only) |
| [second-structure-np-hard](second-structure-np-hard) | Proof of a conjecture of Almodóvar, Ellis-Monaghan et al. (arXiv 2108.00035): deciding whether DNA tiles made for one structure can also form another of the same size is NP-hard, even with at most four arms per tile; construction checked in Lean 4. Short article: [PDF](second-structure-np-hard/second-graph-np-hard.pdf) |

One further note, on catalysis, partly checked in Lean 4. Full text in French, with an English summary. The same warnings apply.

| Folder | Content |
|---|---|
| [catalyst-volcano-single-summit](catalyst-volcano-single-summit/note.md) | Which single-route surface mechanisms always give a volcano plot with at most one summit: an exact criterion for a non-negative degree of rate control, log-concavity of the rate, and an exact competitive Langmuir-Hinshelwood example with at least two summits |
| [feedback-ring-exact](feedback-ring-exact/README.md) | Partial note, the conjecture stays open: the feedback-ring noise conjecture (Yan et al. 2019) in the exact model; a proved reduction of three-node rings to a candidate lemma on information flows, a counterexample to the natural lemma, and numerical evidence |
| [siphon-cyclic-feeding](siphon-cyclic-feeding/README.md) | Conjecture 3.7 of arXiv 2611.21420 (cyclic feeding) settled in all cases, with its exit clause restated as "s_C(τ_ex) > 0 for some exiting component"; a two-species network shows the literal clause is false when no component exits on its own. Not yet checked by a human |
| [line-graph-wiener-cyclomatic](line-graph-wiener-cyclomatic/README.md) | Problem 7.17 of the Wiener index survey (Dobrynin, Gutman and Jovašević, 1997): the smallest graph with cyclomatic number 4 whose line graph has the same Wiener index has 17 vertices (2351 such graphs), by two independent exhaustive searches. Only partial for cyclomatic number 5 (at most 21, lower bound incomplete); at most 25 for 6. Not yet checked by a human |

The programs need Python 3. Some also need numpy, scipy, networkx, mpmath, sympy, a C++ compiler, or `geng` from nauty. Run each program from inside its own folder; usage is in the note or at the top of the program. Many comments and outputs are in French.

Errors and missing references: please open an issue.
