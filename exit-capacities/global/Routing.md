# A fixed cyclic cut bound for arbitrarily many defects

This is a second consequence of the two-sided rank criterion. It uses only the notation and local hypotheses of TwoSides.md, through its Theorem 1. It does not need the numerical cut bound in its Theorem 2.

Write \(L\) for the ordinary incidence graph, with the variables on one side and the ordinary triple vertices \(X\) on the other. Assume every variable has at least two ordinary neighbors. Thus every contact of an arm, a \(B\)-defect or the exit when \(r\in B\) occupies a different variable. Retain
\[
  D=(b-a+p_A+2p_B)/3,\quad \tau=\mathbf 1_{r\in B},\quad
  f=a+b+\tau,\qquad D\ge1+\tau.
\]

**Theorem.** Fix \(j\in\{0,1,2\}\). In each of the \(2a\) quartets, start two paths at any two of its four contacts. If \(r\in B\), additionally start \(j\) paths at each of the two contacts of \(r\). Require all paths to be edge-disjoint within \(L\), and end them at distinct contacts of \(B\)-defects. No pairing is prescribed. Suppose every cut in \(L\) separating two cycles has size at least
\[
                 \lambda=4+\left\lfloor(2-j)2\tau/3\right\rfloor+
                       \mathbf1_{\{(2-j)\tau>0\}} .
\]
Equivalently take \(\lambda=6,5,4\) for \(j=0,1,2\) if the exit lies in \(B\), and \(\lambda=4\) if the exit lies in \(A\). Then both isolated types attain capacity four for an exit in \(B\), and a saturated assignment exists for an exit in \(A\). All mixed paths have order at most three.

In particular when the local and routing conditions hold in the orientation with fewer defects in \(A\), breaking ties to put \(r\) in \(A\), the numerical assumption \(D\ge1+\tau\) is automatic. Indeed if \(r\in A\) then \(D\) is a positive integer. If \(r\in B\), then \(b-a\ge1\) and \(p_A+2p_B\ge3\). Thus an unsaturable exit under these hypotheses must lie on the side with strictly more defects and has both capacities four. The conditions require no chosen decomposition into graph blocks. The paths can be tested by a single integral flow, with one unit of edge capacity in \(L\), supply two per quartet, supply \(j\) per exit contact and demand at most one per target.

## Proof

Suppose the rank condition fails for selected lists \(I\). Use the weight distribution of the proof of Theorem 2 in TwoSides.md. The calculation preceding its cut estimates uses no cyclic cut hypothesis. For clarity, the following are the facts we need from that calculation.

1. With \(c\) components and \(u\) omitted lists, \(c-1\ge u+1\). Thus the graph on variables and ordinary triples outside any fixed component contains a cycle. Its variables outnumber its triples and all have at least two neighbors there.
2. There is a component \(C\) of excess weight, carrying more than \(4(k-1)\) units, with \(p\) variables, \(x\) triples, \(h\) quartets and \(k=p-x-h\). Such a component cannot be a tree in the full incidence graph.
3. Let \(t,w,s\) count contacts at its variables from marked \(B\)-defects, the marked exit and marked omitted quartets respectively. Let \(e=3k-h-t-w-s\) count the unused positions other than these contacts. Then
\[
                 t+\tfrac52s+4e < 2h+12+2w.                       \tag{1}
\]
Indeed each marked quartet already selected contributes at most two, so the excess requires \(4(k-1)<2h+t+2w+s/2\).

We claim that \(C\) contains a cycle even after its quartets are removed. If it does not, \(h\ge1\) by fact 2. Its ordinary forest has \(p+x\) vertices and \(3x\) edges, giving \(p\ge2x+1\). Also \(p\ge4h\), as the selected quartet contacts are distinct. Its weight is at most
\[
                  2h+(p-4h)+\min(2,p-4h).
\]
Here only marked root contacts can contribute an extra unit beyond one at any remaining variable. If \(h\ge2\), then \(3p-4x-2h\ge p+2-2h\ge6\). The same holds for \(h=1,p\ge6\) or \(h=1,p=4\) using \(x\le1\) in the latter case. Consequently \(p-2h+2\le4(k-1)\), a contradiction. For \(h=1,p=5\), use the bound with \(\min(2,p-4h)=1\), giving weight at most four while \(k\ge2\). This proves the claim.

The ordinary vertices of \(C\) now give a cut in \(L\) with a cycle on each side. Every crossing edge goes from an inside variable to an omitted ordinary triple and consumes one position in \(e\). Route the paths starting in the selected quartets of \(C\) and at its marked root contacts. A path ending outside consumes one of these crossing positions. A path ending inside uses either a position counted in \(t\), or one of the other positions in \(e\) at an unmarked target. The crossing edges and target positions are disjoint resources. Thus
\[
                  2h+jw\le t+e.
\]
Together with (1) this gives \(3e<12+(2-j)w\le12+2(2-j)\tau\). The cyclic cut has size at most \(e\), strictly less than the stated integer threshold. This contradiction proves the result.

