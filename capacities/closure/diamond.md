# Diamond closure with the extra seeds

Use the order-five local capacity condition. A state consists of the edge bit, the vertex sum and the incidence capacity. The order on the 22 states is lexicographic in these entries. Write \(M\) for compatibility across a direct edge. For a two-terminal piece let \(I\) be its relation on its two internal free incidences and \(E=MIM\) the relation on the two incidences of the exterior vertices. Retain the Boolean flag for existence of a proper three-edge-coloring of the piece, including the half-edges. A relation is covered if there is a representative of the same flag whose exterior relation is contained in it. Enlarging an exterior relation at a replaced edge preserves all successful assignments on the remaining graph.

## New operation

The extra graph H is the graph6 string in extra.txt with terminals 0 and 1. Hcheck.py independently verifies its two-terminal bit table by direct incidence-word assignments. Normalize the first half-edge to 0 by complementation. Write each terminal as three digits for its half-edge bit, vertex sum and mixed-path order. Give a saturated terminal order zero. Order five also denotes an interior vertex of a mixed path, since its exposed capacity is then zero. A slash indicates that the two terminals do not share a mixed path.

| Records | Assignments |
|---|---:|
| 000/000 | 16 |
| 000/130 | 16 |
| 012/012 | 30 |
| 012/022 | 8 |
| 022/012 | 8 |

These records illustrate an obstruction to the universal exterior pair of state numbers 0 and 15. That pair would require distinct external bits and a mixed first terminal. The table has no such assignment. The exterior states are numbered from zero in lexicographic order. A failure of one prescribed external pair by itself does not exclude an order-five labeling of a closed graph.

Start with the two-terminal pieces and operations of the order-five seed theorem. Include H, the five framed pieces specified in frames.md, and their reversals along with the initial pieces. The initial pieces include all connected simple triangle-free graphs of order at most 18 with two distinct degree-two terminals, all other vertices cubic, and all bridges separating the terminals. The previous operations are reversal, series, parallel, direct parallel and square extension.

A diamond has vertices \(x,u,v,y\) and five edges in the order
\[
 xu,\quad xv,\quad uv,\quad yu,\quad yv.
\]
Its free terminals are \(x,y\). Replace each edge independently by an oriented piece or leave it direct. An edge \(ab\) is replaced by attaching \(a\) to the first and \(b\) to the second terminal of a disjoint copy. If \(uv\) stays direct, replace at least one member of each pair \(\{xu,xv\}\), \(\{yu,yv\}\). There is no such restriction when \(uv\) is replaced. This is precisely the condition that the resulting piece be triangle-free. A cycle traversing a nonempty replacement meets a path of length at least three across it. All core edges lie on cycles. Any old bridge separates the replacement terminals, so it lies on an expanded cycle as well. No loops or repeated edges arise.

A proper three-edge-coloring of a replacement always has a common color on its two half-edges. Each color has even multiplicity at the boundary by parity of the order. Conversely this common color can be prescribed by permuting colors. The diamond itself extends a proper three-edge-coloring of the complete graph of order four after one edge is opened. Thus the diamond result is colorable exactly when every constituent is. Its flag is their conjunction.

## Ternary calculation

Write \(W\) for the 74 legal ordered words of incidence states at a vertex. For \(A,B\) the exterior relations on the two edges from \(x\), define
\[
 F_{A,B}(s,t,r) =
 \bigvee_{(i,j,h)\in W} A(i,s) B(j,t) M(h,r).
\]
Here \(s,t\) are the incidences at \(u,v\), and \(r\) is at the exterior neighbor of \(x\). This is a three-variable test on a fork. If both edges are direct we mark the fork as bare. A fork can be discarded if a retained fork of the same flag has a subset of its relation and is permitted in every central-edge context of the discarded one. In particular a bare fork cannot replace a nonbare one for this test. A discarded representative may later be covered by an even smaller one.

