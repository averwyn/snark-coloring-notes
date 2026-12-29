# Repeated contacts at small edge cuts

The reference manuscript is Repeated.pdf, with its complete LaTeX source in Repeated.tex. This is a local research draft. The authorship of a journal submission has not been set. The mathematical arguments require external review.

Read Theorem 1 on page 3 with the six-vertex hypotheses on page 2. It treats all repeated contacts in the branch list when the four defect positions occupy different maximal tight parts. When both four-position lists are internally separated, at most two shared parts suffice. Sections 3 and 4 give additional conclusions. Sections 9 through 11 treat other configurations. No section claims the unrestricted one-edge theorem or the original snark conjecture.

## Replay

Extract the entire archive. From the resulting directory run the command below with Python 3.10 or later. No external Python packages are needed.

    python -B verify.py

The driver verifies SHA256SUMS, runs ten checks in separate isolated Python processes and compares their text output with the individual records and verified.txt. An assertion failure, a different output or a hash mismatch stops the run. The order-101 witnesses use the sorted adjacency order defined by ParallelExample.py. Vertex words are indexed from zero in base.py. Input states are tested on the block side. The programs verify finite statements and examples. The structural arguments, including rank, induction and cut reductions, are not machine-checked proofs.

The manuscript is self-contained as a TeX source and uses standard LaTeX packages. To typeset, run Tectonic on Repeated.tex. To consult the region proof, see OddEdge.pdf, Section 9. The unchanged predecessor archive OddEdge.zip includes the even-tail lemmas cited in Section 7. It has a separate driver for its own tests. The present driver checks the predecessor archive by digest and does not rerun its enumeration. The short Markdown files in this archive are working proof sections. They reset local notation at each change of geometry. References to CoreRows.md, CoreFour.md, Near.md, OneEdge.md, BipartiteTails.md and EvenDoubleMark.md are to the nested predecessor.

## 中文导读

中文结论和剩余问题见 Progress-zh.md，证明依赖与复现范围见 Proof-map.md。请完整解压后在当前目录运行上面的命令。程序验证有限计算和具体图的赋值，结构定理仍需要数学审阅。

## Rights and status

The original Python verification sources are distributed under LICENSE-MIT. All rights in the manuscript, prose, diagrams, records and example data are reserved. The predecessor retains its own notices. CITATION.cff concerns the verification software. No repository publication, journal submission or DOI registration is part of this draft.
