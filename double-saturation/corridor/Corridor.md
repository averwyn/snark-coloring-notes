# Prescribed exit on a graph built with three open incidences

Use the words, states and edge relation \(M\) of the exit-capacity problem. All mixed paths have budget five. Write \(T=\{0,21\}\) for saturated states, \(P=X_{21}\), \(N=X_{12}\), \(Y=P\cup N\). The two input masks are 3995577 and 4122429. A mark is a free incidence constrained on its own side by \(P\) or \(N\). Inputs are independent.

## The theorem

A frame has ordered degree-two ports \(0,\ldots,a-1\), degrees three elsewhere, and is simple, connected and triangle-free. Each of its edges must have a bypass after temporarily adding a triangle on ports 0, 1 and 2. Parallel temporary edges are permitted. Delete all temporary edges before use. Larger pieces mentioned below are attached with fresh disjoint vertices. Require the final graph to be an admissible block.

Start with one of the following left ends.

* A three-port frame of order at most 15.
* A single vertex with three open positions, numbered 0, 1 and 2.

In position 0 add the exit vertex \(r\), with one edge to the left end, the free exit incidence, and an open incidence for continuing position 0. Positions 1 and 2 can stay as they are. Alternatively extend either or both by a two-terminal piece, joining its first terminal by an edge and retaining its second as the new open position. Its exterior relation, measured across its two attachment edges, must contain one of the 91 rows tagged 13 in basis.txt. These ordinary pieces have distinct attachment vertices. This is an intrinsic lower-bound condition, verified in particular for the ordinary expressions of the earlier two-set note.

Perform any number of the following steps in any order, always keeping three open positions.

1. At any position append a vertex with a mark, joining by an edge and retaining one open incidence.
2. Select any two positions. Join each by an edge to a fresh vertex and run a path between the two fresh vertices. Give every internal vertex on this path a mark. A single edge is allowed. The two fresh vertices have one open incidence each, continuing their respective positions.

Close the three positions by edges to ports \(0,1,2\), in order, of a disjoint frame from this list.

* Three ports and order at most 15.
* Four ports and order at most 14. Give port 3 a mark.
* Five ports and order at most 11. Give ports 3 and 4 marks.
* Five ports and order at most 9. Connect ports 3 and 4 by a marked two-terminal piece whose exterior relation contains a row tagged 31, 32 or 33 of basis.txt. When 3 and 4 are adjacent require tag 32 or 33. The tags allow a single marked vertex when a triangle would not result.

Require at least one mark in the steps or the closing frame, including its possible marked piece. No bound is imposed on the number of steps, the number of marks, the subdivision lengths or the number of times the selected pair changes. The two initial ordinary pieces may have arbitrary order.

**Theorem.** The exterior offer at \(r\) contains \(Y\). If \(r\) cannot be saturated, both types have capacity four. Thus deleting \(r\) allows the two exposed vertices to be simultaneously saturated with equal bits and also simultaneously saturated with distinct bits.

The theorem also applies if either three-port frame is replaced by an arbitrary larger frame whose exterior relation contains that of an allowed frame with the same ordering. At the closing end respect the adjacency of ports 1 and 2 when the two corresponding positions share a vertex. In that case the lower-bound frame must have nonadjacent ports 1 and 2. These substitutions require the graph assumptions above.

## Proof

We use finite relations with Boolean composition. For a set \(X\) of states let
\[
 B(X)=\{(u,v):(u,v,w)\in W,\ w\in X\}.
\]
For any trial \(q\) the first leg of the left end has relation
\[
 R_q=M B(M[q]\cup M[\bar q]) M ,
\]
where the bar complements bits and sums. All the systems are invariant under simultaneous complementation. A successful complementary pair therefore supplies both trials. It suffices to check trials 0, 2 and 7. Indeed 0 requires a mixed exit, while \(M[2]=\{0,10\}\) and \(M[7]=\{0,5\}\). These give exactly the two capacity-four alternatives or a saturated exit. Different trials may use different assignments. With a mixed exit of capacity four both neighboring vertices must be saturated. Equal bits give the minority type and distinct bits the majority type.

For an internal triple relation \(I\) and binary relations \(R_i\), denote the independent image by \(I[R_0,R_1,R_2]\). The initial context is the ternary relation
\[
                 C=I[R_q,R_1,R_2],
\]
where the remaining choices are \(M\) or one of the ordinary rows. A context records sufficient states on the **other** ends of the three new attachment edges. It also has a flag for coincidence of the exposed vertices in positions 1 and 2. This occurs initially only with a single left vertex and two direct positions. No other pair can coincide. The flag is cleared when either of these positions is used. With the flag set a direct new edge in step 2 on positions 1 and 2 would make a triangle and is forbidden. A closing frame with its ports 1 and 2 adjacent is then forbidden as well.

