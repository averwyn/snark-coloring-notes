# Independent checks of the flow argument

I checked the argument in FlowCriterion.tex and the correspondence
to flow.py and family.py. The following items cover the points most
susceptible to changes in convention.

* The count at the neighbors of an incidence component is
  \(3|N_i|=q_i+w_i+\sum_{T\in I_i}(|T|+2)\).
  This uses disjointness of the four-sets and multiplicities at the
  remaining incidences. Hence subtracting \(8\sum(|T|-1)\) from
  \(q_i+4w_i\) gives \(12d_i-3q_i\). The bound of nine and
  the integer parity correction are consistent.
* A column basis of the parity matrix covers its nonzero rows even if
  some columns vanish or are repeated. The restrictions of pair
  differences span the dual of each even-word space because the
  position count is odd. After independent representatives are
  selected with the added dummy vectors, the genuine ones span the
  kernel dual. Replacing dummy choices cannot destroy that spanning
  property. The maps on the remaining equations are consequently
  independent even for repeated external positions.
* The implementation first computes a common base flow saturating
  all unaugmented supplies. It tests each extra supply of nine on
  a fresh copy of the same residual capacities. Source arcs remain
  saturated. This is equivalent to the separate rooted flow tests
  since any full augmented flow extends the *value* of the base
  flow by nine. The residual network permits cancellation and
  rerouting of the old internal assignments.
* The representatives routine uses a shortest exchange path from
  the unrepresented families. At each exchange the new vector is
  a combination of the previously chosen vectors with nonzero
  coefficient at the next index. No coefficient at a later index
  of the path can occur, by shortestness. Thus these changes have
  a triangular coordinate matrix on the displaced vectors.
  The final new vector is outside their original span, giving an
  independent larger system. Binary back substitution uses increasing
  leading-bit order because each pivot is the largest index of its row.
* The Petersen graph argument with one spoke in a perfect matching
  leaves the stated five-cycle in the complement. The expansion at
  a vertex preserves the obstruction by the odd three-edge-cut count.
  The family construction has part sizes 131 and 149. The five branches
  of each special center provide five units each on distinct marked
  subdivision vertices, with reverse loads at most four. Removing
  the prescribed matching endpoints leaves the extra subdivided
  components intact. The \(n\) vertex-disjoint five-cycles certify
  the claimed lower bound on the bipartite index.

I reran verify_flow.py on its 630 small networks, four constructed
graphs and the 2,100-edge witness. All passed. The default random
networks include only five positive cases, so CrossCheckFlow.py adds
120 guaranteed positive networks tested against direct inequalities,
and 42 new cubic graphs with long odd trees and repeated external
positions. Every constructed weighting passed an independent check of
its edge domain, bits, integer sums and saturation set.

## Additional path tests

For any odd \(t\ge3\), start with a path on \(t\) vertices. Install a
single shared external neighbor of its ends, and one further independent
neighbor at each path vertex. Each such external vertex receives enough
ordinary neighbors, called parents, to make its degree three. There are
\(2t+1\) parents. Give each two children, join all children in a rim,
and subdivide the parent-child edges and rim edges once. Group the
\(4(2t+1)\) new subdivision vertices into fours and complete each
group with one new edge whose ends meet the two pairs. The independent
set consists of the path's external neighbors and the subdivision
vertices.

To verify the flow inequality for sets containing the path, route four
units through each parent, two down each outgoing branch. The first
subdivision vertex retains one and passes the other to the child, which
uses the next rim subdivision in a consistent cyclic direction.
This gives \(8t+4\) distinct units of capacity, exceeding the required
\(8t+1\). For nonempty sets of ordinary centers only, the rim with its
parents is connected and bridgeless, so a proper set crosses at least
two of these incidences. The full set of ordinary centers also has
at least two incidences to the path through the external vertices.
Every ordinary center meets a marked subdivision, giving the remaining
one unit required. These examples test the general criterion and carry
no assertion of being snarks.

Run `python -B CrossCheckFlow.py path/to/flow`, with the directory
containing flow.py as the last argument.
