# Three parity changes across both sides of a cut

[Manuscript](MixedLeaves.pdf) · [中文摘要](Progress.md) · [Proof map](Proof-map.md) · [Source](MixedLeaves.tex)

This is a structural sufficient condition for [Botler and Lomenha, Conjecture 2](https://arxiv.org/pdf/2612.37965#page=15). There is no bound on either side of the induced matching. The proof is analytic. Computations below check the displayed weights, local identities and examples. They do not certify the general argument in Section 7.

## Run the checks

Use Python 3.10 or later with assertions enabled. The following commands use the standard library only. Run them from this directory.

```text
python -B Hashes.py
python -B Verify.py
python -B Family.py 0 0
python -B Family.py 1 2 --piece 0 --output additional.txt
```

[Verify.py](Verify.py) reads both rows of weights from the manuscript. It checks their integer sums and exception sets, the two contributions in the far-shore calculation, all 512 local cut assignments, and the graph and weighting data from [Family.py](Family.py). The chosen sample parameters are (0,0), (1,0), (0,1), (1,1), (3,2), (0,5) and (4,5). See [recorded output](Reproduction.txt).

For a prescribed parity vector, an edge joining two vertices of common parity c has to carry c. The two other bits at each end agree, with opposite choices at the two ends. These constraints and the parity equations are linear over the field of two elements. The checker tries every single-exception position on the seven sample graphs. Positive triple assignments are checked directly by addition.

An optional Boolean check reads only the graph and side vector of [Example70.txt](Example70.txt) and tests the exception bounds and proper three-edge colorability independently. The archived run used python-sat 1.9.dev27 with CaDiCaL 1.9.5.

```text
python -B CheckSAT.py
```

See [CheckSAT.py](CheckSAT.py) and [its output](SatLog.txt). No SAT dependency is needed for the other commands. The SAT output is a run log. The analytic lower bound is proved in Section 8.

## Format

The first line of a generated file gives the vertex count, edge count, expansion parameters k and l, and the zero-based index of the special piece. Line two lists the vertex sides in order from zero. Each remaining row gives two endpoints and a bit. The parameter `--piece` may range from 0 to 5 + 3(k + l). Complementing all bits and all sides preserves the exceptional vertices.

This AI-assisted working paper has not been externally peer reviewed. [Software metadata](CITATION.cff) and [rights](LICENSE.md) distinguish the software from the manuscripts and data.
