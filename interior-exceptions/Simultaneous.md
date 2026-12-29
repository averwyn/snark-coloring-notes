# Choosing ordinary roles simultaneously

This supplements the structural decomposition in the companion manuscript
\(\texttt{InteriorExceptions.tex}\) and the local criterion in [Deep.md](Deep.md).
The method does not require a lower bound on the rank of the original matrix of whole-component contact counts.

## Roles and affine equations

Let \(G\) be a simple cubic graph with a cut \(p\). Let its uncut edges \(M\) and the crossing edges among their endpoints \(D\) each be matchings. Write \(H=G-D\). We assume \(H\) is nonempty and has minimum degree at least two. Its contacts are the degree-two vertices, each with one edge to \(D\). These cut hypotheses hold, apart from the conditions on \(H\), at a maximum cut of a triangle-free cubic graph. Indeed a vertex incident to two uncut edges could be switched for an improvement. A two-edge path of crossing edges among matching endpoints would have three distinct uncut edges leaving it by triangle exclusion, so switching its vertices would gain three and lose two.

A label is a connected component of \(G[D]\), a path or an even cycle. Give each uncut edge the common side bit of its two ends. At \(v\in D\) put the same bit \(a(v)\) on its two other edges. These bits must be equal along crossings in \(G[D]\) and opposite along uncut edges. This is consistent because a cycle has an even number of crossings by its cut sides and the types alternate. Choosing one of the two assignments on each label gives the ordinary roles.

Write \(z_L\in\mathbb F_2\) for the choice at label \(L\) relative to a fixed initial choice \(a_0\). Thus \(a(v)=a_0(v)+z_{L(v)}\) modulo two. Adjacent sums on every uncut edge differ by two, and all sums on \(D\) have parity \(p\).

For any set \(U\subseteq V(H)\), let \(d(u)\in D\) denote the matching endpoint adjacent to a contact \(u\). Define
\[
 \begin{split}
 b_U&=\sum_{v\in U}p(v)+\sum_{u\in U\text{ a contact}} a_0(d(u)),\\
 (r_U)_L&=\#\{u\in U\text{ a contact}:L(d(u))=L\}\pmod2,\\
 \Delta_z(U)&=b_U+r_U z.
 \end{split}
\]
All sums in these formulas are binary. Edges of \(H\) joining \(U\) to its complement have not been assigned and are not counted.

For each component \(C\) we seek a valid filling preserving all contact parities and changing at most one internal parity. Necessary conditions for failure are affine equations in \(z\). We give several possible lists below. The use of implications permits adding equations or keeping only some of them.

1. Always include \(\Delta_z(C)=1\). If the value is zero, ordinary parity completion on a spanning tree suffices.
2. Let \(v\) be a vertex such that \(N_C[v]\) contains no contact. If \(C-N_C[v]\) is connected, the component is fillable for every role choice. If that deletion leaves exactly two components, take one \(K\) of them and include
   \[
      \Delta_z(K)=1+p(v)\,|E(K,N_C[v])|\pmod2.
   \]
   Indeed in the deficient case we may give \(v\) the three bits \(1-p(v)\), prescribe the other edges of its neighbors to be \(p(v)\), and apply parity completion. The total discrepancy has been corrected. If the displayed equation fails, both components satisfy their required congruences. These two tests use no bridgelessness.
