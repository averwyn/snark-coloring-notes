# Joining three-terminal pieces using only direct edges

## A family of triangle-free snarks

Let \(H\) be a finite connected loopless cubic multigraph. At every vertex put a disjoint copy of the 13-vertex graph with graph6 string ``LC`QPW_C?C?F?M``. Its three terminals are 0, 1, 2. Assign the three incidences of the vertex bijectively to these terminals in any order. For each edge join the indicated terminals by one direct edge. There are no split links.

**Theorem 1.** This graph has \(\mathcal P_5\). If \(H\) is bridgeless, the graph is a triangle-free snark on \(13|V(H)|\) vertices.

Here \(\mathcal P_5\) means that edges have bits, the incident sums of adjacent vertices differ and the vertices of sum 1 or 2 induce paths of order at most five. This implies a locally irregular two-edge-coloring in a cubic graph. A snark means a connected simple bridgeless cubic graph with no proper three-edge-coloring.

**Proof.** The internal edge list, in the order used to read the witnesses, is
~~~text
03 04 15 16 27 28 35 39 46 47 57 6-10 8-11 8-12 9-11 9-12 10-11 10-12
~~~

Each terminal receives a free incidence with bit zero. Call its type \(S\) if its sum is 0 or 3 and \(M\) if its sum is 1 or 2. The following witnesses give the requested types in order \(0,1,2\). Sums include the three free bits. The bound in the table refers to the largest mixed component inside this piece.

| Types | Internal bits | Bound |
|---|---|---:|
| MSS | 010000001110111111 | 2 |
| SMS | 000100011101010101 | 2 |
| MMS | 101100100010110000 | 3 |
| SSM | 000011101110110000 | 2 |
| MSM | 010001111000111100 | 5 |
| SMM | 000110010101001111 | 5 |
| MMM | 011010000110111111 | 2 |

At each vertex of \(H\) pair any two of its three incidences. Impose opposite types on each such pair and on the two ends of every edge. On the set of incidences the constraints form paths and cycles alternating between the two kinds of pair. Every cycle is even, so all types can be assigned. Each vertex consequently uses one of the first six rows. Use bit zero on all joining edges. Every joining edge has a saturated and a mixed end, hence distinct sums. No mixed path crosses a joining edge. The table proves \(\mathcal P_5\).

The independent script `check.py` verifies directly that the piece is connected, triangle-free and bridgeless and has no proper three-edge-coloring, even before filling the free incidences. It tries each unused color at each edge and backtracks whenever no color is possible. A proper three-edge-coloring of the assembly would restrict to such a coloring. If \(H\) is bridgeless, each edge of \(H\) lies on a cycle that lifts through connected pieces. Every internal edge already lies on a cycle. Distinct terminals give distinct joining edges even in the presence of parallel edges in \(H\). The joining edges form a matching, and no single joining edge belongs to a triangle because it connects two different pieces. This proves the claimed snark properties.

## A local criterion for arbitrary pieces

A three-terminal piece is a connected simple graph with three distinct degree-two terminals and all other vertices cubic. Its **signature** records the realizable triples of terminal types and triples of bits on the free incidences. Check the incident sums including the free bits, require unequal sums at every internal edge, and bound each internal mixed component by a path of order at most five. There are at most 64 entries. Complementing all bits leaves the terminal types unchanged. Thus for each type word \(t\) it suffices to record the set \(D_t\) of possible pairs
\[
  (b_0+b_1,\ b_0+b_2)\in\mathbb F_2^2 .
\]
An entry in \(D_t\) certifies both triples in the corresponding complementary pair.

**Theorem 2.** Use any finite loopless cubic multigraph as in Theorem 1 and allow the pieces to differ. Choose one pair of ports independently at each piece. Consider just the four type words in which these two ports have opposite types. Either of the following global hypotheses suffices for \(\mathcal P_5\).

* At every piece, each of its four words admits \((0,0)\) in \(D_t\).
* At every piece, each of its four words has \(|D_t|\ge3\), or has \(|D_t|=2\) and \((0,0)\in D_t\). The alternatives in this second hypothesis may vary from word to word.

The second condition includes the special case in which all four words at every piece admit at least three pairs. No order bound on the pieces is needed.

**Proof.** Assign the types as before, with the chosen pair at each piece. Under the first hypothesis all joining bits may be zero. For the second hypothesis put a variable \(x_e\) on each edge of the multigraph.

A piece allowing exactly two parity pairs, one of them \((0,0)\), imposes precisely one equality between two of its three edge variables. This follows because the three nonzero vectors in \(\mathbb F_2^2\) give the three possible equality lines. Form an auxiliary graph on the variables, joining those equated. Each variable participates in at most two equalities, one per incidence. Identify the variables throughout each connected component. Each resulting variable occurs at most twice among the remaining pieces. Indeed a component on \(m\) vertices uses at least \(m-1\) equality edges, consuming at least \(2(m-1)\) of its original \(2m\) positions.

At any remaining piece exclude one complementary pair of triples \(z,\bar z\) so that all other triples are admissible. If every triple is admissible make an arbitrary exclusion. For any two distinct positions \(i,j\), the equation
\[
       x_{e_i}+x_{e_j}=1+z_i+z_j
\]
suffices to avoid the excluded pair. After identification some coefficient vectors may be zero. We show one can choose one vector per piece so that the chosen vectors are linearly independent.

Take any subfamily of the lists of three coefficient vectors. Form a graph on the identified variables used in this subfamily, drawing all three position pairs for each list. A connected component with \(q\) variables and \(h\) lists satisfies \(2q\ge3h\), since each variable occurs at most twice. The vectors have rank \(q-1\) there by a spanning tree, with repeated edges and loops unable to raise the rank. For \(h=1\) we have \(q\ge2\). For \(h\ge2\), the same inequality gives \(q-1\ge h\). Summing proves the rank condition for independent representatives.

For clarity, if every union of lists has rank at least the number of lists, independent representatives exist by induction. For a nonempty proper subfamily attaining equality, choose its representatives first and pass to the quotient by its span. Adjoining the tight subfamily to any remaining subfamily proves the necessary quotient inequalities. If no such subfamily exists, choose a nonzero vector from a first list and quotient by its span. Every remaining nonempty union had at least one spare rank. The empty and single-list cases are immediate.

The chosen equations therefore have a solution for their prescribed right sides. Restore the identified variables and realize the resulting bit triples independently in all pieces. Every joining edge still has opposite types, so adjacent sums differ and mixed paths stay inside pieces. This proves the theorem.

## Finite catalogue and a limitation

The three-link enumeration in the companion `Mixed.zip` retains 6,110 ordered representatives among triangle-free pieces of order at most 15 whose bridges each separate the terminals into two nonempty sets. The script `catalogue.py` regenerates them and computes the signatures. It uses length indices \(0,11\) for the saturated states, with bit determined by the block of eleven indices. In the 32-bit representation each type word contributes four bits. A mixed terminal contributes 1 to its type digit. A type word has index \(t=t_0+2t_1+4t_2\), and the two parity coordinates select the bit \(4t+2p_1+p_2\).

These classifications pass to a piece whose exterior tensor contains that of a retained representative. Testing a free incidence against a saturated exterior state forces a mixed state of the same bit. Testing against a mixed exterior state of capacity zero forces a saturated state of that bit. Each test thus forces precisely one type and bit. Projection to types and bits preserves the lower inclusion.

| Criterion | Ordered records | Distinct signatures | Inclusion-minimal signatures | Minimal up to port permutation |
|---|---:|---:|---:|---:|
| Total | 6,110 | 4,271 | 530 | 117 |
| Equal bits | 3,974 | 2,547 | 162 | 32 |
| At least three pairs | 4,664 | 3,022 | 162 | 32 |
| Second hypothesis of Theorem 2 | 5,099 | 3,418 | 264 | 51 |

Each count allows the chosen pair of ports to depend on the piece. The last row includes 73 non-Tait ordered records. These are counts of retained representatives, without a claim of counting nonisomorphic graphs.

The opposite-type method has a limitation. The piece with graph6 string `LkGO_WI@?C_H?L` has no solution of the local conditions with two or more saturated terminals. With this piece at every vertex there are at most \(|V(H)|\) saturated ports, whereas the method needs \(3|V(H)|/2\). This excludes only this method. A joining edge between two mixed ends might work with appropriate sums and capacities.

## Verification

Run `python -B check.py` in this directory to verify the concrete example using only Python 3.10 or later. The program enumerates all local bit triples that agree on edges and distinguish sums at completed adjacent vertices. It then checks the mixed components of every solution. It also certifies all 56 type and bit triples other than the eight with every terminal saturated.

Run `python -B catalogue.py` to check the finite counts. The script needs the companion `Mixed.zip` in the parent directory and a GNU-compatible C++20 compiler with unsigned 128-bit integers. The recorded outputs are `verified.txt` and `catalogue.txt` respectively. Theorems 1 and 2 do not depend on the catalogue counts.

