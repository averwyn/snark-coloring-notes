# A prescribed exit can fail in a bridgeless block

Read Exit.pdf for the main arguments. Exit.tex is the source. Progress-zh.md is a Chinese guide. The earlier research note is preserved in Joint.zip. All current checks use only files outside that nested archive.

## Reproduction

Use Python 3.10 or newer with assertions enabled. From the extracted directory run one of the following commands.

~~~text
python -B verify.py
python -B verify.py --cert
python -B verify.py --full
~~~

The first command needs only the standard library. It reconstructs G60, checks the complete two-terminal calculation and the series identity at two bounds, rebuilds the independent formula, and checks concrete colorings and the route tests. The second command also checks the refutation and the cutwidth induction. The last command includes all of these and the long enumerations. It needs a GNU-compatible C++20 compiler with unsigned 128-bit integers and thread support. The default compiler is g++. Set CXX to the compiler executable to change it. Use --jobs 2, for example, to change the worker count on the two kernel enumerations. The full run can take tens of minutes. All binaries are built in temporary directories.

For just the elementary negative example use the following command.

~~~text
python -B obstruction/check.py
~~~

The input mask is applied on vertex 0. The test index is prescribed on an exterior vertex across the edge at 59. The graph file lists the 89 internal edges, as zero-based unordered pairs, one per line. Append the edge 0 59 at the end to use the closed coloring in check.py. Every script and program verifies the objects it is responsible for. The full driver also compares the large runs with their recorded counts.

## Evidence and scope

* obstruction/Proof.md, check.py and series.py give the two-port graph and the calculation by disjoint pieces. G60.txt is the first member of the family. The file pairs.txt gives all 332 internal pairs up to simultaneous bit complementation. Each line gives two state indices, then 60 word indices in lexicographic order starting at zero. At each vertex the incidences are ordered by increasing neighbor, followed by the free position, if present. The script series.py checks every word against the graph and compares each row with the compositional result. The ingredients are named C,F,O in code and C,F,J in the paper. projection.py checks eligibility and the projection of supplied lower relations in both directions. These tests make no assumption that every row arises exactly from a real graph.
* obstruction/clauses.py generates the necessary clauses for the failed trial directly from the edge list. It compares them with bad7.cnf. The file bad7.rup is a refutation with redundant deletions allowed. The C++ checker ignores deletions and verifies all additions through the empty clause by reverse unit propagation. It does not implement a general DRAT verifier. Regenerating the proof is optional and uses python-sat with Glucose4, via python -B obstruction/clauses.py --produce in a disposable copy. A new proof may have a different length. No solver is used for verification.
* cover.cpp checks the rooted kernel theorem. Each witness is retested at all its positions. order18.cpp reuses the generator and the word solver for the residual order-18 cases. The latter search tries several fixed-seed word orderings before reverting to unbounded backtracking. Coverage is exhaustive. Each successful witness has its root state and every label checked again. The audit.cpp check counts these remaining choices independently by inclusion-exclusion using the same list of kernel representatives. The main program is excluded by a preprocessor guard when used as a library. cover.txt and order18.txt are the corresponding output records. The number of boxes visited may depend on the order in which words are preferred. The code fixes a stable order.
* width.cpp constructs the finite family for bipolar orders, freezes it and verifies closure without further insertions. The width condition concerns the order starting at the chosen exit and ending at a different port. General cutwidth alone is insufficient for this proof.
* ports/ gives an independent direct bit enumeration with the bound on order plus the number of ports. The output counts include repeated isomorphic cases. See Proof.md there for the generator and the pruning rules.
* routes/ contains proofs and checks of the bipartite criterion, its variants and the two-subdivision theorem, along with ten explicit word assignments for G60 and the insertion result. The graph in candidate60.txt must agree with G60.txt. See BipartiteN.md, MixedN.md, DenseProof.md, Subdivided.md and Insertions.md.
* frames/ gives the 264-row induction for marked rings. ring/ uses a separate 175-row induction with a proper edge-colorability flag for unmarked rings. The 311-row variant in alternate/ admits the unmarked ring pieces in the marked theorem. Its default finite checks use the just-verified 175-row certificate for large atoms. Each directory contains its own proof. The programs use two different notational conventions for U. In frames/Proof.md it means the union of P and N. In the other supplements it usually denotes all states. The main manuscript consistently uses Y for the union and Omega for all states.
* tables/ contains the 131, 218 and 134 lower relations from the previous archive. The input pieces must satisfy the indicated containments. The current proof directly enumerates the small frames in its own statements. It does not require that the supplied lists exhaust possible larger pieces.
* verified.txt collects outputs from the checked components. SHA256SUMS covers all files in this archive other than the manifest itself. The verification distinguishes finite computations from the mathematical arguments reducing infinite families to them. This is a research draft without external peer review.

The obstruction settles the specified local assertion negatively. It does not disprove the unrestricted extension of Theorem 8 or the conjecture on locally irregular colorings of triangle-free snarks. The 60-vertex example is not claimed to have minimum order.
