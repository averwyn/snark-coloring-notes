# Locally irregular colorings of triangle-free snarks

[![Verify research artifacts](https://github.com/averwyn/snark-coloring-notes/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/averwyn/snark-coloring-notes/actions/workflows/verify.yml)

[中文导读](README.zh-CN.md) · [Papers](#reading-guide) · [Proof dependencies](docs/proof-map.md) · [Reproduction](REPRODUCTION.md) · [Downloads](https://github.com/averwyn/snark-coloring-notes/releases/tag/v0.2.0) · [Changes](CHANGELOG.md) · [Citation](#citation-and-reuse)

**The working papers give a computer-assisted proof through bipartite index five.** The [index-five manuscript, Theorem 1](index-bounds/ThroughFive/ThroughFive.pdf) allows arbitrary graph order, four-cycles and two-edge cuts. [Botler and Lomenha’s Conjecture 2](https://arxiv.org/pdf/2612.37965#page=15) remains open in this collection at unrestricted index.

A snark here is a finite, simple, connected, bridgeless cubic graph with no proper three-edge-coloring. We additionally exclude triangles. The bipartite index is the minimum number of edges whose removal makes a graph bipartite. To find a locally irregular coloring with two colors, give each edge a bit and make the three incident bits sum to different integers at adjacent vertices.

## Three starting points

| Question | Result | Evidence |
|---|---|---|
| How far does the index argument go? | Through index 5 without the small-cut assumption of the earlier note. The recursive check covers 197,299 of 197,300 initial states. Section 8 handles the remaining state by a graph argument. | [Proof map](index-bounds/ThroughFive/Proof-map.md) · [Run log](index-bounds/ThroughFive/Reproduction.txt) |
| Can a block offer one of the two boundary sets P or N? | Yes under the block hypotheses when deleting the exit and at most one further edge makes the block bipartite. Different boundary states may use different witnesses. | [AfterExit, Theorem 3](after-exit/AfterExit.pdf) · [Cases](after-exit/Proof-map.md) |
| Which vertices can change parity together? | [UnifiedSelection, Theorem 2](unified-selection/UnifiedSelection.pdf) combines terminal, contact and interior changes. Its refinement allows disconnection when the new equations have enough independent columns. Theorem 5 gives every optimal count triple on an infinite family. | [Selection code](unified-selection/Select.py) · [160-vertex weighting](unified-selection/Ring160.txt) · [Checks](unified-selection/Reproduction.txt) |

These AI-assisted manuscripts have not undergone external peer review. The [index-three paper](https://github.com/averwyn/snarks-bipartite-index-three/releases/tag/v1.0.0) and [Petersen study](https://github.com/averwyn/petersen-locally-irregular-coloring) are maintained separately.

## What the parity results measure

Fix a maximum cut and write 0 and 1 on its sides. A vertex is exceptional if its incident sum has the opposite parity from its side. The endpoints of uncut edges are terminals. A remaining vertex with a terminal neighbor is a contact. The other vertices are interior. The following families are different. Each row holds for **every** maximum cut of its own family.

| Order | Sharp statement | Paper |
|---|---|---|
| $8k+14$, even $k\ge2$ | Exactly $k$ exceptions are necessary at optimum. All can be terminals. | [ParityDistance](index-bounds/ParityDistance/ParityDistance.pdf) |
| $144m+50$ | At least $m$ exceptions outside the terminals, even if terminal changes are free. This is attainable. | [BeyondEndpoints](beyond-endpoints/BeyondEndpoints.pdf) |
| $240m+50$ | At least $13m$ terminals and $m$ contacts must change. Both minima can be attained together. | [InteriorExceptions](interior-exceptions/InteriorExceptions.pdf) |
| $42m+34$ | Exactly $2m$ exceptions at optimum. The nonnegative counts of terminals, contacts and interior vertices satisfy $t+a+i=2m$ and $a\le t$. Every such triple occurs. | [UnifiedSelection](unified-selection/UnifiedSelection.pdf) |

Here $m\ge1$. All these graphs have valid colorings. The lower bounds concern how to find one from a chosen cut. For the last family, the program reconstructs the local assignments and also solves the parity equations independently. It checks 515 combinations of size, cut and optimal triple at orders 76, 118, 160, 202 and 286.

```sh
python -B check_files.py
python -B unified-selection/verify.py
python -B unified-selection/Optimal.py 3 0 2 2
```

The last command prints the 160-vertex example with two exceptions of each type. See [reproduction instructions](REPRODUCTION.md) for the full index calculation and the supplementary C++ checks.

## Earlier results and limits

The [prescribed-exit paper](prescribed-exits/Exit.pdf) shows why three individual trials do not suffice. A 60-vertex block and an infinite family rule out one trial. The corresponding closed graphs admit locally irregular two-edge-colorings.

| Question | Result in these manuscripts | Where to start |
|---|---|---|
| Which independent sets can occur? | A necessary and sufficient criterion | [Independent, Proposition 1](independent-sets/independent/Independent.pdf) |
| Can mixed paths always be limited to four vertices? | Some triangle-free snarks require five | [ShortPaths, Theorem 1](short-paths/ShortPaths.pdf) |
| Do all three prescribed trials succeed? | Yes through order 18. Trial 7 fails at every order 60 + 28m for some block | [Exit, Corollary 12 and Theorem 2](prescribed-exits/Exit.pdf) |
| Does a universal five-vertex bound hold? | Open here, with sufficient conditions for several families | [Proof map](docs/proof-map.md) |

## Check the counterexample

Use Python 3.10 or later, with assertions enabled. From the repository root run

```sh
python -B prescribed-exits/obstruction/check.py
python -B prescribed-exits/obstruction/series.py
```

The graph is simple, connected, bridgeless and triangle-free. Give vertex 0 the input set P. The prescribed state is **outside** vertex 59, across a new edge. Each trial is allowed its own assignment.

| Exterior state | Compatible states at vertex 59 | Attainable among them |
|---|---|---|
| 0 | 1 through 10 | 1–4 and 6–10 |
| 3 | 0, 9, 10 | 9, 10 |
| 7 | 0, 5 | none |

The edge list has 89 internal edges. Adding the edge between 0 and 59 gives a triangle-free snark with mixed paths of order at most four. Repeating a pair of internal pieces gives counterexamples to the boundary assertion at every order of the form 60 + 28m for nonnegative integers m. The paper also proves that every eligible block on at most 18 vertices passes all three trials. Minimality of the 60-vertex graph is open.

For a separate check of the unsatisfiability certificate and the cutwidth argument, run `python -B prescribed-exits/verify.py --cert`. For all finite checks in the prescribed-exit note use `--full`. These modes also require a GNU-compatible C++20 compiler. See the [recorded output](prescribed-exits/verified.txt) and [verification instructions](prescribed-exits/README.md) for the distinction between computations and general proofs.

## Reading guide

### Additions in v0.2.0

| Paper | Contribution | Verification |
|---|---|---|
| [Terminal, contact and interior exceptions in cubic graphs](unified-selection/UnifiedSelection.pdf) | Joint changes, full rank, exact optimal triples and the one-rank loss supplements | [Guide](unified-selection/README.md) |
| [Selecting parity exceptions in subcubic bipartite graphs](interior-exceptions/InteriorExceptions.pdf) | Local exceptions and lower bounds by vertex type | [Guide](interior-exceptions/README.md) |
| [Parity changes away from uncut edges in triangle-free snarks](beyond-endpoints/BeyondEndpoints.pdf) | Why changing only terminals can fail | [Guide](beyond-endpoints/README.md) |
| [Locally irregular two-colorings through bipartite index five](index-bounds/ThroughFive/ThroughFive.pdf) | Reductions, enumeration and the paired-star proof | [Guide](index-bounds/ThroughFive/README.md) |
| [Distance from maximum cuts in triangle-free snarks](index-bounds/ParityDistance/ParityDistance.pdf) | An exact distance formula | [Guide](index-bounds/ParityDistance/README.md) |
| [A flow criterion for locally irregular two-colorings of cubic graphs](index-bounds/FlowCriterion/FlowCriterion.pdf) | A sufficient max-flow test for a prescribed independent set, applied at unbounded index | [Guide](index-bounds/FlowCriterion/README.md) |
| [Two boundary sets after deleting an exit](after-exit/AfterExit.pdf) | The combined result for deletion of at most one further edge | [Guide](after-exit/README.md) |
| [A terminal alternative with one exceptional edge](fixed-contacts/Fixed.pdf) | Contacts with fixed relative colors | [Guide](fixed-contacts/README.md) |
| [Repeated contacts at small edge cuts](repeated-contacts/Repeated.pdf) | Repetition after separation | [Guide](repeated-contacts/README.md) |
| [One exceptional edge after deleting an exit](one-odd-edge/OddEdge.pdf) | Extension to a nonbipartite remainder | [Guide](one-odd-edge/README.md) |
| [Simultaneous saturation after deleting an exit](double-saturation/Double.pdf) | Joint constraints at the two neighbors | [Guide](double-saturation/README.md) |
| [Capacity at an unsaturable exit](exit-capacities/ExitCapacity.pdf) | Capacity bounds in the absence of saturation | [Guide](exit-capacities/README.md) |
| [What must a block transmit in a locally irregular coloring?](exit-states/PN.pdf) | The alternative boundary sets P and N | [Guide](exit-states/README.md) |

[OneSide](index-bounds/OneSide/README.md) contains additional component arguments. The [two-terminal reduction](unified-selection/EdgePieces.md) and [Petersen fragment construction](unified-selection/PairPoles.md) are independent of the optimal-triple theorem.

### Original collection in v0.1.0

In a cubic graph with binary edge labels, a vertex is mixed if it sees both bits. Requiring the mixed vertices to induce short paths strengthens the original coloring problem. The notes investigate this stronger condition and when local choices can be joined.

| Paper | Question addressed | Code and certificates |
|---|---|---|
| [A prescribed exit can fail in a bridgeless block](prescribed-exits/Exit.pdf) | The obstruction, two alternative sets of boundary states and extensions for several classes of arbitrary order | [Guide](prescribed-exits/README.md) |
| [Joint extension at adjacent cubic vertices](joint-extension/Joint.pdf) | How neighboring branch vertices interact when some edges are replaced | [Guide](joint-extension/README.md) |
| [Mixed edge substitutions and locally irregular colorings of cubic graphs](mixed-edges/Mixed.pdf) | Keeping some edges direct and replacing others with two-terminal graphs | [Guide](mixed-edges/README.md) |
| [Local capacities and five-vertex paths in cubic graphs](capacities/Five.pdf) | Encoding the path bound by local constraints | [Guide](capacities/README.md) |
| [How short can the mixed paths of a snark be?](short-paths/ShortPaths.pdf) | Counterexamples to the four-vertex bound and classes admitting the five-vertex bound | [Lower bounds](short-paths/README.md) · [Upper bounds](five-vertex-families/README.md) |
| [Independent sets and locally irregular edge-colorings of cubic graphs](independent-sets/independent/Independent.pdf) | Which independent sets can be the saturated vertices of a coloring | [Guide](independent-sets/README.md) |
| [Locally irregular two-colorings at bipartite index five under a small-cut condition](independent-sets/index-five/IndexFive.pdf) | A conditional result at bipartite index five | [Guide](independent-sets/README.md) |
| [Small cuts in a width-six order and locally irregular binary labels](independent-sets/cutwidth/Width.pdf) | A sufficient condition using small cuts in a vertex order | [Guide](independent-sets/README.md) |

## Files and provenance

The [original release](https://github.com/averwyn/snark-coloring-notes/releases/tag/v0.1.0) contains the eight PDFs, seven original verification archives, the example edge list and a SHA-256 manifest. Each directory above preserves the corresponding archive contents, including any earlier notes bundled with it. Statements in older drafts describe the results available when those drafts were prepared.

[Version 0.2.0](https://github.com/averwyn/snark-coloring-notes/releases/tag/v0.2.0) adds 13 papers in 11 verification packages. The archive Snark-progress.zip contains the three index-bounds papers and the OneSide notes. Run `python -B check_files.py` to check all 18 top-level manifests after cloning. This checks file integrity. The proof checks are separate and documented in each guide.

OpenAI Codex was used to develop the arguments, prepare the manuscripts and verification programs, run the computations and review the results in separate sessions. External mathematical review is welcome.

## Citation and reuse

For the verification collection, see [CITATION.cff](CITATION.cff). For a mathematical statement, give the paper title, result number and release or exact commit containing it. One citation for the earlier release is

> *A prescribed exit can fail in a bridgeless block*, Theorem 2, in *Locally irregular colorings of triangle-free snarks*, v0.1.0, [archived manuscript](https://github.com/averwyn/snark-coloring-notes/blob/v0.1.0/prescribed-exits/Exit.pdf).

Original verification code in Python and C++ is available under the [MIT License](LICENSE-MIT). Manuscripts, standalone documentation, data and certificates remain outside that grant. See [license scope](LICENSE), including identical copies in both releases.

To report a gap or contribute a counterexample, [open an issue](https://github.com/averwyn/snark-coloring-notes/issues) with the theorem number and relevant argument or edge list.
