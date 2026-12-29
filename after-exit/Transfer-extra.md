# Additional examples for Section 31

## A same-side two-terminal piece accepting every exterior pair

**Corollary.** Let the tight piece be the deletion of one vertex of a simple 3-connected det-extremal cubic bipartite graph. Give one of its positions an input \(P\) or \(N\), and use the other two positions as terminals on the same side. Both terminal statuses, saturated or mixed, and both terminal bits can be specified independently. All mixed components can be kept to order at most three, with the mark obeyed. In particular **all \(22^2\) pairs of exterior states** can be accepted, for either choice of the mark.

Choose the terminal status opposite the exterior status separately across each edge. This last step imposes no capacity demand across a mixed edge, since each exterior mixed vertex then sees a saturated contact and vice versa. Thus it suffices to prove the assertion on statuses and bits.

Here is the base table with contacts zero and one as terminals and contact three marked. Write \(S,M\) for the two statuses in that order of positions. Complement to arrange bit one at the first terminal, and exchange the two terminals if necessary so a single saturated terminal comes first. Such exchanges are realized by the automorphisms of the Fano plane. Explicitly the map of points \(0,1,2,3,4,5,6\) to \(1,0,2,3,6,5,4\) exchanges zero and one while fixing three and permutes the seven lines. Together with the earlier cyclic permutation all orders are available.

| Statuses | Incoming bits | Line 1 | Line 2 | Line 3 | Line 4 | Line 5 | Line 6 | Contact sums |
|---|---|---|---|---|---|---|---|---|
| SS | 100 | 010 | 111 | 100 | 001 | 100 | 010 | 302 |
| SS | 111 | 100 | 010 | 100 | 001 | 001 | 010 | 333 |
| SM | 100 | 111 | 100 | 010 | 001 | 001 | 010 | 320 |
| SM | 110 | 000 | 111 | 000 | 101 | 000 | 110 | 311 |
| MM | 100 | 111 | 111 | 111 | 000 | 000 | 000 | 112 |
| MM | 110 | 111 | 111 | 111 | 000 | 000 | 000 | 122 |

In each row the mark is saturated or at an endpoint of a mixed path of order at most three, including an isolated vertex. It therefore has room for either charge. The table and the symmetry are checked in Transfer.py. Lift these patterns by successive replacements in the first theorem. A terminal that is replaced retains its bit and status as observed above, and all three contacts remain distinct. The charge at the mark continues to fit. This proves the corollary.

## Why arbitrary tight pieces cannot preserve the path bound

Let \(Q=K_{3,2}\) with one position at each of the three vertices in the large class. Its closure is \(K_{3,3}\). Start with a saturated vertex \(q\) at bit one whose three neighbors are each central on a three-vertex mixed path. Suppose that all old edge bits, including the three joining bits, are fixed after replacement. A mixed contact would give its external neighbor three mixed neighbors, violating the path requirement at any bound. Thus all three contacts must be saturated at bit one. The two remaining vertices of \(Q\) would also be saturated at bit one and adjacent to saturated vertices. This is impossible. At the level of words, each exterior neighbor uses zero units toward \(q\), so a mixed contact is equally impossible by the capacity test.

Here is an explicit realization even for the simple bridgeless triangle-free snark convention of Fixed.pdf. Use subscripts modulo three. Take \(q,h,z_0,z_1,z_2\) saturated with \(q,h\) at one and the three \(z_i\) at zero. Add three disjoint mixed paths \(l_i,c_i,r_i\). Join \(q\) to each \(c_i\), \(h\) to each \(l_i\), and \(z_i\) to \(l_i,r_i,r_{i+1}\). Give \(l_ic_i\) bit zero and \(c_ir_i\) bit one. The sums on each path are \(1,2,1\).

Use a Petersen graph with outer vertices \(0,\ldots,4\), inner vertices \(5,\ldots,9\), outer edges of step one, inner edges of step two and spokes \(i(i+5)\), with indices within each cycle reduced modulo five. Saturate vertex zero at one and \(2,8,9\) at zero. The three remaining mixed edges are \(16,34,57\), all of bit one. Delete \(hl_0\) and the Petersen edge \(01\), replacing them by \(h1\) and \(0l_0\), both of bit one. This preserves the coloring. The result and its \(Q\)-replacement are both simple cubic bridgeless triangle-free graphs. Direct checks of these properties and of the displayed coloring are given in Transfer.py. Neither graph admits a proper three-edge-coloring. The colors across the two-edge cut toward the Petersen shore would have to agree by counting each color on that shore, so restoring the missing edge would properly three-edge-color the Petersen graph. The check includes a direct finite test of this impossibility.

This counterexample rules out extending **each given exterior coloring** with its bits fixed under the path bound. It does not rule out recoloring the exterior or obtaining an unrestricted locally irregular coloring after replacement. In fact in this example setting every internal edge of \(Q\) to zero gives an unrestricted extension. The three contacts then have sum one and the two other vertices sum zero.
