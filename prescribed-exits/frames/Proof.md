# Prescribed exits in recursively assembled blocks

Use lexicographic incidence states \((b,d,h)\), starting at index zero, with \(b\in\{0,1\}\), \(b\le d\le b+2\), and \(0\le h\le4\) for \(d=1,2\), \(h=0\) otherwise. A vertex has a common sum \(d\) equal to its three bits added together. When \(d=1,2\), its three capacities have sum four and minimum zero. The direct relation \(M\) requires equal bits, distinct sums and, if both vertices are mixed, capacities adding to at least five. A port is a free incidence. An input restricts the state at its own vertex. An output records possible states at the far end of one new edge, using \(M\). Masks use bit \(i\) for state \(i\). Write
\[
 P=3995577,\qquad N=4122429,\qquad U=P\cup N=4126653 .
\]

## Construction

A frame of arity \(r\) is a connected, simple, triangle-free graph with \(r\) ordered degree-two vertices \(0,\ldots,r-1\), all other vertices having degree three. Put one port at each degree-two vertex. Every original edge must have a bypass after adding a virtual edge \(01\) for \(r=2\), a virtual triangle on \(0,1,2\) for \(r=3\), or the two virtual edges \(01,23\) for \(r=4\). Virtual edges may duplicate existing edges. They serve only to test for bypasses and are then removed. The order bounds are respectively 18, 15 and 12.

Form expressions with two open terminals. All ingredients are disjoint. Joining ports uses a new ordinary edge. The following rules may be repeated without any bound on depth or total order.

1. Take a two-port frame as an ordinary piece. More generally any actual two-terminal piece whose exterior relation contains a class 13 row of `basis.txt` may be used, assuming its terminal vertices are distinct.
2. Take a three-port frame and mark port 0, leaving ports 1 and 2 open. One may also use a single vertex with one marked and two open incidences.
3. Reverse an expression, or join two expressions in series by connecting the last terminal of the first to the first terminal of the second.
4. Take two new vertices, each with a free terminal. Attach the two expressions in parallel between them, using one edge per terminal. One branch may instead be a single ordinary edge between the new vertices.
5. Insert an expression between ports 2 and 3 of a four-port frame, leaving 0 and 1 open.

Close a ring by joining the two terminals of one expression to those of another in either order. Require a simple triangle-free result and at least two marks. This excludes, for example, a direct branch parallel to a marked single vertex. A mark is an unfilled port.

**Theorem.** Choose any one mark as the output. At every other mark independently give either \(P\) or \(N\) as input. The output contains \(N\). If every input is \(N\), the output contains \(U\). Inputs may be enlarged without affecting either assertion.

For example, let \(C\), \(F\), \(O\) be the frames in graph6 notation `MSP@@?QCOS@C@Q@D?`, `G?iRIo`, `OqG___GA?H?a?g?a?IOAI` of orders 14, 8, 16. Put a marked singleton in parallel with a series pair of copies of \(C\). Put the result in parallel with a direct edge. Insert it in \(F\), put that result in parallel with \(O\), and close with another marked singleton. This is the 60-vertex example with output exactly \(N\) for input \(P\) at the first singleton. That exact calculation belongs to the separate example verifier. The theorem here gives the matching lower bound.

## Proof

First expose the chosen mark by moving the cut in the ring. At any stage one expression contains this mark and the other is its complement. Drop reversals by adjusting the order of terminals. For a series expression, absorb the child without the chosen mark into the complement in series. For parallel composition, put the other branch in parallel with the complement, retaining the two branch vertices. For a four-port frame, insert the complement on the old output pair and expose the old input pair. The condition on virtual edges is invariant under exchanging the pairs. These operations present the same graph. They cannot create a forbidden triangle since every edge used is already present in it. They end with a singleton or a three-port frame containing the chosen mark opposite an expression with at least one input.

Write \(I\) for the relation on the two open incidences of an expression, with inputs imposed. Its exterior relation is \(A=M I M\), using Boolean matrix products. We work by inclusion. Define
\[
 D(A)=\{(i,j):M[i]\times M[j]\subseteq A\}.
\]
For a relation of the displayed form, \(I\subseteq D(A)\) and \(M D(A) M=A\). The equality follows because each rectangle contributed by \(D(A)\) is already in \(A\). In series the product of two exterior relations \(A=M I M\), \(B=M J M\) is
\[
 A D(B) M = M I (M D(B) M)= M I B=M I M J M .
\]
This formula is monotone in both arguments. It does not assume that a pair in \(D(B)\) must itself be internally realizable.

