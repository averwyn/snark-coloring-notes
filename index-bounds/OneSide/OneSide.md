# A matching in one side of a cut with a connected remainder

## Statement

**Theorem.** Let \(G\) be a finite simple connected triangle-free cubic graph. Suppose there is a partition \(A,Y\) of its vertices such that \(Y\) is independent, \(G[A]\) is the union of a matching \(M\) and isolated vertices, and \(H=G-V(M)\) is nonempty and connected. Then \(G\) has a binary edge weighting in which adjacent vertex sums differ.

The matching can have arbitrary size. The cut need not be maximum. The graph \(H\) may have any number of bridges and leaves. The statement applies in particular to snarks satisfying the hypotheses. It does not cover all snarks.

We use the two- and three-position substitution lemmas of Substitution.md. The theorem needs only two consequences. A connected simple bipartite piece cubic counting two positions on opposite sides accepts arbitrary incoming bits when the forbidden sums on the exterior vertices differ. A connected simple bipartite piece cubic counting three positions in one class can replace a single vertex in a valid weighting, preserving the bits on its exterior edges. The common filling lemma there also settles the case of a cubic bipartite graph, by taking zero positions. CheckLeaf.py independently checks the local assignments and the chamber claim in Section 5. The proof itself is by hand.

Choose a counterexample of smallest order. Thus \(M\ne\varnothing\). Put \(D=V(M)\) and \(X=A-D\). The vertices in \(D\) are called terminals. Each terminal has two distinct neighbors in \(Y\), its contacts. Their two incidences at this terminal form a pair. Give each of the four incidences from an edge of \(M\) to \(Y\) the label of that edge. We always count incidences with multiplicity. A leaf of \(H\) carries two labels, distinct by triangle exclusion. Every vertex in \(X\) has degree three in \(H\). The graph \(H\) has more than one vertex since every terminal has two distinct contacts. Every member of \(Y\) has degree one, two or three in \(H\).

## 1. Roles and a local change

All parity calculations are modulo two. The ordinary assignment puts zero on each matching edge and assigns one terminal bit zero and the other one, in either order. Put the terminal bit on its two edges to \(Y\). The terminal sums are zero and two. The choice of the order is the role of the label. Prescribe even sums in \(X\) and odd sums in \(Y\). Every comparison then holds.

In a connected graph with some fixed incoming bits the target parities are attainable exactly when their total equals the total of the incoming bits. Give nontree edges zero and solve on a spanning tree toward its root. We apply this rule separately to every residual component. The ordinary assignment provides two incoming ones per label. Consequently we may assume that \(|Y|\) is odd.

For a set \(S\) of vertices in \(H\) write \(v(S)\) for the vector recording the parity of the occurrences of each label in \(S\). Denote by \(\delta(S)\) the parity of \(|S\cap Y|\) plus the sum of its ordinary entering terminal bits. Flipping a role adds the corresponding coordinate of \(v(S)\) to \(\delta(S)\). A bridge of \(H\) gets the vector of either shore, since \(v(H)=0\). Its two shores have opposite values of \(\delta\). If its vector is zero both values are independent of roles.

At a terminal \(U\) with mate \(u\), change the target parity by giving \(U\) sum three. Give both its contacts sum one, using zero on each of their other incidences. At \(u\), give the two contact edges bits zero and one in either order, giving sum two at \(u\). All other matching edges keep their ordinary rules. The change works locally unless incompatible roles are forced at other terminals meeting the selected contacts. No such other terminal is \(u\), by triangle exclusion. When there is exactly one leaf among the two contacts it forces just one other terminal to have bit zero. With two leaves, a conflict occurs only if their two other terminals are mates.

Once feasible locally, the change corrects the total parity because exactly one vertex changes target parity. The contacts retain odd parity, and every edge at them compares unequal sums. Delete the two contacts and complete the parities in the remainder. The order at \(u\) still toggles every remaining occurrence of its label, and all other roles except those forced by leaves remain free.

Here and below a **cut contact** means a degree-two vertex in \(Y\) that is a cut vertex of \(H\). Both its incident edges are bridges. A **regular contact** is a degree-two vertex in \(Y\) that is not a cut vertex of \(H\). The following consequences will be used.

