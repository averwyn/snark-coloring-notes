# Two simultaneous substitutions inside recursively assembled snarks

## Statement

A two-terminal piece is a connected simple triangle-free graph with two distinct degree-two vertices and every other vertex cubic. Attach one free incidence at each degree-two vertex. Require every bridge to separate the terminals. A Tait coloring assigns three colors to edges and free incidences so that the three colors at every vertex differ. Use flag 1 for a Tait piece and 0 otherwise.

For \(r=4,6\), an \(r\)-port frame is a connected simple triangle-free graph with precisely \(r\) vertices of degree two, numbered \(0,\ldots,r-1\), and all others cubic. Require that deleting any original edge and adding the virtual links \(01,23,\ldots,(r-2)(r-1)\) leaves a connected graph. Virtual links may duplicate real edges in this test.

Take the least class \(\mathcal C\) with the following rules. Use disjoint copies at every operation.

1. Every two-terminal piece of order at most 18 is allowed. More generally one may take any two-terminal piece whose exterior relation contains a row of `basis.txt` with the same flag.
2. Allow reversal and series composition by joining the last terminal of the first piece to the first of the second. Allow parallel composition by adding two new terminal vertices and attaching them to the first and last terminals of each child, respectively. One of the two branches may instead be an ordinary edge between the new vertices.
3. In a four-port frame of order at most 12 insert one piece at \(2,3\). In a six-port frame of order at most 8 insert two independently chosen pieces, one at \(2,3\) and one at \(4,5\). Each insertion joins the two specified frame vertices by one edge each to the corresponding child terminals. Keep \(0,1\) as the new terminals.

There are no restrictions on depth, total order or the interleaving of the operations.

**Theorem.** Close a sequence of at least two members of \(\mathcal C\) in a ring by joining consecutive terminal pairs, including the last to the first. If this graph is not Tait colorable, then it is a connected simple bridgeless triangle-free cubic graph admitting binary edge labels with unequal sums at neighbors and mixed components that are paths of order at most five. In particular both bit classes induce locally irregular edge subgraphs.

The new six-port operation tests two children simultaneously. The certificate also covers every row of the earlier 131-row table with the same flag. Thus any previously certified piece with that guarantee can be used as an atom, including one built with earlier operations outside these local order limits.

## Structural and color checks

Adding a virtual link between the two terminals of a piece leaves no bridge. In each construction contract each child to an edge for the purpose of testing for bypasses. A bridge within a child separates its own terminals, and the route around its contracted edge supplies a bypass. Its attaching edges also have bypasses. For a frame, every contracted edge has an alternative route through the connected frame. Every original frame edge has a bypass by the virtual-link condition. In series both contracted edges belong to the circuit using the link across the new terminals, and in parallel each branch has a return route through the other. Triangles cannot traverse a child because both attaching edges and an internal terminal path would be required in addition to the outside return route. The same bypass and length arguments apply to closing a ring. All operations use distinct vertices for the two ends of an attachment pair.

Counting incidences of each color in a Tait piece shows that the two free colors coincide. Indeed the order is even and every internal edge contributes twice. Any prescribed common color can be realized by permuting the colors. Therefore reversal preserves the flag, series and both types of parallel take the conjunction, and a ring is Tait if and only if every piece is Tait. At a frame take the conjunction of the child flags with the flag of the frame after adding only the virtual links on the **input** pairs and leaving \(0,1\) free. This is necessary by contraction of each child and sufficient by matching the colors on re-expansion. A virtual edge parallel to an existing edge must have its own color. The checker handles the two edges separately.

## Relations and the finite certificate

Index states \((b,d,h)\) lexicographically from zero. A bit \(b\) is 0 or 1 and \(b\le d\le b+2\). The capacity \(h\) ranges from 0 to 4 at a mixed sum \(d=1,2\) and is zero at \(d=0,3\). In a vertex word the common sum is the sum of the three bits. For a mixed sum require the three capacities to add to four and their minimum to be zero. The symmetric direct relation \(M\) requires equal bits, unequal sums and capacity sum at least five if both ends are mixed.

There are 22 states and 74 ordered vertex words. In any realization a mixed vertex has at most two mixed neighbors. In a mixed component with \(p\) vertices and \(e\) edges the capacity bound gives \(5e\le4p\). Thus the component is a path of order at most five. The reversed implication follows from the path assignment below. On a cubic graph the degrees of the two edge colors are \(d\) and \(3-d\), so unequal sums give local irregularity in both colors.

For an internal relation \(I\) on the terminal incidences write \(A=M I M\) for its exterior relation. Products are Boolean. For any row matrix \(A\) define
\[
  D(A)=\{(i,j):M[i]\times M[j]\subseteq A\}.
\]
When \(A=M I M\), one has \(I\subseteq D(A)\) and \(M D(A) M=A\) by the definition of a union of rectangles. The verifier checks the latter identity on every certificate matrix. In series the exterior product of \(A=M I M\) and \(B=M J M\) is
\[
            A D(B) M=M I (M D(B) M)=M I M J M .
\]
The expression on the left is monotone in both relations. The calculation does not require \(D(B)=J\).

