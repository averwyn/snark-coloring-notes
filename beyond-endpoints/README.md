# Parity changes away from uncut edges in triangle-free snarks

The [nine-page manuscript](BeyondEndpoints.pdf) and its [TeX source](BeyondEndpoints.tex)
give a family where every maximum cut needs arbitrarily many exceptions
on the remainder after deleting all ends of uncut edges. Each graph
in the family admits a locally irregular two-edge-coloring.
This is a limitation of a method. The general existence problem
in [Botler and Lomenha, Conjecture 2](https://arxiv.org/pdf/2612.37965#page=15)
is unresolved here.

See the [Chinese research summary](进展.md) and the [proof map](Proof-map.md).
These are working drafts, with internal review and supplementary
tests. No claim of priority or external review is made.

## Reproduction

Use Python 3.10 or later with assertions enabled. All scripts use
the standard library. From the extracted directory run

```console
python -B verify.py
```

The command checks the file manifest and runs nine scripts.
Use `--hashes-only` for integrity alone or `--tests-only` for
the finite tests on a modified copy. The code writes no files
during normal verification. Compare with [Reproduction.txt](Reproduction.txt).
The manifest covers the files it lists. Do not apply line-ending
conversion when checking the archived distribution.

| Script | What is tested |
|---|---|
| [ObstructionCheck.py](ObstructionCheck.py) | Small obstructions, including the 24-vertex graph, local tables and a switched witness on 120 vertices |
| [R32.py](R32.py) | Conditional cut costs and full internal port tables of the 32-vertex piece |
| [Remainder.py](Remainder.py) | Explicit maximum-cut candidates, assignments, structural conditions, ranks and deviation sets for nine values of the parameter |
| [Audit194.py](Audit194.py) | Independent optimization from the [194-vertex edge list](Witness194.txt) as described in [Audit194.md](Audit194.md) |
| [CheckFour.py](CheckFour.py) | Small four-contact pieces, four joined shores and the cycle rule for lengths 2, 4, 6 and 8 |
| [CheckMixed.py](CheckMixed.py) | Local choices in the mixed four- and six-contact proof |
| [patterns.py](patterns.py) | Two subdivided cubic multigraphs with six contact vertices, including failure of 48 lists without the forbidden-pair condition |
| [CheckChoices.py](CheckChoices.py) | Abstract rank and operation tests, plus the elementary fractional inequalities |
| [CheckGroupFlow.py](CheckGroupFlow.py) | Exact comparison of the maximum-flow deficit against all deletion families on 1,000 seeded arrays and a special boundary case |

The independent-choice test in `CheckChoices.py` sorts the contacts within each terminal and the labels
as a multiset. The two terminals and the component numbers are
distinguished. It tries all two-row arrays with two through four
labels and ordinary-only flags under these conventions, followed
by fixed-seed samples with three through seven rows. Only arrays
passing the numerical hypotheses are tested for a basis. These
arrays need not be graph-realizable. The program checks operations
at the terminals and the input vectors, leaving the geometry of
the components to the hypotheses. It does not test arbitrary
Boolean formulas or solve a general linear program.

To test another positive parameter, for example, run
`python -B Remainder.py --m 17`. To regenerate the edge-list
file on a working copy use `python -B Remainder.py --m 1 --write`.
The first line gives side bits, and the remaining noncomment
lines give two zero-based vertex numbers followed by an edge bit.

For the manuscript use a LaTeX distribution with the packages
listed in its preamble. The included PDF was built with Tectonic.
The verification does not require TeX.

## Rights

See [LICENSE.md](LICENSE.md). The original Python verification
sources use [MIT](LICENSE-MIT). The paper, notes, data and logs
are separate. [CITATION.cff](CITATION.cff) refers to the software.
