# Bond types needed for DNA cages: dodecahedron 13, 60-vertex cage 39

Author: Cyrus White (whiteshade15). Found and written with the help of an AI system (Claude). 30 December 2026. Not peer reviewed.

In the flexible tile model of DNA self-assembly (Scenario 3: nothing smaller and nothing different of the same size may form), this note shows that

- the dodecahedron needs exactly **13** bond-edge types (proof by hand, small facts checked by program; the 14 optimal labelings are counted by computer);
- the truncated icosahedron, the shape of C60, needs exactly **39** (by computer only).

**Reservations.** Modest novelty: a theorem of Baek et al. (arXiv 2502.03716) already gives at least 12 for the dodecahedron. Two removed Zenodo deposits on neighbouring solids could not be read. The value 39 rests entirely on computation.

- `note.md`: the note. `note-fr.md`: French version.
- `lance.sh`: repeats the main checks (about 4 minutes; g++, Python 3, `pip install networkx ortools highspy`).
- `relecture/`: separate programs and outputs of the AI review. File comments are in French.
