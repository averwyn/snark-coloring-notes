# Two independently marked children in a six-port frame

This certificate extends the marked construction of Section 6 of *A prescribed exit can fail in a bridgeless block*. It uses the same local rules at path order five. A marked child may have arbitrarily many free input positions. Both children may carry marks at once. The two orientations of the entire 60 + 28m family are also allowed as ordinary atoms. The result concerns a class of arbitrary total order. It leaves the unrestricted block problem open.

## Construction and assertion

At each degree-two vertex of a graph with degrees two and three, provide one free incidence, called a port. When two ports are joined they become the two incidences of a new edge. Use disjoint parts throughout.

An a-port frame is a connected simple triangle-free graph with the a distinct port vertices numbered from 0 and all other vertices cubic. The order bounds, counting the port vertices, are as follows.

| a | Maximum order | Temporary links |
|---|---:|---|
| 2 | 18 | 01 |
| 3 | 15 | 01, 12, 20 |
| 4 | 12 | 01, 23 |
| 6 | 8 | 01, 23, 45 |

Require that deleting any one original edge after adding the temporary links leaves a connected graph. A temporary link may be parallel to an original edge. Remove all temporary links before using the frame.

Build an expression with two ordered open terminals. A mark is a free incidence left over in addition to these terminals.

* Ordinary atoms are two-port frames. More generally admit any connected simple triangle-free two-terminal graph, with distinct degree-two terminals and all other vertices cubic, whose exterior relation contains any ordinary row of the supplied table.
* Marked atoms are three-port frames with 0 marked and 1, 2 open, or a single vertex with one mark and two open incidences.
* Reverse the terminal order or put two expressions in series by joining the second terminal of one to the first of the other.
* Parallel composition adds two new vertices, each with one new terminal. Run two expressions between these vertices, attaching their terminals by edges. A single direct edge may replace one of the expressions.
* In a four-port frame fill 23 with an expression by joining its terminals to 2 and 3. In a six-port frame fill 23 and 45 independently in this manner. In either case leave 01 open. Every inserted expression may itself be marked or unmarked.

Close two expressions by two edges matching their pairs of terminals. Require a simple triangle-free result with at least two marks. There is no bound on nesting depth. When used as a bridgeless block, the final graph must also be bridgeless.

**Theorem.** At any one mark r viewed as the exit, impose an arbitrary choice of P or N at each of the other marks. The exterior offer at r contains N. When every input is N, the exterior offer contains Y = P ∪ N. Enlarging any of the inputs preserves the respective conclusion.

This includes the case of two marked children, with the exit arbitrarily deep inside one child, and the case in which the exit is outside both of them.

For inputs exactly P or N the only possible offers are N, Y and the full set. All-N inputs leave only Y and the full set. Indeed the difference Y minus N is the complementary pair 7,12. Any exterior state outside Y is mixed with capacity zero and requires a saturated state at the exit. Complementation then makes both saturated exit states possible, which together give every mixed exterior state. The saturated exterior pair already belongs to N. The full-set conclusion in this argument needs symmetry of the input sets.

## Local interpretation

Order the 22 states (b,d,h) lexicographically from index 0. Here b is 0 or 1, b ≤ d ≤ b + 2, and h is between 0 and 4, with h = 0 for d = 0 or 3. A word is an ordered triple of states with common d equal to the sum of its bits. When d = 1 or 2, its capacities h sum to four and have minimum zero. The 74 words are invariant under permutation. Direct compatibility M means equal bits, unequal d, and capacity sum at least five if both d are mixed (1 or 2). A mask is the sum of the powers of two indexed by its members. In this convention P = 3995577, N = 4122429, Y = 4126653.

At a mark the input restricts its own state. The exterior offer at the exit is the union of M rows of attainable exit states. Different trials may use different assignments. For a two-terminal expression let I be its attainable relation on its own two terminal states after the mark restrictions. Its exterior relation A = M I M is computed by Boolean matrix multiplication. A pair in A records joint attainability at the other ends of two new edges. All these relations are invariant under simultaneous complementation of the bits and replacement of d by 3 − d.

