# How large can the coefficients of a balanced chemical equation be?

Author: Cyrus White (whiteshade15). Found and written with the help of an AI system (Claude). 30 December 2026. Not peer reviewed.

Take a chemical equation with a unique balancing, involving k elements. Three notes give the largest possible coefficient under three different limits on the molecules:

| Folder | Limit | Largest coefficient |
|:--|:--|:--|
| `subscripts/` | each subscript at most m | exact for k ≤ 5 (k = 2: m²; k = 3: 2m³ − 2m² + m, for m ≥ 2); for fixed k, equivalent to D_k mᵏ, with D_k the largest 0/1 determinant |
| `atoms/` | at most s ≥ 2 atoms per molecule | s(s−1)^(k−1) for all k |
| `valences/` | at most s ≥ 3 atoms and fixed valences | the same if all valences are even; at most half if at least one is odd; hydrocarbons: s⌊(s+1)/3⌋ |

**Reservations.**

- These are formal equations: nothing is claimed about stability or about reactions taking place.
- `subscripts/`: the limit for fixed k follows the same outline as an earlier public proof on a neighbouring question (October 2026, cited in section 5). The exact values for k = 2 to 5 depend on the program `majorant.c`.
- `atoms/`: for fixed s, the order of magnitude already follows from arXiv 2611.14140; only the exact value is added.
- No human specialist has checked the proofs. Not finding an earlier statement is not a proof of novelty.

Each folder has its note, its programs with expected outputs, and the commands to run them. In `atoms/` and `valences/`, `relecture/` holds the separate programs of the AI review; those used to review `subscripts/` were not kept.
