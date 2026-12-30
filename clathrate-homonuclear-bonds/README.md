# Type I clathrate with two species: the smallest number of bonds between like atoms

Cyrus White (whiteshade15), December 2026. Full text, in French: [note.md](note.md).

> **Reservations.** No claim of novelty is made. The proofs, programs and reviews were produced with an AI assistant (Claude, by Anthropic) and re-checked by separate instances of the same assistant. No human specialist has checked them. Sources that could not be read are listed at the top of each note.

**Question.** The host framework of a type I clathrate has 46 sites and 92 bonds per cell. Each site carries one of two species. How few bonds can join two atoms of the same species?

**Results (per 46-site cell, any periodic arrangement).**
1. At least 17 if the composition is free, and 17 is attained at composition 1:1 with a cell four times larger. The proof is by hand.
2. At least 20 at the composition 27:19 of A8T27Pn19 ([arXiv:2604.05264](https://arxiv.org/abs/2604.05264)), and 20 is attained. The proof uses an exact integer computation that runs in about one second. The published count for the observed order is also 20. We do not claim that it is the only optimum.
3. If a single cell is repeated, the minimum at 27:19 is 22.

These are counts of bonds, not energies.

**Not read.** Došlić and Vukičević (2007), on bipartite edge frustration of fullerene graphs. The proofs do not use it, but it may overlap.

**Open.** All arrangements with 20; clathrates of type II and H.

## Reproduce
Python 3, standard library only:
```
cd scripts
python3 verif.py                      # compare with sortie-attendue.txt
cd composition-27-19
python3 verif_cristal.py              # compare with sortie-cristal.txt
python3 maille_unique.py              # compare with sortie-maille.txt
```
`recherche-des-poids/` and `recuit-27-19/` show how the weights and arrangements were found. They need numpy, scipy and ortools, and no proof depends on them. `relecture/` and `relecture2/` hold the separate reviews; run their scripts from their own folder, after compiling the C and C++ files there.