## Proof by a finite induction

First move the closing cut to the atom containing r. Reversal only swaps terminal order. In series absorb the child without r into the complementary expression in series. In parallel combine that complement and the other branch between the same two junctions, keeping the direct branch if present. In a four- or six-port frame exchange the pair attached to the child containing r with 01. The old complement now occupies the vacated position, and the other child, if present, is unchanged. This exchange preserves the set of temporary links. All steps use the original graph and reduce the depth of r in the selected expression. At the end a singleton or a marked three-port frame closes against an expression with at least one input. The latter expression can have marks coming from both original subtrees.

Rows in basis.txt have a tag, a pair count and 22 row masks. The first tag digit is 1 for ordinary expressions, 2 for nonempty all-N inputs and 3 for nonempty arbitrary P/N inputs. The second digit for a marked expression is 1 plus its terminal distance, capped at 3. Thus it distinguishes a singleton, adjacent terminals and terminals farther apart. Ordinary expressions are assigned 3 by convention. Their terminals are distinct. They never close directly at r after moving the cut because the complementary expression has at least one input. In series with a marked expression they yield actual terminal distance at least two. All other uses only need their terminals to be distinct.

A row covers an expression if its first digit is the same, its second digit is at least the assigned digit of the expression, and its matrix is contained in the actual exterior relation. All operations are monotone under this containment. For series this follows by defining
\[
 D(A)=\{(i,j):M[i]\times M[j]\subseteq A\}.
\]
For A = M I M we have I contained in D(A) and M D(A) M = A by taking the union of the permitted rectangles. For the second operand B = M J M the series result is
\[
 A D(B) M = M I M D(B) M = M I B = M I M J M.
\]
The formula is monotone in each operand. The checker verifies the rectangle identity on every supplied row.

In parallel choose words at the two junctions. Require their corresponding positions to form pairs in the two child relations, using M for a direct branch. Retain the third positions and apply M at both ends. When a direct branch is present, require a nonsingleton child, since a singleton would create a triangle. The new distance digit for a marked expression is then 2, and otherwise 3. In series the digit is the sum capped at 3.

For a six-port frame let T be a set of witnessed internal state tuples and A,B the children's exterior relations. Before applying M on the two remaining positions, the lower relation consists of
\[
 \{(t_0,t_1): t\in T,\ (t_2,t_3)\in A,\ (t_4,t_5)\in B\}.
\]
The two choices of extensions into the children are independent because the two subgraphs are disjoint. The four-port operation omits the second pair test. A singleton child is forbidden across adjacent frame vertices. A marked output gets digit 2 if 0 and 1 are adjacent, 3 otherwise. In each binary operation the larger first digit applies. Every exclusion by distance remains sound when a row with larger digit is substituted for the actual operand. A closing singleton requires digit 3. A closing three-port frame whose two attaching vertices are adjacent requires digit at least 2.

The program checks coverage of the atoms and the results of these operations, including reversal and passage from all-N to arbitrary P/N. Thus every complementary expression after moving the cut contains a row of the proper type. For each such row and each possible closing atom with legal distance, keep the attainable states at its mark and apply M. The verifier checks inclusion of N for arbitrary inputs and Y for all-N inputs. These last tests complete the induction. There is no assumption that a row taken in isolation has an exact realizing graph.

## Frame enumeration and tuple witnesses

The checker fixes the labels of the port vertices and numbers other vertices in discovery order. To see completeness, for each eligible graph choose a numbering of the other vertices maximizing its upper triangle in row order, with a 1 preferred to a 0. The fresh neighbors in a row must occupy the next unused labels by exchange. Connectivity ensures that all nonports have an earlier neighbor. Two consecutive unprocessed nonports with the same earlier neighborhood are interchangeable, so a row cannot use only the later one. When two successive nonport rows have identical neighborhoods preceding both, that neighborhood is nonempty. They cannot be adjacent by triangle exclusion. Their first difference in later columns must favor the earlier vertex, again by exchange. These are the ordering prunings of the generator.

