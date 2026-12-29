# Isolated vertices in a one-sided maximum cut

Let \(G\) be a finite connected simple triangle-free cubic graph. Take a maximum cut with classes \(A,Y\) in which every uncut edge is in \(A\). The uncut edges form a matching \(M\) by a one-vertex switch. Call their endpoints terminals. Write \(H=G-V(M)\), and let \(Z\) consist of the isolated vertices of \(H\). Every vertex of \(Z\) is in \(Y\).

Each terminal has precisely two contacts in \(Y\). Make an auxiliary graph \(R\) on \(Y\) with one edge per terminal joining its two contacts. Every matching edge in \(M\) pairs two edges of \(R\). Call them mates. They have disjoint ends by triangle exclusion. Every vertex of \(Z\) has degree three in \(R\).

**Theorem 1.** If \(H\) has no vertices of degree one, there is a choice of bits \(a_y\) for \(y\in Y\) such that for each matched pair of edges of \(R\) the sum of the bits on their four ends is odd.

**Theorem 2.** If all vertices of \(H\) are isolated, then \(G\) has a binary edge weighting distinguishing the sums at adjacent vertices, with all vertices of \(Y\) saturated. In this case \(R\) is either \(K_4\) or the cube, and \(G\) has order ten or twenty. In particular only the order-ten case can be a snark.

## Maximum-cut conditions

There are no parallel edges in \(R\) having an end in \(Z\). Indeed, switch an isolated vertex of \(H\) and its three neighboring terminals. The terminals are pairwise nonadjacent by triangle exclusion, so all three matching edges are gained and only the three other contact edges are lost. In this new maximum cut the three new uncut edges cannot have a repeated endpoint.

For a subset \(S\subseteq Z\), regard each edge of \(R\) as inside, outside or crossing according to its two ends. Let \(p\) count mate pairs consisting of two crossing edges, and \(r\) count pairs consisting of one inside and one outside edge. Then
\[
                         r\le p.
\]
To prove this switch the vertices of \(S\) and independently optimize the two terminal switches for each matching edge. Each inside edge can have its terminal switched, each outside one left unchanged. A crossing edge always costs one lost contact, whether its terminal is switched or not. For a pair with a crossing, switch exactly one of the two terminals, respecting any noncrossing prescription. This gains the old matching edge. Thus pairs counted by \(r\) gain one, those counted by \(p\) lose one, and the remaining pairs break even. Switching \(S\) affects no edges within \(H\), proving the inequality.

Two consequences will be useful.

* For adjacent \(s,t\in Z\), some mate pair joins the two other incident edges at \(s\) to those at \(t\). Indeed the set \(\{s,t\}\) gives \(r=1\). Both members of a crossing mate pair cannot touch the same vertex.
* In a triangle on \(Z\), each triangle edge is paired with the third edge at the opposite vertex. For the three vertices as \(S\), no two inside edges can be mates. If \(r\) of the three inside edges are paired outside, the remaining \(3-r\) take \(3-r\) of the three crossing edges. This leaves at most \(r/2\) crossing pairs. Hence \(r=0\).

## Consistency of the parity equations

The equations of Theorem 1 are linear over the field of two elements, with right-hand side one on every row. In a dependence among the rows take both edges of every selected pair. Each vertex then has even degree in the selected graph. Vertices outside \(Z\) have degree at most one in \(R\), since \(H\) has no leaves. Every nontrivial selected component is therefore a simple cycle on \(Z\).

We claim that each such cycle has length four. Label its successive vertices \(v_i\), its edges \(e_i=v_iv_{i+1}\), and the third edges at those vertices \(f_i\), with indices taken cyclically. The \(e_i\) are all selected and the \(f_i\) are unselected. Say that \(i\) is marked if \(e_{i-1},e_{i+1}\) are mates. At an unmarked \(i\), the first maximum-cut consequence implies that \(f_i,f_{i+1}\) are mates. A selected edge cannot be paired with an unselected edge.

Suppose the cycle length is different from four. Two consecutive indices cannot both be unmarked. Otherwise \(f_{i-1}=f_{i+1}\) for their common vertex \(v_i\). In a three-cycle this would duplicate a cycle edge. In a longer cycle this gives a triangle on \(v_{i-1},v_i,v_{i+1}\). The second maximum-cut consequence forces \(e_{i-2}\) paired with \(e_i\), and \(e_{i-1}\) with \(e_{i+1}\), contrary to the two unmarked indices. On the other hand, two indices separated by two steps cannot both be marked, since the intervening edge would have two different mates. If there is an unmarked index, both its neighbors would be marked, a contradiction. All indices marked is also impossible. This proves the claim.

