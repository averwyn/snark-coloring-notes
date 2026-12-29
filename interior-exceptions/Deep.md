# An internal parity change in a bridgeless bipartite component

## Local theorem

Let \(C\) be a finite connected simple bridgeless bipartite graph with sides specified by \(p:V(C)\to\{0,1\}\). Every vertex has degree two or three. Give every vertex of degree two one boundary edge with an arbitrary prescribed bit, counting that bit in its sum. Call these vertices contacts. Distances below are measured within \(C\).

**Theorem.** Suppose there is a vertex \(x\) at distance at least three from every contact. This includes the case with no contacts. We seek an assignment of the internal bits with unequal sums at adjacent vertices of \(C\) and with the prescribed parities \(p\) everywhere except possibly at one vertex of \(N_C[x]\). Such an assignment exists unless *all* of the following conditions hold. When they all hold no such assignment exists.

1. The total defect \(\Delta(C)\), defined below, equals one.
2. The auxiliary multigraph on the components of \(C-N_C[x]\) consists of two vertices joined by a single edge, with one loop at each vertex. Denote by \(z\) the neighbor of \(x\) corresponding to the joining edge.
3. Both components \(U,V\) of \(C-\{x,z\}\) have defect zero.
4. For each of the two neighbors of \(x\) other than \(z\), deletion of its closed neighborhood leaves a component separated from \(z\) that fails test (1) below. There is at most one such separated component for each of the two neighbors.

In particular, a single internal exception always suffices under the distance condition when no edge at \(x\) has an adjacent pair of endpoints whose deletion disconnects \(C\). No restriction on four-cycles is needed. The family at the end shows that the distance condition alone cannot suffice, even when the distance is arbitrarily large.

All comparisons claimed in the local theorem are internal. Boundary comparisons follow when the exterior sums have parity opposite to the contact parities.

For \(U\subseteq V(C)\), write
\[
 \Delta(U)=\sum_{v\in U}p(v)+
              \sum_{\text{boundary edges of }C\text{ at }U} w(e)
              \pmod 2 .
\]
Here internal edges between \(U\) and \(C-U\) do not enter the definition.

## Preparing a single exception

On a connected graph with fixed incoming bits, prescribed parities can be realized precisely when their total is congruent to the incoming sum. Solve along a spanning tree starting at the leaves after giving the other edges arbitrary bits. Thus if \(\Delta(C)=0\), we are done by bipartiteness. Assume \(\Delta(C)=1\).

For any \(v\in N_C[x]\), let \(c=p(v)\). All vertices of \(N_C[v]\) have degree three. Put bit \(1-c\) on all three edges at \(v\) and bit \(c\) on the other two edges at each neighbor. Its neighbors are independent. The sum at \(v\) is \(3(1-c)\), of parity \(1-c\), while its neighbors have sum \(1+c\) and their original parity \(1-c\). These sums differ along the edges at \(v\). All further comparisons follow from the original opposite parities.

This pattern is necessary when \(v\) is the only exception. Indeed, after the change its sum has the same parity as all its neighbors. If this parity is odd and its sum is one, then each neighbor must have sum three, which would require every incident bit to be one. If the parity is even and its sum is two, each neighbor would require sum zero. Both cases are impossible. This argument also forces saturation at a contact if that contact is the only exception, since it still has two internal neighbors of its new parity.

For each component \(K\) of \(C-N_C[v]\), the required test is
\[
                      \Delta(K)=c\,|E(K,N_C[v])|\pmod2.             \tag{1}
\]
The sum of all these congruences holds automatically, because the single change at \(v\) corrects the total, and all vertices already filled meet their new targets. In particular a connected remainder suffices, and if there are two components we need check only one.

## The six edges out of \(N_C[x]\)

A bridgeless connected subcubic graph of order at least two has no cut vertex. Indeed every component after removal of a cut vertex would need at least two edges back to it. We will use this property for \(C\) throughout.

