# What must a block transmit in a locally irregular coloring?

This package accompanies the English note in PN.pdf and its source PN.tex. The short account in Chinese is Progress-zh.md. The markdown supplements are part of the proofs. The unrestricted P-or-N question, the unrestricted version of the earlier block theorem and the triangle-free snark conjecture remain unresolved here.

## Results and evidence

| Result in PN.pdf | Additional proof or data | Verification |
|---|---|---|
| Theorems 2, 4, 5 on the local witnesses, pentagons and split equivalence | local/Proof.md, G16, G22, G60 and Gfull edge lists | local/Normal.py, local/Frontier.py, local/Sixty.py |
| Theorem 6 and Corollary 7 on orders \(74+28j\) | local/Proof.md, G74.txt, witness.txt, CNF and RUP files | local/Normal.py, local/rup.cpp, recursion/Sharp.py, local/Frontier.py |
| Theorem 8 on the recursion with two marked children | recursion/Proof.md, basis.txt, previous.txt | recursion/Marked.cpp, recursion/Example.py |
| Theorem 9 on a partition, rank and cyclic cuts | rank/LocalDensity.md | rank/DensityCheck.py checks local calculations and a 62-vertex example |
| Theorem 10 and Corollary 11 on guards and two opposite ports | triples/GuardTriples.md, GuardRepair.md, GuardTips.md | Corresponding C++ files and triples/Eleven.py |
| Theorem 12 on the opposite choice of saturated side | triples/Reverse.md | triples/Reverse.py |

Theorem 8 in this new note concerns a recursive class. Theorem 8 of the earlier paper [Joint extension at adjacent cubic vertices](https://github.com/averwyn/snark-coloring-notes/blob/v0.1.0/joint-extension/Joint.pdf) is the target of the removal of the block restrictions. The previous [prescribed exit note](https://github.com/averwyn/snark-coloring-notes/blob/v0.1.0/prescribed-exits/Exit.pdf) gives the first obstruction to requiring P alone. There is no need to download the previous packages to run these checks.

## Reproduction

Extract the archive into a new directory and run the following commands from that directory. Use Python 3.10 or newer with assertions enabled. There are no Python package dependencies for checking. The default and full commands require a GNU-compatible C++20 compiler named g++ or specified by the CXX environment variable. Keep the original byte contents, including line endings, for the manifest.

~~~text
python -B verify.py --python-only
python -B verify.py
python -B verify.py --full
~~~

Choose one of the three levels. The first checks input digests, finite examples, regenerated formulas, direct witnesses, mask calculations, the three pentagons, selected relations and the local cases of the opposite saturation construction. The second additionally checks three RUP refutations. The full command also enumerates the ordered guard seeds, verifies the two repair arguments and checks the complete 346-row inductive certificate, including the two-port frames of order 18. The long checks may take several minutes. The driver compiles into a temporary directory. Its last step for each long check is to compare the output to its component record. Using the optional certificate producer in local/Normal.py is unnecessary for verification.

The combined log verified.txt was assembled in driver order from successful component runs. It omits the archive digest line to avoid a circular checksum. The long induction and the first two guard checks ran together. GuardTips and the short checks including Reverse were run separately. The file SHA256SUMS covers all other package files.

The computational checks certify explicit finite statements. The induction on constructions, the cut arguments and the reductions to those finite statements are mathematical proofs that must be read separately. No count in the induction is a count of all bridgeless blocks, and ordered generator leaves can repeat isomorphic graphs.

To typeset the note, run Tectonic on PN.tex or run a standard LaTeX installation with the packages in its preamble until cross-references stabilize. This is an AI-assisted working note without external peer review.
