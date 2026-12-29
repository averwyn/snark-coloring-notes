# Locally irregular two-colorings through bipartite index five

[Manuscript](ThroughFive.pdf) · [LaTeX](ThroughFive.tex) · [Proof map](Proof-map.md) · [Reference run](Reproduction.txt)

**Claim under review.** Every finite connected simple bridgeless triangle-free cubic graph with bipartite index at most five admits a proper three-edge-coloring or a locally irregular two-edge-coloring. The latter follows for snarks. The bipartite index is the smallest number of edges whose deletion leaves a bipartite graph. Neither graph order nor the order of any shore of a small edge cut is bounded.

The paper addresses a range of [Botler and Lomenha, Conjecture 2](https://arxiv.org/pdf/2612.37965#page=15). It does not establish the conjecture at arbitrary index. This research draft includes a computer-assisted proof. No external peer review or proof-assistant certification is claimed.

## Run the verification

Use standard Python 3.10 or later, with assertions enabled, and a recent GNU C++20 compiler with OpenMP. The recorded full run used Python 3.12.10 and g++ 14.2.0. No Python packages, network access or graph databases are needed. Run from this directory.

```sh
python -B verify.py --jobs 8 --audit
```

For a small first run try `python -B verify.py --index 3`. Use `--index 4 5` to limit the indices, `--jobs 4` for four worker threads, or `--serial` to compile without OpenMP. If necessary set `CXX` to the path of the GNU compiler executable. The driver builds the programs and generates fresh inputs in a temporary directory. The input comparison ignores line endings. Printed progress times and the order of concurrent progress lines may vary.

| Index | Layouts used | Initial states | Checked by recursion | Left to Section 8 |
|---|---:|---:|---:|---:|
| 3 | 227 | 1,360 | 1,360 | 0 |
| 4 | 833 | 6,170 | 6,170 | 0 |
| 5 | 15,398 | 189,770 | 189,769 | 1 |
| Total | 16,458 | 197,300 | 197,299 | 1 |

The index-three lists are labeled. The other two indices use orbits. A state describes an entire class of possible graphs. The last two expected lines of a full run are

```text
Verified 197299 roots by the cover. Reserved 1 for the paired-star proof.
All requested checks passed.
```

The last case is intentionally separated by complete layout and mask. The graph argument in Section 8 excludes it using the **other** states at index five. Replaying the program alone does not prove that argument or the general validity of the reductions.

## Reading and auditing

* [Proof dependency map](Proof-map.md) connects the reductions, searches and proof obligations.
* [Substitution](Substitution.md) gives a separate account of the local lemma proved in Appendix A.
* [Index four](FourAudit.md) and [index five](LayoutAudit.md) describe the independent layout checks. The checks establish coverage of input states. They do not replace review of the recursive program.
* The run with `--audit` includes local differential checks and deliberately corrupted layout lists. Their coverage is described in the proof map.
* `ThroughFive.tex` uses standard LaTeX packages. It can be compiled with Tectonic. All references are in the source.

This is a local research package. For citation and reuse see [CITATION.cff](CITATION.cff) and [LICENSE.md](LICENSE.md). The MIT license applies to the original verification source code only.
