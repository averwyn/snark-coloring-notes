# Short paths in locally irregular edge-colorings

## Result

The four-vertex strengthening fails for triangle-free snarks in the sense of Botler and Lomenha, including two-edge cuts. Three infinite families have optimum five. For any positive integer h, the girth-five family can require exactly h paths of order five under the five-vertex bound. These examples have valid two-colorings. They leave [Conjecture 2](https://arxiv.org/pdf/2612.37965#page=15) undecided.

Read ShortPaths.pdf, especially Sections 2–5. This archive checks Theorem 1. The separate FiveVertex.zip contains the computer-assisted proof for the larger positive classes in Section 6. Neither archive requires files from the other. All vertex numbers start at 0. The paper is a working draft and has not been peer reviewed.

## Reproduction

Use Python 3.10 or newer. Run in this directory. There is no need to install a SAT solver. The local calculation takes only Python's standard library.

```text
python -B shortcheck.py
python -B run.py --local
python -B run.py
```

The three commands are alternatives, in increasing order of scope. The first recomputes the two tables for the shortest example presented. The second runs both local algorithms, tests the explicit upper bounds and reconstructs all six CNFs. The last additionally compiles rup.cpp using g++ with C++20 and checks all six stored proofs. CXX can specify another compatible compiler executable. The executables are temporary. The last command also requires rejection of an invalid proof consisting only of the empty clause. The file verified.txt records one full run with local paths and blank lines removed.

## Data and constructions

* G56.txt, G80.txt and G202.txt give the order on the first line, then one undirected edge per line in lexicographic order. An edge is recorded with its smaller endpoint first. The corresponding .bits files give one bit per edge in this order. All three are valid five-vertex witnesses.
* build.py constructs the full graphs. blocks.py decodes the small pieces, tests the graph properties, computes the local tables and checks complete labelings. tables.py states the properties used in the proof. The records in tables.txt are normalized to first half-edge bit 0. A hyphen means the terminals belong to the same mixed path. A slash denotes all other cases.
* shortcheck.py is independent of those modules. Its edge lists are in hexadecimal, with vertices 10 through 13 denoted by a through d. It builds the 28-vertex piece by combining the 12-vertex piece with the remaining ten and six vertices separately. The local tests for the other families are in tables.py.
* witness.py checks periodic words, including sizes not used for the stored proofs. It also checks both independent sets related by exchanging 16 and 14 in Section 3. The uniform arguments in Section 5 establish the infinite claims. Finite test cases alone would not do so.

Generate a graph with build.py and the matching edge word with witness.py, using the same arguments. The examples produce orders 56, 80, 202 and 414 respectively.

```text
python build.py short 1
python witness.py short 1
python build.py square 0
python build.py girth5 1
python build.py many 1 2
python witness.py many 1 2
```

The parameter short r takes r at least 1. The parameter square j takes j at least 0. The parameter girth5 k is the h=1 case of many k1 ... kh with all inputs positive. The construction does not imply minimality of order 56. All the families use two-edge cuts.

## Whole-graph cross-check

certificates.py rebuilds each DIMACS file and compares every clause. For proper three-edge-coloring, each edge has three Boolean variables for the three color choices. Each edge takes exactly one and adjacent edges cannot agree. For the path bound, variables 1 through m are edge bits, the next 4n are sum indicators, and the last n indicate saturation. Each local word forces its correct sum and saturation. A true sum indicator cannot simultaneously hold at both ends of an edge. Requiring at least one saturated vertex in each closed neighborhood, short cycle and five-vertex path enforces the mixed graph restriction. The path search can stop at a shorter cycle, since all supersets of an already forbidden vertex set are redundant.

rup.cpp takes a DIMACS file with one clause per line and a textual proof. Each added clause is tested by unit propagation after assuming all its literals false. Deletion lines can be ignored because earlier verified consequences remain valid. Acceptance requires an empty clause. The displayed counts refer to checked additions through that clause. The proofs can also be checked with other compatible RUP checkers.

Only for regenerating the solver traces, on a separate working copy, use `python certificates.py --produce` with python-sat and its Glucose4 backend installed. This overwrites the input graphs, CNFs and traces. Generated proofs may differ with solver version. The checking route above is independent of Glucose4.

SHA256SUMS lists the archive contents other than the manifest itself. All programs operate on local files.
