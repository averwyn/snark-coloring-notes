# Five vertices suffice in several substitution classes

This archive verifies Theorem 5 of ShortPaths.pdf, independently of the lower bounds. The statement concerns restricted constructions of unbounded order. It gives no classification of arbitrary snarks. The separate ShortPaths.zip checks Theorem 1 and includes the paper source.

Read proof.md for the capacity argument and the three small colorable cores. Read seeds.md for the initial order-18 enumeration. Read petersen/proof.md for the additional Petersen-core theorem. A seed is a simple, connected, triangle-free two-terminal graph of at most 18 vertices in which every bridge separates the two terminals. Seed size places no upper bound on the size of a generated piece.

## Reproduce the checks

Run the following in this directory with Python 3.10 or newer and a C++20 compiler. No solver or third-party Python modules are needed. The default compiler is g++, or set CXX to the name of another compatible compiler executable. Assertions are required. The full calculation takes several minutes on the original machine.

```text
python -B run.py
```

The script builds temporary executables, checks all 109 retained seed rows and 77 final representative rows against regenerated data, checks the templates including the Petersen extensions, reconstructs every DIMACS clause, and verifies three reverse unit propagation proofs. An invalid or missing comparison is an error. The supplied verified.txt contains output with machine-specific command paths and blank lines omitted.

`python -B run.py --quick` skips only the initial enumeration. It checks the theorem starting with the listed seed rows, without checking the premise that they cover every eligible piece up to order 18.

## Reading the certificate

* seed5.cpp generates the seed list. The first field is 1 for a proper three-edge-colorable piece and 0 otherwise. The graph6 name ends with a colon and an orientation flag. The last field counts entries in the length-based relation R.
* relay.cpp independently enumerates local assignments on the retained pieces, derives maximal capacities, and checks closure, including both orientations. profiles.txt records a colorability flag, expression, cardinality and 22 decimal row masks. A bit at position j indicates the column of index j, starting at zero. The 77 representatives distinguish colorability even when two matrices agree.
* verify.py checks the tetrahedron, bipartite and prism templates against the matrices and rederives the CNFs. The suffixes .txt, .cnf and .rup denote raw templates, formulas and textual proof traces. rup.cpp tests every added clause by unit propagation under its negation through the empty clause. Deletions need not be performed because verified earlier consequences may be kept.
* petersen/check.py and petersen/triples.py use two explicit templates for an induced matching and 114 templates for arbitrary triples. The scripts read profiles.txt directly and do not require any solver traces.
* generate.py and generate.log document the optional discovery step for the first three cores. Running `python generate.py tetrahedron bipartite prism` needs python-sat with Glucose4 and replaces those templates and proofs. Use a separate copy. Reproduction of the proof uses the stored data and does not depend on repeating discovery.

SHA256SUMS contains the manifest of all other files. This working paper and its software have not been peer reviewed.
