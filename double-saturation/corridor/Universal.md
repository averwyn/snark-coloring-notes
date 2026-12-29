# Two witnesses on an unrestricted terminal piece

Use the construction and notation of Corridor.md up to the closing frame. Keep the graph hypotheses and at least one ordinary input. Replace the closing frame by an arbitrary connected piece with three distinct attachment vertices, assigned marks elsewhere and free attachment positions numbered 0, 1, 2. Require every vertex to have three incidences counting the marks and attachments. The construction can use any finite sequence of the permitted moves, including the empty sequence. No restriction on the order or construction of the new piece is needed.

**Theorem.** Suppose the piece can realize the two internal triples
\[
                      (10,5,5),\qquad (5,10,10).
\]
These are separate realizations under the same input constraints. Then the offer at the exit contains \(Y\). In particular if the exit cannot be saturated, deleting it permits simultaneous saturation at its two neighbors with equal bits and also with unequal bits. The same conclusion holds for every pair of triples listed in universal.txt.

Here 5 means a mixed majority bit zero with capacity four, and 10 means a mixed minority bit zero with capacity four. Thus in the two displayed realizations all three attachment vertices are isolated mixed vertices in the piece.

## Proof

An attachment in state 5 or 20 has unequal bits in its other two positions. They have capacity zero, and both neighbors are saturated. There cannot be a marked position at this vertex because every mixed mark costs at least one. The attachment bit may be flipped independently, changing the sum between one and two on all three positions of this vertex while keeping all capacities and the other two bits fixed. This remains valid for any collection of such attachments since they are pairwise nonadjacent. Global complementation is also permitted.

For triples with entries in \(\{0,5,10,15,20,21\}\), take the orbit under these operations. Replace 20 by 5, then identify triples under the permutation \(0\leftrightarrow21\), \(10\leftrightarrow15\), fixing 5. The lexicographically first representative gives 63 labels, since only the all-5 label is fixed. Reconstruct the complete set of allowed flips for each representative.

Use the initial contexts and closures from Corridor.md. For a retained context \(C\), define \(B(C)\) to be the subset of these 63 labels whose orbits are disjoint from \(C\). A pair of labels \(i,j\) suffices whenever there is no context with both \(i,j\in B(C)\). Indeed the state triples supplied by the two witnesses then hit every applicable context. The actual combination may choose a different witness, different flips and a different global complementation for each desired trial. The test even includes contexts with the coincidence flag when they would be inapplicable due to a triangle.

Universal.cpp regenerates the families from Corridor.cpp. For each label \(i\) it records the union of all \(B(C)\) containing \(i\), across all three trials. It checks 21,954 contexts for trial 0, 33,183 for trial 2 and 33,760 for trial 7, counting the two families separately. The 41 unordered pairs of different labels surviving this comparison include the displayed pair. Each is sufficient by the preceding argument. Failure of this particular sufficient test does not imply nonextendability.

## Examples of arbitrary order

Take an even cycle of any order \(n\ge8\), with vertices numbered cyclically from zero. Use vertices 0, 2 and 4 as the three attachment vertices, marking every other vertex by an arbitrary choice of \(P,N\). Saturate all odd vertices. For the first triple prescribe bits \(1,0,1,1\) at vertices \(1,3,5,n-1\), respectively. For the second prescribe \(1,1,1,0\). Assign arbitrary saturated bits elsewhere on the odd vertices. Use free bit zero at 0, 2 and 4. Each other even vertex may choose a free bit that keeps it mixed. Give every mixed vertex four units at its free position. Since every edge joins a saturated and a mixed vertex, these are the two asserted realizations.

## Reproduction

Keep Universal.cpp beside Corridor.cpp and basis.txt. Compile and run with assertions enabled.

~~~text
g++ -std=c++20 -O3 Universal.cpp -o universal
./universal
~~~
