# A three-link test at the exit and the necessity of an input

Use the state indices \(0,\ldots,21\), direct relation \(M\), 74 words \(W\) and exterior sets \(P=X_{21}, N=X_{12}, Y=X_{11}, \Omega\) of the two-set note. The exit \(r\) is a degree-two vertex with an extra free incidence. Every other degree-two vertex carries either \(P\) or \(N\) on its free incidence. All terminal orders are fixed. Inputs may be chosen independently. The graph formed below must be connected, simple, bridgeless and triangle-free.

## Two junctions

A junction is either a singleton with three attachment positions or a connected simple triangle-free frame with three distinct degree-two vertices and all other vertices cubic. A frame here has at most 15 vertices. After temporarily joining the three ports in a triangle, every original edge must have a bypass. Remove the temporary edges before use. The exterior relation of a junction is the set of triples of states on the opposite ends of its three attaching edges.

Take two junctions and connect their corresponding positions, using disjoint parts.

1. Put the exit \(r\) between the two positions numbered zero. Each meets \(r\) by one edge.
2. Insert a two-terminal piece at positions numbered one. Its exterior relation, measured on the junctions, must contain a row with tag 31, 32 or 33 of basis.txt. This link must carry at least one input.
3. Connect the remaining positions by a direct edge, by another piece as in step 2, or by an unmarked two-terminal piece containing a row with tag 13. A direct edge is excluded when both junctions are singletons since it forms a triangle with \(r\).

The table is the 346-row table of the preceding two-set note. The row-containment conditions are intrinsic finite predicates. That note proves in particular that the marked and ordinary recursive expressions there satisfy the respective conditions, in either terminal order. A row is encoded by its tag, its size and 22 row masks. Every mask has bit \(j\) set if column \(j\) occurs. No upper bound on the sizes of the two links is needed.

**Theorem.** The exterior offer at \(r\) contains \(N\). If at least one junction is a nonsingleton, it contains \(Y\). If both are nonsingletons, the offer is \(\Omega\).

In particular a nonsaturable exit in this construction has a minority witness of capacity four and a majority witness of capacity at least three. With one nonsingleton it has capacity four in both types, and with two nonsingletons nonsaturability is impossible. One may use a junction of arbitrary order if its exterior relation contains that of some eligible nonsingleton junction, with the same terminal order. Such a junction counts as a nonsingleton for the theorem. The direct-edge exclusion above is required whenever two singleton lower bounds are used.

## Proof by finite relations

Write \(\bar q\) for the state obtained by complementing all bits while preserving capacity. If \(D\) is the set of states attainable internally at \(r\), the exterior trial \(q\) means \(q\in M[D]\). Every system considered here is invariant under simultaneous complementation. For \(S\subseteq\Omega\) let
\[
 B(S)=\{(i,j): (i,j,k)\in W,\ k\in S\}.
\]
The binary relation to insert between positions zero for the trial \(q\) is exactly
\[
 R_q=M B(M[q]\cup M[\bar q])M.
\]
Products are Boolean. A successful test with either representative of this complementary pair supplies both trials. In particular trial 0 witnesses a mixed exit, and trial 1 witnesses a saturated exit. Trials 0, 2, 8 suffice for \(N\). Trial 7 in addition gives \(Y\), and trial 1 together with trial 0 gives \(\Omega\). This follows by direct application of \(M\), since an offered mixed state supplies all greater capacities of that type and bit.

For an internal ternary relation \(I\), write \(I[R_0,R_1,R_2]\) for the independent relational image in its three coordinates. The existence test for two junctions with internal relations \(I,J\) is
\[
 I[R_q,X,Z]\cap J\ne\varnothing ,
\]
where \(X,Z\) are exactly the indicated row choices or \(Z=M\). This is a lower-bound test on the pieces. Monotonicity permits any extra feasible pairs there.

Here is why the reductions made during the finite check are valid. Each tested binary relation \(R\) has a left and right factor \(M\), except a direct edge which itself is \(M\). For a row the checker verifies \(M D(R) M=R\), where
\[
 D(R)=\{(i,j):M[i]\times M[j]\subseteq R\}.
\]
In the first coordinate the assertion is immediate from the formula for \(R_q\). Thus if \(I[M,M,M]\) is enlarged, every image in the displayed existence test is enlarged. The same argument applies to \(J\) after reversing the three relations. Therefore one may retain just inclusion-minimal exterior relations of nonsingleton junctions, and a separate singleton.

After processing the first \(j\) coordinates, compare ternary relations with a direct edge applied on each remaining coordinate. For example at \(j=2\) compare \(I[R_q,X,M]\). Only inclusion-minimal images are needed since every subsequent choice on an unprocessed coordinate factors through \(M\) on the left. The checker keeps the corresponding internal representation \(I[R_q,X,\mathrm{Id}]\) for its next operation. It treats singletons separately throughout, and at the last step keeps a separate tag when the first junction is a singleton and the final branch direct. Comparisons and intersections need only half of the first coordinate due to complementation.

