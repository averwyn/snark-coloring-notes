# Arbitrarily large distance does not guarantee an internal repair

This family accompanies [Deep.md](Deep.md). It distinguishes a local problem with prescribed boundary bits from unrestricted edge weighting. All graphs and assignments below are explicit. No enumeration is needed for the proof.

**Theorem.** For every \(n\ge0\) there is a simple connected bridgeless bipartite graph \(C_n\) of girth six, with prescribed sides \(p\) and fixed boundary bits at the contacts of degree two. Its other vertices have degree three. It has \(26\cdot 2^n-6\) vertices and \(10\cdot 2^n\) contacts. A specified cubic vertex is at distance \(n+3\) from the nearest contact.

* Among internal assignments distinguishing all internal edges and using the fixed boundary bits, the exact minimum number of sum parities differing from \(p\) is three.
* Requiring the contact parities alone to remain unchanged makes such a filling impossible, even with arbitrarily many changes on interior vertices.
* The component and boundary data occur at a maximum cut of a simple connected bridgeless cubic graph of girth five. Its uncut edges form an induced matching and its remainder has minimum degree two. If the specified ordinary terminal roles are fixed, then even without any parity restrictions there is no way to distinguish every internal edge of \(C_n\) and every attachment to those terminals.

The last assertion uses one particular choice of ordinary roles. It does not exclude different roles or other changes at the terminals.

## Construction

A two-terminal piece \(U_n(c)\) enters between adjacent vertices \(x,z\) with \(p(x)=c\), \(p(z)=1-c\), using one attachment at each. The vertices \(x,z\) and their edge belong to the exterior, not to the piece. A contact in the piece has one further fixed boundary bit. Reversing sides and complementing every prescribed bit takes \(U_n(0)\) to \(U_n(1)\).

For \(U_0(0)\), use vertices \(y,a,p_1,p_2,t,u,v,r,s\), with side-one vertices \(y,t,v,r,s\) and all others on side zero. Attach \(xy,za\) and include the edges of the paths
\[
       p_1,y,p_2 \qquad
       p_1,t,u,v,p_2 \qquad
       p_1,r,a,s,p_2 .
\]
The five contacts \(t,u,v,r,s\) have boundary bit one.

To form \(U_{n+1}(c)\), add the path
\[
                          x,y,q,b,a,z
\]
with alternating sides, and attach a fresh \(U_n(1-c)\) to the ordered pair \(y,q\) and a fresh \(U_n(c)\) to \(a,b\). Finally \(C_n\) consists of an edge \(xz\) of sides \(0,1\) and two disjoint copies of \(U_n(0)\) between \(x,z\).

Each new path together with its exterior edge is a six-cycle. At the base, the three paths give cycles of lengths six and eight, and the shortest path between \(x,z\) using the base piece has length five. Every new edge lies on a cycle. Any cycle using the interior and exterior of a piece traverses both its attachments, so no cycle shorter than six occurs. The resulting graphs are simple, bridgeless and bipartite. The piece sizes satisfy \(b_0=9\) and \(b_{n+1}=4+2b_n\), and the contact counts double at each step. This gives the asserted orders.

Distances from \(x,z\) to the closest contact through a base piece, ignoring the exterior edge, are three and two respectively. For \(U_1(c)\) both distances are four. At every subsequent step both increase by one, since the new path reaches one endpoint of a child piece after one edge and a child piece cannot shorten the path between its own endpoints. This proves the distance assertion for \(C_n\).

## A forced equality at each piece

For the moment consider \(U_0(0)\). Suppose the four contacts \(t,v,r,s\) must all have odd sum. The same condition follows if each meets a terminal of sum two since the entering bit is one. We do not need a condition at the fifth contact \(u\).

The two internal bits at each of \(t,v,r,s\) must coincide. Denote these four bit values respectively by \(i,j,h,k\). The corresponding contact sums are one plus twice their respective bits. If \(i=j\), then \(u\), whose own boundary bit is one, has the same sum as \(t\) and \(v\). Thus \(i\ne j\).

Each of \(p_1,p_2,a\) has two neighbors among these four contacts. Its sum must be even. If its two contact bits are zero, sum one is excluded by a neighbor of sum one. If both are one, sum three is excluded. If they differ, its sum is one or two, and one is excluded. In particular
\[
 w(yp_1)=i\oplus h,\qquad
 w(yp_2)=j\oplus k,\qquad
 w(az)=h\oplus k .
\]
If either bit at \(yp_1,yp_2\) is one, its corresponding \(p_j\) has sum two. The positive sum of \(y\) cannot then be two, so is odd. If both bits vanish, the two sums at \(p_1,p_2\) are zero and two in some order since \(i\ne j\), again forcing \(y\) odd. Therefore
\[
 w(xy)=1\oplus i\oplus j\oplus h\oplus k
      =h\oplus k=w(az).
\]
The complementary case follows by reversing every bit and sum.

This equality of the two attachment bits propagates through the recursion. At the two ends of \(yq\) the edge \(yq\) contributes equally, as do the two attachments into the corresponding child piece. Hence distinguishing \(y,q\) forces \(w(xy)\ne w(qb)\). The same reasoning at \(ba\) forces \(w(qb)\ne w(az)\). Thus \(w(xy)=w(az)\) for every piece. In the final \(C_n\) both pieces force equal attachments, making the sums at \(x,z\) equal. This proves impossibility with the prescribed contact parities.

## Exactly three exceptions when only internal edges are compared

