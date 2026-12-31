# The minimum number of paths in a connected cubic graph

Author: Cyrus White (whiteshade15). Found and written with the help of an AI system (Claude). 30 December 2026. Not peer reviewed.

The note gives the exact minimum of the number of paths (the "subpath number") over connected cubic graphs of order n, for every even n ≥ 10, and all the graphs that attain it. For n ≡ 4 (mod 6) the minimum is (16n² − 21n − 104)/2. The question comes from S. Cambie ([arXiv 2608.23542](https://arxiv.org/abs/2608.23542)), who had disproved a conjecture of Knor, Sedlar, Škrekovski and Yang ([arXiv 2503.00558](https://arxiv.org/abs/2503.00558)) and suggested the shape of the extremal graphs.

**Reservations.** The proof is by hand except for one exhaustive table (Lemma 2), on which everything depends. No human specialist has checked it. The version of Cambie's article registered under doi 10.66977/xsci.2611.006f could not be opened; the arXiv version was read.

- `minimum-paths-cubic-graphs.pdf`: the note as a PDF, with the theorem and a picture of the extremal graphs on the first page.
- `note.md`: the note (same text for the proof).
- `figures/`: draws the graphs, checks each drawn graph by counting its paths, and builds the PDF.
- `run_all.sh`: repeats every computation (about 30 minutes; C++ compiler, Python 3, `pip install passagemath-nauty networkx`). Expected outputs: `min.txt`, `blocks.txt`, `blocks7.txt`, `multi.txt`, `check.txt`.
- `review/`: separate programs and outputs of the AI reviews.
