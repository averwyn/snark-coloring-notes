# Two-terminal pieces that become bipartite after deleting one edge

## Statement

A two-terminal piece $P$ is finite, connected, simple and triangle-free. Two distinct vertices $x,y$ have degree two and every other vertex has degree three. At each terminal prescribe an incoming bit $c$ and the sum $h$ at the exterior end, with $c\le h\le c+2$. The state index $i=2c+h$ lies in $\{0,\ldots,5\}$. The six states in order are

$$
(0,0),(0,1),(0,2),(1,1),(1,2),(1,3).
$$

An accepted pair permits a weighting of the internal edges by bits. Every internal edge joins vertices of distinct incident sums, including the prescribed bits. The terminal sums must differ from their prescribed exterior sums. Complementation sends each index $i$ to $5-i$.

**Theorem (computer-assisted).** Suppose $P$ is nonbipartite and $P-ab$ is bipartite. Then $P$ accepts every ordered pair of exterior states outside the following lists. Up to isomorphism there is exactly one piece in this class that fails to simulate an edge.

| Order of $P$ | Possible omissions | Number guaranteed |
|---|---|---|
| $0\bmod 4$ | $(1,4),(4,1)$ | 34 of 36 |
| $2\bmod 4$ | $(0,1),(1,0),(4,5),(5,4)$ | 32 of 36 |

Both rows are sharp. In the second row the only piece with any omission has ten vertices. In labels with $x=0,y=1,a=2,b=3$ its edges are

$$
 02,\ 13,\ 04,\ 15,\ 26,\ 46,\ 37,\ 57,\ 48,\ 58,\ 69,\ 79,\ 89,\ 23.
$$

In particular every piece in the second row of order greater than ten accepts all 36 pairs. Here simulation of an edge means allowing all demands with the same bit and distinct exterior sums, so that a valid weighting lifts through a replacement while keeping all exterior bits fixed.

The assertion is independent of the order of $P$ apart from its residue. No minimality, bridgelessness or assumption on the lengths of paths of mixed vertices is imposed.

## Reduction to four exposed vertices

Write $H=P-ab$. If $ab$ were a bridge, a bipartition of either component could be flipped to make $P$ bipartite. Thus $H$ is connected and both ends of $ab$ lie on one side, say $A$. A missing incidence at an end of $ab$ counts separately from a terminal position. With $t_A,t_B$ the numbers of missing incidences in the two classes, degree sums give

$$
 3(|A|-|B|)=t_A-t_B.
$$

The four positions split two and two. Hence $a,b,x,y$ are distinct, $x,y$ lie in $B$, and $|A|=|B|$. Each terminal sees at most one of $a,b$, by triangle-freeness. Up to renaming $a,b$ and interchanging the terminals the extra edges among the four are precisely

$$
 \varnothing,\quad ax,\quad ax+by,\quad ax+ay .
$$

Assign labels $0,1,2,3$ to $a,b,x,y$ and side bits $0,0,1,1$. Expose these vertices and $ab$ and the extra edges. Every other connected component is bipartite. Record one position for every edge of the component to an exposed vertex, labelled by that vertex. Labels can repeat. The position is at a vertex of side opposite its label. For each component $W$ record

$$
 \sigma_W=|W\cap B|\pmod 2.
$$

Every nonempty component has at least two positions. Indeed the degree identity rules out one, and connectedness rules out zero. At each component the difference of the two numbers of position sides is a multiple of three. There are at most eight positions altogether. The program tries all partitions satisfying these necessary conditions, with both values of $\sigma_W$ except at a two-position component, which is treated independently of parity.

## Local extension and refinement

The only imported result is the **Substitution** proposition in *ThroughFive*, Section 2, proved in its appendix and included here as [Substitution.md](Substitution.md). For a connected simple bipartite piece with three positions, an extension exists whenever the total of the three boundary bits differs from all three exterior sums. For two positions an extension exists whenever the two exterior states differ. Both parts allow several positions at one vertex.

Use the two-position result by retaining a flexible link between the two exterior labels. The link permits distinct states even when its two prescribed bits differ. When a three-position component has three distinct pairwise nonadjacent exterior vertices, it suffices to weight a temporary vertex at these three positions and then expand it by the substitution result. This temporary vertex is fully exposed, so no additional positions can use it. It cannot create a triangle later. Each new exposed edge has at least one newly exposed endpoint, and a triangle through the temporary vertex would require a new edge between two of its old neighbors. For all other components use the following parity argument. A remaining three-position component cannot be a singleton since that would force a multiple edge or a triangle.