Write \(y_1,y_2,y_3\) for the neighbors of \(x\). There are six edges from them to \(C-N_C[x]\), two at each \(y_i\). Call them arms. The far endpoints within any one pair of arms are distinct by simplicity, but endpoints of arms at different \(y_i\)'s can coincide. All far endpoints have degree three by hypothesis.

If the remainder is connected, take \(v=x\). Otherwise form a multigraph on its components with one edge per \(y_i\), joining the components of its two arms, allowing a loop. This multigraph is connected since \(C-x\) is connected. Each degree is at least two by bridgelessness, so the possible degree lists are \((2,2,2),(2,4),(3,3)\).

A component meeting just two arms has distinct arm endpoints. Otherwise the common endpoint has one further edge, necessarily a bridge. Removing either of these endpoints leaves that component connected. Indeed every remaining piece would have to meet the other attachment since deleting one vertex does not disconnect \(C\). We use the same observation for any number of arms. Every piece after deleting an arm endpoint has an attachment at a surviving endpoint, unless that entire component was removed.

### Three components of degree two

The multigraph is a triangle. Use \(v=y_1\). Besides \(x,y_1\) this deletes one arm endpoint in each of two components. Both stay connected and retain their other attachments, and the third component joins them through \(y_2,y_3\). Hence \(C-N_C[y_1]\) is connected.

### Two and four arms

Call the components \(A,B\), respectively. The multigraph has two edges between them, say \(y_1,y_2\), and a loop \(y_3\) at \(B\). Write \(a_i\in A,b_i\in B\) for the endpoints at \(y_i\) for \(i=1,2\). Let \(r,t\) be the distinct endpoints at \(y_3\).

Suppose first that \(b_1\ne b_2\). Consider the connected graph \(B^+\) formed from \(B\) by adding \(y_3\) and its two arms. For \(i=1,2\), putting \(v=y_i\) leaves \(A-a_i\) connected and attached through the other \(y_j\) to \(b_j\). If this fails to give a connected remainder, \(B^+-b_i\) must be disconnected. Each piece must contain \(b_j\) or \(y_3\). Indeed \(B^+\) attaches to the exterior only through \(b_1,b_2\) and the edge \(y_3x\), and \(C-b_i\) is connected. Hence \(b_i\) separates \(b_j\) from \(y_3\) in \(B^+\). This cannot hold for both \(i\), as a shortest path from \(y_3\) to the nearer of \(b_1,b_2\) avoids the other. This also deals with coincidences between a \(b_i\) and \(r\) or \(t\).

Now let \(b_1=b_2=b\). The test at \(v=x\) on \(A\) is \(\Delta(A)=0\) by (1). If it fails, take \(v=y_1\). The new remainder has two components. One is \((A-a_1)\cup\{y_2\}\), which is connected because \(a_1\ne a_2\). The other is \(B^+-b\), connected since \(b\) has degree one in \(B^+\). The first component has four edges to the deleted neighborhood, two at \(a_1\) and two at \(y_2\). Its value of \(\Delta\) is
\[
                       \Delta(A)+p(a_1)+p(y_2)=1+1=0
                       \pmod2.
\]
Neither \(a_1\) nor \(y_2\) is a contact. Thus (1) holds there and also in the other component.

### Three arms each, with three edges between the components

Call the components \(A,B\) and let \(a_i,b_i\) be the endpoints of the arms from \(y_i\) in \(A,B\).

If all \(a_i\) coincide, \(A\) is a single vertex, by degree three. Use \(v=x\). Its three prescribed incoming bits on \(A\) all equal \(p(x)=p(a_1)\), so (1) holds. The same reasoning applies in \(B\).

If exactly two \(a_i\) coincide, say \(a_1=a_2\ne a_3\), take \(v=y_3\). All pieces of \(A-a_3\) must meet \(a_1\), so this graph is connected. Both \(y_1,y_2\) attach there. Every surviving piece of \(B-b_3\) attaches to one of \(y_1,y_2\), proving connectivity. The argument is symmetric if the repetition occurs in \(B\).

