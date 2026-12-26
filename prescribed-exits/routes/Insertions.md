# Oriented insertions in a graph already having the five-vertex bound

Let a two-terminal piece in the order \(0,59\) admit the exterior relation
\[
        R=(U\times N)\ \cup\ (\{0,10,15,21\}\times U),
        \qquad U=4194303,\quad N=4122429.
\]
The displayed sets in the second product are state indices. The program Guards.py certifies this inclusion for the ordered 60-vertex piece. Either coordinate of \(R\) may be saturated with the other arbitrary.

**Theorem.** Let \(K\) be a simple cubic graph with a fixed \(\mathcal P_5\) labeling. On any specified set of edges insert copies of this piece, using disjoint interiors. The following hold.

1. If the given labeling has maximum mixed path order at most four, then every choice of orientations gives \(\mathcal P_5\).
2. For any labeling with maximum mixed path order at most five, one can always choose orientations giving \(\mathcal P_5\). In fact at most one orientation per mixed path of order five ever needs to be specified, and only if just one inserted edge meets that path.
3. For a single insertion, at least \(21/22\) of all oriented edges of \(K\) give \(\mathcal P_5\) by this test. This is a guarantee over all oriented placements. At each particular edge at least one of the two orientations works.

With the actual 60-vertex piece, if \(K\) is connected and bridgeless, at least one insertion is made, and no triangle remains entirely direct, the result is a triangle-free snark. The theorem uses no bipartiteness assumption.

## Proof

Keep every originally saturated vertex saturated with its old bit. We will keep every other old vertex mixed. Positions facing saturated vertices initially have their original bit and may have any capacity at the mixed end. This is true also on inserted edges since the saturated end admits every partner.

For each original mixed path \(v_1,\ldots,v_p\), \(p\ge2\), let \(a_i\) count the one-bits on incidences leading from \(v_i\) to saturated vertices. The two end counts are in \(\{0,1,2\}\) and internal counts are in \(\{0,1\}\). The order of two exterior incidences at an end is immaterial, since a vertex word permits arbitrary permutations of its positions. Keep the exterior bits fixed for now.

Use a type string of length \(p-1\) on the internal edges of the path. Type 0 means direct, type 1 means terminal 0 attached on the left and 59 on the right, and type 2 denotes the reverse. Assign these types the relations \(M,R,R^{\mathsf T}\), respectively. With \(C_x=M[21x]\) and \(B_{x+y}=O(C_x,C_y)\), start with \(B_{a_1}\). For each successive edge take the image under its type relation. At an interior vertex turn the arriving mask \(V\) into \(O(V,C_{a_i})\). At the last vertex test intersection with \(B_{a_p}\). These operations describe exactly the local word choices with the stated lower bounds, since each path vertex has an exterior incidence from a saturated neighbor, hence is mixed.

The program Insertions.py checks every count sequence feasible before insertion and then every type string. The original path order one always works with its original word.

| Path order | Original count sequences | Type tests | Failures of this test |
|---|---:|---:|---:|
| 2 | 4 | 12 | 0 |
| 3 | 6 | 54 | 0 |
| 4 | 8 | 216 | 0 |
| 5 | 10 | 810 | 4 |

Up to reversal and simultaneous bit complementation the only failing input is
\[
           (a_1,\ldots,a_5)=(1,0,1,0,2),\qquad
           \text{types}=(1,0,0,0).
\]
The reverse path has the endpoint with count one at the other end. Thus for a fixed original path there is at most one risky oriented internal edge. If any edge to a saturated neighbor was also replaced, one may flip the bit on just its mixed-side incidence, since the saturated side of \(R\) or its transpose admits every partner. All legal changes of one count by one in the exceptional sequence restore feasibility, as checked in the program. This operation changes no other path.

Consequently the only remaining orientation prescriptions concern paths of order five with exactly one insertion meeting the path. Reverse that insertion if necessary. These prescriptions are independent on distinct paths. All local choices extend across the inserted pieces, proving the first two conclusions.

If \(n=|V(K)|\) and there are \(p\) paths of order five, those paths have \(7p\) incidences to saturated vertices. Each saturated vertex receives at most three, so \(n\ge5p+7p/3\). At most \(p\le3n/22\) of the \(3n\) directed placements can be exceptional. This proves the fraction in the last assertion. The test does not assert nonexistence of a labeling at an exceptional placement.

Run python -B Insertions.py alongside BipartiteN.py. The verification uses the standard library only.
