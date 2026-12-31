# Cubic graphs of small Wiener index on 40, 42, 44 and 46 vertices

**Cyrus White (whiteshade15)**, 30 December 2026. *Not peer reviewed.*

**Read this first.**

- These are **upper bounds only**. We have no proof that they are minimal, and we could not improve the known lower bounds.
- **The values for 40 and 42 vertices are not new.** Graphs with W = 2474 (n = 40) and W = 2783 (n = 42) were posted, with Lean certificates, in the GitHub project trureturing on 6 and 22 December 2026 [T], before our computation of 28 December 2026. We did not know this when we found them.
- For 44 and 46 vertices we have found no earlier value. This is not a proof of novelty: we could not open the MathWorld page on the subject.

**Use of AI.** The programs, the search and this text were produced with Claude, an AI system by Anthropic.

## The question

W(G) is the sum of the distances over all pairs of vertices. For even n, let w(n) be the minimum of W over connected cubic graphs with n vertices (OEIS A395986, where a(n/2) = w(n)). The proved values stop at n = 38 (Prizmic [P]).

## Result

| n | known lower bound | upper bound found here | gap | random starts that reach it | graphs up to isomorphism (girth) |
|---|---|---|---|---|---|
| 40 | 2460 | **2474** (already in [T]) | 14 | 15 of 24, then 2 of 4 longer runs | 1 (7) |
| 42 | 2751 | **2783** (already in [T]) | 32 | 24 of 24 | 3 (7, 7, 8) |
| 44 | 3058 | **3102** | 44 | 23 of 24 | 2 (7, 8) |
| 46 | 3381 | **3453** | 72 | 24 of 24 | 3 (7, 8, 6) |

- *Proved by explicit graphs:* w(40) ≤ 2474, w(42) ≤ 2783, w(44) ≤ 3102, w(46) ≤ 3453. All nine graphs are in [graphs](graphs) and have diameter 5. `verify.py` recomputes everything about them from the edge lists.
- *Cited:* the lower bound n(4n − 37)/2, valid for 22 < n ≤ 46 (Lemma 2.2 of [P]).
- *Cited, from the descriptions in [T] only:* a cubic graph of diameter at least 7 has W ≥ 2496 for n = 40 and W ≥ 2787 for n = 42, so every minimiser on 40 or 42 vertices has diameter at most 6. The exact minima are stated there to be open.
- *Conjecture:* the four upper bounds are the true minima. The only evidence is that the search always comes back to them.

## Method and checks

Simulated annealing on connected cubic graphs; a move exchanges the ends of two edges. As a test, from random starts it finds the proved minima 1683, 1928 and 2185 for n = 34, 36, 38 in 3 runs out of 3 each.

Mark Prizmic recomputed the nine graphs from the edge lists with a separate script, and confirmed that each is connected and cubic, with the stated diameter and Wiener index. This does not address minimality.

The weakest point is minimality. At n = 40 many runs stop at 2476 instead of 2474, so an isolated graph with W ≤ 2472 could have been missed.

## What did not work

- A linear program on the spectrum (`borne_spectrale.py`) gives nothing better than the counting bound.
- A SAT formulation without symmetry reduction (`sat_far.py`) does not settle n = 36 in 15 minutes, a case that Prizmic settles with 169 symmetry classes.

## Programs

Comments are in French. Run from this folder.

- `python3 verify.py graphs/*.txt`: nine lines with `OK`.
- `gcc -O2 -o sa sa.c -lm`, then `./sa 38 1 3000000 1.0 0.15` (first value 2185) and `./sa 40 102 150000000 0.8 0.15` (first value 2474).
- `bash passe.sh`: the full run. Outputs are in `journaux/`.

## References

- [P] M. V. Prizmic, *A cubic counterexample to the minimum-diameter conjecture for the Wiener index of regular graphs*, arXiv:2612.04745v1 (2 December 2026).
- [T] the-omega-institute/trureturing, GitHub, pull requests [40734](https://github.com/the-omega-institute/trureturing/pull/40734) (merged 6 December 2026) and [46475](https://github.com/the-omega-institute/trureturing/pull/46475) (merged 22 December 2026). We read only their descriptions; we have not compared the graphs with ours.
- OEIS A395986, read on 30 December 2026 (revision 35).