The ordered generator fixes the port labels and assigns new internal labels in discovery order. To see completeness choose a numbering of the nonports maximizing the adjacency string in row order, with a one preferred to a zero. Each fresh neighbor must get the next unused label by exchange. When consecutive unprocessed labels have the same earlier neighbors, one cannot use the later without the earlier one. For two consecutive nonport rows with the same earlier neighborhood, it is nonempty, so they are nonadjacent by triangle exclusion. Their first difference in later columns must favor the earlier label. These are the ordering prunings used in the code. Connectedness and the bypass condition are tested directly.

At each frame vertex branch over bit triples, requiring common edge bits and distinct endpoint sums. Fix the first port bit to zero and include the complementary tuples as well. Vertices already forced mixed must induce paths of order at most five. On a surviving mixed path of order \(p\), its exposed endpoints share at most \(5-p\) units of free capacity. Every split is realized by capacities \(j-1+s,5-j-s,0\) toward predecessor, successor and spare position at vertex \(j\), with \(0\le s\le 5-p\). A single exposed endpoint takes all the available capacity, an exposed internal vertex takes zero. Enumerating these maximal tuples suffices because every attaching test is upward closed at fixed bit and sum. In particular, keeping just these feasible tuples proves all the positive assertions.

Theta.cpp recomputes the ordered junctions, retaining 5,998 nonsingleton ternary relations and one singleton. It verifies the five trials above over the appropriate junction classes. The exact counts are in verified.txt. All counts are counts of finite calculation steps or generator leaves, not counts of pairwise nonisomorphic blocks. This completes the proof.

## Sharpness for one nonsingleton

The 13-vertex example below has graph6 label

~~~text
LCO___IAOK_kw?
~~~

The ports are \(0,1,2\), with exit 0. One junction is a singleton and the other is the nine-vertex piece obtained by deleting a vertex of the Petersen graph. Place one vertex on each of the three connecting edges. For input \(P,P\) the exit offer is exactly \(Y\). Replacing either or both inputs by \(N\) gives \(\Omega\). Examples.py checks the graph, the attachments and these four outputs by direct path enumeration. The \(P,P\) example shows why a conclusion of universal saturability with only one nonsingleton would be false.

## If the additional input is omitted

The examples in this section have just one degree-two vertex. They lie outside the two-set assertion. They show that a proof of the nonsaturable case must use the existence of a second port or some replacement for it.

* Subdivide an edge of \(K_{3,3}\) once, using the new vertex as \(r\). The exact interior states are \(1\) through \(4\), \(6\) through \(9\), \(11\) through \(14\), and \(16\) through \(19\). The offer is \(X_{22}\) of mask 3991353. Both types attain three but neither attains four.
* On the 11-vertex graph G11 in Examples.py, with exit 10, the exact internal states are \(1,2,3,4,16,17,18,19\). Only the majority type occurs, with maximum capacity three. The exterior offer has mask 2156289, equal to \(X_{52}\).

For these two graphs the verifier directly enumerates all \(2^{10}\) and \(2^{16}\) edge-bit strings with the exit bit fixed to zero. It checks the integer sums and mixed components and restores the complement. At a mixed endpoint any capacity from zero through the maximum is available since unused capacity at that endpoint can go on its nonpath edge. An internal mixed exit has zero free capacity. Every graph has been checked for simplicity, the degree pattern, triangle exclusion and connectivity after each single edge deletion.

The second obstruction occurs also at every order \(47+28j\), \(j\ge0\). Take vertices \(u,v\) both joined to \(r\). Between \(u,v\) run two internally disjoint branches. One is a single copy of \(O\). The other is a series of \(2+2j\) copies of \(C\). Join successive terminals by edges. The terminal labels of both pieces are 0 and 1, in that order, and the graph6 strings are

~~~text
C  MSP@@?QCOS@C@Q@D?
O  OqG___GA?H?a?g?a?IOAI
~~~

Both ingredients are themselves bridgeless and triangle-free. Each new edge is on a cycle and creates no triangle. If \(I_C,I_O\) denote their internal relations, the verifier checks equality of the exterior relations of \(C\) and \(C^3\) by comparing \(M I_C M\) with \(M I_C M I_C M I_C M\). Thus replacing a single copy of \(C\) by three preserves every use at its attaching edges. At \(j=0\) the program enumerates pairs of words at \(u,v\) against the two branch relations, then all words at \(r\). It obtains exactly the same eight internal states as on G11. Equality of the series relations proves the claim for the whole family.

## Verification

Run in this directory. A GNU-compatible C++20 compiler and Python 3.10 or later suffice. Assertions must be enabled.

~~~text
g++ -O3 -std=c++20 Theta.cpp -o theta
./theta
python -B Examples.py
~~~

The two programs are independent. The C++ calculation needs the included basis.txt. The Python examples use only the standard library.
