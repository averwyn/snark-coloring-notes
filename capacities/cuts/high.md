# A cut result with no condition on the bipartite remainder

Use the notation \(P_k\) for a bit labeling of a simple cubic graph with unequal sums at adjacent vertices in which mixed vertices (those with sums 1 or 2) induce paths of order at most \(k\).

**Theorem.** Let \(G\) be a connected triangle-free simple cubic graph. In a maximum cut with sides \(A,B\) let \(a,b\) count the uncut edges on these sides, with \(a\le b\). Assume every edge cut with cycles on both sides has size at least \(3b+4a+1\). If \(b\ge 7a+3\), then \(G\) has \(P_4\). If the uncut edges form an induced matching then \(b\ge 4a+3\) suffices and gives \(P_3\). When \(a=0\) we get \(P_2\). No conditions are imposed on the graph remaining after deletion of all uncut endpoints.

**Proof.** A maximum cut has a matching of uncut edges by the single vertex switch. The crossing edges induced on their endpoints are also a matching. Otherwise a three-vertex path of crossing edges would have three different uncut edges leaving it, since triangles are forbidden. Switching its vertices gains three and loses two. The graph has girth at least \(3b+4a+1\). Indeed a shortest cycle of length \(g\le3b+4a\) would be chordless, and by the cut hypothesis the remaining vertices would be a forest with boundary \(g\). The graph would have order at most \(2g-2\). This is impossible for \(g\ge5\) since the distance-two tree at a vertex for \(g=5\) and its larger-radius analogues give \(1+3(2^{(g-1)/2}-1)\) for odd \(g\) and \(2(2^{g/2}-1)\) for even \(g\), each greater than \(2g-2\). For \(g=4\) this would give at most six vertices, forcing the bipartite graph \(K_{3,3}\), contrary to \(b>0\).

## The independent set

The set \(S\) will consist of every vertex of \(A\) outside the \(a\) uncut pairs and exactly one vertex of each such pair. We first choose which endpoint of each pair will stay outside \(S\). Contract the uncut pairs on both sides for this choice only. Keep the bipartite incidence graph of the \(a\) contracted pairs against all contracted or single vertices on side \(B\). Each cycle in this multigraph would use at most \(a\) vertices on either side, lifting to a cycle of length at most \(4a\) in \(G\), even in the case of a double edge. Hence it is a forest. Root each of its nontrivial components at an \(A\)-pair. At any nonroot \(A\)-pair put in \(S\) the endpoint incident with its parent link. For a root use either choice. Consequently every single \(B\) vertex and every uncut \(B\)-pair has at most one neighbor outside \(S\) on side \(A\).

Thus a remaining \(A\) vertex having no neighbors on a \(B\)-pair gives a three-vertex path. If it meets a \(B\)-pair, it meets exactly one of its endpoints and has only one such pair by the crossing matching property. This gives a path of order four. The rest are \(B\)-pairs and singletons. Let \(c\le a\) count the four-vertex paths. In the induced matching case \(c=0\). The counts of paths of orders one through four are
\[
                    s_0,\quad b-c,\quad a-c,\quad c .
\]
The mixed vertices are to be exactly these paths. There are \(m+2\) links to \(S\) on a path of order \(m\).

## The sufficient rank condition

For clarity we include the needed fixed-set criterion. Write one variable on each vertex of \(S\), used on all its incident edges. On a remaining path alternate reference bits, and let \(z_i\) be the sum modulo two of the attached variable and the reference bit of the path vertex on link \(i\). We need the word \(z\) to have weight one or one less than its length. Indeed, choose the majority bits on the path alternating so one link disagrees. Orient the path toward that link and give each internal edge the majority bit of its head. Then its tail receives its minority bit. All comparisons hold, including comparisons to \(S\).

Impose the parity row \(\sum z_i=1\) on each two- or four-vertex path. For two-vertex paths this suffices. The total number of these mandatory rows is \(b\). For other constraints use the following nonmandatory families. Each singleton has quota one. Each three- or four-vertex path has quota three, in addition to any mandatory row. For any set \(I\) of families, let \(s,t,u\) count its singletons, three-vertex and four-vertex paths. It suffices that the joint rank of all mandatory rows and all pair differences within the families of \(I\) be at least
\[
                        b+s+3t+3u.                              \tag{1}
\]

