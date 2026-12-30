# Largest number of contacts of a ring polymer on the cubic lattice

Cyrus White (whiteshade15), December 2026. Full text, in French: [note.md](note.md).

> **Reservations.** No claim of novelty is made. The proofs, programs and reviews were produced with an AI assistant (Claude, by Anthropic) and re-checked by separate instances of the same assistant. No human specialist has checked them.

**Result.** Largest number of contacts of a self-avoiding ring of n sites on the cubic lattice, for every even n, with one exceptional family n = a³ + 1, a ≥ 3 odd.

**Closest work.** Ferrone et al., Comput. Biol. Med. (2026), doi 10.1016/j.compbiomed.2026.112144, give the maximum for open chains (Theorem 8). The article does not treat rings; its supplementary files were not read. The proof does not use it.

## Reproduce
Python 3, standard library only:
```
python3 scripts/anneau3d.py 600
python3 scripts/exception.py
```
The `relecture` folders hold the programs of the separate reviews.

The file `scripts/b007818.txt` is the b-file of OEIS A007818, used for comparison only (OEIS content, CC BY-SA 4.0).