1. If the two contacts of a terminal are leaves, their other terminals must be mates. Indeed deleting leaves leaves a nonempty connected graph.
2. If one contact is a leaf, a second contact of degree two must be a cut contact. Removing a leaf after a regular contact leaves connectivity unchanged, since both contacts lie in \(Y\).
3. Two regular contacts paired at a terminal must disconnect \(H\) on deletion. If so there are two components and the vector of each is zero. Each component meets both deleted contacts because neither alone disconnects. A nonzero coordinate would permit settling one component by flipping a role, and the total would settle the other.
4. Call a cut contact \(z\) **allocated** if its partner at the terminal is a leaf or a regular contact. In \(H-z\) let \(S\) be the side away from its partner. Removing that partner does not disconnect the other side, since it is not a cut vertex, does not neighbor \(z\), and this side has just one link to \(z\). Thus \(v(S)\) can be supported only on the label forced by the partner if it is a leaf. Otherwise it is zero. The vectors on the two bridges at \(z\) differ by the unit vector of the label at \(z\). In particular both are supported on the label at \(z\) and the possible second label at its partner.

## 2. The graph of leaves

Form a graph on the terminals, joining the other two neighbors of each leaf in \(H\). Its maximum degree is two. A double edge is excluded by consequence 1. In any path of length two the endpoints must be mates, again by consequence 1. Therefore the nontrivial components are paths of one, two or three edges or cycles of length four. Indeed a path of four consecutive edges must return to its starting vertex by uniqueness of the mate two steps from the middle. A triangle would join two mates at a leaf.

**Four-cycles are impossible.** Number the terminals of such a cycle \(0,1,2,3\), with mates \(02,13\). Write \(l_i\) for the leaf between \(i\) and \(i+1\) modulo four, and \(x_i\in X\) for its remaining neighbor. Remove the four leaves from \(H\), leaving a connected graph \(K\) of order at least two. By cyclic relabeling choose \(x_0\) so that the other distinct \(x_i\) lie in one component of \(K-x_0\). Such a choice follows by taking a minimal connected subgraph joining the distinct \(x_i\), then a leaf of that tree. A repeated \(x_i\) has degree at most one in \(K\).

Use the following patterns. Each pair of digits at a leaf lists its bits to the two terminals in cyclic order. The last column gives its bit to \(X\), in leaf order.

| Mode | \(02,13\) | \(l_0,l_1,l_2,l_3\) | Bits to \(X\) |
|---|---|---|---|
| I | 00 | 00, 11, 11, 11 | 0111 |
| II | 11 | 11, 10, 11, 01 | 0010 |

Give the remaining edges at \(x_0\) bit one in mode I and zero in mode II. The sum at \(l_0\) is respectively zero or two, and at \(x_0\) respectively two or zero. The other leaves have odd sums and all comparisons hold. In mode I this also works if some \(x_i=x_0\). Exactly three parities change from the ordinary targets, those of terminals \(0,1\) and \(l_0\).

If \(K-x_0\) is connected, mode I suffices by total parity. Otherwise \(x_0\) has two remaining edges, one to each of the two components. Switching modes toggles both these bits and the outgoing bits of \(l_1,l_3\), whose neighbors lie in the same component. Thus it toggles the parity equation in each component, and one mode succeeds.

Let \(p_i\) be the number of paths of \(i\) edges in the graph of leaves. The number of leaves is now
\[
                 L=p_1+2p_2+3p_3 .
\]
Exactly \(2(p_1+p_2+p_3)\) cut contacts are allocated to leaves, one at each endpoint of these paths.

## 3. Counting on the tree of bridges

Delete all bridges of \(H\), and contract each remaining component. The result is a tree. Call its nonsingleton components blocks. They are bridgeless and subcubic, hence have no cut vertex. For a block \(B\) write \(x_B,y_B\) for the numbers of its bridge endpoints in \(X,Y\). Each has exactly one bridge. We mark these endpoints in the block. Every other degree-two vertex of the block is a regular contact in \(Y\). Let \(u_B\) count regular contacts in the block whose partner is outside. The partner must be a cut contact. A leaf is ruled out by consequence 2, and two regular contacts in different blocks could be deleted without disconnection.

