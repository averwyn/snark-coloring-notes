# Proof dependencies and audit scope

The [paper](UnifiedSelection.pdf) asks for a binary weighting that distinguishes adjacent sums. The [source](UnifiedSelection.tex) and all supporting files use the snark convention of [Botler and Lomenha, Conjecture 2](https://arxiv.org/pdf/2612.37965#page=15). No cyclic connectivity bound is imposed on a snark. The results here do not settle the conjecture.

## Main arguments

| Result | Dependencies | Check |
|---|---|---|
| §1, prescribed exceptions | Local equal-parity edge test from the earlier work | [Affine.py](Affine.py) has a direct linear solve and a second count by marking saturated ends. |
| Theorem 1, distance lower bound | The two ordinary words on one label and parity summation | [Select.py](Select.py) computes the distance on the first maximum cut of the family. |
| Theorem 2, simultaneous choices | Local four-row table and spanning-tree parity completion | [Select.py](Select.py) checks the reserved sets and solves the unit and ordinary column system. The refinement test also covers a disconnected remainder after fixing the used contacts. |
| Lemma 3 and Theorem 4, rank h−1 | Cut reversal, one terminal correction, incidence matrix of a forest | [Rank.py](Rank.py) tests the abstract column replacement step under Lemma 3. The proof is independent of finite enumeration. |
| Theorem 5, every maximum cut and all optimal triples | A Petersen expansion, three disjoint paths, a parity count per region and four local choices | [Optimal.py](Optimal.py) checks the finite seed data, the cell deletions and actual edge bits. The arbitrary-order argument is in §5. |

The two counts in Affine.py use different reductions. For the second one let F be the set of same-parity edges and W their endpoints. Each such edge has one saturated end, and any vertex incident with two such edges must be saturated. On every edge within W the saturated status alternates. Indeed both saturated is impossible, and on a crossing edge two nonsaturated endpoints in W would demand different bits. Thus each component of the graph induced on W has at most two choices of orientation. At a remaining vertex v the external bit from W is its own parity if the neighbor is nonsaturated and the opposite parity otherwise. Summing over each remaining component K leaves the equation that the number of edges to saturated ends equals the number of internal edges modulo two. The number of internal fillings there, once consistent, is two raised to the cycle rank. These equations and counts give the second check.

## Related proofs of existence

* [Connected.md](Connected.md) proves the one-exception result for connected H under the induced matching and minimum degree hypotheses. No assumption on bridges is needed. It uses its own local filling arguments.
* [Crossing.md](Crossing.md) uses the preceding proof. It treats a single crossing edge among terminals and gives a separate sufficient condition for several. The proof for one crossing includes the case of three islands. This is a longer supplementary argument. [Prism.py](Prism.py) only verifies the obstruction to dropping the crossing condition on general cubic graphs. It cannot certify the positive argument.
* [OneDefect.md](OneDefect.md) proves the odd-total, rank h−2 result when either part of the kernel partition is a singleton. The letter M in that note denotes the matrix P in the paper.
* [FourComponents.md](FourComponents.md) treats the remaining two-by-two case using internal pairs and a decomposition into two paths. [EvenShoreTwo.md](EvenShoreTwo.md) reduces the case with two components on the even-defect side and arbitrarily many on the odd side to that result. Both use OneDefect.md.
* [PairPoles.md](PairPoles.md) gives a separate construction for assemblies of four-terminal Petersen fragments, including an unbounded cyclically four-edge-connected family. It depends on local tables checked by [PairPoles.py](PairPoles.py). These are join constraints, independent of the rank hypotheses above.

## Separate computer-assisted reduction

[EdgePieces.md](EdgePieces.md) studies triangle-free two-terminal pieces made bipartite by deleting one edge. It uses the earlier two- and three-position [substitution proof](Substitution.md), the reduction in EdgePieces.md and both passes of [run.py](run.py) and [check.cpp](check.cpp). The proof distinguishes omitted demands from genuine failures. The two small examples are also enumerated directly. The [replay](EdgeReplay.txt) records the root and refinement counts. This supplement is independent of Theorems 1–5. The [additional checker](ReviewEdge.py) reads the successful search plans and independently reconstructs their required children, using the same root generator. See [EdgeAudit.txt](EdgeAudit.txt). The supplement's possible reductions of a smallest counterexample do not address graphs without the indicated cut.

The scripts test finite tables, certificates and implementations. They are not formal proof checking of the handwritten lemmas. In particular no computation in this package exhausts all triangle-free snarks.