**Plans.** A plan assigns the three incidence bits at every exposed vertex and a flip $f_W\in\{0,1\}$ to every remaining hidden component. It respects the two fixed exterior tests, every exposed edge and every flexible link. In $W$ prescribe the side bit plus $f_W$ modulo two as the target parity. If $t$ is its number of positions and $c_i$ the incoming bits, require

$$
  \sum_i c_i = \sigma_W + t f_W \pmod 2.
$$

Here $|W|\equiv t\bmod 2$ by degree sums. This is sufficient for realising all the parities on a connected graph. Set nontree edges to zero and solve along a spanning tree from leaves to root.

If the exterior sum $d_i$ at position $i$ has the same parity as its target in $W$, call that position pinned. The plan allows at most two pins per component. It requires a bit $u_i$ such that $c_i+2u_i$ has the target parity and differs from $d_i$. When the contact has only one position this can be enforced by assigning $u_i$ to its other two incidences. For pins in opposite classes the two requested bits must agree, except in a separate four-position case handled below. With no pins, completing the parities suffices. Every internal edge of $W$ then has opposite endpoint parities.

**Possible failures.** If a pin has another position at the same vertex, expose that vertex as a leaf. Try every second position of the same side with a distinct exterior label. A contact with three positions would be a singleton and has already been excluded. Deleting the leaf leaves one connected component, with one new position for its edge to the leaf.

Now each pin is a separate contact with two internal edges. For independent pinned contacts delete them and form a connected multigraph on the remaining components, with one edge for each deleted pin joining the components touched by its arms. Loops are allowed. Mark a vertex of this multigraph if the parity condition fails in its component after the fixed arms are counted. There are evenly many marks since every deleted pin met its target parity. If there are none, fill the components. Otherwise choose an edge of a spanning tree for which a side has an odd number of marks. Such an edge exists by rooting the tree and taking a deepest marked nonroot vertex. Restore every pin except those crossing that cut. Deletion of this nonempty subset of one or two pins leaves exactly two connected shores, and each deleted vertex sends one arm to each shore. The program tests every such separation, with all distributions of the old positions and both compatible pairs of parity labels. A shore with no old positions is allowed when it has at least two new ones.

If the two pinned vertices are adjacent and request the same bit, fix all three incident internal edges accordingly. A connected remainder satisfies its parity condition by summation. A disconnected remainder has two components, each joined to just one pinned vertex. Deleting that one vertex gives a single-pin separation already tested. In the relaxed four-position case, if opposite-side pins could be adjacent the program additionally exposes their common edge and retains the entire connected remainder as one component. If that remainder is disconnected, a single-pin separation again applies. This also covers conflicting requests.

Each time vertices are exposed, remove their side bits from the hidden parity sum. All children may choose completely fresh plans. Geometries producing repeated explicit edges or triangles are impossible. There is no exclusion based on the order of a hypothetical counterexample.

**Free exposure.** If the plan search fails, choose any one remaining position. Expose its contact even without a pin. The leaf and separating cases are as above. A contact with one exterior incidence whose deletion leaves the component connected creates two positions labelled by this exposed vertex in that remainder. These are all cases. One successful choice must certify every one of its children. A depth or size limit on trying this optional step returns failure, so it cannot establish a false success.

This proves soundness by induction on the finite successful recursion trees. The cache records only completed successes within a fixed ordered pair of exterior demands and uses full labelled state strings. The search has a separate check of every successful local plan, including the original exterior tests.

## The finite check

Run `python -B run.py` in this directory with Python 3.10 or later and a C++20 compiler. The default compiler is `g++` and the environment variable `CXX` may specify another compiler executable. No third-party Python packages are needed. The source `check.cpp` adapts the MIT-licensed verification code of *ThroughFive*. Only the program sources are covered by `LICENSE-MIT`.

Each root has an explicit edge string formed by concatenating pairs of labels. Each hidden word starts with its parity bit followed by its sorted exterior labels. For example, `10123` is a component of odd $B$-class size with one position at each of the four labels. The root generator obtains 108 labelled layouts. Complementation allows the first state index to be less than three, giving 18 demand pairs per layout. The following five tests are outside the assertion being certified.

| Edges | Hidden words | Demand pairs omitted |
|---|---|---|
| `01` | `00023 01123` | $(1,4)$ |
| `010213` | `00123` | $(1,4)$ |
| `010203` | `01123` | $(1,4)$ |
| `010213` | `10123` | $(0,1),(1,0)$ |

