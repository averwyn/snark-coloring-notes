# Locally irregular colorings of triangle-free snarks

[![Verify research artifacts](https://github.com/averwyn/snark-coloring-notes/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/averwyn/snark-coloring-notes/actions/workflows/verify.yml)

[中文导读](README.zh-CN.md) · [Papers](#reading-guide) · [Proof dependencies](docs/proof-map.md) · [Reproduction](REPRODUCTION.md) · [v0.3.0 downloads](https://github.com/averwyn/snark-coloring-notes/releases/tag/v0.3.0) · [Changes](CHANGELOG.md) · [Citation](#citation-and-reuse)

**The working papers give a computer-assisted proof for every triangle-free snark of bipartite index at most six.** The [new argument at six](through-six/ThroughSix.pdf) and the [earlier proof through five](index-bounds/ThroughFive/ThroughFive.pdf) allow arbitrary graph order, four-cycles and two-edge cuts. The unrestricted case of [Botler and Lomenha’s Conjecture 2](https://arxiv.org/pdf/2612.37965#page=15) remains open here. These AI-assisted manuscripts have not undergone external peer review.

[Download the combined verification archive](https://github.com/averwyn/snark-coloring-notes/releases/download/v0.3.0/Snark-Checkpoint.zip) · [Six new papers and individual packages](#additions-in-v030) · [Three-page overview in Chinese](docs/Progress-zh-CN.pdf)

A snark here is a finite, simple, connected, bridgeless cubic graph with no proper three-edge-coloring. We additionally exclude triangles. The bipartite index is the fewest edges one must delete to make a graph bipartite. Give each edge a bit. The goal is for adjacent vertices to have different sums of their three incident bits. In a cubic graph this is equivalent to a locally irregular edge coloring with two colors.

## What was checked at index six

A maximum cut misses six edges. The two sides contain either six and zero or three and three of them. Section 3 of [ThroughSix](through-six/ThroughSix.pdf) reduces both cases to 1,024,868 boundary layouts. Allowing all relevant parity choices gives 19,493,767 initial states. One state can stand for graphs of unbounded order. Sections 5 and 6 explain why the cases checked cover every possible failure of an extension.

| Implementation | Status | Evidence |
|---|---|---|
| First | All 19,493,767 states closed. The four passes left 2,354, 73, 2 and 0 states open. | [Proof map](through-six/Proof-map.md) · [Run log](through-six/Reproduction.txt) |
| Second | Paused after 14,634,069 distinct states closed (75.07%). The remaining 4,859,698 include 950 awaiting another attempt. | [Status](through-six/SecondStatus.txt) · [206 batches](through-six/Recorded/Checkpoint.tsv) · [Retry list](through-six/Recorded/Pending.tsv) |

The proof uses the first run. The second implementation shares candidate generation and checks acceptance separately. The automated checks audit the saved records. [Full reproduction](REPRODUCTION.md#index-six) reruns the derivations.

## Results without an index bound

[MixedLeaves, Theorem 1](mixed-leaves/MixedLeaves.pdf) starts with a cut whose uncut edges form an induced matching. Delete their endpoints, called terminals, and suppose the remainder is nonempty and connected. A **cut contact** is a degree-two vertex of the remainder lying on no cycle there. At most three vertices need to differ in sum parity from their cut side if either of the following holds.

- At most one terminal has two cut contacts as neighbors.
- There are at most seven cut contacts in total.

Both sides may contain arbitrarily many uncut edges. The [70-vertex example](mixed-leaves/Example70.txt) has index 12 and requires three exceptions at its unique maximum cut up to reversal. [Theorem 2](mixed-leaves/MixedLeaves.pdf#page=10) proves sharpness for an infinite family. The [one-sided result](three-changes/ThreeChanges.pdf) needs no restriction on cut contacts when the uncut matching lies on one side and the remainder is nonempty and connected.

Other approaches address [several remainder components](five-and-six/FiveAndSix.pdf) and [joint changes at three types of vertices](unified-selection/UnifiedSelection.pdf). Under the port hypotheses of [AfterExit, Theorem 3](after-exit/AfterExit.pdf), a block can offer P or N if deleting the exit and at most one more edge makes it bipartite. Different states may use different weightings. The [index-three paper](https://github.com/averwyn/snarks-bipartite-index-three/releases/tag/v1.0.0) and [Petersen study](https://github.com/averwyn/petersen-locally-irregular-coloring) are maintained separately.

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
python -B mixed-leaves/Verify.py
python -B through-six/Audit.py --engine first
python -B through-six/Partial.py
python -B unified-selection/verify.py
python -B unified-selection/Optimal.py 3 0 2 2
```

Run these commands from the repository root. The last one prints the 160-vertex example with two exceptions of each type. For the combined archive, enter the extracted Snark-Checkpoint directory and run `python -B VerifyArchive.py`. See the [reproduction instructions](REPRODUCTION.md) for the full index calculations and supplementary C++ checks.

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

### Additions in v0.3.0

| Paper | Contribution | Verification |
|---|---|---|
| [Locally irregular edge colorings at bipartite index six](through-six/ThroughSix.pdf) | Complete first computation at index six, with no order bound | [Guide](through-six/README.md) |
| [Three parity changes across both sides of a cut](mixed-leaves/MixedLeaves.pdf) | A sufficient condition for induced matchings on both sides and a sharp family of order 70 + 36(k + l) | [Guide](mixed-leaves/README.md) |
| [Three parity changes suffice for a matching on one side with connected remainder](three-changes/ThreeChanges.pdf) | Sharp control of the number and location of changes for one-sided matchings | [Guide](three-changes/README.md) |
| [When one parity exception suffices in cubic graphs](five-and-six/FiveAndSix.pdf) | Under the component and discrepancy hypotheses, one exception through five components and existence through six, allowing a change of cut | [Guide](five-and-six/README.md) |
| [Binary edge weights on bipartite pieces with two or three positions](small-ports/SmallPorts.pdf) | Hidden pieces in a smallest counterexample at fixed index have order at most eight and nine respectively | [Guide](small-ports/README.md) |
| [Four boundary edges in a smallest counterexample](four-ports/FourPorts.pdf) | Order at most ten for a hidden piece with a bridge. A larger bridgeless piece reduces to a core by removing at most eight vertices. The core size is still unrestricted. | [Guide](four-ports/README.md) |

A hidden piece is connected and induced, with all internal and outgoing edges crossing the chosen maximum cut. The [two- and three-position reductions](small-ports/Proof-map.md) are used at index six. The four-position result is separate.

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

[Version 0.2.0](https://github.com/averwyn/snark-coloring-notes/releases/tag/v0.2.0) adds 13 papers in 11 verification packages. The archive Snark-progress.zip contains the three index-bounds papers and the OneSide notes.

[Version 0.3.0](https://github.com/averwyn/snark-coloring-notes/releases/tag/v0.3.0) adds six working papers and six verification packages. The combined archive also includes the previously published ThroughFive and UnifiedSelection packages. The [release manifest](https://github.com/averwyn/snark-coloring-notes/releases/download/v0.3.0/SHA256SUMS.txt) lists the 14 downloads. Run `python -B check_files.py` after cloning to verify 1,165 file entries across 25 manifests. The proof checks are separate and documented in each guide.

OpenAI Codex was used to develop the arguments, prepare the manuscripts and verification programs, run the computations and review the results in separate sessions. External mathematical review is welcome.

## Citation and reuse

For the verification collection, see [CITATION.cff](CITATION.cff). For a mathematical statement, give the paper title, result number and release or exact commit containing it. One citation for the earlier release is

> *A prescribed exit can fail in a bridgeless block*, Theorem 2, in *Locally irregular colorings of triangle-free snarks*, v0.1.0, [archived manuscript](https://github.com/averwyn/snark-coloring-notes/blob/v0.1.0/prescribed-exits/Exit.pdf).

Original verification code in Python and C++ is available under the [MIT License](LICENSE-MIT). Manuscripts, standalone documentation, data and certificates remain outside that grant. See [license scope](LICENSE), including identical copies in the release archives.

To report a gap or contribute a counterexample, [open an issue](https://github.com/averwyn/snark-coloring-notes/issues) with the theorem number and relevant argument or edge list.
