# Direct edges forming a matching among the branch vertices

## Theorem

Let \(D\) be the graph of direct edges of a finite simple cubic core, and let \(F\) consist of the vertices of degree three in \(D\). Assume \(D\) is triangle-free and \(D[F]\) has maximum degree at most one. On every replacement edge use a Cartesian product of two masks from

\[
                     P=3995577,\qquad Q=2097150
\]

contained in its exterior relation. Require \(P\) at each vertex of degree two in \(D\), and require \(P,P\) at every leaf of \(D\) adjacent to a vertex in \(F\). Then the expanded graph has a locally irregular binary edge coloring in which the mixed vertices induce paths on at most five vertices.

In particular every replacement may contain \(P\times P\). There is no bound on the number of direct edges or the number of edges of \(D[F]\). The latter edges may occur together with arbitrarily many chains of length two.

## Incidence states and chains

Number the triples \((b,d,h)\) lexicographically from 0 to 21, where \(b=0,1\), \(b\le d\le b+2\) and \(0\le h\le4\), taking only \(h=0\) if \(d\in\{0,3\}\). States 0 and 21 are saturated. The others are mixed. A mask assigns weight \(2^i\) to state number \(i\). A vertex word consists of three states with common sum \(d\) equal to the sum of their bits. At a mixed vertex the capacities \(h\) sum to four and at least one is zero. A direct edge requires equal bits, unequal sums, and combined capacity at least five when both states are mixed. Write \(M\) for this relation and \(O(X,Y)\) for the possible third states of words whose first two entries are in the given masks.

The conditions suffice. Each edge between mixed vertices takes positive capacity at both ends, so the mixed degree is at most two. In a mixed component with \(n\) vertices and \(m\) edges one has \(5m\le4n\), giving a path with \(n\le5\). In a cubic graph unequal incident sums distinguish the degrees of adjacent vertices in either color. The exterior relation of a replacement is the set of pairs of core incidence states for which its interior and attachments have compatible states. Thus one can delete the replacement and use its two offered masks independently.

Suppress the degree-two vertices of \(D\). A chain with \(j\) edges has relation
\[
T_1=M,\qquad T_{j+1}[i]=M[O(T_j[i],P)],
\]
where brackets denote row or forward image. The program verify.py checks the following facts directly from the 74 words. A minority bit at a mixed vertex is the unique bit different from its other two bits.

* \(T_2\) admits all saturated pairs. Between mixed states it requires exactly equal bits. A saturated state of bit \(c\) accepts any mixed partner of bit \(1-c\) with capacity at least three.
* \(T_3\) admits every saturated–mixed pair. Between mixed states it admits opposite bits when one capacity is at least three. At a minority bit with capacity at least three it admits every mixed partner.
* \(T_4\) admits all mixed–mixed and all saturated–saturated pairs. \(T_5\) admits all saturated pairs and all mixed pairs of opposite bits. A mixed state of capacity at least three accepts every mixed partner across \(T_5\).
* \(T_6\) is complete and stays so at every larger length. The counts for lengths two through six are \(232,312,464,434,484\).

Isolated vertices accept every triple of split masks. The arrivals \(M[O(X,Y)]\) from a leaf with masks \(PP,PQ,QQ\) are respectively \(4194303,3729201,4126653\). All intersect each possible other leaf's output, and one further step makes each complete. Thus paths between leaves work, and a path from a leaf to \(F\) gives an unrestricted incidence under our hypothesis. Every cycle with no branch vertices has length at least four, so a saturated diagonal entry of its chain relation closes it.

## Choosing saturated vertices

In the graph of chains on \(F\), call an edge of length one a **pair edge**. They form a matching. A vertex is a candidate if all incidences other than its possible pair edge belong to length-three chains. Take a maximal independent set of candidates with respect to the pair edges and length-three chains. A length-three loop at a single original vertex would be a forbidden triangle.

Saturate the selected vertices, leaving their bits temporarily free. Every neighbor along a length-three chain can use any mixed state. If a selected vertex has a pair edge, its mate may use arbitrary bits on its other two incidences. Choose the selected bit afterwards to make the mate mixed. These choices are independent since no two selected vertices meet along a chain and the pair edges form a matching.

Plan to make all remaining vertices mixed. Group the endpoints of each pair edge still having both ends unselected into a single vertex called a pair, recording its two original sides. Keep every other unselected vertex singly. A former mate of a selected vertex now has two unconstrained bits. Every other single vertex requires its three bits to be nonconstant. A pair has four external bits. They must have odd sum modulo two. Indeed then exactly one side has two equal bits. Take the pair-edge bit opposite to that repeated value. The two sums are 1 and 2.

The remaining length-three chains have maximum degree two after grouping, counting loops twice. For a single vertex with three such incidences maximality would have removed at least one. In a pair, each side with two original length-three incidences was a candidate and must have lost at least one of them, since its mate was unselected. Mark one end of each remaining length-three chain so that no grouped vertex bears more than one mark. This is possible by orienting paths and cycles consistently and marking each head, including one end of a loop.

A mark asks for capacity at least three. At a pair give the marked incidence three, put the rest of that side's capacity on the pair edge, and put four on the pair edge at the other side. With no mark give the pair edge four at each end. A single mixed vertex may put all four on a marked incidence, or anywhere if unmarked. These rules allow exactly the bit constraints just stated. Additional marks below are used only at vertices with no previous mark.

## Bit equations

On each remaining length-two chain require equal bits. On lengths three and five require opposite bits. Length four, lengths at least six, and the contacts to selected vertices on length-three chains give free incidences. Retain only the equality and opposition edges in a multigraph \(H\), keeping the free incidences at their vertices.