3. Suppose \(C\) is bridgeless. For every vertex of distance at least three from the contacts, the local theorem gives either unconditional success or an adjacent pair \(x,z'\) whose deletion leaves two shores \(U,V\) with
   \[
                        \Delta_z(U)=\Delta_z(V)=0 .
   \]
   Include these equations in the latter case. Here \(z'\) is a vertex and \(z\) is the role vector. The adjacent pair is determined by the structure of \(C\), independently of \(z\). One may include the tests of item 2 for the other two neighbors as well.
4. In the tree of pairs from \(\texttt{InteriorExceptions.tex}\), write \(P\) for the set of original vertices in a part, excluding all paired vertices, and let \(h_P\) be its degree in the tree. Include
   \[
                        \Delta_z(P)=h_P-1\pmod2.                 \tag{1}
   \]
   Indeed choose one incident tree edge as the parent edge. The shore facing \(P\) has defect zero. It consists of \(P\), the \(h_P-1\) other incident pairs and the branches beyond them. Each of these other pairs has one vertex on either side of the cut, contributes one and has no contacts. Each branch contributes zero by item 3. This proves (1), including parts with no original vertices. If there are no pairs, (1) for the unique part reduces to item 1. The equations on all parts also imply the shore equations by summing on a subtree and including its internal pairs.

## Independent selections

Write each necessary equation as \(r z=\eta\). Discard any component whose list is inconsistent, as no choice of roles can fail there. In each remaining list discard tautologies. If a list becomes empty, the following test offers no guarantee for that component.

**Theorem.** Suppose for every subcollection of the remaining components, the coefficient rows in their lists together span at least as many dimensions as there are components in that subcollection. Then \(G\) admits a valid weighting using ordinary roles, keeping all contact parities and making at most one interior parity change per component of \(H\).

Indeed choose one row from each list with all chosen rows linearly independent. Here is the independent representatives argument for completeness. For a nonempty proper subcollection attaining equality, first solve it by induction and quotient by the span of its rows. Applying the rank condition to unions with that subcollection verifies the condition in the quotient. If no such subcollection exists, take any nonzero row from one list and quotient by that row. All remaining nonempty subcollections previously had at least one spare dimension. This proves the selection by induction, including the immediate one-list case.

For every chosen equation impose instead \(rz=1+\eta\). Independence gives simultaneous solvability. At least one necessary equation for failure is now false in each list. Thus all components admit the required fillings. All comparisons between \(D\) and \(H\) hold by opposite parities. This proves the theorem.

There is a stronger consistency test if the selected rows are dependent. It suffices that for every dependence among the selected rows the corresponding values \(1+\eta\) sum to zero. This is precisely consistency of the simultaneous modified equations. One may also select a nonzero linear combination of rows within each list and use the same combination of their right-hand sides, since failure implies every such combined equation.

## A numerical condition from disjoint parts

Suppose each remaining list supplies at least \(r\) nonzero rows coming from pairwise disjoint vertex sets in that component. Suppose every label has at most \(r\) contacts in total. Then the theorem applies.

Indeed, any \(k\) lists supply at least \(rk\) nonzero rows with each column supported on at most \(r\) rows, by disjointness. The union of the supports of a column basis must include every nonzero row. Thus the rank is at least \(k\). In particular the partition into the parts of (1) can be used directly. For an induced matching of uncut edges one can use \(r=4\). For labels each consisting of a single edge or a path on four vertices one can use \(r=6\). These are sufficient counts, not necessary ones.

## Changing roles on all cubic completions in DeepFamily.md

Consider any pairing of the contacts by side in the completion of [DeepFamily.md](DeepFamily.md). The obstruction there used a fixed choice of ordinary roles. The following different choice works for every depth and every such pairing.

Give all \(t_i\) attachment bits zero and all \(u_i\) attachment bits one. The edge \(t_iu_i\) on the side opposite to the paired contacts of side \(d\) has bit \(1-d\). Its endpoint sums are \(1-d\) and \(3-d\), as required. At each subdivided \(K_4\), the three incidences from each of its two labels have bits \(0,1,1\). Their total is four and the required parity sum is \(4(1-d)+6d\), which is even. Each such component therefore completes by parity. The odd number of incidences per label does not allow treating the label columns there as zero.

All boundary bits of the central component \(C_n\) are now zero. Its number of side-one vertices is odd, since it consists of two identical pieces and the two initial vertices of opposite sides. There is a base piece \(U_0(0)\) at every depth, obtained by taking the child at \(a,b\) at every recursive step. Denote the edge at which this base piece enters by \(xz'\), with \(p(x)=0\) and \(p(z')=1\). Deleting this pair leaves the base piece \(U\) and a connected exterior \(V\). This follows directly from the construction, since removing an adjacent pair on one of the added six-cycles leaves a path through the other four vertices. At depth zero the other base piece supplies the exterior.

The base piece has five side-one vertices and hence defect one. Since the central component and the pair \(x,z'\) each have defect one, the exterior \(V\) also has defect one. Each of the two vertices of the selected pair has one neighbor in each shore, and all three neighbors of \(x\) are noncontacts. Give \(x\) three ones and all other incidences at its neighbors zero. The new sum at \(x\) is three, and each of its neighbors has sum one. The remainder on each shore is connected after removing its neighbor of \(x\). Indeed each shore had only two exits and deletion of that neighbor alone does not disconnect the bridgeless subcubic graph \(C_n\). Each removed neighbor had side one, so the remaining defect on each shore is zero. All incoming bits there are now zero. Parity completion works independently in both remainders.

Every comparison holds, with just \(x\) changing parity in \(H\). This is the minimum for these new roles by the odd total in \(C_n\). It is also the minimum over all ordinary roles on this cut. Indeed any ordinary role choice with no change in \(H\) would require even input on every subdivided \(K_4\). A label with bit \(b_i\) at \(t_i\) contributes \(b_i+2(1-b_i)\equiv b_i\) there, so the two bits \(b_i\) for a pair of contacts must agree. This forces an even total input on \(C_n\), again contradicting its odd number of side-one vertices.

## A single change at a matching endpoint

If a terminal is allowed to change parity, the minimum number of exceptions in \(H\) on this same cut is zero. Start from the new ordinary roles above. Take any side-one contact \(c_i\) of \(C_n\) and its matching edge \(t_iu_i\), on side zero. Set this matching edge and both attachments of \(t_i\) to one. Give the attachments of \(u_i\) bits zero and one. These terminals now have sums three and two, respectively. There is a single incoming one on \(C_n\). The corresponding label sends \(1+0+1=2\) into its subdivided \(K_4\), so this component still receives four ones.

Prescribe zero on both internal edges at each of \(c_i,d_i\), the contacts of \(t_i\). These contacts have sum one and retain their prescribed parity. Removing either contact from its own component leaves a connected remainder, because each component is bridgeless and subcubic. Both total congruences hold, and removing the prescribed contacts preserves them. Spanning-tree completion gives the required assignment. The only change anywhere is the parity of \(t_i\). One change in the whole graph is necessary since \(C_n\) has odd side-one count, all subdivided copies have even side-one count, and the terminals come in pairs on the same side.