To put two relations in parallel, take two legal vertex words and require that their first entries form a pair in the first relation, and likewise for the second entries and second relation. Keep the third entries as the internal terminal pair. Use \(M\) in place of an ordinary edge. For a frame use its feasible port tuples, test each input pair against the appropriate exterior relation and keep the output pair. In both operations multiply the resulting internal relation on both sides by \(M\). These maps are monotone because each choice is existential and children have disjoint interiors.

A matrix is covered if it contains a certificate row with the required flag. Each row of `basis.txt` gives a flag, label, pair count and 22 row masks. Bit \(j\) in mask \(i\) records the pair \((i,j)\). The certificate contains 89 Tait and 86 non-Tait rows. Its verification consists of the following checks.

* All authorized atoms are covered. The supplied tables `profiles.txt` and `seed218.txt` are checked row by row with their flags. The small ordinary pieces can also be enumerated directly.
* Transposition, series, parallel, ordinary-edge parallel, and every permitted frame operation on certificate rows give coverage with the flag specified above.
* If \(A,B\) are two certificate rows and at least one flag is 0, then \(A\cap D(B)\ne\varnothing\).

By induction and monotonicity every expression has coverage. Group the ring into two pieces using series, preserving the presence of a flag 0. For their actual internal relations \(I,J\), choose covering rows \(A\subseteq M I M\) and \(B\subseteq M J M\). The last check gives
\[
  (M I M)\cap D(B)\ne\varnothing
  \quad\Longrightarrow\quad
  I\cap (M D(B) M)=I\cap B\ne\varnothing .
\]
The implication just moves the two symmetric copies of \(M\) to the other side of a nonempty intersection. Since \(B\subseteq M J M\), the two pieces close. This proves the theorem. The proof does not require a construction realizing each row exactly.

## Enumeration details

The graph generator fixes the ordered ports and exposes the upper triangle of the adjacency matrix one row at a time. A lexicographically largest numbering with 1 preferred to 0 occurs in this search. New neighbors must occupy the next unused labels. Otherwise an exchange would improve the current row. No nonport can be reached without having an earlier neighbor, since that would leave a closed component in the prefix. Future nonports having the same earlier neighborhoods may be ordered so that the earlier one is chosen first. When consecutive processed nonports have the same neighbors preceding both, that set is nonempty and they cannot be adjacent by triangle-freeness. Their remaining adjacency entries must be in decreasing lexicographic order by exchange. The other filters enforce degrees, simplicity, triangle-freeness, connectivity and the virtual bypass tests.

For six-port frames the checker identifies equal adjacency matrices up to permuting nonports, swapping the input pairs and reversing either input pair or the output pair. Reversals are legitimate since transpose coverage is tested for both flags and both orders of the child choices occur. The code uses the largest encoded adjacency integer among those permutations as a key at each fixed order. At orders 6 and 8 there are 60 and 1,230 eligible search leaves, reducing to 8 and 105 keys. With 175 choices per input there are \(113\cdot175^2=3,460,625\) simultaneous tests.

For the Tait flag the search tries permutations of three colors at each vertex, requiring agreement across each edge. The first vertex can be fixed up to global color permutation. For the incidence relation, search over bit triples at vertices. The first port bit can be fixed to 0 since both complementary orientations are restored in the output. Every certificate row is checked for this symmetry. Local propagation requires support across each edge for equal bits and unequal sums. Vertices already forced mixed must induce a subgraph of a union of paths of order at most five. Every remaining triple is tried at a selected nonsingleton domain.

At a complete assignment, an interior vertex of a mixed path must spend its two positive capacities on its two path edges. At the endpoints of a path of order \(p\), up to \(5-p\) capacity units in total can be used on free incidences, by summing the edge inequalities. At path position \(j\) the capacities in the preceding, following and remaining directions can be taken as
\[
             j-1+t,\qquad 5-j-t,\qquad 0,
             \qquad 0\le t\le5-p .
\]
At missing neighbors choose the corresponding spare directions. The enumeration takes all such splits when both endpoints carry ports and the full amount when just one does. A one-vertex path carries at most one port in a frame. Saturated ports take zero. Every recorded tuple is feasible and every feasible tuple is dominated in capacity by a recorded one with the same bits and sums. Along ordinary edges larger capacities preserve compatibility. In particular these maximal tuples suffice to compute exact exterior relations of actual pieces, and suffice for lower bounds when filtering through certificate rows.

## An example outside the earlier matrix test

Use graph6 labels with ports first. Insert two copies of the 16-vertex piece `OqG___GA?H?a?g?a?IOAI` into the six-port frame ``GQ`@_[``. The resulting Tait piece of order 40 has exactly 204 exterior pairs and contains **none** of the earlier 131 rows. The program reconstructs the frame and the child, verifies their graph conditions and computes the exact relation. The new table covers this piece. Closing it with the non-Tait 16-vertex piece `O]GWOGA?_A?G?I?H?BG?k` therefore gives a snark of order 56 with the five-vertex path property. This comparison concerns the designated 40-vertex piece. A different decomposition of the same closed graph may be available.

## Reproduction

Use C++20 with assertions enabled. Run from this directory.

~~~text
g++ -O3 -std=c++20 Six.cpp -o six
./six --full
~~~

The default run omits only the direct enumeration of order-18 ordinary pieces. It checks 5,551,050 inclusions and 22,704 ordered closing pairs. The last number is \(175^2-89^2\). Both input tables are included as fixed data. No external library is required.
