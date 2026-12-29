# Selecting parity exceptions in subcubic bipartite graphs

[English research note](InteriorExceptions.pdf) · [TeX source](InteriorExceptions.tex) · [Proof guide](Proof-map.md) · [中文说明](进展.md)

This package studies the selection of sum-parity exceptions in the approach by cuts to [Botler and Lomenha, Conjecture 2](https://arxiv.org/pdf/2612.37965#page=15). The unrestricted conjecture remains open here. These are draft results awaiting external review. No claim of publication priority is made.

* Sections 1–6 give sufficient conditions for arbitrary fixed input bits, including remainders with many deficient components. Section 7 tests a proposed set of exceptions without distance restrictions.
* Section 8 changes the terminal rule and handles arbitrary assemblies of the exceptional eleven-vertex graph.
* Section 9 and its appendix give the exact tradeoff in two infinite families. For the basic twisted family [Sharp.md](Sharp.md) proves two sharp lower bounds on **every** maximum cut. The examples admit valid weightings. They obstruct restrictions on where changes may occur.

## Reproduce the calculations

Extract the complete directory. Use Python 3.10 or later with the standard library and assertions enabled. From this directory run

```sh
python -B verify.py
python -B verify.py --full
```

The second command extends the five-contact scan through order 21. The first line reports the manifest check. The remaining output can be compared with [Reproduction.txt](Reproduction.txt) or [Extended.txt](Extended.txt). The logs omit the manifest line so that they can themselves be included in the manifest. Diagnostic lines beginning with `failure 5` are the four expected obstructions at smaller side size five. The final success line requires the program to find precisely this exception. Some iteration or formatting details can depend on the Python version.

Use `python -B verify.py --hashes-only` for file integrity. Use `--tests-only` to skip the manifest after editing files. No network or package installation is needed. The verifier runs the scripts in separate processes and leaves certificate files unchanged. Some individual scripts accept a separate `--write` flag to regenerate their own witnesses. Recompile the article with a current LaTeX installation, for example `tectonic InteriorExceptions.tex` in a working copy.

## Main checks

| Script | Scope |
|---|---|
| [Centers.py](Centers.py) | Compares the constructive center test against 459,008 complete interior and exterior bit strings on 27 small matrices. Includes 978 boundaries and 2,568 separated-set tests. |
| [Exact.py](Exact.py) | Two separate counts for prescribed parity, one on edge variables and one on endpoint marks. Cross-checks with all weightings and all parity targets through order eight. Also checks supplied witnesses. |
| [Assembly.py](Assembly.py) | Direct formulas on all 192 lists. Independent minimization on the 144 basic lists. Three assemblies from files and 160 seeded examples with mixed orientations. An exhaustive failed list on a different 13-vertex graph. |
| [ShallowTwo.py](ShallowTwo.py) and [CheckFive.py](CheckFive.py) | Two-contact regression tests and a four-cycle-free five-contact enumeration. The extended run retains 72,980 connected matrices and checks 1,167,680 incompatible bit lists. Matrix representatives can be isomorphic. |
| [CheckDeep.py](CheckDeep.py) | Exact dynamic programming on the first four deep components and verification of their cubic completions. The printed depth parameter is the recursion index, three less than the indicated distance. |
| [HardFive.py](HardFive.py) | Checks ordinary roles, cut costs, bridges, girth, colorings and witnesses for the graphs of orders 54, 108 and 166. [FiveAll.txt](FiveAll.txt) covers the five induced maximum cuts up to reversal on 166 vertices. |
| [RingSnarks.py](RingSnarks.py) | Builds the uniform family, with [Ring162.txt](Ring162.txt) as the first certificate. Try `python -B RingSnarks.py --extra 4` for 378 vertices. |
| [Cube36.py](Cube36.py) | Exact obstruction to changes only at contacts in a specified cut of a cubic graph of index two. This graph is not used as a snark counterexample. |
| [ObstructionCheck.py](ObstructionCheck.py), [R32.py](R32.py), [Remainder.py](Remainder.py) | Earlier four-square, substitution and ring calculations needed for [Contacts.md](Contacts.md). |
| [Twisted.py](Twisted.py) | Enumerates the two-port table. Checks a common optimum on ten orientations for each of five parameters, including [Twisted290.txt](Twisted290.txt). |
| [Joint.py](Joint.py) | Enumerates the cut costs for the opened core and builds witnesses minimizing changes in the remainder. [Joint398.txt](Joint398.txt) has 17 terminal changes and one contact change. |
| [Frontier.py](Frontier.py) | Decodes all 14 printed words from the TeX and checks the 161 inequalities per word. Verifies all minimal pairs for eight parameter choices on ten oriented induced maximum cuts each, 590 assignments in total. [Sharp398.txt](Sharp398.txt) has 14 terminal changes, one contact change and three further changes. |

The programs check finite instances and explicit tables. The infinite claims use the proofs and constructions in the manuscript and supplements. These checks do not constitute formal proof verification.

## Solver interfaces and data

Use zero-based vertices and edges ordered with the smaller endpoint first. For example

```python
from Exact import read, solve, sums
p, E, bits = read("Sharp398.txt")
observed = sums(len(p), E, bits)
r = [s % 2 for s in observed]
count, witness = solve(E, r)
assert count and witness is not None
```

For any desired exception set `Z`, set `r = [b ^ (i in Z) for i, b in enumerate(p)]`. The return value `(0, None)` rules out this exact set. The solver requires a simple cubic graph. In [Centers.py](Centers.py), `choose(p, E, b)` instead takes a connected bipartite component, the bipartition list, the internal edges and a dictionary of incoming bits indexed by the degree-two contacts. It returns an internal edge dictionary or `None` when no filling with at most one noncontact exception exists.

The graph witnesses start with a line giving the vertex sides, then an edge list with an assigned bit on each edge. The label and row ordering of [CoreWords.txt](CoreWords.txt) is specified on the last page of the manuscript. In [Frontier.py](Frontier.py), `base(0)` uses the 58-vertex expansion. For positive parameters it uses the twisted examples.

See [LICENSE.md](LICENSE.md) for rights and reuse. The original verification source code is under [MIT](LICENSE-MIT). The manuscripts, proofs, data and logs are separate. [CITATION.cff](CITATION.cff) describes the software.
