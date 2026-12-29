# Independent review of the one-sided connected case

I checked the proof in `OneSide.md`, with special attention to the block
and chamber arguments, against the substitution statements in
`Substitution.md`. This note records an internal review. The mathematical
reductions use those substitution results and ordinary parity completion.

## Blocks with few marks

* A regular contact in a block is not a cut vertex of that block. If two
  partners in the block separate the entire remainder on deletion, they
  separate this block too, as each exterior branch attaches at just one
  vertex. Each side has one edge to each deleted vertex. Edges of the
  full graph incident to contacts do not affect this separation, which
  is in the remainder.
* In an unmarked two-edge portion whose bounding contacts have no
  partners inside, minimization on an internal pair preserves both
  boundary properties. A surviving internal-pair contact must separate
  the two bounds along the portion. The subpiece before the first such
  separator has two outgoing edges at its \(X\) vertices, while its
  remaining exits lie at \(Y\) contacts counted by \(u_B\). Hence their
  number is two modulo three.
* For two marks and no external partnerships, crossing pairs yield four
  nonempty portions. Each such portion has its bounding contacts paired
  elsewhere. The unmarked portion is excluded by the preceding count.
  For nested pairs, the intervening set between consecutive pairs need
  not be connected. Degree subtraction still applies to its union. Four
  outgoing incidences on \(X\) alone are impossible.
* After this step a remaining pair leaves one mark on each shore. Both
  marks must lie on \(X\). The three exterior neighbors of each shore
  are distinct members of the independent set \(Y\), so contraction
  introduces neither a parallel edge nor a triangle. It preserves the
  specified partition, matching, and connected remainder. This checks
  minimality in the actual theorem's class.
* In the resulting exceptional square, the mate's two contacts lie on
  one shore because the vectors vanish on both. If that shore has
  discrepancy one, the ordinary equal bits at the mate become opposite
  bits on a terminal change, fixing exactly its parity equation. In the
  remaining case the bridge toward the other shore has zero vector.
  A cut contact there can be given its terminal bit zero since it is of
  a different label. The local assignment then gives sum three at the
  marked vertex, sum one at that contact and corrects the odd equation
  on that shore. This leaves a degree-three incidence available for the
  exceptional square.

## Three-leaf paths

The two mode substitutions leave their surviving sources at the correct
parity. A repeated \(x_0=x_1\) or \(x_2=x_1\) is compatible with mode I
and forces \(x_1\) to have residual degree at most one. Once the branch
case is reached, both neighbors of \(x_1\) outside its leaf are distinct
and lead to different endpoint chambers. The terminal change at \(0\)
still has its role on \(2\) free, as the forced role at the leaf uses
the other label. This supplies the first separation restriction and
reversal supplies the second one.

Suppressing the three degree-two nodes of the chamber tree produces a
tree. Degree parity at its vertices is exactly the sole even demand
possibly missed by using the three displayed rows. At the two-adjacency
exception the extra seventeen-bit witness supplies both odd demands.
The new sum two at \(x_0\) meets the comparison with its leaf and works
even if the other endpoint at \(t_0\) is the same \(x_0\). A second leaf
at \(x_0\) after a split permits its role to toggle that part while
leaving both chamber equations unchanged. Hence the two half units
really use senders having just their designated leaf.

A full-unit recipient cut contact has a nonzero bridge vector supported
on one path's two labels. Crossing that contact adds only its own label,
which belongs to no three-leaf path because that contact is unallocated.
Thus it cannot receive a second assignment from another such path.
Half units alone cannot overload a degree-two recipient. The used
degree-three incidences all have nonzero bridge vector, avoiding those
used by exceptional blocks.

## Independent verification

Run `python -B AuditLeaf.py OneSide.md` to check the actual displayed
witnesses. The optional filename can be omitted to check the numerical
copy embedded in the audit. No original verification module is imported.
The program enumerates trees by Prüfer words with the three degree-two
vertices each appearing once, filters by the three separation properties,
and recovers all possible boundary position orders. For each fixed
boundary pattern it evaluates all internal assignments simultaneously
using the two binary digits of each vertex sum. It also reads the four
modes, three eleven-bit rows and one seventeen-bit witness from the
manuscript when the file argument is given.

| Adjacencies | Feasible boundary patterns | Labeled trees |
|---|---:|---:|
| 00 | 51 | 240 |
| 01 | 25 | 6 |
| 10 | 25 | 6 |
| 11 | 10 | 1 |

On all 253 trees the missing even demand from the three-row construction
and the missing even demand from all locally admissible choices agree.
All 27 admissible uses of the eleven-bit rows and the other displayed
witnesses pass. No substantive gap was found in the reviewed arguments.
This review does not cover disconnected remainders, uncut edges on both
sides, or any assertion of novelty.