The total number of selected edges is divisible by four, so the number of selected equations is even. Every row dependence is compatible with the right-hand side, proving Theorem 1.

When all vertices in \(H\) are isolated, put \(a_y\) on every edge at \(y\). For a matching edge the two sums of the contact bits at its terminals differ by exactly one since their total is odd. Set the matching bit to make the final sums one and two. All comparisons hold because every vertex in \(Y\) has sum zero or three. For general \(H\), the remaining requirement for this construction is that the three neighbors of every \(x\in A-V(M)\) receive nonconstant bits. Theorem 1 alone makes no assertion about these additional constraints.

## Structure in the all-isolated case

Now \(R\) is cubic, simple and connected. To justify connectedness, in a connected graph the crossing edges of a maximum cut form a connected spanning graph. Otherwise switching a component gains all edges to the rest. Here the crossing graph is precisely a subdivision of \(R\).

If \(R\) contains a triangle, let \(s\) be any vertex of it with external neighbor \(t\). The first maximum-cut consequence applied to \(st\) requires the mate of a triangle edge at \(s\) to meet \(t\). By the second consequence, \(t\) must also be the external neighbor of another triangle vertex. Every one of the three external neighbors therefore occurs at least twice. They must all be equal, giving \(R=K_4\).

Suppose \(R\) is triangle-free. At each vertex \(s\), each neighbor \(t\) is met by the mate of at least one of the three edges incident to \(s\), by the first consequence. No mate meets two such neighbors since that would give a triangle. This is a bijection between the incident edges and the neighbors of \(s\). It has no fixed point, so the resulting permutation of the three edge directions at \(s\) is a three-cycle.

For each matched pair \(st,uv\), exactly one end of \(uv\) is adjacent to \(s\) and exactly one to \(t\). They are different ends by triangle exclusion. This defines a four-cycle with the matched pair as opposite edges. Regard these four-cycles as chosen squares. At each vertex the three-cycle permutation gives one chosen square through each pair of incident edges, since every direction points to a different direction and no two point to each other. In particular no two matched pairs define the same square.

Write \(N=|V(R)|\). There are \(3N/4\) chosen squares, each edge in exactly two of them. The square adjacency graph defined by shared edges is connected. All squares at a vertex are linked to one another, and the graph \(R\) is connected. Over the binary field the boundary vectors of the chosen squares have only the all-squares dependence, because the coefficients of the two squares at each edge must agree. These vectors lie in the cycle space, which has dimension \(3N/2-N+1\) by a spanning-tree basis. Consequently
\[
                       3N/4-1\le N/2+1.
\]
Since \(N\) is a multiple of four and \(R\) is triangle-free, \(N=8\).

Take a vertex \(v\) with neighbors \(a,b,c\). The chosen squares through its incident pairs give three further vertices \(d_{ab},d_{bc},d_{ca}\), all outside \(\{v,a,b,c\}\) by triangle exclusion. If two agree, say \(d_{ab}=d_{bc}=d\), the pair of edges \(bv,bd\) lies in two distinct chosen squares. This contradicts uniqueness. Thus the three further vertices are distinct. The eighth vertex must join all three by degree counting. This is the cube.

Finally \(G\) has one vertex for each vertex and each edge of \(R\), giving the two asserted orders. Label the coordinate directions of the cube by \(0,1,2\). Every square uses two directions alternately, so mates have the same direction. For a cube vertex \(v\) let \(h(v)\in\{0,1\}\) denote the parity of its coordinates. Color the contact edge in \(G\) joining \(v\) to the terminal of an edge of direction \(d\) by \(d+h(v)\) modulo three. The three colors at each cube vertex are distinct. The two colors at each terminal before adding its matching edge are \(d,d+1\). Hence the common missing color \(d+2\) at both mates colors that matching edge properly. This proves Tait colorability in the cube case.

In the \(K_4\) case the only possible mates are disjoint edges. Label the four vertices by \(1,2,3,4\). Assign \(\{0,i\}\) to vertex \(i\) and \(\{1,2,3,4\}\setminus\{i,j\}\) to the terminal of \(ij\). This identifies \(G\) with the Petersen graph in its disjoint-pairs representation. The proof of Theorem 2 is complete.
