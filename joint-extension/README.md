# Joint extension at adjacent cubic vertices

Read **Joint.pdf** for the proofs and **Progress-zh.md** for a Chinese overview. The TeX source is Joint.tex. The reference to Theorem 13 is to the earlier paper in Mixed.zip. The scope of the present work is stated on page 14 of Joint.pdf. The general triangle-free snark conjecture remains open in this work.

## Reproducing the checks

From this extracted directory run one of these commands.

~~~text
python -B verify.py
python -B verify.py --full
~~~

The first runs the standard-library Python checks, including the independent bridge search and five explicit labeled graphs. The second adds the rooted kernel verification, the two ring pieces, and the generation and testing of the three-terminal catalogue. Use Python 3.10 or later. For the second command use a GNU-compatible C++20 compiler with unsigned 128-bit integers and assertions enabled. The default is g++. The CXX environment variable may supply a single compiler path. Temporary files go to the system temporary directory. The scripts need no network access. The catalogue generator writes diagnostic counts on stderr.

The top-level verified.txt is the full run's stdout. Logs alongside individual scripts are regression references. A local compiler may print different diagnostics. No precompiled binaries are needed. SHA256SUMS covers all archive files except the checksum list itself.

## What is checked

| Directory or file | Scope |
|---|---|
| pairs/release/Proof.md | Base matching proof, including all six parity repairs. The same directory holds the local word checker. |
| pairs/supplement/Virtual.md | Handling two charges along a path and eliminating the resulting 40-entry relation. |
| pairs/supplement/Recursive.md | Further sufficient reductions with two hard charges and an exact fixed-mask test on alternating rings. See OddRings.md for the obstruction. FlexibleEnds.md and Prescribed.md have additional saturation criteria. |
| cycles.py | Single and paired templates for Theorem 4 and words for Proposition 6. |
| ranks/ | The route calculation in PathRanks.md, forest proof in SwitchLeaves.md and extra repairs in QualifyingLeaves.md and CoverRoutes.md. RoutesExample.py generates the G118 witness. |
| blocks/ | Bridge obstruction, propagation tests, rooted enumeration with a separate labeling and inclusion-exclusion audit in audit.hpp. |
| rings/ | Independent substitutions in rings of two previously obstructing pieces, including internal edges. |
| banks/ | Forests, unicyclic components and cacti of three-terminal pieces. The local names A,B,U,J in this supplement are masks defined in banks/Proof.md. In particular its U differs from the full mask U in Joint.pdf. |
| plain/ | Directly joined three-terminal graphs and a parity criterion using 5,099 of 6,110 retained records. |
| ports.py and instances.py | Additional conditional contacts for Theorem 10, the three-edge-connected closure and two concrete expansions. |
| examples.py | Direct search at every free state of the 7-, 33- and 85-vertex fragments. Checks witnesses on orders 92, 106 and 118. |
| Mixed.zip | Unchanged preceding archive. The full run reads links/three.cpp and links/profiles.txt to regenerate 6,110 ordered representatives. |

The scripts check the stated finite reductions. They do not formalize the graph-theoretic proofs. The three tables in blocks/ are fixed lower relations with 131, 218 and 134 ordered rows. Use of a row assumes actual exterior containment. Those tables are not regenerated in the present command. The earlier Mixed.zip gives their provenance. The explicit 106-vertex obstruction, the 118-vertex witness, the 13-vertex piece and the rooted test through eight internal cubic vertices are checked independently of table completeness.

The rooted search counts length assignments, with isomorphic repetitions. The audit fixes the root's two distinct neighbors, generates all multiplicity matrices with the degree sequence, checks every cut, and compares with the full set of relabelings of the searched kernels. Its separate count of length assignments uses inclusion-exclusion. The 6,110 bank records are representatives retained by exterior tensor containment. Counts on those records are not counts of all graphs.

## Labeled graphs

Each G file starts with a comment and has one edge per line in the form u v bit. Labels begin at zero. The maximum below refers to the witness. Only G92 and G106 have a matching lower bound proved in this note.

| File | Edges | Bridges | Longest mixed path | Purpose |
|---|---:|---:|---:|---|
| G18.txt | 27 | 0 | 3 | Isolated replaced vertex in Theorem 10 |
| G56.txt | 84 | 0 | 2 | Replaced tree of order four in Theorem 10 |
| G92.txt | 138 | 13 | 6 | Original core of Proposition 9 |
| G106.txt | 159 | 14 | 6 | Substituted graph of Proposition 9 |
| G118.txt | 177 | 0 | 4 | A forbidden forest route in both orientations |

The 106-vertex example disproves deletion of independence under the original general core hypotheses. Both G92 and G106 have bridges. Neither is a snark. All five files exhibit locally irregular two-edge-colorings.

## Rebuilding the paper

Use a standard LaTeX installation supporting the packages in Joint.tex, for example Tectonic.

~~~text
tectonic -X compile --untrusted Joint.tex
~~~

This is an AI-assisted working note and has not undergone external peer review.
