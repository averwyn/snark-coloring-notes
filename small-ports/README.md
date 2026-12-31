# Binary edge weights on bipartite pieces

[English paper](SmallPorts.pdf) · [中文说明](Progress.md) · [Proof map](Proof-map.md) · [Source](SmallPorts.tex) · [Appendix](Substitution.tex)

A boundary request specifies a bit at an unfinished edge and a vertex sum to avoid at its endpoint. With three positions at distinct vertices and the reduced-cut hypothesis of Theorem 2, all 216 ordered requests extend whenever the smaller part has odd size at least five. With two positions there are two sharp uniform lists. In a minimum-order counterexample at any fixed bipartite index, every hidden two-position piece has at most eight vertices and every hidden three-position piece has at most nine. The restriction to hidden pieces is essential to the reduction.

The general [triangle-free snark conjecture](https://arxiv.org/pdf/2612.37965#page=15) remains open. This is an AI-assisted working paper awaiting external review.

## Replay

From this directory, with Python 3.10 or later and assertions enabled, run

```text
python -B Verify.py
```

Only the Python standard library is needed. The last line must be `PASS`. Compare the other lines with [Reproduction.txt](Reproduction.txt). To check file integrity separately, run `python -B Hashes.py`. The manifest excludes itself.

[Families.py](Families.py) generates the matrices for the two inductions and the reduced small orders. Each line of [Weights.txt](Weights.txt) is a word of internal bits for one case in generator order. Edges are ordered by left vertex and then by increasing column index, starting at the least significant bit. [Verify.py](Verify.py) checks all 9,374 assignments by summing the bits at both ends of every edge. It also enumerates the small representatives directly.

[Branches.py](Branches.py) regenerates four local diagrams, reconstructs every required refinement and checks 36 supplied incidence plans. Each row of [Plans.json](Plans.json) contains the side vector, sorted explicit edge list, ordered words with their side parities, and one bit string. Bits run through explicit edges, positions within successive words, and the flips of the words. The old boundary labels 0, 1 and 2 have input zero and their labels are the forbidden sums. The order of the three low labels does not encode a cut side.

## Optional reconstruction

[Make.py](Make.py) can regenerate the weight words in a scratch copy with `python -B Make.py`. It uses python-sat with Glucose4. Different satisfying assignments can change the checksum. The proof and replay depend only on the verified positive witnesses. No SAT library is needed to review them. The plan file is itself the certificate for the four short trees. All tree branching and local validation are implemented by the checker.

Compile the paper with a standard LaTeX distribution using two passes on [SmallPorts.tex](SmallPorts.tex) with [Substitution.tex](Substitution.tex) in the same folder. The included copy used Tectonic. The appendix reproduces the substitution proof of the earlier [ThroughFive manuscript](https://github.com/averwyn/snark-coloring-notes/tree/716d690dbf2af3c5abb6b5c5d4e721b1e1909b2f/index-bounds/ThroughFive).

The MIT license covers the original verification source. See [rights and reuse](LICENSE.md) and [software metadata](CITATION.cff).