Write \(C\) for the number of cut contacts, and \(n_X,n_Y\) for the numbers of singleton nodes of degree three in the tree, according to class. The other singleton nodes are the \(L\) leaves and the \(C\) cut contacts. Counting the ends of bridges on each side gives
\[
 3n_X+\sum_B x_B=L+2C+3n_Y+\sum_B y_B .
\]
The tree degree sum gives
\[
 n_X+n_Y=L-2+\sum_B(2-x_B-y_B).
\]
These also hold for a tree of one node. Elimination yields
\[
 C=L-3-3n_Y+\sum_B(3-x_B-2y_B).
\]
Let \(F\) be the number of unallocated cut contacts. Subtract the allocations to leaves and the \(\sum_B u_B\) allocations to regular contacts. Rearranging gives the exact identity
\[
 F+3n_Y+\sum_B (u_B+x_B+2y_B-3)=p_3-p_1-3.              \tag{1}
\]

## 4. Blocks with few marks

Two regular contacts paired within one block are called an internal pair. Their deletion separates the block into two components, each meeting both contacts. This follows from consequence 3, since every bridge branch outside the block attaches at just one vertex.

We will use the following observation about a portion of a block. Suppose two distinct regular contacts \(a,b\) bound a nonempty connected set \(J\) by exactly two block edges, one to each, with no marks in \(J\). Suppose the complementary part of the block, including \(a,b\), is connected. Assume neither \(a\) nor \(b\) has its partner in \(J\). Then \(J\) contains at least two contacts counted in \(u_B\).

To prove this, if \(J\) contains an internal pair, take a side of such a pair strictly inside \(J\), and repeat until none remain. A side inside exists because the complement of \(J\) is connected and avoids the deleted contacts. The new sides retain the stated boundary and complement properties. In the resulting set any regular contact \(t\) paired within the block has its partner outside, distinct from the two current bounding contacts. Every path between the bounding contacts through the set must contain \(t\). Otherwise deletion of \(t\) and its partner would keep the block connected. Indeed all surviving components on each side touch at least one bounding contact because neither deleted contact alone disconnects the block, and the surviving path joins the two bounds.

Consequently, before the first such separator on a path from the first bound to the second there is a portion with no internal-pair contact. More explicitly, delete the first separator \(t\) from the set and take the component meeting the first bound. It is nonempty since both bounding vertices and \(t\) belong to \(Y\). It has one edge to that bound and one to \(t\), by the degree-two separation property. It contains no other separator because every separator occurs on the chosen path and the remaining ones are beyond \(t\). If there is no separator take the entire set. In either case the two outgoing block edges have their interior ends in \(X\). Every further outgoing edge in \(G\) comes from a contact counted in \(u_B\) and lies at \(Y\). The difference of the outgoing incidence counts in the two classes of any bipartite cubic piece is divisible by three, by subtraction of the degree sums. Hence there must be at least two such contacts. This proves the observation.

**Block bound.** Except for blocks of a specific form described below,
\[
                       u_B+x_B+2y_B-3\ \ge\ y_B .      \tag{2}
\]

If \(x_B+y_B\ge3\) this is immediate. With no marks, the whole graph \(H\) is this block. There is at least one pair, all pairs are internal, and the observation applied to either side is a contradiction. With one mark and at least one internal pair, take the side avoiding the mark. Again the observation gives \(u_B\ge2\). With one mark and no internal pair, degree balance gives the same bound unless the only outgoing edges are one bridge at \(X\) and one terminal incidence at \(Y\). In this last case the exterior vertex of the bridge lies in \(Y\). Prescribe ordinary roles and choose the bridge bit to meet the parity equation on \(H-B\), which is connected. Its exterior sum is odd, and the terminal sum is even. The two-position lemma fills the block with the given terminal bit and bridge bit, a contradiction.

It remains to consider two marks with \(u_B=0\). If there are no internal pairs, the two marks are in opposite classes by degree balance. The block is a two-position piece. On each side of it choose the bridge bit to settle the parity equation there, using arbitrary ordinary roles. The exterior sums have opposite parities. Again the two-position lemma fills the block.

If there is an internal pair, every such pair separates the two marks by the observation. We show there is just one internal pair. Two pairs cannot cross, meaning that one has its contacts in different sides of the other. Indeed if \(c,d\) are separated by \(a,b\), every path from \(a\) to \(b\) through the side of \(c\) passes through \(c\), and likewise for \(d\). Otherwise the same connectivity argument as in the observation contradicts separation by \(c,d\). Removing all four leaves four nonempty portions in cyclic order, each bounded by one contact of each pair, since all four contacts are degree two and lie in \(Y\). Each portion has connected complement. At least one portion has no mark, so the observation applies there, a contradiction.

