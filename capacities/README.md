# Local capacities and five-vertex paths in cubic graphs

This is the verification archive for Five.pdf. The general five-vertex assertion and the unrestricted snark conjecture remain open in this work. The results are for finite simple cubic graphs, with the definition of a snark allowing two-edge cuts. The proofs, code and draft used AI assistance. No independent human peer review is claimed.

## Quick start

Extract the entire archive. Keep Python assertions enabled. Use Python 3.10 or later. The C++ checks were run with g++ in C++20 mode. A compatible compiler executable can be specified by CXX. The long checks use -march=native. No external Python library, SAT solver or network connection is required for verification.

~~~text
python -B verify.py --python-only
python -B verify.py
python -B verify.py --frames
python -B verify.py --full
python -B verify.py --full --twenty
~~~

Each line is an alternative. The first checks the stored witnesses, refutation, partition procedure, path and cycle calculations, small cut examples and Petersen templates using the supplied tables. The default adds the factor tests and rebuilds all 218 seed relations from the 109 named seed graphs. The third also enumerates the frames through order 14. The fourth additionally regenerates the 109 seeds through order 18, recomputes the composition closure and runs the second Petersen covering verifier. The last command adds a separate order-20 calculation. The last two runs are substantially longer. Compiled binaries and intermediate files are kept in temporary directories.

## Map of results

| Result | Data and verification | Limits |
|---|---|---|
| Theorems 2 and 3, Corollary 4 | paths/check.py, example.py, partition.py | Two sufficient tests and a partition criterion for combining them |
| Proposition 5 | G138.txt, G138P4.txt, G138P3.cnf, G138P3.rup, example.py | Failure of a maximal-independent-set prescription on the original core |
| Theorem 6 | factors.cpp | Matching rectangles, with separate rules for direct edges |
| Theorem 7 | closure/, frames.cpp | Rings of generated pieces with at least one non-Tait member |
| Theorem 8 | fullseeds/Proof.md, fullseeds/Seeds.md, fullseeds/check.py, fullseeds/export.cpp, fullseeds/seed5.cpp | Every edge of the core receives a nonempty eligible piece of order at most 18, or a piece containing a certified seed relation |
| Theorem 9 | The hand proof in Five.pdf and cuts/snark26.py | A one-sided cut with a connected bridgeless remainder |
| Section 11 | petersen/ | Any five positions on the Petersen graph, with a restriction on the other ten |
| Separate order-20 test | twenty/ | An induced matching in the Petersen graph, not all placements |
| Supplementary arguments | cuts/ | Research notes on stronger path bounds under extra cut hypotheses |

The root profiles.txt, repeated under closure, paths and petersen for standalone use, is the **131-record** table. Each line consists of a Tait flag, a construction, a count and 22 integer row masks. Bit zero represents state zero. The separate fullseeds/seed218.txt uses **218 records** with different row numbers. The orientations of each retained seed occur on two consecutive lines. The files seed5.txt and seed5.cpp coincide between fullseeds and closure. Do not mix indices between the two tables. For Theorem 8, flags are immaterial. For Theorem 7, inclusion must preserve the Tait flag.

Both G138 files have 207 lines of the form `u v bit` on vertices 0 through 137. The graph is the same in both files. The first six vertices are the original core. The first coloring illustrates the capacity construction, the second gives the optimum order four. The RUP verifier reconstructs the order-three formula and checks the proof clause by clause. A solver is unnecessary.

To test the sufficient partition criterion of Corollary 4, use `python -B partition.py input.txt`. Each nonempty input line contains two endpoint numbers followed by the one-based number of the chosen 131-table relation, ordered from the first endpoint to the second. Type zero represents a bare edge. Supply the edges of a simple cubic core numbered consecutively from zero. A failure only concerns the sufficient partition test for these chosen lower relations. With no argument the script checks the implementation on small cores.

## Verification records

The default run is recorded in verified.txt. The frame enumeration is recorded in frames-verified.txt. The two-terminal seed enumeration and the closure have separate records in closure/seed-verified.txt and closure/verified.txt. The closure driver checks the five particular framed constructions. The separate frames.cpp calculation with the same table supplies the full frame induction. Both parts are needed. The two Petersen recursion logs and the order-20 log are in the respective directories. These are component runs, not a transcript of one monolithic command.

The independent cuts directory also contains notes on cut criteria outside the main paper. In particular six.md studies a two-vertex bound at bipartite index three and cyclic edge connectivity at least six. It builds on high.md and extras.md. The small scripts check finite parts only. The remaining arguments require mathematical review. No conclusion of the main paper relies on those extensions.

SHA256SUMS checks the files in this archive. The LaTeX source is Five.tex. The numerical logs are evidence of rerunning the checks and do not replace the structural proofs.
