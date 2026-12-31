# A 128-atom fullerene that contradicts the near-mirror conjecture

Cyrus White (whiteshade15), December 2026. Full text with proofs: [note-en.md](note-en.md) (English), [note.md](note.md) (French original).

> **Reservations.** No claim of novelty is made. The proofs, programs and reviews were produced with an AI assistant (Claude, by Anthropic) and re-checked by separate instances of the same assistant. No human specialist has checked them. One recent Zenodo record on the same conjecture (24778735) was read only as an abstract.

**Question.** J. Pastorek ([arXiv:2609.02585](https://arxiv.org/abs/2609.02585), Conjecture 1) conjectures the following. Take an isolated-pentagon fullerene without symmetry in which two or three atoms can be deleted so that the rest matches another part of the cage in a nontrivial way. Then such a match can always be chosen to be a "near-mirror": it reverses orientation and is its own inverse. The author checked this on 727 cages with up to 118 atoms.

**Results.**
1. The conjecture is false. An explicit isolated-pentagon fullerene with 128 atoms and no symmetry has exactly six nontrivial matches after deletion of two atoms, and none is a near-mirror. The hidden symmetry has order 6: a third of a turn combined with a mirror. Four such cages are given, two with 128 atoms and two with 198.
2. For any fullerene without symmetry, a nontrivial match after deletion of two atoms exists if and only if a Stone-Wales rotation of one bond gives back the same fullerene.
3. For any isolated-pentagon fullerene without symmetry, such a match after deletion of two atoms always comes from a hidden symmetry that reverses orientation and has order 2 or 6. Order 2 is the near-mirror case, so at this depth order 6 is the only way the conjecture can fail.

**Still open.** The case where three atoms must be deleted, and the smallest counterexample.

**Checks.**
- `cd scripts && python3 verif.py cage128A.json cage128B.json cage198A.json cage198B.json` (standard library only, about two minutes); compare with `sortie-attendue.txt`.
- `lean lean/NearMirror.lean` with Lean 4.24.0, no library (about one minute). It checks the core of result 1 for the first cage: no symmetry, a nontrivial match after deletion of two atoms, and no near-mirror. It does not check 3-connectivity, or results 2 and 3.