## An explicit family

Let \(n\ge7\) be odd. The cubic graph \(J_n\) has vertices \(x_{pq},y_{pq}\) indexed modulo \(n\). Join \(x_{pq}\) to \(y_{pq},y_{p+1,q},y_{p,q+1}\). This graph is simple and connected. It has girth six since all six directed differences of its three displacement vectors are distinct and it has the hexagonal faces.

Every cut separating two cycles has size at least six. To verify this, let \(b_i\) count cut edges in the three displacement directions. Each pair of directions gives \(n\) disjoint cycles of length \(2n\), so the three counts have the same parity. The directions may be permuted by shifting the \(y\)-labels to put a chosen displacement first and changing coordinates by the other two displacement differences. These form a basis modulo \(n\).

For an even nontrivial cut of size at most four at least one count is zero. Contract that perfect matching to obtain the square torus. A cut of size at most four there isolates a single vertex on some shore. Indeed a mixed row or column consumes at least two crossing edges. If all rows or all columns are constant, a nontrivial cut already has size at least \(2n\). Otherwise there is one mixed row and one mixed column, and all entries outside their intersection are forced equal by the other rows and columns. The original two vertices on the small shore form a single edge.

For an odd cut of size at most five, two directions have count one. Among their cycles there is just one mixed cycle. All the other cycles have the same color, since adjacent monochromatic cycles of different colors would force \(n\) crossing edges in the third direction, and removing one cycle from the cyclic order of the rows leaves a connected path. Each vertex of the exceptional color on the mixed cycle contributes one crossing edge of the third direction, hence there are at most three such vertices. Again one shore has no cycle. This proves the bound. Subdividing every edge once preserves it. Any cut separating cycles in the subdivision induces a cut separating cycles on the old vertices with no more crossing edges.

Subdivide every edge of \(J_n\) once. The \(3n^2\) subdivision vertices will be the variables \(U\), and the original \(2n^2\) vertices are the ordinary triples \(X\). Put
\[
       a=(n^2-5)/4,\qquad b=a+3,\qquad p_A=p_B=1.
\]
At any \(4a=n^2-5\) distinct vertices of the \(x\)-side, pick two of the incident subdivision vertices and pair them as source and target. These \(4a\) paths of length two are disjoint. Use the \(4a\) sources as one contact each on \(4a\) arms, supplying one distinct further contact per arm. Group arms into pairs on each endpoint of the \(a\) defects of \(A\). Supply the \(4b\) contacts of the \(b\) defects in \(B\) using all targets and twelve additional variables. Two more variables meet an exit \(r\in B\), and one last variable is the input port in \(A\). In total \(8a+4b+3=3n^2\) positions are used, all distinct.

The added pieces are trees attached at distinct variables. Every edge in such a tree lies between attachments and has a bypass through the subdivision. The resulting graph is simple, bridgeless and triangle-free. It has order
\[
                5n^2+6a+2b+1=7n^2-3.
\]
Here \(D=2\) and \(\tau=1\), so the theorem with \(j=0\) supplies both isolated types with either input and arbitrarily many defects in each part. No claim that these examples forbid saturation is needed or made.

Closing the two ports by an edge gives a simple bridgeless triangle-free cubic graph with mixed paths of order at most three. To see this, prescribe unequal bits at the exit neighbors. The exit's free bit is then arbitrary and can match the bit at the saturated input. The new edge has distinct sums and creates no new mixed adjacency. The fact that these labelings exist does not by itself imply failure of a proper three-edge-coloring.

## Closing to a triangle-free snark

Instead of the closing edge, insert the graph with graph6 string ISP@PGXD_ and terminals 0 and 1. It is the Petersen graph with one edge removed. Join the saturated input to 0 and the isolated mixed exit to 1. The edges in graph6 order are

~~~text
02 03 14 15 26 46 27 57 38 48 78 39 59 69
~~~

For attachment bits zero use the internal bit string 01000101000111 in that order. The sums at vertices 0 through 9 are \(1,0,0,2,1,2,2,1,0,3\). The internal mixed graph consists of the edges 03, 46 and 57. For attachment bits one complement all the bits in the inserted piece. In each case the external sums differ on both new edges, and neither attachment joins two mixed vertices. This substitution works on *any* saturated-to-mixed edge of an existing labeling with path bound at least two. The calculation applies independently to any set of such edges.

The substituted graph stays simple, connected, bridgeless and triangle-free. The interior piece is itself bridgeless and each new attachment lies on a cycle lifting a cycle through the old edge. In a proper three-edge-coloring the two attachment colors would coincide by counting the incidences of each color at the ten vertices. Restoring edge 01 would then properly three-edge-color the Petersen graph, which is impossible. The short verifier also checks this impossibility directly. Thus the modified closures give triangle-free snarks of orders \(7n^2+7\) with mixed paths of order at most three. Here snark has the convention of PN.pdf, with no additional cyclic connectivity requirement. The two attachments form a two-edge cut.
