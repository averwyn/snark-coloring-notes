# Three parity changes suffice for a matching on one side with connected remainder

[Working paper](ThreeChanges.pdf) · [LaTeX](ThreeChanges.tex) · [Proof dependencies](Proof-map.md) · [中文说明](Progress.md)

Fix a cut of a simple connected triangle-free cubic graph. Suppose all uncut edges form a matching in one side and deleting their ends leaves a nonempty connected graph. Theorem 1 constructs binary edge weights distinguishing adjacent sums. At most three vertices have sum parity different from their cut side. No bound on the index or the order is used. Theorem 2 gives triangle-free snarks requiring three exceptions for every maximum cut. Both arguments are mathematical proofs independent of the software. The general conjecture remains open in this work.

## Reproduction

From the extracted directory, run the following with Python 3.10 or later, without optimization. Only the standard library is needed.

```sh
python -S -B Hashes.py
python -S -B Verify.py
python -S -B Family.py 0
python -S -B Family.py 4 --piece 2 --output example250.txt
```

[Hashes.py](Hashes.py) checks the files listed in [SHA256SUMS](SHA256SUMS). [Verify.py](Verify.py) reads both tables directly from the manuscript, enumerates all assignments of a two-attachment piece up to complementation and tests five nonisomorphic orders. The expected output is in [Reproduction.txt](Reproduction.txt). It verifies the prescribed cut, connectivity, absence of triangles and bridges, the induced matching, the remaining tree and direct weight certificates. It checks the auxiliary graphs for the first three parameters by proper edge-coloring search.

For each possible single exceptional vertex the script solves an exact binary linear system. Each vertex imposes a sum parity. On every edge with equal target parities, the shared bit equals this parity. The other two bits at each end agree, with opposite choices at the ends. These equations force unequal sums, and every valid weighting with these parities satisfies the equations. Elimination uses exact integer bit operations.

[Family.py](Family.py) constructs a representative for each nonnegative parameter. [Example106.txt](Example106.txt) starts with the vertex count, edge count, parameter and chosen exceptional piece. The second line gives the cut bits in vertex order starting at zero. Each subsequent line gives the endpoints of one undirected edge and its weight.

## Additional cross-check

With the optional `python-sat` package and its CaDiCaL 1.9.5 backend, run

```sh
python -B CheckSAT.py
```

[CheckSAT.py](CheckSAT.py) reads only the graph and cut in Example106.txt, ignoring the supplied weights. It encodes integer comparisons on four bits per edge after cancelling the common bit. It checks both budgets and solves the proper three-edge-coloring problem on the full graph. See [SatLog.txt](SatLog.txt) for versions and results. Neither SAT nor the linear-system tests certify the infinite family by themselves.

The paper builds with pdfLaTeX or Tectonic. The supplied PDF was compiled with Tectonic. Run the checks on the extracted files before rebuilding. A local rebuild may change the PDF hash.

## Status and rights

Working paper, pending external review. OpenAI Codex assisted with the arguments, computation and manuscript. [CITATION.cff](CITATION.cff) covers the original verification software. See [LICENSE.md](LICENSE.md) for rights in the paper and accompanying files.