For the central relation \(C\) and upper fork \(F\) put
\[
 G(a,b,r)=\bigvee_{(s,a,l),(t,b,m)\in W} F(s,t,r) C(l,m).
\]
The exterior relation after adding the other fork \(F'\) is
\[
 E(r,q)=\bigvee_{a,b} G(a,b,r) F'(a,b,q).
\]
For the internal relation use \(h=r\) instead of \(M(h,r)\) in both fork definitions. The implementation verifies \(E=MIM\) at every new representative. All formulas are monotone in each input. We need only unordered pairs of retained forks because swapping them transposes the result. Before these tests each current representative has its transpose covered, and both orientations of every new representative are offered. Even when the two ordered endpoints of an edge are swapped, the transposition therefore preserves coverage.

## Implementation and results

The code requires C++20 with assertions enabled. Run the following in this directory.

~~~text
python -B run.py
~~~

This checks the supplied 109 initial oriented seed rows and their reversals directly. The default run takes the list of 109 seed rows as given. Run with the --full option to reproduce their coverage from the order-18 enumeration. Both routes recalculate H and the five framed pieces directly.

The seed evaluator in raw.hpp reconstructs the maximal intrinsic capacities and the exterior relations, including the case of two free ends on the same path. kclosure.cpp alternates closure under the older operations with one round of diamond calculations. In the stable subroutine each pair of representatives of which at least one is noncolorable also undergoes a test for consistent closure into a ring. The two final representatives may thus stand for any two nonempty sequences of pieces arranged in series.

The ternary test indexes each of the 22 terminal states by a 484-bit vector of possible ordered pairs at the remaining incidences. An exterior entry is true exactly when the corresponding vectors intersect. The program tests coverage first at minimal entries of a candidate representative. Complementing all bits sends \((b,d,c)\) to \((1-b,3-d,c)\). With the bits and vertex sums fixed, increasing an exterior capacity cannot spoil compatibility. Consequently only minimal entries up to complementation need be tested. The Target constructor independently reconstructs every full matrix by this rule and asserts equality. The comparison against stored profiles ignores ordering and expression names, which can vary between implementations.

| Iteration | Two-terminal representatives before diamonds | Retained forks | Diamond tests | New offers admitted |
|---|---:|---:|---:|---:|
| 1 | 111 | 3537 | 700775199 | 19 |
| 2 | 131 | 4676 | 1443392356 | 0 |

Accepted offers can replace previous representatives. Further closure under the older operations occurs between the two iterations. The 131 final representatives comprise 73 colorable and 58 noncolorable rows. The direct edge is a separate 132nd option on a diamond. The final result is a closure theorem and the ring assertion in basic.md.

## Why the final list suffices

Each successful insertion offers an actual piece with its own internal relation. Rejections and removals always preserve coverage by a current representative of the same flag, by transitivity of inclusion. It is therefore safe to retain a previously computed target in a round even if a smaller representative has subsequently replaced it. For the older operations the stable subroutine uses complete snapshots, with repeated expression pairs skipped only after they have been checked. It terminates when there are no further insertions. Reversal is also checked explicitly. The final diamond round then has no insertion. The code returns with a nonzero exit status if its iteration bound is reached without closure. Matching the final set in run.py compares the full exterior matrices and flags irrespective of the order of their discovery.

For two actual pieces with intrinsic relations \(I_1,I_2\), closure into a ring requires a nonzero diagonal entry of \(I_1 M I_2 M\). The subroutine checks this when at least one piece is noncolorable. The test is the Boolean trace of \(I_1 E_2\), or equivalently of \(I_2 E_1\) by cyclic permutation. Thus replacing one piece at a time by a piece with a more permissive exterior relation preserves a successful closure. If only maximal capacities were retained internally, a successful choice still gives legal words and therefore a valid coloring. Conversely any choice can be replaced by one with maximal capacities on each internal piece without invalidating an incident edge test. Grouping any ring of at least two pieces into two nonempty subchains gives the theorem. At least one subchain must be noncolorable, since otherwise any common boundary color extends around the ring.

