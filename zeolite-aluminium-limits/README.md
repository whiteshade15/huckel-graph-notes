# How much aluminium can a zeolite framework hold?

Cyrus White (whiteshade15), December 2026. Full text, in French: [note.md](note.md).

> **Reservations.** No claim of novelty is made. The proofs, programs and reviews were produced with an AI assistant (Claude, by Anthropic) and re-checked by separate instances of the same assistant. No human specialist has checked them. The 1995 article that proposes the rule studied here (Takaishi, Kato and Itabashi) was read only as an abstract, and it may already contain some of these values.

**Question.** Two aluminium atoms are never neighbours (Löwenstein's rule). A second proposed rule says that a ring of five sites holds at most one aluminium. How much aluminium can a given framework then hold, in an infinite crystal?

**Results.** Exact maxima for 23 frameworks under both rules, for example 8 of 48 sites for mordenite, 7 of 36 for ferrierite and 20 of 96 for ZSM-5, and for 8 frameworks under Löwenstein's rule alone. Each upper bound has a weight certificate, and each maximum is attained by an explicit arrangement. Bikitaite, with 4 aluminium atoms per cell, exceeds the maximum of 3, so with Löwenstein's rule it must break the five-ring rule.

**Check.** `python3 scripts/verif.py` (standard library only, about one second); compare with `scripts/sortie-attendue.txt`.
