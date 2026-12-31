# Can a DNA tile set also build something else of the same size? The question is NP-hard

Author: Cyrus White (whiteshade15). Found and written with the help of an AI system (Claude). 31 December 2026. Not peer reviewed by a human.

Almodóvar, Ellis-Monaghan, Harsy, Johnson and Sorrells ([arXiv 2108.00035](https://arxiv.org/abs/2108.00035), end of section 2.2) conjecture that it is NP-hard to decide whether a pot of DNA tiles made for a graph G can also form a different graph with the same number of vertices. This note proves it, and shows that it stays true when G is simple and connected, each molecule has at most four arms, no two molecules are equal, and nothing smaller than G can form.

**Reservations.** The bare conjecture has a half-page proof, so the difficulty is modest; the restricted version is the main content. The journal version of the source (2024) still states the conjecture as open. Our literature search found no earlier proof. Classical NP-completeness results are cited, not re-proved.

- `second-graph-np-hard.pdf`: short article for specialists (start here).
- `note.md`: the note, with both proofs.
- `lean/SecondStructure.lean`: Lean 4 proof that the construction for the restricted version is correct. Not covered: NP-completeness of the starting problems, running time, and the short proof.
- `reduction.py`, `teste.py`, `teste.txt`: construction and tests (10 seconds; `pip install networkx ortools`).
- `relecture/`: separate program and report of the AI review, in two passes; the points raised there are corrected in the current files.