Here is a short proof of sufficiency. The empty family gives independent mandatory rows. In the quotient by those rows map each formal even-weight word space on link positions to its coefficient rows in the variables. For a four-vertex path also quotient its formal space by the all-ones word, as this maps to its mandatory row. Denote the formal spaces by \(V_i\), with dimensions equal to their quotas plus one. Forms \(x_j+x_k\) for distinct positions span their duals, since any common zero is constant. Let \(K\) be the kernel of the sum map from the direct sum of all \(V_i\) into the quotient row space. Condition (1) gives \(\dim(K\cap\bigoplus_{i\in I} V_i)\le |I|\) for every \(I\). If there are \(f\) families and \(d=\dim K\), the restrictions to \(K\) of the forms from a subfamily \(J\) have rank at least \(d-f+|J|\), by taking the annihilator. Add the same \(f-d\) independent auxiliary directions to each list of forms. The independent representative theorem yields one independent choice per family. At least \(d\) of these choices are original forms, so they span \(K^*\). Replacing auxiliary choices arbitrarily by original forms preserves this spanning property.

The sum map is now injective on the sum of the kernels of the selected forms. For the chosen pair of positions \(j,k\) impose \(z_j+z_k=1\) and impose equality of all the other entries of that word. The coefficient rows span the kernel of \(x_j+x_k\) modulo the mandatory rows. Their internal constants are consistent, as witnessed by the word with a single one at \(j\). Joint independence of the kernel bases modulo the mandatory rows ensures consistency after substituting the actual variables, even for repeated contacts. These equations give the required weights. This proves the sufficient condition.

## Verifying the rank

Put \(p=|S|\). Counting the incidences of \(S\) shows
\[
       p=s_0+\frac{4b+5a-3c}{3}
         =s_0+3a+b+L,\qquad L=(b-4a)/3-c\ge1.
\]
For a given \(I\) form the graph on all of \(S\) and the paths in \(I\), using their path edges and all their links. In each component \(C\) use counts \(p_C,s_C,t_C,u_C\) as above and set
\[
                    r_C=p_C-s_C-3t_C-4u_C .
\]
The pair differences have rank \(\sum_C(p_C-1)\) by spanning trees on their glued variable sets. A selected four-vertex path has its mandatory coefficient row already in this span. Compress to one coordinate per component by summing coefficients within it. Let \(q\) be the rank of the resulting rows for the \(b-u\) remaining mandatory paths. Condition (1) becomes
\[
                   \sum_C(r_C-1)\ \ge\ b-u-q.                    \tag{2}
\]
For every component,
\[
               |\delta(C)|=3r_C+4t_C+6u_C.
\]
For a tree component, counting edges gives \(p_C=1+2s_C+4t_C+5u_C\) and \(r_C-1=s_C+t_C+u_C\).

If a cyclic component \(C\) has \(r_C\le b-u\), then its boundary is at most \(3b+4a\). Its complement is a forest by hypothesis. Contract all the other selected components in that forest and contract each unselected path separately. The result is a bipartite forest on the other components and unselected paths. Each other component has degree at least three, because every link leaving it goes to an unselected path, and the original component is an induced tree in a cubic graph. The rows of component incidences against all unselected paths have full rank on the other components. Indeed a nonempty set of such components has at least as many neighboring paths by the forest edge count. A matching covering those components gives a nonsingular minor over \(\mathbb F_2\), because a forest contains no alternating cycle and that matching on the minor is unique.

If the total number of components is \(j\), the rank \(q\) is therefore at least
\[
                 j-1-(s_0-s)-(a-c-t),
\]
since only the unselected singletons and three-vertex paths have no mandatory row. This suffices for (2). Explicitly, subtracting \(b+s+3t+3u\) from \(p-j+q\) gives at least \(L-1+2(a-c-t)+3(c-u)\ge0\).

If there is a cyclic component and every cyclic component has \(r_C>b-u\), its allowance \(r_C-1\) already covers \(b-u\). All other allowances are nonnegative.

Finally suppose that all selected components are trees and (2) fails. Then the kernel of the \(b-u\) projected mandatory rows has dimension greater than \(s+t+u\). By forcing \(s+t+u\) specified coordinates to zero, obtain a nonzero dependency supported on at most \(b-u-s-t-u\) mandatory paths. In the incidence multigraph between these paths and the selected tree components, each such path has degree at least four and each used component has positive even degree. Hence there is a cycle, including possibly a double edge. It lifts to a simple cycle of \(G\), using the unique connector in each selected tree and the appropriate segment of each unselected path.

To bound its length, contract every original mixed path and count each traversal from one variable to another across a path of order \(m\) by at most \(m+1\) edges. Inside a selected tree no path can be traversed twice, since its contraction is a vertex of a tree. The selected paths contribute at most \(2s+4t+5u\) and the unselected mandatory ones at most \(3(b-u-s-t-u)+2(c-u)\). The sum is at most \(3b-s+t-3u+2c\le 3b+2a\), contradicting the girth. This proves (2) and the theorem.
