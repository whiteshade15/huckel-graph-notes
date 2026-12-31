# Independent check by complete enumeration (nauty geng)

Written by the separate reviewer, independent of the SAT encodings.
- `prune.c`: PRUNE hook for nauty 2.8.8 `geng` that rejects a graph as soon as two vertices have more than MAXCN common neighbours. Build in the nauty source directory: `gcc -O3 -o geng_cn2 -DMAXN=WORDSIZE -DPRUNE=cnprune -DMAXCN=2 geng.c prune.c gtools.o nauty1.o nautil1.o naugraph1.o schreier.o naurng.o` (or equivalent; `-DMAXCN=1` was checked against `geng -f` for n = 6, 8, 10).
- `geng_k23.txt`: number of graphs on n = 8…12 vertices with e edges in which any two vertices have ≤ 2 common neighbours (`geng_cn2 -u n e:e`). Key lines: n=12, e=30: 2 graphs; e=31: 0 graphs.
- `droit.py`, `g6.py`, `geng_droit.txt`: all C4-free graphs on l ≤ 12 vertices (`geng -f`), re-checked, and the maximum weight for every number d of doubled vertices. Last lines: k, overall maximum, [(d, maximum)].
- `seuils_exact.py`: thresholds of Lemma 2 in exact integer arithmetic. `bornes.py`: cap-based upper bounds for k = 7…11 (not part of the proof). `ext.py`: the two 30-edge graphs. `repro_mine.txt`: the reviewer's rerun of `reproduire.sh`.
Paths inside the scripts point to the reviewer's scratch directory; edit them before rerunning.
