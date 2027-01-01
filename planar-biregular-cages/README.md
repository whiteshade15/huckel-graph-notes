# Planar biregular cages of girth 3 with degrees {5, m}, 8 ≤ m ≤ 13

Cyrus White (whiteshade15). 1 January 2027. Computer-assisted result, produced with an AI assistant; checked by a separate AI reviewer, not by a human referee.

## Result

**Theorem [P].** np({5, m}; 3) = 18, 20, 22, 24, 25, 26 for m = 8, 9, 10, 11, 12, 13.

| m | bounds before (source) | value |
|---|---|---|
| 8 | 15 ≤ np ≤ 18 ([1], Th. 13) | **18** |
| 9 | 16 ≤ np ≤ 20 ([1]) | **20** |
| 10 | 17 ≤ np ≤ 22 ([1]) | **22** |
| 11 | 18 ≤ np ≤ 24 ([1]) | **24** |
| 12 | 19 ≤ np ≤ 25 ([1], [2]) | **25** |
| 13 | 20 ≤ np ≤ 26 ([1], [2]) | **26** |

This closes the range 8 ≤ m ≤ 13 of Theorem 13 of [1]: the upper bounds 2m + 2 of [1] (m ≤ 11) and 25, 26 of [2] (m = 12, 13) are the exact values.

Definitions as in [1] [C]: a ({r, m}; g)-graph has girth g and its vertices have degrees r and m; np({r, m}; g) is the least order of a planar one. Here girth 3 is automatic: a triangle-free planar graph has at most 2n − 4 edges, fewer than (5(n − 1) + m)/2 for the orders considered. Our lower bounds do not assume connectivity; all the extremal examples we list are connected.

## Proof

1. **Reduction.** Every simple planar graph G on n ≥ 3 vertices is a spanning subgraph of a simple triangulation T (add edges while the graph stays simple and planar; a maximal planar simple graph on n ≥ 3 vertices is a triangulation, with 3n − 6 edges). Degrees only increase, so T has minimum degree ≥ 5, and G = T minus s = 3n − 6 − |E(G)| edges.
2. **Enumeration.** For n = 12, …, 2m + 2, plantri [3] (`plantri -m5 n`) lists all simple triangulations with minimum degree ≥ 5 up to isomorphism. The counts for n = 12 to 22 are 1, 0, 1, 1, 3, 4, 12, 23, 73, 192, 651, as in OEIS A081621.
3. **Filter.** For every T, every number k ≥ 1 of vertices of degree m (with 5(n − k) + km even and s ≥ 0), and every set K of k vertices of T-degree ≥ m, the script looks exhaustively (backtracking) for s edges of T whose degree vector equals the excess d_T − target.
4. **Outcome** (`tout.sh`, output `tout.txt`, 38 s): no graph for any n below the values of the table; graphs exist at those values. One example for each m (edge lists in `exemples.txt`) is checked separately with networkx: planar, degree set exactly {5, m}, connected.

Independent control: the case n = m + 7 (the lower bound of [1]) was first ruled out by a separate home-made generator (in `../`), with the same conclusion.

## Dependencies and most fragile point
- Correctness and completeness of plantri 5.8 for triangulations with minimum degree 5. The counts for n = 12 to 28 equal OEIS A081621, but those values were probably produced by plantri itself, so this is not an independent calibration.
- **Most fragile point:** every non-existence rests on plantri. The independent reviewer used two different plantri generators, which agree; they may share code.
  - Method A: connected planar maps with minimum degree 5 and the exact edge count (`plantri -pc1m5e`), with a filter in C.
  - Method B: triangulations (`-m5`) with the edge removal solved exactly as an f-factor, via Tutte's reduction to perfect matching.
  - A different program, fullgen, agrees with plantri on triangulations with degrees 5 and 6 (fullerene duals, n = 12 to 28). This does not cover triangulations with a vertex of degree ≥ 8.
- What would change our mind: a smaller graph found by a generator independent of plantri, or a known bug of `-m5`, `-c1` or `-e` in plantri 5.8.

## Independent review
A separate AI agent wrote its own programs without reading ours (folder `independent-check/`). It found the same first orders: 18, 20, 22, 24, 25, 26.
- It confirmed the reduction: for n = 12 to 20 and every edge count, the graphs from `-pc1m5e` and from triangulations minus edges are the same isomorphism classes.
- It reproduced np({5,6};3) = 14 and np({5,7};3) = 16 from [1].
- It noted that m = 12, n = 24 and m = 13, n = 25 are already excluded by parity and edge counting.
- It checked the six examples.
- [C] A sentence of [1] (after its Proposition 18) mentions ({5,13};3)-cages of order 28. Our 26-vertex graph, like the one in [2], shows that order 28 is not minimal.

## Reproduction
Get plantri from the PyPI wheel `passagemath-plantri` (10.8.17): `pip download --no-deps --only-binary :all: passagemath-plantri`, unzip, use `sage_wheels/bin/plantri`. Then `bash tout.sh /path/to/plantri` (about 40 s), then `python3 exemples.py /path/to/plantri`.

## References
[1] G. Araujo-Pardo, F. Barrera-Cruz, N. García-Colín, *Biregular (and regular) planar cages*, arXiv:1811.07449 (Discuss. Math. Graph Theory). Theorem 13 read in the arXiv version.
[2] *Smallest three-connected disk-fullerenes of prescribed boundary length*, arXiv:2612.41764 (25 Dec 2026), Corollary improving the bounds for m = 12, 13 to 25 and 26.
[3] G. Brinkmann, B. D. McKay, plantri, as packaged in passagemath-plantri 10.8.17.