A component with a free incidence or an unconstrained vertex can be solved towards it. Take a spanning tree rooted there, set the nontree edge bits respecting their signs, and work from the leaves up. Each vertex can extend arbitrary bits on all but one incidence. Use the free incidence or the unconstrained condition at the root.

A remaining component with a three-incidence vertex has a cycle through some such vertex. If there are bridges, take a smallest side of any bridge. It has no internal bridge and the degree sum shows that it contains an odd number of vertices of degree three. Each has at least two internal incidences. Without bridges the claim is immediate. Assign bits towards this cycle by the same tree argument. At a pair the two cycle bits are now related by a bijection, while a three-incidence vertex allows three of the four bit pairs. Such a relation contains a bijection. Keep one three-entry relation and restrict all others to bijections. Composing around the cycle still gives three entries, hence a diagonal entry. This also works for loops and parallel edges.

Only closed four-regular components consisting of pairs remain. Here the sum of the edge signs, taking opposition as one, must equal the number of vertices modulo two. The condition is sufficient by the spanning tree argument since the final equation is the sum of the rest and the edge constraints. We give repairs when the parity is wrong.

## Repairs in a closed four-regular component

A length-two loop is impossible. Returning to one original vertex would repeat an edge, while returning to its mate would give a direct triangle. A length-three loop can only connect the two sides of a pair.

1. If a length-five loop lies on a single side, saturate that side. The loop accepts either saturated bit. The other side now has two arbitrary bits, since the saturation bit can be chosen afterwards. The component is solvable towards this free vertex. Any mark at that vertex belongs to the remaining side.
2. If a non-cut vertex \(v\) meets a length-three chain, choose the orientation so \(v\) receives a mark there. Write the two bit positions on its marked side as positions 1 and 2, with 1 marked. Use the four bits \((a,1-a,a,a)\), making position 1 a minority bit, and change the marked chain from opposition to equality. Its high capacity permits this. A marked loop has its other end on the opposite side and satisfies equality. Any other loop at \(v\) must be a length-five loop between the sides and satisfies opposition. The sign change restores parity. Fixing these four bits leaves a connected graph after deleting \(v\), or no vertices. The remaining equations are consistent since their summed parity follows from the corrected global parity and the equation at \(v\).
3. We may now assume that non-cut vertices meet no length-three chains. If one meets a length-five chain, mark that incidence and drop the bit constraint on the chain. This creates free incidences and allows the spanning tree argument in every resulting component.

Consequently every non-cut vertex now meets only length-two chains. Choose a region \(B\) of non-cut vertices. If there are no cut vertices take the whole component. Otherwise take a smallest component left after deleting any cut vertex \(c\). Its vertices are non-cut, since a cut within it would give a smaller component away from \(c\). There are exactly two edges from \(B\) to \(c\), by even degree and the existence of another component at \(c\). As there are no length-two loops, \(B\) has at least two vertices. The two edges to \(c\) meet distinct vertices of \(B\), since a common vertex would be a cut vertex.

4. If two length-two chains join the same two original sides, saturate those two original vertices. Their two bits can be chosen independently, so both remaining mates have arbitrary bit pairs. Every component after deleting these two chains contains at least one of the freed vertices. Solve towards them, then choose the saturation bits. All marks on these pairs remain on the mixed sides.
5. Suppose a side of a vertex \(v\in B\) sends its two chains to distinct vertices of \(B\). Saturate that side at bit zero, and give both remote incidences bit one with a mark. They are at different vertices and neither vertex was marked, since all their chains have length two. On the other side of \(v\) the two bits can be chosen with either parity, avoiding \(00\) so that the side stays mixed. Its two chains transmit these bits unchanged. Since the graph minus \(v\) is connected, there is only one parity requirement on the four resulting boundary bits. Choose the two adjustable bits accordingly and solve by a spanning tree.
6. Suppose the previous two cases do not apply. Each vertex of \(B\) not touching \(c\) sends the two chains of each side to a common neighbor. If both sides send to the same neighbor, all four positions there are consumed and the component is just two vertices with four length-two chains. Its parity was correct. Otherwise each of its two neighbors receives exactly two chains from it. A neighbor not touching \(c\) must receive both on a single side. A neighbor touching \(c\) has one incidence at \(c\), a second on that side and two more on the other side going to a common neighbor in \(B\). Receiving exactly two chains from the given vertex forces both onto that other side as well. Either outcome gives case 4.

Thus every vertex of \(B\) touches \(c\), leaving just two vertices joined by three chains. Write their sides as \(a,b\) and \(a',b'\), with \(a,a'\) incident to \(c\). In the absence of case 4 the three chains are \(ab',ba',bb'\). Saturate \(b,b'\) at one. At each of \(a,a'\) put bit one on its pair edge and bit zero with capacity four on the chain to the opposite saturated side. Its external bit towards \(c\) is arbitrary, with capacity zero. This satisfies all three chains, and the two remaining length-two chains transmit arbitrary bits at \(c\). Solve the rest towards these free incidences.

This exhausts the repairs. All chains can now be expanded and the split replacements extended independently.

## Scope of the leaf assumption

The unrestricted statement with fixed masks fails already for a direct double star whose four leaves each receive \(P,Q\). Each leaf sends \(X=3729201\) to its center, and \(O(X,X)\) consists of the two saturated states. No pair of saturated states can meet on the central direct edge. One may complete this direct graph to a simple cubic core by putting alternating \(P\times P\) and \(Q\times Q\) replacements on a cycle through the four leaves. The obstruction concerns the fixed masks only. A replacement with a larger actual exterior may allow other assignments.

## Reproduction

Run `python -B verify.py` from this directory. It needs only the Python standard library. The script checks the local tables, marked words, exceptional three-chain crossing and fixed-mask obstruction. The argument on arbitrary multigraphs is combinatorial.