It remains that the three endpoints on each side are distinct. At most one of \(a_1,a_2,a_3\) can disconnect \(A\) upon deletion. Any such endpoint would have to separate the other two from each other. Among three distinct vertices in a connected graph at most one separates the other two, as is seen in a minimal tree joining them. The same holds in \(B\). Choose \(i\) avoiding these at most two exclusions. Then \(A-a_i\) and \(B-b_i\) are connected and still joined through the other two \(y\)'s. Take \(v=y_i\).

### Three arms each, with one edge between the components

Write \(z\) for the neighbor of \(x\) giving the edge between the two components, and \(y_A,y_B\) for the neighbors giving loops at \(A,B\). Write \(a,b\) for the neighbors of \(z\) in \(A,B\). The two components of \(C-\{x,z\}\) are \(U=A\cup\{y_A\}\) and \(V=B\cup\{y_B\}\). The only attachments of \(U\) are \(y_Ax,az\). Similarly those of \(V\) are \(y_Bx,bz\).

With \(v=x\), the part \(U-\{y_A\}\) is connected, and (1) on that part reads
\[
                 \Delta(U)+p(y_A)=3p(x)=p(x)\pmod 2 .
\]
With \(v=z\), the part \(U-\{a\}\) is connected, since \(C-a\) is connected and only \(y_A\) still attaches to the exterior. Its three outgoing edges to \(N_C[z]\) are the edge \(xy_A\) and the two edges inside \(U\) at \(a\). Thus (1) there reads
\[
                 \Delta(U)+p(a)=3p(z)=p(z)\pmod 2 .
\]
The other part on the \(V\) side is connected in either case for the same reason. Both tests require \(\Delta(U)=1\), since \(p(a)=p(x)\) and \(p(y_A)=p(z)=1-p(x)\). The total defect condition gives \(\Delta(V)=\Delta(U)\). This proves condition 3 as the exact obstruction at the two ends of \(xz\).

For \(v=y_A\), write \(p_1,p_2\) for its two neighbors in \(A\). Delete \(x,y_A,p_1,p_2\). The surviving vertices on the \(V\) side remain connected to \(z\), as does the component of \(A-\{p_1,p_2\}\) containing \(a\), if \(a\) survives. All components separated from \(z\) attach only to \(p_1,p_2\), using at least two edges each by bridgelessness. If \(a\) lies among \(p_1,p_2\), only three edges from that pair lead to the remainder of \(A\). Otherwise there are four, but at least one reaches the component containing \(a\) by connectedness of \(A\). Thus at most one component \(T\) is separated from \(z\), with either two or three edges to the deleted neighborhood. It is the only additional test required in (1). The same argument applies to \(y_B\). This proves the theorem.

## Simultaneous application

Suppose a prescribed cut of a cubic graph has uncut edges forming a matching. Use any consistent assignment on the matching endpoints giving their original sum parities and distinguishing their uncut edges. For instance, put \(p(v)\) on the uncut edge at \(v\) and give both other edges there a common bit \(a(v)\). Require \(a\) to be opposite across uncut edges and equal across crossing edges between matching endpoints. This example applies when the crossing edges among the matching endpoints are themselves a matching. A path causes no consistency condition, and on a cycle the number of uncut edges is even since the number of crossing edges is even and the types alternate.

Apply the local theorem independently in every deficient remainder component satisfying its hypotheses and avoiding the obstruction, and solve the other components of defect zero by parity. If all deficient components are covered this gives a valid weighting with exactly one interior exception per deficient component. Each attachment comparison holds because its two ends keep opposite parities.

The companion [DeepFamily.md](DeepFamily.md) gives arbitrarily deep examples meeting the obstruction. Its scope is a fixed set of boundary choices, including a realization by ordinary roles at a maximum cut.
