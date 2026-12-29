# Capacity at an unsaturable exit

Read ExitCapacity.pdf for the question, reductions and conclusions. Progress-zh.md is the Chinese summary. The source is ExitCapacity.tex. This project uses the convention that a snark has no proper three-edge-coloring and may have two-edge cuts. The unrestricted capacity assertion and the general snark conjecture remain open in this work.

## Reproduction

Extract the archive while retaining the directory structure. From its top-level directory run one of the following commands.

~~~sh
python -B verify.py
python -B verify.py --full
~~~

The first command checks SHA256SUMS and all direct Python computations. It requires Python 3.10 or later with assertions enabled and only the standard library. The second also compiles and runs the enumerations, which can take tens of minutes. It needs a GNU C++20 compiler with unsigned 128-bit integers and thread support. Set CXX to an executable name or path if necessary. Temporary build files are outside the source tree. No graph database, solver, previous paper package or network access is needed for verification.

Both modes check their outputs against the included records, ignoring line-ending differences. verified.txt collects the records of the individual runs in verification order. The long runs were executed by component. The two ranges of Both.cpp were run separately, with the certification counts added for the displayed total. This is an execution record, not a formal proof object. For a new complete run the driver invokes Both.cpp once over the whole range. Its worker count changes the runtime but not the output. The distribution includes no executable binaries.

## Proof dependencies

| Claim | Reasoning and code | Output |
|---|---|---|
| Exit deletion, sharp local alternatives | Sections 1 and 2, Check.py | check.txt |
| Shortening port paths | Section 3, Paths.py | paths.txt |
| Both isolated types under unsaturability in the stated ranges | Section 4, Both.cpp, separate minority test in Minority.cpp | both.txt, minority.txt |
| Independent check of the two-set assertion through eight cubic vertices | Kernels.md, Kernels.cpp | kernels.txt |
| Unsaturable instances through order 16 | Section 5, Small.cpp, direct bit enumeration in Check.py | small.txt, check.txt |
| Two ports through order 20, three ports at order 19 | Two.cpp, Three.cpp, Check19.py | two.txt, three.txt, check19.txt |
| Order bound for an unsaturable counterexample | Sections 4 and 5 combined, including the even number of cubic vertices | both.txt, two.txt, three.txt |
| Partition criterion, routing, polynomial variant and snark families | global/TwoSides.md, Routing.md, Polynomial.md and corresponding programs | global/*.txt |
| Feasible switches and necessity of large changes | switch/Switches.md, Phases.md, splits.py, phase.py | switch/splits.txt, switch/phase.txt |
| Thirteen-vertex test and two-terminal relations | Section 8, Check.py using links/Examples.py | check.txt |
| Junction theorem, conditional descent and endpoint restrictions | links/Theta.md, Descent.md, Common.md, Runs.md and their programs | links/verified.txt, descent.txt, common.txt, runs.txt |
| Importance of an ordinary input | links/Theta.md, Examples.py | links/examples.txt |

A label in small.txt or three.txt starts at vertex 0, the exit. A dash is a cubic vertex. P and N are input types. The witness strings in check.txt list all internal edge bits in lexicographic edge order, followed by the input bits in increasing vertex order and finally the exit bit. The input-mask index uses a one at position i for N at the i-th input, numbering from zero. The example G11 in links/Examples.py has just one port. It differs from the order-11 representative in small.txt, which has five ports.

## Prior work and scope

The local two-set note PN.pdf is cited for context. Its state definitions are repeated in Section 1. The table links/basis.txt is the same 346-row table used there. In the junction theorem the presence of a particular table row as a subrelation is itself a hypothesis. The table is not assumed to classify arbitrary links. The fixed tester uses no table. The unrestricted assertion would address only the block step in Theorem 8 of Joint extension at adjacent cubic vertices.

* [Joint extension at adjacent cubic vertices](https://github.com/averwyn/snark-coloring-notes/blob/v0.1.0/joint-extension/Joint.pdf)
* [A prescribed exit can fail in a bridgeless block](https://github.com/averwyn/snark-coloring-notes/blob/v0.1.0/prescribed-exits/Exit.pdf)
* [Botler and Lomenha, Locally irregular coloring of some cubic graphs](https://arxiv.org/abs/2612.37965)

The finite computations check the listed statements only. The counting, induction and other mathematical arguments remain open to external review. This AI-assisted research note has not been peer-reviewed.

Original verification software in .py and .cpp files is supplied under LICENSE-MIT, including adaptations from the cited project. All rights in the paper, proofs, supporting data and records are reserved. No publication or DOI registration is implied by this local archive.