Since there are no crossings, the sides containing the first mark are nested by inclusion. Indeed if both contacts of a second pair lie in such a side for a first pair, the complementary side together with the first pair stays connected upon deleting the second. This gives strict containment. Between two consecutive pairs in that order the intervening set therefore contains no marks and no contacts. Its four outgoing edges all have their inside ends in \(X\), contrary to the same divisibility condition. The set cannot be empty since regular contacts in \(Y\) are nonadjacent.

Let \(c,d\) be the unique internal pair. Each side has two edges to this pair and one mark. Degree balance forces the mark to be in \(X\). Each side is thus a three-position piece, with exterior neighbors \(c,d\) and a distinct vertex of \(Y\) beyond the bridge. These vertices are independent. Contraction to a single \(X\) vertex preserves simplicity, triangle exclusion, the matching property and connectivity of the remainder. The three-position substitution lemma and minimality imply that both sides are singletons. Thus the exceptional block is a four-cycle with two marks in \(X\) and two contacts \(c,d\) belonging to a single terminal \(U\). Its summand in (1) is \(-1\).

**A neighboring incidence for each exceptional block.** Denote the two marked vertices by \(a,b\), and the corresponding external shores of the two bridges by \(S_a,S_b\). Consequence 3 gives \(v(S_a)=v(S_b)=0\) because removing \(c,d\) leaves each shore enlarged by just its adjoining vertex in \(X\). The two contacts of the mate \(u\) of \(U\) must both belong to one shore, say \(S_a\). Since \(c,d\) contribute a pair of identical ordinary bits, \(\delta(S_a)\) and \(\delta(S_b)\) differ. If \(\delta(S_a)=1\), change terminal \(U\) as in Section 1. The split bits at \(u\) toggle the equation for \(S_a\), giving consistency on both components. Therefore \(\delta(S_b)=1\).

The neighbor \(z\) of \(b\) in \(S_b\) cannot be a leaf. Its two labels would be distinct and give a nonzero bridge vector. If \(z\) is a cut contact, choose its terminal bit zero. This terminal is outside the label \(Uu\), so we can also put the ordinary bit zero at \(U\) and one at \(u\). Give \(a,b\) sums zero and three, setting all their bits accordingly. The sums at \(c,d\) are one. At \(z\) put zero on its remaining edge, giving sum one. The residual graph consists of \(S_a\) and \(S_b-z\), both connected. The parity equation in \(S_a\) already holds, with bridge bit zero. Removing \(z\) corrects the equation in \(S_b\) because it removes one odd target, its incoming terminal bit was zero, and the new entering bit is zero. This yields a weighting, a contradiction.

Thus \(z\) has degree three in \(H\). Assign this exceptional block to the incidence of the bridge at \(z\). It is either one of the \(3n_Y\) incidences at singleton degree-three nodes in \(Y\), or one of the \(y_B\) marked incidences in a block satisfying (2). These assignments are distinct and have zero bridge vector.

## 5. Three-leaf paths

We will assign one unit for every three-edge path in the graph of leaves. Available places are the \(F\) unallocated cut contacts, the \(3n_Y\) incidences at singleton degree-three nodes in \(Y\), and the \(y_B\) marked incidences in unexceptional blocks. Each place receives at most one unit. Only nonzero bridge vectors will be used at degree-three vertices, so these uses avoid all assignments from exceptional blocks.

Fix a path on terminals \(0,1,2,3\) with matching edges \(02,13\). Write \(l_i\) for the leaf between \(i,i+1\), for \(i=0,1,2\), and \(x_i\in X\) for its third neighbor. Write \(t_0,t_3\) for the remaining contacts at \(0,3\). Both are cut contacts by consequence 2. Call the two matching labels of this path \(e=02\) and \(f=13\). They have no terminal outside the path.

### The central vertex

Use the following two patterns, with the same conventions as for four-cycles. In both patterns put one on the two edges from the terminal endpoints to \(t_0,t_3\).