Reversal transposes the relation. In parallel composition take two legal vertex words, require the pair across each branch to belong to its exterior relation, and keep the remaining pair. For a direct branch use \(M\). Multiply by \(M\) on both sides to obtain the new exterior relation. For four-port insertion take all feasible internal tuples of the frame for which positions 2 and 3 are in the input exterior relation, keep 0 and 1, and again multiply on both sides by \(M\). For a singleton or three-port atom restrict the marked state and keep the other two. For a closing atom require that its two attaching states lie in the complementary exterior relation and apply \(M\) to the possible remaining states. Each rule is monotone by existential quantification.

### Finite certificate

A row in `basis.txt` is a two-digit tag, a pair count, and 22 row masks. The first digit 1 designates expressions with no mark, 2 designates nonempty all-\(N\) inputs, and 3 designates nonempty arbitrary \(P,N\) inputs. The last digit \(d\) equals one plus terminal distance capped at three for marked expressions. Every unmarked expression may be assigned tag \(d=3\), even if the two terminals are adjacent. Unmarked expressions always have distinct terminals and cannot themselves be closed at the designated mark. When used in series with a marked operand they always give distance at least two. All other uses only distinguish a singleton from a nonsingleton, or set the output distance independently of the input. These facts justify the unmarked convention.

Coverage means containing a row with the same first digit and a last digit at least as large. The first digit in a binary operation is the maximum, with all-\(N\) expressions also checked for coverage by the mixed class. In series the last digit is the sum capped at three. It is three in a parallel pair, two with a direct branch, and two or three for a frame according to adjacency of its open pair. Inserting a singleton across adjacent vertices is disallowed. Closing with a singleton requires \(d=3\). Closing at a three-port frame with its attaching vertices adjacent requires \(d\ge2\). All admissibility conditions persist under increasing \(d\).

The verifier checks the following finite assertions.

* Every basis row \(A\) equals \(M D(A) M\) and is invariant under simultaneous bit complementation.
* The ordinary atoms and all choices of marked atoms are covered.
* Each admissible reversal, series, parallel and frame operation on basis rows has coverage.
* Every admissible closing atom on every marked basis row gives the required output mask.

By monotonicity and induction every expression is covered. The final check and the cut movement prove the theorem. The rows need not be minimal or individually realizable. Their coverage and closure properties suffice.

### Enumeration

The verifier keeps the port labels fixed. It constructs adjacency rows successively, using the existing numbered neighbors and then the required number of fresh vertices. To see coverage, choose a numbering of the nonports maximizing the upper triangle of the adjacency matrix in row order with 1 preferred to 0. New neighbors must then be the next unused vertices. Connectivity forces every nonport to have an earlier neighbor. Among two successive future nonports with identical earlier neighborhoods a choice of the later alone is excluded by exchange. For successive processed nonports with the same neighbors preceding both, that earlier set is nonempty. The two cannot be adjacent in a triangle-free graph. The first differing later entry must favor the earlier vertex, again by exchange. These are the ordering tests in the generator. Remaining tests enforce degrees, simplicity, absence of triangles, connectivity and bypasses. Different numberings may survive.

For each frame the search assigns a triple of bits to each vertex. It may fix the first port bit to zero by complementation. Both orientations are restored in the tuple tests. All imposed masks and all basis rows have this symmetry. Propagation retains only triples having support across each incident edge for agreement of bits and distinct sums. Vertices already forced mixed must induce paths of order at most five. Indeed each has at most two mixed neighbors, and each mixed component of order \(p\) and size \(e\) satisfies \(5e\le4p\). Forced mixed vertices induce a subgraph of these paths. Branching tries every surviving triple at a chosen vertex.

At a complete assignment give saturated ports capacity zero. An interior vertex of a mixed path uses both positive capacities on path edges and has zero left for a free port. The two endpoints of a path of order \(p\) can share \(5-p\) capacity units between their free incidences. At vertex \(j\) along the path the preceding, following and spare capacities can be taken as
\[
       j-1+t,\quad 5-j-t,\quad 0,\qquad 0\le t\le 5-p .
\]
At a missing neighbor choose a spare incidence in the corresponding direction. Thus every recorded split is achievable. If just one endpoint has a port, it can take the whole amount. A one-vertex path has at most one port in a frame and can take four. These tuples give valid lower relations, which is sufficient for every coverage and output test.

## Reproduction

Use a C++20 compiler and keep assertions enabled. Run in this directory.

~~~text
g++ -O3 -std=c++20 Closure.cpp -o closure
./closure --full
~~~

The default run omits only the two-port frames of order 18. The certificate has 74 ordinary rows, 82 all-\(N\) rows and 108 mixed rows. The default run checks 3,444,135 inclusions and 17,978,230 output masks. The optional Python program `Tables.py` takes paths to additional two-terminal tables in the companion format. It verifies containment of ordinary basis rows in those external lower relations. Actual use of a table for a piece still requires the corresponding exterior containment.
