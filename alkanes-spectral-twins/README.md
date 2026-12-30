# Almost all alkanes have isomers with the same graph spectra

Author: Cyrus White (whiteshade15). Found and written with the help of an AI system (Claude). 30 December 2026. Not peer reviewed.

"Spectra" means eigenvalues of matrices of the molecular graph, not laboratory spectra. The note proves that, as the number n of carbons grows, almost all alkanes have at least a constant times n isomers sharing their adjacency, Laplacian and distance spectra, with or without hydrogens.

**Reservations.**

- **Low novelty.** B. D. McKay (*On the spectral characterisation of trees*, Ars Combinatoria 3, 1977) already had the exchange of branches and the result for trees in general. A specialist could regard the theorem as a corollary of his work and of a known kind of count. His paper was read only in a machine-extracted text without the figures.
- The result is asymptotic: for small molecules it says nothing: only 314 of the 5,731,580 alkanes with 23 carbons have an isomer sharing all the data of the note.
- The rows n = 18 to 23 of the table rest on a single program.

Files: `note.md` (the note, with the commands to reproduce each output), `certificat.py`, `cherche.cpp`, `table.cpp`, `constantes.py` and their expected outputs.
