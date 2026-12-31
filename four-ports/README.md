# Four boundary edges in a smallest counterexample

[Working paper](FourPorts.pdf) · [LaTeX](FourPorts.tex) · [Proof map](Proof-map.md) · [中文说明](Progress.md)

Fix an index and a hypothetical smallest triangle-free snark at that index having no locally irregular two-edge coloring. In any maximum cut consider a connected induced piece whose internal and outgoing edges all cross, with exactly four outgoing edges.

* A piece containing a bridge has at most ten vertices.
* A bridgeless piece has at most ten vertices or is obtained from a core by adding at most eight vertices in at most three of the operations in Theorem 1.
* Theorem 2 strengthens three restrictions on pieces with two or three outgoing edges.

The bound on additions is relative to the core. Its size is still unrestricted. These results are conditions on a smallest counterexample. The two small examples test boundary substitutions and do not disprove the original conjecture.

## Reproduction

Extract the archive and enter its FourPorts directory. With an unoptimized Python 3.10 or newer, run

```sh
python -B -S Hashes.py
python -B -S Run.py
```

The first command checks the top-level files, and the second checks the companion manifest, reproduces its finite computations and runs the four programs below. All use only the standard library. See [Reproduction.txt](Reproduction.txt) for the expected output of the second command. The tables are recalculated from their mathematical rules. No solver, downloaded datasets or pregenerated table files are needed.

| Program | Check |
| --- | --- |
| [Narrow.py](Narrow.py) | Tests the inclusions after adding adjacent endpoints, a pair of mates or a common exterior vertex. |
| [Bridge.py](Bridge.py) | Tries both bridge bits and all internal assignments on each possible half. It checks 144 inclusions, with explicit comparison on an extra joining edge when present. |
| [Verify.py](Verify.py) | Reconstructs the starting tables and both one-piece transfers. All 94 ordered tables take part in 8,836 two-piece joins. |
| [Examples.py](Examples.py) | Checks every boundary cut and internal assignment of the 10- and 12-vertex cores. |

The [included companion](SmallPorts/README.md) supplies the two- and three-position results used in Section 2. The supplied PDFs were built with Tectonic. Rebuilding a PDF may change its checksum.

## Status

This working paper has not been externally reviewed. OpenAI Codex contributed to development, implementation and writing. [Citation metadata](CITATION.cff) describes the verification software. See [rights and reuse](LICENSE.md) before redistributing files.