Step 1 in coordinate \(i\) applies the image \(B(X)M\) in that coordinate alone. For step 2 write the chosen positions in cyclic order and rotate them to the first two coordinates. Given the relation \(R\) across the joining path, form
\[
 J=\{(u,v,k):(a,d,k)\in C,\ (a,b,u),(d,e,v)\in W,\ (b,e)\in R\}.
\]
The new context is \(J[M,M,\mathrm{Id}]\), rotated back. The formula uses the actual words at the two fresh vertices, so each retained tuple has a realization. Use \(R=M\) for a direct edge. With marks on the path, use one of two common lower relations. For one or three marks use the intersection of \(M B(X)M\) over \(X=P,N\), of size 228. For two or four use the intersection of \(M B(X)M B(Z)M\) over all four pairs, of size 282. At five marks every relation is full, and extension by another mark preserves fullness. The finite calculation checks the relevant inclusions on all strings through length five and checks the last implication. Any further length is therefore covered.

All updates are monotone. At each stage it suffices to keep inclusion-minimal contexts within each flag value. For initialization one can also reduce before all leg choices are made. Keep a representative internal relation with unprocessed coordinates untouched, comparing the images with \(M\) applied to each unprocessed coordinate. This is valid because every subsequent choice starts with a factor \(M\), including the direct relation. For a row \(R\) in the table the code verifies \(R=M D(R) M\), with
\[
 D(R)=\{(i,j):M[i]\times M[j]\subseteq R\}.
\]
Similarly at the closing end we may compare three-port frames by their exterior relations, separately by adjacency. The context there ends with a factor \(M\) on every coordinate. Thus intersecting the internal relation of a closing frame with the context is equivalent to intersecting the exterior relation of the frame with the corresponding relation before these last factors.

For each trial first close the initial contexts under all direct steps of type 2, retaining families without marks. Apply each possible first marked move, then close the resulting marked family under **all** moves. The program processes only the newly retained family at each generation. If a context generated earlier is deleted, each of its continuations is covered by the corresponding continuation of a retained subset with the same flag. When a generation adds no retained member, the family is closed. This proves coverage by induction for every finite sequence, without a depth hypothesis.

Every closing three-port frame is tested against the marked family. The closing frames with additional marks are tested against the union of the two families. For the latter check the program indexes the contexts by bit positions. It starts with all allowed contexts and deletes those intersecting each feasible closing triple. An empty bit set proves success for all the required contexts. Projection to a closing triple is allowed only after all extra input or marked-piece constraints are checked on that same tuple.

## Exhaustive frame calculation

The generator in Corridor.cpp fixes the ordered ports and introduces all other labels by discovery. To verify completeness choose a labeling maximizing the upper triangle of the adjacency matrix in row order, with a one preferred to a zero. Among the nonports, fresh neighbors have the earliest available labels. Consecutive future nonports with identical earlier neighborhoods are interchangeable up to the current row, so the first cannot be skipped in favor of the second. For two consecutive nonport rows with identical earlier neighbors, these neighbors are nonempty by discovery. Triangle exclusion makes the rows nonadjacent, and exchange requires the first differing later column to favor the earlier row. The program tests connectivity and each one-edge deletion with the specified temporary links.

At each vertex enumerate its eight bit triples, pruning incompatible shared bits, equal sums across an edge, and forced mixed components containing a cycle, a branch or more than five vertices. At a complete assignment the exposed endpoints of a mixed path of order \(p\) share \(5-p\) units. Retain every maximal split at two exposed ends or assign the full slack to a single exposed end. Any exposed incidence at an interior vertex has zero capacity. These maximal tuples are feasible by the usual path allocation \(j-1+s,5-j-s,0\) at the vertex in position \(j\), with \(0\le s\le5-p\). This preserves all the comparisons at fixed bits and sums. Fixing the first free bit to zero is justified by complementation. Every table row is checked for that symmetry. The checker reads only basis.txt and regenerates the frame data itself.

The proof is confined to the stated three-position constructions. It does not show that arbitrary marked graphs admit such a construction. The terminal relations and steps are tested by program, while the induction and representation argument are mathematical parts of the proof.

## Records

| Trial | Initial contexts | Closed without marks | Closed with marks | Comparisons with ordinary terminal frames |
|---|---:|---:|---:|---:|
| 0 | 5,504 | 9,335 | 12,619 | 83,144,608 |
| 2 | 4,325 | 8,593 | 24,590 | 162,020,866 |
| 7 | 4,325 | 8,676 | 25,084 | 165,275,832 |

For each trial the further tests cover 285,146 four-port and 258,632 five-port parameter choices, each checked against the applicable contexts simultaneously. These numbers count comparisons and generation choices with possible repetitions. No value counts nonisomorphic graphs.

Run in the directory containing basis.txt. The computation requires GNU C++20 with assertions enabled.

~~~text
g++ -std=c++20 -O3 Corridor.cpp -o corridor
./corridor
~~~

The same tests can be run separately by passing 0, 2 or 7 as the command argument. The three individual records were combined in that order, with the identical initialization and final success lines printed once in corridor.txt. The 346-row basis file is unchanged from the previous two-set calculation. Its containment is a condition on inserted pieces. The proof does not presume that every two-terminal graph contains a row.