| Mode | \(02,13\) | \(l_0,l_1,l_2\) | Bits to \(X\) |
|---|---|---|---|
| I | 00 | 11, 00, 11 | 101 |
| II | 11 | 01, 11, 10 | 000 |

At \(x_1\) give both remaining edges bit one in mode I and zero in mode II. In mode I a coincident \(x_0\) or \(x_2\) is compatible with this prescription. The sum at \(l_1\) is zero or two, respectively, and that at \(x_1\) is two or zero. At \(0,3\) the sums are two. Exactly the parities of \(1,2,l_1\) change. The prescribed comparisons hold and the total parity is corrected.

Remove the three leaves, retaining a connected graph containing \(t_0,t_3\). If deleting \(x_1\) from this graph leaves connectivity, mode I succeeds. Otherwise deletion gives two components and \(x_0,x_2\) both differ from \(x_1\). If \(x_0,x_2\) lie in the same component, switching modes toggles each component equation by one. This proves that \(x_1\) separates \(x_0,x_2\). Its three edges in \(H\) are bridges.

Moreover \(t_0\) cannot separate \(x_1,x_2\). Otherwise changing terminal \(0\) as in Section 1 allows the two orders at terminal \(2\) to toggle the bits at \(l_1,l_2\) on different sides. These are the two sides left after deleting \(t_0,l_0\), and the role forced by \(l_0\) is on the other label. This would give a weighting. Likewise \(t_3\) cannot separate \(x_0,x_1\).

### A small boundary calculation

Delete \(l_0,l_1,l_2,x_1,t_0,t_3\) from \(H\). Write \(a,b\) for the indicators of \(t_0x_1,t_3x_1\), respectively. Call the surviving components chambers. In \(H-\{l_0,l_1,l_2\}\) the three deleted vertices \(t_0,t_3,x_1\) are cut vertices of degree two. Their incident edges are bridges. On contracting the chambers the resulting graph with these three vertices is a tree, and counting edges gives \(n=4-a-b\) chambers. Number the chambers at \(x_0,x_2\) by \(0,1\), respectively.

For each chamber prescribe the old even and odd targets and choose arbitrary ordinary roles at all labels except \(e,f\). The required parity for the sum of the incoming bits from the six deleted vertices is \(\delta\) of the chamber. The resulting vector has even weight since five vertices of \(Y\) were removed and every other label contributes two ones in total.

The following three assignments settle all but at most one of the possible even demand vectors. Number \(l_0,l_1,l_2,t_0,t_3,x_1\) by \(4,5,6,7,8,9\), respectively. Give the edges from \(4,6\) toward their chambers bit zero. At each of \(7,8,9\) use a common bit on its two remaining edges after the following eleven edges have been filled. Denote these common bits by \(u,v,w\), respectively. If two of \(7,8,9\) are adjacent, require their common bits to agree. The eleven edges, in order, are
\[
 02,\ 13,\ 04,\ 14,\ 15,\ 25,\ 26,\ 36,\ 07,\ 38,\ 59.
\]
For any \(u,v,w\) other than \(1,1,1\), use a row with its indicated zero. The final three sums are \(1+2u,1+2v,2w\) in every row.

| Condition | Eleven bits | Sums at \(0,1,2,3,4,5,6\) |
|---|---|---|
| \(u=0\) | 10100101110 | 3022111 |
| \(v=0\) | 01101001110 | 2203111 |
| \(w=0\) | 11011110110 | 2332121 |

Direct comparison shows that each row works. In particular the optional adjacencies between \(7,8,9\) join opposite parities. All the outgoing positions have the old target parity at their sources.

Suppress \(7,8,9\) in the tree on the chambers. The resulting tree has a free bit on each edge, copied along the suppressed path. These are exactly the choices of \(u,v,w\) subject to the adjacency equalities. At every chamber the sum of these incident bits is its incoming bit sum, since the positions from \(4,6\) were given zero. Every even demand vector determines a unique edge assignment by solving from the leaves. Only the all-one edge assignment might fail. In particular when \(a=b=1\) the only possible failure is \((1,1)\).

In a counterexample every chamber must therefore have **zero vector on all labels other than \(e,f\)**. Indeed toggling any such role that changes a chamber gives two different even demand vectors, one attainable. It follows that the two nonleaf bridges at \(x_1\) have vectors supported only on \(e,f\), since their shores are unions of chambers and local vertices carrying no other labels. The xor of these two vectors has both coordinates \(e,f\) equal to one, by the third bridge at \(x_1\) leading to \(l_1\).

