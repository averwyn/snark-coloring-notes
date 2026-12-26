# A second matching theorem allowing all three difficult rows

Use the same 22 incidence states and direct relation as in matching14/Proof.md. Number rows of seed218.txt from one. A matrix represents a piece if its exterior relation contains every entry of the matrix. Pick a representative for each edge and use the transpose when reading backwards. Put

    G = {3,4,13,15,17,18,19,21,25,37,38,41,57,61,123,215,216}.

These 17 matrices are closed under transpose. Row 25 is symmetric. They cover 188 of the 218 oriented records, including all six records that lie outside the rectangular reduction in matching14.

**Theorem.** Let the core be any finite simple cubic graph and its direct edges any matching. Suppose that each remaining edge has a representative in G. On the set of endpoints of the direct edges form the graph J of the nondirect edges between them. Assume that every odd cycle of J of length at least five contains an edge whose representative differs from 25. Then the expanded graph admits a locally irregular binary edge coloring with all mixed paths of order at most five. If every replacement has representative 25, the same conclusion holds without the odd-cycle hypothesis.

## Choosing the selected vertices

The graph J has maximum degree two. On each path and even cycle pair off consecutive vertices along the component, leaving at most one unpaired vertex at a path end. On an odd cycle leave one unpaired vertex incident with an edge different from 25 when possible, and pair off the rest consecutively. Use the union of these auxiliary pairs and the direct matching. It is a union of paths and even cycles since both edge sets are matchings. Two-color it, calling one class selected. Also select every core vertex not incident with a direct edge. The direct edges now run from selected to unselected.

Each unselected vertex has a selected mate across its direct edge. The graph induced by the unselected vertices is a union of paths on at most three vertices. Indeed every segment of three consecutive unselected vertices must be centered at an unpaired vertex on an odd cycle, since it cannot contain both members of a pair. A triangle cannot have all three vertices unselected. No segment of four is possible. On a path of three unselected vertices the two internal labels cannot both be 25, by the hypothesis on odd cycles.

## Local extension

Give each selected vertex a saturated word of bit 0 or 1. Each matrix in G admits all four saturated pairs, so edges between selected vertices cause no constraint. For a path of r unselected vertices let \(a,b\) be the bits of the adjacent selected vertices at the two ends along the nondirect edges, and \(c_1,\ldots,c_r\) the bits of the selected direct mates in order. These variables may refer to the same vertex in different positions. The following finite tests treat the positions independently first, so repetitions are allowed afterwards.

* For \(r=1\), any choices extend.
* For \(r=2,3\) and the allowed internal labels, one parity condition on \(a+c_1\) suffices, independently of all other bits. A second sufficient condition, usable instead, prescribes the parity of \(c_r+b\).
* With both boundary and all interior labels 25, all zero bits extend for each of the three lengths, including the excluded triple.

To verify this, read both boundary matrices from the selected side. Their two saturated rows at 0 and 21 respectively contain the corresponding pairs of rows of some matrix in \(\{17,38,61\}\), using the same matrix for both bits. This gives nine boundary choices in total. Start with the left matrix row indexed by \(21a\). At vertex \(i\) take all outputs of words whose first entry belongs to the current set and whose second entry has mixed sum and bit \(c_i\). This second entry is exactly what the direct edge to a saturated mate allows. Pass the output across the next internal matrix, or at the last vertex test intersection with the right boundary row indexed by \(21b\). For each boundary and interior choice, and all \(2^{r+2}\) bit vectors, the infeasible vectors are empty at length one. At the two larger lengths their projections onto each of the two end parities each omit at least one value. These are 9, 153 and 2592 choices at the three lengths. The verifier also checks the uniform row-25 claim.

## Simultaneous choices

In the uniform case the all-zero conclusion now settles the theorem directly. For the general case use one variable per selected vertex. Each nontrivial path offers two candidate parity equations, each drawn as an arc from the selected direct mate of the relevant endpoint to its selected neighbor on the other incident boundary edge. Loops are impossible by simplicity of the core. Outdegree is at most one since the direct edges form a matching.

For any r nontrivial paths the \(2r\) candidate arcs have binary incidence rank at least r. Indeed a connected component on m vertices containing at least one arc has \(m\ge2\), at most m arcs by the outdegree bound, and rank \(m-1\ge m/2\) by a spanning tree. Thus one can choose one independent equation per path. To see this directly, use induction on the number of lists. For a tight proper nonempty subfamily solve it first, then pass to the quotient by its span and use the inequalities for unions with the tight subfamily. If no proper nonempty subfamily is tight, choose any nonzero row from the first list and pass to the quotient by that row. Every remaining subfamily has enough slack. The one-list case is immediate.

Solve the independent equations over the binary field, then extend each path by the local test. All choices respect the lower matrices, so the disjoint pieces extend independently. The capacity condition proves the claimed bound as in matching14.

## Verification

Run `python -B verify.py` in this directory. It needs only Python's standard library. The file seed218.txt acts as a list of explicit matrices. The statement uses their contents only. The graph-to-matrix computation and the definitions of the states are in matching14.