For six ports the program also identifies frames up to swapping the two ends of any of the three pairs, exchanging the two child pairs, and permuting all remaining vertices. It takes the maximum binary adjacency code under these permutations. Equal codes give an explicit isomorphism. Reversal covers either orientation of each child and the result, and the two child choices are both quantified. Repetitions for other arities are harmless.

At each vertex the code branches on triples of bits, with the free bit of port 0 fixed to zero by complementation. Neighbor propagation enforces equal edge bits and unequal sums. Forced mixed vertices must already induce paths of order at most five. Indeed a mixed vertex has at most two positive capacities and mixed edges require positive capacities at each end. In each connected mixed component of p vertices and e edges we have 5e ≤ 4p. This excludes cycles and enforces the path bound.

For each surviving assignment place zero capacity at saturated ports. The two ends of a mixed path of order p can share 5 − p units of capacity. At vertex j of the path, numbered from 1, use capacities
\[
       j-1+t,\qquad 5-j-t,\qquad 0,\qquad 0\le t\le 5-p
\]
in the preceding, following and spare directions. At each end choose the free incidence if present for the direction leaving the path. A singleton path has at most one port and can give it four units. A port internal to a mixed path gets zero. If both ends have ports, enumerate all splits. If just one has a port, give it the whole budget. All recorded tuples are attainable, which suffices for lower bounds. The two complementary orientations are restored in the pair and exit tests.

## Relation to the previous certificate

The 346 rows split as 91 ordinary, 113 all-N and 142 arbitrary. The file previous.txt reproduces the earlier 311-row table from the alternate certificate. The checker verifies that each earlier row contains a current row of the appropriate type and distance.

The unmarked atom test has also changed. Put
\[
 R=(\{0,10,15,21\}\times\Omega)\cup(\Omega\times N).
\]
This is the 376-pair exterior relation of the 60 + 28m family as established in the earlier obstruction proof. The present checker verifies admission of R and its transpose. Neither contains any of the earlier 89 ordinary rows. This is a strict difference in the atomic relation test. The same underlying family was already available with its two terminal vertices treated as marked positions in the previous construction.

For X = P,N let S be respectively 2063358 or 1048542. The checker verifies M[S] = X. Taking the union of exterior rows indexed by S therefore imposes X on the first terminal itself. On R the resulting offers are N and the full set, respectively. Both projections of the transpose are full.

## An explicit use of two marked children

The script Example.py uses the following ordered frames, in graph6 notation.

| Name | Label | Ports |
|---|---|---:|
| C | MSP@@?QCOS@C@Q@D? | 2 |
| J | MqG___IA?J?a?c?P_ | 2 |
| F | G?iRIo | 4 |
| H | I@aAQGhD_ | 4 |
| T | ESXO | 6 |

Let p denote a marked singleton with input P, use + for series, use \(\parallel\) for parallel composition, and write brackets for filling the child pairs. Form
\[
  X=H[(C+C)\parallel p], \qquad
  Z=H[F[J\parallel p]], \qquad
  B=T[X,Z].
\]
The six-cycle T has edge set 02, 03, 14, 24, 15, 35. The two marks are on distinct singleton vertices. The child orders are 41 and 35, so B has order 82.

The script independently enumerates the bit triples in the five frames. Its path allocations give exact exterior relations. Indeed, on a path with p vertices the total capacity left after paying for all path edges is at most \(4p-5(p-1)=5-p\). At an internal vertex the third position must be zero. Thus any feasible port capacities are dominated by one of the enumerated allocations with unchanged bits and sums. Larger capacities only help direct compatibility. In particular all exterior witnesses survive in the enumeration. The imposed P restriction on the singleton is evaluated using the full set of words.

