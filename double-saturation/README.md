# Simultaneous saturation after deleting an exit

The full mathematical argument is in Double.pdf and Double.tex. Theorem 1 assumes that deleting the designated exit produces a bipartite graph. The graph before deletion need not be bipartite. Proposition 2 gives a six-vertex counterexample to dropping the unsaturability condition from the implication. Section 9 uses a different, finite transfer argument on arbitrary bridge pieces. The general terminal alternative and the triangle-free snark conjecture are open in this work.

## Reproduction

Run these commands in the directory containing Double.tex with Python 3.10 or later. All Python checks use only the standard library. Assertions must be enabled.

~~~text
python -B verify.py
python -B verify.py --full
~~~

The first command verifies SHA-256 checksums and reruns the direct tests. It compares the 32 integer coefficients in Double.tex with those in the detailed proof, and checks the individual programs against their saved output. The second command also compiles and executes the three C++ programs. It needs GNU C++20 with 128-bit integers and threads. The default compiler is g++, or set CXX to a compatible executable. Leave the table corridor/basis.txt in place. The full run may take several minutes. The text from the individual runs is combined in verified.txt. The source is self-contained for compilation with Tectonic or XeLaTeX.

## Proof dependencies

Read Proof-map.md for the logical dependencies. The bipartite directory supplies more detailed or alternate versions of the individual arguments. Entry.md includes an alternative proof at the transition between Sections 5 and 7. K.md uses C' for the second tight piece. Some earlier modular notes refer to the previous project paper *Capacity at an unsaturable exit*. All definitions needed here are in Sections 1 and 2. The main proof can be read without that paper. IndependentTerminals.md is an auxiliary result with independently adjustable exterior bits, outside the proof of Theorem 1.

The corridor directory contains a separate family of nonbipartite examples with arbitrary length and changes of the active pair. The side directory contains independent arguments for a cut condition and families based on Petersen graphs. The program counts refer to different calculations and should not be summed as a number of tested graphs. The three-position table is used through explicit containment hypotheses.

## Provenance and scope

The motivating question is [Botler and Lomenha, Conjecture 2](https://arxiv.org/abs/2612.37965). Earlier public project notes include [Joint extension](https://github.com/averwyn/snark-coloring-notes/blob/v0.1.0/joint-extension/Joint.pdf) and [Prescribed exits](https://github.com/averwyn/snark-coloring-notes/blob/v0.1.0/prescribed-exits/Exit.pdf). The present proof is a local AI-assisted research manuscript. It has not been peer-reviewed or checked in a proof assistant. Exact arithmetic certifies finite identities only. The graph reductions still require mathematical review.

Original verification software in .py and .cpp files is supplied under LICENSE-MIT, including adaptations from earlier project checkers. All rights in the paper, proofs, data and computation records are reserved. This archive does not imply publication or DOI registration.
