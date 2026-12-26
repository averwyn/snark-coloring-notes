# A family of fixed-mask obstructions

For any odd \(m\ge3\), put \(2m\) branch vertices around a cycle, alternating single edges and chains of length two. Attach a leaf by a single edge at each branch vertex. Supply \(P\) at the internal vertices of the length-two chains, and \(P,Q\) at every leaf. The edges induced by the branch vertices form a matching. Each of its endpoints is incident with exactly one leaf.

At a branch vertex the leaf supplies
\[
               X=M[O(P,Q)]=3729201 .
\]
If the vertex is mixed, its leaf incidence has capacity at least two. Its direct contact with its matching partner therefore has capacity at most two. Both endpoints of a matching edge cannot be mixed since four units are insufficient on that edge. Neither can they both be saturated, so each such edge changes the saturation status.

On a length-two chain suppose one end is saturated and the other mixed. The mixed endpoint needs capacity at least two on the chain, and at equality its state has the minority bit. The same assertion holds for its leaf incidence by \(X\). Thus the chain and leaf incidences both have capacity two and both carry minority bits, which is impossible. Every length-two chain therefore preserves saturation status. An odd number of changes around the ring gives a contradiction.

To obtain a simple cubic core add one isolated vertex of the direct graph. There are \(5m\) vertices before this addition. On the \(2m\) leaves take a cycle of replacement edges with alternating products \(P\times P,Q\times Q\). Subdivide one of its \(Q\times Q\) edges with the added vertex, retaining this product on the two new replacement edges. Pair the \(m\) internal degree-two vertices together with the added vertex by replacement edges of product \(P\times P\). The resulting cubic core is simple and connected. Its direct graph consists of the obstructed component and the added isolated vertex.

The assertion only rules out the prescribed Cartesian products. A graph whose pieces admit extra state pairs can evade this obstruction.
