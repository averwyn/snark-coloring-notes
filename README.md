# Locally irregular colorings of triangle-free snarks

[![Verify research artifacts](https://github.com/averwyn/snark-coloring-notes/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/averwyn/snark-coloring-notes/actions/workflows/verify.yml)

[Proof dependencies](docs/proof-map.md) · [Reproduction](REPRODUCTION.md) · [Open problems](docs/proof-map.md#open-in-this-collection) · [Citation](#citation-and-reuse) · [Changes](CHANGELOG.md)

[中文导读](README.zh-CN.md) · [Latest paper](prescribed-exits/Exit.pdf) · [60-vertex graph](prescribed-exits/obstruction/G60.txt) · [Verification guide](prescribed-exits/README.md) · [Download v0.1.0](https://github.com/averwyn/snark-coloring-notes/releases/tag/v0.1.0)

**A prescribed exit can fail in a bridgeless block.** The question on [page 14 of the preceding note](joint-extension/Joint.pdf#page=14) asks whether three separate boundary conditions always extend. A 60-vertex block and an infinite family of larger blocks rule out one of the three. The closed graphs all admit locally irregular two-edge-colorings. [Botler and Lomenha's Conjecture 2](https://arxiv.org/pdf/2612.37965#page=15) remains unresolved in this work.

These are AI-assisted working papers and computational supplements. They have not undergone external peer review. The earlier [paper on bipartite index three](https://github.com/averwyn/snarks-bipartite-index-three/releases/tag/v1.0.0) is maintained separately.

## Results and limits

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

For a separate check of the unsatisfiability certificate and the cutwidth argument, run `python -B prescribed-exits/verify.py --cert`. For all finite checks in the latest note use `--full`. These modes also require a GNU-compatible C++20 compiler. See the [recorded output](prescribed-exits/verified.txt) and [verification instructions](prescribed-exits/README.md) for the distinction between computations and general proofs.

## Reading guide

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

The [release](https://github.com/averwyn/snark-coloring-notes/releases/tag/v0.1.0) contains the eight PDFs, seven original verification archives, the example edge list and a SHA-256 manifest. Each directory above preserves the corresponding archive contents, including any earlier notes bundled with it. Statements in older drafts describe the results available when those drafts were prepared.

Run `python -B check_files.py` to check the seven file manifests after cloning. This checks file integrity. The proof checks are separate and documented in each guide.

OpenAI Codex was used to develop the arguments, prepare the manuscripts and verification programs, run the computations and review the results in separate sessions. External mathematical review is welcome.

## Citation and reuse

For the verification collection, see [CITATION.cff](CITATION.cff). For a mathematical statement, give the paper title, result number and [release](https://github.com/averwyn/snark-coloring-notes/releases/tag/v0.1.0) or exact commit. For example,

> *A prescribed exit can fail in a bridgeless block*, Theorem 2, in *Locally irregular colorings of triangle-free snarks*, v0.1.0, [archived manuscript](https://github.com/averwyn/snark-coloring-notes/blob/v0.1.0/prescribed-exits/Exit.pdf).

Original verification code in Python and C++ is available under the [MIT License](LICENSE-MIT). Manuscripts, standalone documentation, data and certificates remain outside that grant. See [license scope](LICENSE), including for copies in v0.1.0.

To report a gap or contribute a counterexample, [open an issue](https://github.com/averwyn/snark-coloring-notes/issues) with the theorem number and relevant argument or edge list.
