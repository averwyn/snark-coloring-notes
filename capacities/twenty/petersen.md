# A two-template extension on the Petersen graph

**Claim.** Choose any induced matching of edges of the Petersen graph. Replace each chosen edge independently by an oriented two-terminal piece as in README.md. The resulting graph admits a bit labelling with unequal incident sums on adjacent vertices in which the vertices of sum one or two induce disjoint paths of order at most five. The orientations of the pieces are arbitrary. The same conclusion holds whenever the exterior relation of each piece satisfies the four-entry test below.

Use the following vertex labelling, with adjacency given by disjointness of two-element sets.

| Vertex | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| Set | 12 | 34 | 13 | 24 | 45 | 35 | 25 | 15 | 23 | 14 |

The edges are 01, 04, 05, 16, 17, 23, 24, 26, 35, 37, 48, 59, 69, 78 and 89. For any edge the union of its endpoints is a four-element set. In an induced matching every other endpoint meets both sets of the first edge, so lies in their union. The three partitions of a given four-element set into two pairs give all possibilities. Permuting the underlying five symbols reduces every induced matching to a subset of 01, 23 and 89. Allowing a direct edge at each of the three positions covers every subset.

## Four-entry test

Use the capacity criterion from `capacity.md`. A core incidence state is a triple consisting of bit, vertex sum and capacity, in that order. Put
\[
 u=(0,0,0),\quad v=(0,2,3),\quad w=(1,2,2),\quad z=(0,2,0).
\]
The following four ordered pairs refer to the exterior states at the two endpoints of a chosen edge, in increasing vertex order.
\[
 A=(u,v),\qquad B=(v,u),\qquad D=(w,w),\qquad F=(z,z).
\]
The required test is that the exterior relation contains at least one of
\[
 \{A,B\},\qquad \{A,D,F\},\qquad \{B,D,F\}.
\]
This is invariant under reversal and persists under enlarging the exterior relation. The direct edge admits both \(A\) and \(B\). In the order of the 22 states given in capacity.md, the indices of u, v, w and z start at zero and are respectively 0, 9, 18 and 6. The separate enumeration in twenty.cpp establishes the required test for the order-20 class in README.md.

## Two templates

At each vertex list the three bits and the three capacities in increasing order of the neighbours in the original Petersen graph. At a replaced edge the incidence refers to the new neighbour occupying that slot.

| Vertex | Neighbours | Bits I | Capacities I | Bits II | Capacities II |
|---|---|---|---|---|---|
| 0 | 145 | 000 | 000 | 000 | 000 |
| 1 | 067 | 011 | 310 | 011 | 301 |
| 2 | 346 | 000 | 000 | 101 | 220 |
| 3 | 257 | 011 | 310 | 101 | 220 |
| 4 | 028 | 001 | 004 | 001 | 031 |
| 5 | 039 | 010 | 040 | 001 | 031 |
| 6 | 129 | 100 | 400 | 111 | 000 |
| 7 | 138 | 111 | 000 | 111 | 000 |
| 8 | 479 | 110 | 103 | 110 | 400 |
| 9 | 568 | 000 | 000 | 110 | 400 |

In either template each mixed vertex has capacities summing to four with at least one zero, and saturated vertices have zero capacities. Off 01, 23 and 89 the bits agree across every edge and the sums differ. The mixed-mixed edges among these twelve direct edges are 16, 35 and 48 in Template I, and 24, 35, 48 and 59 in Template II. Each has capacities summing to five. The prescribed pairs on 01, 23 and 89 are \((A,A,B)\) in I and \((A,D,F)\) in II.

The automorphisms
\[
 (0\ 1)(4\ 6)(5\ 7)(8\ 9)
 \qquad\text{and}\qquad
 (2\ 3)(4\ 5)(6\ 7)(8\ 9)
\]
fix each designated edge setwise. They independently reverse 01 or 23 while also reversing 89. Thus Template I realizes all choices of \(A,B\) with an odd number of \(B\)'s. If any one of the three positions admits both \(A,B\), choose an available letter at each of the other two and use the flexible position to achieve odd parity.

Otherwise all three positions admit both \(D,F\), and each admits at least one of \(A,B\). Use Template II or its image under the first automorphism according to the available letter at 01. The diagonal pairs remain unchanged. In every case the prescribed exterior states extend independently through the pieces. The capacity criterion proves the claim.


