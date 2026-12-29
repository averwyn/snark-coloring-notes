# One exceptional edge after deleting an exit

Read OddEdge.pdf for the statements, definitions and proofs. OddEdge.tex is standalone. Progress-zh.md summarizes the results in Chinese. Proof-map.md lists dependencies and verification evidence. This working paper establishes three sufficient conditions in Theorem 1. The unrestricted one-edge case and the triangle-free snark conjecture remain open here.

## Reproduction

After extracting the archive run either command in the extracted directory.

~~~sh
python -B verify.py
python -B verify.py --full --workers 6
~~~

Use Python 3.10 or newer with assertions enabled. The direct checks need only the standard library. The full run also needs a GNU C++20 compiler with unsigned 128-bit integers and threads. It uses g++ by default. To change the compiler, set CXX to its executable path. The worker count can be 1 to 32. No graph database, solver, internet connection or prior manuscript archive is needed for these checks.

The driver checks SHA256SUMS, executes each test in a separate process, and compares its output with the included records. Full mode compiles Both.cpp in a temporary directory and runs the range 2 through 10. Search counters describe calls and include overlapping cases. The aggregate record is verified.txt. The 12 Python checks and the bounded enumeration supplement proofs that require mathematical review.

The Markdown fragments use local notation. The paper is the reference version. In the notes Double.tex denotes the predecessor on bipartite deletion. Its incidence argument, two-row argument and boundary moment method are included in Sections 2, 9 and 3, respectively. References to ThreeContacts.md and TwoDoubles.md refer to those arguments. The optional signed extension is separate from terminal agreement in Theorem 1.

## Rights and status

The original Python and C++ verification sources are distributed under LICENSE-MIT. All rights in the manuscript, notes, examples as data and computational records are reserved. This is a local, AI-assisted research draft. The manuscript and supplemental arguments have not undergone external peer review.
