# When one parity exception suffices in cubic graphs

[English working paper](FiveAndSix.pdf) · [中文进展](Progress.md) · [Proof dependencies](Proof-map.md) · [LaTeX source](FiveAndSix.tex)

**The result.** Consider a fixed maximum cut of a connected simple bridgeless cubic graph. Assume the uncut edges form an induced matching, and deleting their endpoints leaves bridgeless components of minimum degree at least two. An exception is a vertex where the parity of its incident edge sum differs from its cut side. All ranks below are over the two-element field.

When ordinary choices can concentrate their parity discrepancy in one component, one exception suffices for at most five components. For at most six components a distinguishing weighting always exists under the same conditions. The latter argument may change the maximum cut. Neither conclusion requires an order bound on the graph.

A family of triangle-free snarks of order 120 + 8k shows the single-exception threshold is sharp for the specified cut. The minimum is three at that cut and one after switching. The paper proves both claims for all nonnegative k. The graphs admit the desired locally irregular two-edge-coloring.

This is a partial result on [Botler and Lomenha, Conjecture 2](https://arxiv.org/pdf/2612.37965#page=15). It does not establish the existence of a suitable cut and unit discrepancy for every triangle-free snark. This AI-assisted working paper has not undergone external peer review.

## Reproduction

Use Python 3.10 or later with assertions enabled. From the extracted directory run

```console
python -B verify.py
python -B verify.py --full
```

The default run checks the SHA-256 manifest, rebuilds six graphs, verifies both certificate files, tests the switching tables and tests local components through order 14. The full run raises that local limit to 16. No third-party package is needed for either command. The logs [Reproduction.txt](Reproduction.txt) and [Local16.txt](Local16.txt) give the expected results for the default tests and the extended local enumeration. The first log omits the manifest line. Use `--hashes-only` for the manifest or `--tests-only` when running tests on edited sources.

An optional independent SAT test reads the base certificates directly. With the Python package `python-sat` available run

```console
python -B Audit.py --sat
```

The recorded [SAT run](Sat.txt) used Python 3.12.10 and python-sat 1.9.dev27. Without this package `python -B Audit.py` still verifies both text files. The SAT check uses Glucose 4. The proof itself requires no SAT solver. No standalone SAT refutation trace is supplied.

## Files

| File | Purpose |
| --- | --- |
| [Witness120.txt](Witness120.txt) | One line of vertex sides followed by 180 rows giving the smaller endpoint, the larger endpoint and the edge bit. Vertices start at zero. |
| [Packing120.txt](Packing120.txt) | Each row starts with the cycle weight in quarters. The remaining integers give the vertices in cyclic order. The closing edge is implicit. |
| [Examples.py](Examples.py) | Build the three-terminal solution using a spanning tree in each remaining component and compare both prescribed-parity counts. Run `python -B Examples.py --extra 0 3 9` for other k values. |
| [Six.py](Six.py) and [Cycles.py](Cycles.py) | Graph construction, connectivity, rank, Petersen test, odd-cycle packing and loads. |
| [Affine.py](Affine.py) | Two fixed-parity counting procedures, reused from [Unified Selection](https://github.com/averwyn/snark-coloring-notes/tree/716d690dbf2af3c5abb6b5c5d4e721b1e1909b2f/unified-selection). |
| [Switch.py](Switch.py) | Reduced layouts, orientations, repair rows and two actual new maximum cuts per graph. |
| [Local.py](Local.py) | Local tests by degree-constrained binary matrices. The counts can include isomorphic cases. |
| [Audit.py](Audit.py) | Standalone certificate reader, with optional independent CNF checks. |

## Reuse

See [LICENSE.md](LICENSE.md), [LICENSE-MIT](LICENSE-MIT) and [CITATION.cff](CITATION.cff). The MIT license applies to the original verification sources. The manuscript and data are reserved separately.

