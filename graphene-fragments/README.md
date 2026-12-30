# How many graphene fragments have the most bonds?

Cyrus White (whiteshade15), December 2026. Full text, in French: [note.md](note.md).

> **Reservations.** No claim of novelty is made. The proofs, programs and reviews were produced with an AI assistant (Claude, by Anthropic) and re-checked by separate instances of the same assistant. No human specialist has checked them.

**Result.** Exact number of sets of N atoms of the graphene lattice with the largest number of bonds (polyiamonds of minimal perimeter), for every N, up to translation. A second formula counts them up to rotation and reflection; it relies on a formula of Macdonald whose finite part is only checked by computation.

**Not read in full.** Harary and Harborth, *Extremal animals* (1976); Zenodo 25238134 on lattice animals of minimal site perimeter (abstract only; a newer version, 25593509, exists and was not read). Both may overlap with this note.

## Reproduce
Python 3, standard library only:
```
python3 scripts/formule.py 100 scripts/table-brute-16.txt
python3 scripts/libres.py 120 45
```
The `relecture` folders hold the programs of the separate reviews.