In order, the child exterior relations have 338 and 426 pairs. They coincide with rows 252 and 299 of previous.txt, numbered starting at 1. The result B has exactly 400 pairs. Its terminals are nonadjacent, both inputs are P, and no row of tag 33 of the earlier table is contained in that result. Row 310 of the new table has 324 pairs and is contained in it. This exhibits failure of the earlier finite table to be closed under this operation. It does not rule out a different decomposition or a different induction.

Close B against one more marked singleton. The script checks the resulting 83-vertex graph for simplicity, triangle exclusion, degrees, connectivity and absence of bridges. New row 310 alone gives all 22 exterior states there when this last singleton is the exit.

## Sharpness under all-N inputs

**Proposition.** For every integer \(m\ge 0\) there is a connected simple bridgeless triangle-free block of order \(74+28m\) with two marks whose exterior offer at the second mark is exactly Y when the first input is either N or P. For an arbitrary input set \(X\) at the first mark, the exit can be saturated with either bit if and only if \(X\) contains 1 or 16. If neither is present, no saturated exit is attainable.

Use C from the previous example, the two-port frame O with graph6 label OqG___GA?H?a?g?a?IOAI and the three-port frame D with graph6 label LqGO_WI@?C_H?L. Use vertex 0 of D for the input and 1,2 for its ordered terminals. In the expression
\[
              C^{2m+1}+O+D+O+C
\]
the power means series repetition. Close the two remaining terminals against an additional singleton with the exit mark. The frame orders are 14, 16 and 13, respectively. Each of the three frames is itself bridgeless, as checked by deleting each edge. The interframe links run around a ring of disjoint connected pieces. Hence every link is on a cycle and no triangle uses a link. The exit is the only new vertex, and the other mark belongs to D.

First take \(m=0\). Write \(Z(X)\) for the exterior relation of the open expression on the two attaching incidences at the closing singleton. The exact tuple enumeration in Sharp.py uses 12, 32 and 104 tuples for C, O and D. It computes the following identities where \(T=\{0,21\}\) and \(U=\Omega\setminus\{1,16\}\).
\[
\begin{aligned}
 Z(T)=Z(P)=Z(N)=Z(U)&=\Omega^2\setminus (T\times T),\\
 Z(\{1,\ldots,5\})=Z(\{16,\ldots,20\})&=\Omega^2 .
\end{aligned}
\]
All six masks are upward closed in capacity at fixed bit and sum. Consequently the dominance argument for frame tuples is exact at their input as well as at all joining edges. A saturated singleton must use two identical saturated states on its attaching incidences. A mixed singleton has mixed attaching states and can realize any mixed exit state when the only omitted pairs lie in \(T\times T\). Thus for P and N the free states at the exit are precisely 1 through 20. Their direct image is Y.

No input disjoint from \(\{1,16\}\) can supply a pair in \(T\times T\), by inclusion in U. Each such pair occurs for input \(\{1,\ldots,5\}\), and its witness must therefore use 1. The second majority input likewise forces 16 for these pairs. This proves the stated threshold even for input sets that are not upward closed. In particular every input containing both saturated states gives Y or the full set, with the latter occurring exactly when the input also meets \(\{1,16\}\).

Finally the exterior relations of one and three copies of C in series agree entry by entry. The sizes for one, two and three copies are 428, 284, 428. Substitution of an equal exterior relation preserves all choices at the other ends of its attaching edges. Repeating the substitution proves the identities for the entire family. This also proves that the all-N guarantee cannot in general be strengthened to the full set, even with only two marks.

## Reproduction

Use a GNU-compatible C++20 compiler, with assertions enabled, and work in this directory.

~~~sh
python -B Example.py
python -B Sharp.py
g++ -O3 -std=c++20 Marked.cpp -o marked
./marked --full
~~~

The default invocation without the flag omits only the direct two-port enumeration at order 18. The six-port part checks 8 representatives of order 6 and 105 of order 8. The full run passes 18,964,841 inclusion tests and 24,138,863 exit tests. The exact eligibility and test counts for every order are in verified.txt. The independent examples use only Python 3.10 or newer and its standard library.
