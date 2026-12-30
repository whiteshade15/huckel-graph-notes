# Largest number of contacts of a polymer on the honeycomb lattice

Cyrus White (whiteshade15), December 2026. Full text, in French: [note.md](note.md).

> **Reservations.** No claim of novelty is made. The proofs, programs and reviews were produced with an AI assistant (Claude, by Anthropic) and re-checked by separate instances of the same assistant. No human specialist has checked them.

**Result.** Largest number of contacts of a self-avoiding chain or ring of n sites on the honeycomb lattice, for every n. The chain case is probably a direct consequence of Harary and Harborth (1976).

**Not read in full.** Harary and Harborth, *Extremal animals* (1976). **Closest work.** Ferrone et al., Comput. Biol. Med. (2026), doi 10.1016/j.compbiomed.2026.112144, treat open chains on the square, cubic and triangular lattices, not the honeycomb lattice and not rings; the supplementary files were not read.

## Reproduce
Python 3, standard library only:
```
cd scripts
python3 verif.py                      # compare with sortie-attendue.txt
```
The `relecture` folders hold the programs of the separate reviews.