All hidden words in these four rows have two positions in each class. The first three rows have both classes of even size in every component. The last has both classes odd in its single component. Counting the four exposed vertices gives the stated residues. The last row also proves the necessary configuration in the second case. The shape of the omitted tests is invariant under the allowed swaps after identifying equivalent layouts. The exceptional demands have been enlarged in the theorem to cover their full orbits. The check supplies no impossibility inference from a skipped test.

The replay checks $108\cdot18-5=1939$ labelled input rows. Reordering components with identical boundary words identifies 18 duplicates, leaving 1921 rows after that identification. In the local run it reported

```text
roots 1939 fails 0 calls 194469 plans 117918 settled 92789 depth 10 maxn 17 cache_hits 68143 peels 775
```

The depth and vertex count describe the calculation. The hidden components may be arbitrarily large.

For sharpness `run.py` also gives explicit edge lists and exhaustively enumerates every internal bit and both boundary bits on two examples. Both use terminals 0 and 1 and special edge 23. Their closures by the edge 01 are simple, triangle-free and bridgeless. The order-eight example misses exactly the two demands of the first row and the order-ten example exactly the four demands of the second row. Thus a nonbipartite piece one edge away from bipartite need not simulate a single edge.

## Uniqueness of the obstruction to simulating an edge

Only the last line of the skipped tests can prevent simulation. The second pass of the checker (`--edge`) starts separately from its two demand pairs. It modifies two rules to avoid losing the order and structure of the underlying graph.

1. No vertex represents an arbitrary three-position component. Before planning on a state, the checker branches on every three-position component that could be a singleton. Its labels must be distinct and pairwise nonadjacent, and its parity bit must equal the side bit of its contact. In that branch the singleton is exposed as an actual vertex and the checker recurses. If none of these singleton cases occurs, the remaining calculation can assume that every three-position component is nonsingleton. A later repetition of a singleton case only adds checks.
2. The claimed implication is now conditional on the original piece being different from the displayed ten-vertex graph. The only new base case requires ten explicit vertices, no hidden component and no flexible link. Every explicit vertex in this pass is genuine. After switching from the displayed labels to $a,b,x,y=0,1,2,3$, the checker tries the $6!$ permutations of the other labels and tests equality of the complete edge lists. A match is precisely an excluded case. Once a flexible link has been introduced it persists, so such a state cannot qualify for this exclusion.

The plan and refinement arguments are unchanged. In particular the singleton branch precludes a contact with three positions when peeling the remaining components. The replay reported

```text
roots 2 fails 0 calls 1042 plans 816 settled 715 depth 9 maxn 14 cache_hits 209 peels 6
exception matches 7
```

The seven matches count visits in the recursion. They all passed the same full edge-list comparison. Direct enumeration on that example proves that it really fails both tests. This proves uniqueness.

## Consequence for a smallest counterexample

Suppose a smallest counterexample to the binary weighting conjecture for connected, simple, bridgeless, triangle-free, non-Tait cubic graphs has a two-edge cut with a shore $P$ as in the theorem. The two cut ends on each shore are distinct, since otherwise an internal edge would be a bridge. Closing a shore by joining its ends gives a bridgeless cubic graph, allowing a parallel edge on the other shore. Indeed any bridge internal to a shore before closure must separate the ends. The new edge itself lies on a cycle.

The closure of $P$ has a proper three-edge-coloring. To see this directly, delete $a,b,x,y$. In the balanced bipartite remainder Hall's condition must hold. For a deficient $S\subset A-\{a,b\}$ let $T$ be its remaining neighbors, let $\alpha$ count edges from $S$ to $x,y$, and let $\beta$ count edges from $T$ to $A-S$. Then $\alpha-\beta=3(|S|-|T|)\ge3$. In the closure $S\cup T\cup\{x,y\}$ has $4-\alpha+\beta\le1$ outgoing edges, which is impossible. A perfect matching of the remainder together with $ab,xy$ leaves only even cycles and gives a Tait coloring.

Replace $P$ by the corresponding order-eight or order-ten example, preserving the other shore and its attachment vertices. The resulting graph remains simple, triangle-free and bridgeless. A Tait coloring would give equal colors on the two cut edges by counting incidences of each color, and would therefore lift using the Tait coloring of the closure of $P$. A valid binary weighting would lift by the proven inclusion of exterior relations. If $P$ were larger than the representative, this would contradict minimality. Consequently every such shore has order at most eight in the first row and at most ten in the second.

This reduction leaves two-edge cuts whose shores require more deletions and graphs without two-edge cuts outside its scope.