Define the defect of a piece to be the sum modulo two of its side bits and its fixed contact bits. Do not include the two attachments to its exterior vertices. A base piece has defect zero, as does its complement because there are nine vertices and five contacts. Each recursive step adds two vertices of each side, so all pieces have defect zero. The defect of \(C_n\) is one because its two initial vertices have opposite sides. Every filling has an odd number of parity exceptions.

No single exception suffices. An exception at a vertex of degree at least two whose internal neighbors retain their opposite original parities forces saturation there, as explained in Deep.md. Every edge at that vertex must have bit \(1-p(v)\), and the two remaining bits at each of its internal neighbors must have bit \(p(v)\).

For an exception at any vertex outside the contacts the equality proof above already gives a contradiction. An exception at a contact in \(U_0(0)\) cannot occur at \(t,v,r,s\), since the entering bit one prevents saturation at zero. If it occurs at \(u\), the forced zeros at \(t,v\) contradict their entering bits. The complementary case is identical. In fact even an exception at \(u\) without changing the other four contact parities would still leave the equality proof applicable. This proves the lower bound three.

For the upper bound, any piece can be filled on its original parities if both attachment bits are zero, or if both are one, by the spanning-tree parity rule and zero defect. All its internal edges then compare opposite parities.

We also claim that \(U_n(0)\) admits attachment bits \(1,0\) at \(xy,az\), with sums \(1,0\) at \(y,a\), exactly three parity exceptions and all internal comparisons valid. At the base, give the two internal edges \(tu,uv\) bit one and all other internal edges zero. In the construction's vertex order the sums are
\[
                         (1,0,0,0,2,3,2,1,1),
\]
so the exceptions are precisely \(t,u,v\). In the recursive piece give \(yq,qb,ba\) bits \(0,1,0\). For the child at \(y,q\) use the complement of the claimed filling, with incoming bits \(0,1\) and sums \(2,3\) at its two inside ends. For the child at \(a,b\) use a parity-preserving filling with incoming bits \(0,0\). The four sums on \(y,q,b,a\) are \(1,2,1,0\), respectively. Thus the comparisons to the first child hold directly, and to the second by parity. This proves the claim inductively.

Use the claimed filling in one initial piece of \(C_n\), a parity-preserving filling with attachment bits \(0,0\) in the second, and bit one on \(xz\). The sums of \(x,z\) are two and one. All comparisons hold and only the three claimed exceptions occur.

## A realization at a maximum cut

The contacts of \(C_n\) on each side are even in number because the two initial pieces are identical. Pair them arbitrarily within each side. For every pair \(c_1,c_2\) of side \(d\), add a fresh copy of \(K_4\) with every edge subdivided once. Put its four original vertices \(0,1,2,3\) on side \(1-d\), and the six subdivision vertices, written \(ij\), on side \(d\). Add two new edges \(t_iu_i\), \(i=1,2\), on side \(1-d\). Add the four links
\[
                     t_ic_i,\quad t_id_i,\quad u_ie_i,\quad u_if_i
\]
for each \(i\), using
\[
 (d_1,e_1,f_1)=(01,02,13),\qquad
 (d_2,e_2,f_2)=(23,03,12).
\]
These are all the missing incidences. Each pair adds fourteen vertices, so the completed graph has order \(96\cdot2^n-6\).

The graph is simple and connected. Each \(t_iu_i\) lies on a five-cycle through \(d_i,e_i\) and their common original neighbor, respectively 0 or 3. The two cycles are edge-disjoint and the cycles for distinct added pieces are disjoint. Thus every cut leaves at least \(10\cdot2^n\) edges uncut, attained by the indicated sides. The uncut edges are exactly the \(t_iu_i\) and form an induced matching. Deleting their ends leaves \(C_n\) and the subdivided copies of \(K_4\), with minimum degree two.

Every added link lies on a cycle. For the two links to \(C_n\), use a path in \(C_n\) and a path between their new endpoints through the added piece. For the remaining links use the indicated five-cycle or a path from \(e_i\) to \(f_i\) in the subdivision. Thus the graph is bridgeless. A cycle using both links to \(C_n\) has length at least five since \(c_1,c_2\) are distinct and \(t_1,t_2\) are nonadjacent. A shorter cycle within the added piece cannot use one uncut edge by parity, nor both since their ends induce a matching. With neither uncut edge, \(t_i\) has degree one in that piece and the two subdivision neighbors of \(u_i\) have no common original neighbor. This excludes four-cycles, and the remaining graph is bipartite. The girth is five.

Give \(t_iu_i\) bit \(1-d\) and give both other incident edges at \(t_i\) the desired contact bit. Give the other two edges at \(u_i\) its complement. These are ordinary terminal roles, realizing the fixed boundary bits simultaneously. At the four contacts \(t,v,r,s\) of every base piece of type zero the exterior terminal sum is two. In the complementary case it is one. Thus the forced equality argument applies even if all parities in \(C_n\) are free, provided these exterior bits and sums are fixed and the attachment comparisons are required.

## Independent finite checks

Run \(\texttt{python -B CheckDeep.py}\). The script constructs the first four components and their cubic completions, checks girth, simplicity, connectivity, lack of bridges, the indicated depth, and disjoint odd-cycle certificates of maximality. It tests every possible location of a sole parity exception by forced bits and residual parity feasibility. A separate dynamic program enumerates the two-boundary sum tables and checks all three conclusions about the fillings. None of these finite checks is needed by the proof.
