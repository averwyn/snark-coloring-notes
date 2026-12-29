# Terminal, contact and interior exceptions in cubic graphs

[English working paper](UnifiedSelection.pdf) · [中文进展](进展.md) · [Proof dependencies](Proof-map.md) · [LaTeX source](UnifiedSelection.tex)

This package contains partial results on the binary weighting formulation of [Conjecture 2](https://arxiv.org/pdf/2612.37965#page=15). Theorem 2 has a local separation and connectivity hypothesis. Theorem 4 is a maximum-cut theorem under rank and graph hypotheses. Theorem 5 is an exact result for the displayed family.

## Reproduce the checks

Use Python 3.10 or later, without optimization. No Python packages are needed. Extract the archive and enter the directory containing this file.

```console
python -B verify.py
python -B verify.py --with-poles
```

The first command verifies [the manifest](SHA256SUMS) and runs the Python checks. The second also compiles the separate two-terminal reduction with a C++20 compiler, default g++. Set CXX to a compatible executable if needed. Compilation takes place in a temporary subdirectory of the extracted directory. For the C++ supplement alone run `python -B run.py`. For a separate traversal of the successful plans run `python -B ReviewEdge.py`. It compiles an instrumented temporary copy and independently reconstructs the required child states in Python. See [EdgeAudit.txt](EdgeAudit.txt). Use `--hashes-only` on verify.py to skip computation, or `--tests-only` for a modified copy without the manifest check.

* [Reproduction.txt](Reproduction.txt) records the Python results without the first manifest line.
* [EdgeReplay.txt](EdgeReplay.txt) records the optional two-pass computation.
* Rank.py enumerates four abstract labels with two through five component indices. All loops are represented by a zero vector. The switch condition and the full rank assumption are tested before searching for a replacement. No realizability or count of nonisomorphic graphs is inferred.
* Select.py first checks an order-28 example where removing the chosen contacts disconnects the remainder. It also checks the distance and joint selection statements for m = 1, 2, 3, 5, 12. Its Cut class takes an ordered side list and a list of distinct edges, each with its smaller endpoint first. The joint method takes a dictionary mapping each active terminal to its selected contact and a list of interior centers. It validates the reservations, solves the component equations, and reconstructs a weighting for the selected exception set. An inconclusive result leaves open other choices. The distance method is exponential in rank.
* Optimal.py checks local facts for all m and runs direct tests for m = 1, 2, 3, 4, 6 on each of the five maximum cuts up to complementation. It implements the literal construction and also solves the full affine system for the same exceptional vertices. The two solutions may use different edge bits. All sums and all edges are checked for each. A second count uses the marking rule in the proof map.
* Prism.py exhausts all 1,024 cuts and 32,768 edge words of the pentagonal prism. PairPoles.py tests its local tables and all two- and three-fragment labelled assemblies without self-joins. It also constructs doubled cycles up to 1,000 fragments.

## Generate a witness of Theorem 5

```console
python -B Optimal.py 3 0 2 2
```

The arguments in order are m, the seed-cut index from 0 through 4 in the order of the paper, the terminal count t and the contact count a. They must satisfy 0 ≤ a ≤ t and t+a ≤ 2m. The interior count is 2m−t−a. The example prints [Ring160.txt](Ring160.txt). The first line gives the side bits in vertex order starting at zero. Each subsequent data row gives two endpoints and their edge bit. To use the complementary maximum cut, complement the side bits and every edge bit.

## Rights

See [LICENSE.md](LICENSE.md) for the distinction between the verification sources and the research materials, [LICENSE-MIT](LICENSE-MIT) for the source license and [CITATION.cff](CITATION.cff) for software citation information.
