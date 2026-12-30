# Counts of Kekulean benzenoids by number of internal vertices, up to 16 hexagons

**Cyrus White (whiteshade15)**, 30 December 2026. *Not peer reviewed.*

**Read this first.**

- **We do not claim that these numbers are new.** The source of the OEIS sequences, an article by J. R. Dias [D], is behind a paywall and we have not read it. Its tables may already contain the values up to 15 hexagons. Older tables may exist too.
- **The values for 16 hexagons come from one program only** (as far as the split by internal vertices and the Kekulé test are concerned). Up to 15 hexagons, independent programs agree.
- One value in OEIS A141789 appears to be in the wrong place (see below). We have not submitted anything to the OEIS.

**Use of AI.** The programs, the computation and this text were produced with Claude, an AI system by Anthropic, and checked by a separate AI reviewer.

## What is counted

Benzenoids are the simply connected sets of h hexagons of the hexagonal lattice, up to rotation and reflection (no overlap, no holes). An internal vertex belongs to three hexagons. A benzenoid is Kekulean if its graph has a perfect matching. With h hexagons and k internal vertices the formula is C<sub>4h+2−k</sub>H<sub>2h+4−k</sub>.

## Kekulean benzenoids

Values in bold are beyond the terms listed in the OEIS on 30 December 2026 for A141789, and on 28 December 2026 for the other sequences.

| k | OEIS | first h | counts for increasing h |
|---|---|---|---|
| 2 | A141786 | 4 | 1, 3, 13, 62, 287, 1352, 6256, 28737, 130665, **589703, 2643832, 11789545, 52334537** |
| 4 | A141787 | 6 | 2, 9, 58, 333, 1907, 10552, 57019, 300833, **1557169, 7923245, 39740530** |
| 6 | A141788 | 7 | 1, 8, 46, 337, 2191, 13805, 83376, **488912, 2793751, 15628525** |
| 8 | A141789 | 9 | 3, 34, 264, 2085, 14896, **100947**, 653556, **4085566** |
| 10 | A141790 | 10 | 1, 20, 213, 1836, 14693, **108941, 766894** |
| 12 | none found | 12 | 10, 139, 1471, 13137, 108012 |
| 14 | none found | 13 | 3, 89, 1124, 11390 |
| 16 | none found | 14 | 1, 49, 790 |
| 18 | none found | 16 | 22 |

The last value of each row is for h = 16. For benzenoids with one internal vertex (A122740, Kekulean or not; none can be Kekulean, since the number of vertices is odd) the program gives **11642030** and **49231423** for h = 15 and 16.

**A141789.** The entry lists 3, 34, 264, 2085, 14896, 653556 for h = 9 to 14. We find 100947 for h = 14 and 653556 for h = 15. The value 653556 is impossible for h = 14, because by our count only 141268 benzenoids, Kekulean or not, have 14 hexagons and 8 internal vertices. We do not know where the slip comes from.

## Checks

- All the other terms listed in the OEIS for these five sequences are reproduced (34 terms in all).
- Up to h = 15, `benz.c` agrees with `controle2.cpp`, which uses a different generation method and a determinant modulo a prime for the Kekulé test. `controle.py` agrees up to h = 13, and a program written by the AI reviewer (not kept) up to h = 14.
- For h = 16, the totals over all shapes agree with OEIS A001207, A000228 and A018190, and the count for k = 0 with A038142.
- The definition matters: allowing overlaps (helicenes) or holes changes the counts from h = 8 to 13 on, depending on k.

## Programs

Comments and outputs are in French (`fixes`: up to translation; `libres`: up to symmetry; `sanstrou`: without holes). Run from this folder.

- `bash lance.sh 12`, then `python3 somme.py 12` (seconds). With 16 instead of 12: about 30 minutes on 4 cores; expected result in `journaux/somme_16.txt`.
- `python3 controle.py 9` (needs networkx).
- `g++ -O2 -o controle2 controle2.cpp && ./controle2 12` (with 15: 25 minutes, 5 GB of memory).

## Reference

- [D] J. R. Dias, *Isomer enumeration of practical benzenoids*, J. Math. Chem. 44 (2008) 711–724. Not read; cited after the OEIS entries.