### Assigning a unit when at most one adjacency is present

If \(a+b\le1\), one nonleaf bridge at \(x_1\) has a nonzero vector and goes to a neighbor \(z\) other than \(t_0,t_3\). For \(a+b=0\) this follows from the xor. If \(t_0\) is adjacent to \(x_1\), it lies on the branch toward \(x_0\), since it cannot separate \(x_1,x_2\). Thus the other branch contains \(l_2\) as its only occurrence of label \(e\). The case \(b=1\) follows by reversal.

The neighbor \(z\) cannot be a leaf because both branches lead to further vertices of \(X\). If it has degree three in \(H\), assign one unit to this incidence at \(z\). Otherwise \(z\) is a cut contact and must be unallocated. Indeed, if allocated, both its bridge vectors would be supported on labels disjoint from \(\{e,f\}\) by consequence 4. The only cut contacts bearing \(e,f\) are \(t_0,t_3\), and the other labels at the three path leaves are also exhausted by this path. Assign one unit to \(z\).

### Assigning two half units with both adjacencies

Let \(a=b=1\). Chamber \(0\) receives edges only from \(l_0,t_0\), and chamber \(1\) only from \(l_2,t_3\). Their demand is \((1,1)\). Append the two edges \(79,89\) to the eleven listed above. On these thirteen edges, followed by the outgoing positions of \(4,6,7,8\) in that order, use the bit string
\[
                   0000111010110\ 0011 .
\]
It gives sums
\[
             (1,1,2,0,0,3,1,3,1,2)
\]
in vertex order \(0,\ldots,9\). Both demands are met and all internal edges compare correctly. Only \(l_0\) now has the wrong parity among the sources. Give \(x_0\) sum two by putting ones on its other two edges. This is compatible even when \(x_0\) is also the neighbor of \(t_0\), whose outgoing bit is one. Chamber \(1\) is settled. If chamber \(0\) stays connected upon deleting \(x_0\), parity completion succeeds there too. Therefore \(x_0\) separates chamber \(0\) into two parts. In particular it does not neighbor \(t_0\), and each of its three edges in \(H\) is a bridge.

There is no other leaf of \(H\) at \(x_0\). Such a leaf would be one of the two parts by itself. Its two distinct labels are outside \(e,f\), so either role toggles its equation without changing either chamber total. The other part would then also satisfy its equation. The same argument with the reversed path applies to \(x_2\).

At \(x_0\) take the bridge pointing toward the neighbor of \(t_0\) in chamber \(0\). Its vector has both coordinates \(e,f\) equal to one, since the opposite shore contains \(l_0\) and no other occurrence of either label. Its neighbor in \(Y\) is not \(t_0,t_3\) and is not a leaf. Allocate half a unit there, to a degree-three incidence or to an unallocated cut contact as above. Repeat from \(x_2\) toward the neighbor of \(t_3\).

### No place is overused

Every sending vertex in \(X\) has just one leaf of \(H\) attached, belonging to the path for which it sends. This holds at a central vertex by separation, and at an end by the previous argument. Hence each incidence at a degree-three \(Y\) vertex receives at most one assignment. An unallocated cut contact can receive at most two half units, by its degree.

If a cut contact receives a full unit from a path, one of its two bridge vectors is supported only on that path's two labels. The other differs from it by the unit vector of the contact's own label. This last label cannot belong to any three-edge path because all cut contacts of such a path are allocated to leaves. Therefore neither bridge can have a nonzero coordinate from a different three-edge path, ruling out a second assignment. The same path sends just one full unit. This proves the asserted capacity bound.

## 6. Conclusion

Let \(J\) count the exceptional four-cycle blocks. From Sections 4 and 5, distinct available places of total capacity
\[
                         F+3n_Y+\sum_B y_B
\]
receive \(J+p_3\) units in all. By (2), the left side of (1) is at least that capacity minus \(J\), hence at least \(p_3\). Its right side is \(p_3-p_1-3<p_3\), a contradiction. This finishes the proof.

The calculation uses boundary patterns on at most ten local vertices, with no bound on \(G\). It does not treat disconnected \(H\), or cuts having uncut edges on both sides.
