# Orders of regular signed nut graphs

Answers Questions 23 and 24 of Bašić, Fowler, Pisanski and Sciriha (2022): for every degree ρ ≥ 6, the exact set of orders of ρ-regular unbalanced signed nut graphs. AI-made (Claude), examined by a separate AI reviewer, not checked by a human mathematician.

- `note.md` / `signed-nut-orders.pdf`: statement and proof
- `verify.py`, `data.json`: exact checks, `python3 verify.py 30` (a few seconds, expected output in `out30.txt`)
- `SignedNut.lean`: algebraic principle and induction in Lean 4 (the graph constructions and finite data are not formalised)

Cyrus White (whiteshade15), 31 December 2026
