# Mixed port offers for n + k at most 18

**Proposition.** Let a connected simple triangle-free graph have \(k\ge2\) ordered degree-two vertices (ports) and all other vertices of degree three. Both sides of each bridge must contain a port. Suppose \(n+k\le18\), where \(n\) is the order. Choose any port as the root. At each other port restrict the free incidence independently to \(P=3995577\) or \(N=4122429\). The exterior offer across the root edge contains
\[
                         T=P\cup N=4126653.
\]
If the offer is smaller than the full set of 22 states, it equals \(T\) and \((k,n)\) is \((3,13)\) or \((5,11)\).

## Reproduction

Run these commands in this directory with a C++20 compiler. There are no data dependencies. Keep assertions enabled.

~~~sh
g++ -O3 -std=c++20 check.cpp -o check
./check
~~~

On Windows run .\check.exe. The recorded output is in verified.txt. The counts below refer to generated cases after elementary symmetry reductions. Repeated isomorphic graphs are harmless.

| Ports | Maximum order | Generated graphs | P/N assignments covered | Offers equal to T |
|---:|---:|---:|---:|---:|
| 2 | 16 | 70,748 | 141,496 | 0 |
| 3 | 15 | 94,778 | 379,112 | 1 |
| 4 | 14 | 142,964 | 1,143,712 | 0 |
| 5 | 13 | 210,472 | 3,367,552 | 12 |
| 6 | 12 | 270,249 | 8,647,968 | 0 |
| 7 | 11 | 265,590 | 16,997,760 | 0 |
| 8 | 10 | 153,720 | 19,676,160 | 0 |
| 9 | 9 | 20,160 | 5,160,960 | 0 |
| Total | | 1,228,681 | 55,514,720 | 13 |

## Coverage of the generator

The degree sum gives \(n\equiv k\pmod 2\) and \(k\le n\), so the loops over \(2\le k\le9\) and \(n=k,k+2,\ldots,18-k\) cover all orders. Fix the first \(k\) labels in the desired port order, with the root first. Among permutations of the remaining labels choose one maximizing the upper triangle of the adjacency matrix lexicographically, read by rows with columns increasing and \(1>0\).

Unseen interior vertices form a suffix. Indeed a previously seen column precedes any column with no 1 so far, by exchanging the two vertices. All new interior neighbors at a row therefore receive the next unused labels. Generator::rec chooses the other neighbors among already seen larger labels, then introduces the required new vertices. If the seen prefix is exhausted with unseen vertices remaining, the graph would be disconnected. Each interior vertex thus has at least one earlier neighbor and needs at most two further edges. Each port also needs at most two. Degree and common-neighbor tests forbid excess degrees and triangles.

The two additional order tests preserve the maximizing labeling. Among consecutive interior columns with equal earlier entries, selecting the later column and skipping its predecessor would lose at the current row after an exchange. Likewise, when successive interior vertices have identical neighbors preceding both, this common earlier neighborhood is nonempty. The vertices cannot be adjacent by triangle-freeness. Exchanging them leaves earlier rows unchanged, so their first difference in the remaining columns must favor the earlier row. The bit test on diff enforces this. Neither test permutes ports.

At a leaf the program checks connectivity of the original graph. For each single-edge deletion it then checks connectivity after making the ports a clique. This succeeds exactly when no bridge has a port-free side.

## Exact evaluation of offers

Number \((b,d,h)\) lexicographically from 0, with bit \(b\in\{0,1\}\), incident sum \(b\le d\le b+2\), and capacity \(h=0\) if \(d\in\{0,3\}\), otherwise \(0\le h\le4\). A mask sums \(2^i\) over included indices. The direct relation asks for equal bits, unequal sums, and \(h+h'\ge5\) when both endpoints are mixed. The exterior offer consists of states compatible through this relation with an achievable root incidence. The implementation stores length \(5-h\) at a mixed port and zero at a saturated one.

Fragment::search branches on the eight bit triples at each vertex. At a port the third bit belongs to the free incidence. Equality of the two edge bits and inequality of the two sums are propagated in both directions. Simultaneously complementing every bit preserves each input set and sends \((b,d,h)\) to \((1-b,3-d,h)\). Hence the search may fix the free root bit to zero and include both complementary outputs.

At each mixed vertex the three capacities have sum four and minimum zero. The induced mixed graph has maximum degree two. A mixed component of order \(p\) with \(e\) edges satisfies \(5e\le4p\), so it is a path of order at most five. These restrictions also hold on any subset of vertices already forced mixed. Mixed input ports require capacity at least one and cannot have two mixed neighbors. With the stricter input \(X=P\cap N=3991353\), each mixed input port requires at least two units, so adjacent mixed input ports are impossible.

For a path of order \(p\), at most \(5-p\) capacity units remain after the internal edges. Internal vertices have no spare capacity for free incidences. With one port endpoint allocate all residual units there. With two port endpoints enumerate all splits. For a split \(t,5-p-t\), capacities at vertex \(j\), numbered from one along the path, can be taken as \(j-1+t,5-j-t,0\), with the first two positions pointing backward and forward. Use a spare incidence for a missing direction. At a singleton there is at most one port, which can receive four. This proves realizability of the recorded budgets. They dominate all other feasible budgets for the same bits, and all membership and compatibility tests are monotone in capacity. Fragment::record chooses splits independently for distinct paths.

First apply \(X\) to every input. A full output proves fullness for all \(2^{k-1}\) assignments by inclusion. Otherwise a second traversal evaluates all these assignments separately. A traversal stops early only when all outputs being computed are full.

The intersection alone cannot replace the two-mask assertion. On an odd cycle with all free incidences in \(X\), mixed vertices cannot be adjacent and saturated vertices cannot be adjacent either. With only the root unrestricted, a saturated root is impossible. A mixed root must give at least three units to a mixed neighbor, so its free capacity is at most one. Its exterior offer is then contained in \(\{0,5,10,15,20,21\}\). This explains the intersection output 3179553 on the 5-cycle.

## Consequence for unbounded order

Delete all bridges, retaining their ends as free incidences. Suppose every nontrivial component has \(n'+k'\le18\), where \(k'\) counts both original ports and new free incidences in that component. Then the root offer contains \(T\) without a global order bound.

Indeed, the components form a tree rooted at the component of the chosen port. A nontrivial component has minimum internal degree two, so its free incidences occur at distinct vertices. It has at least two free incidences, since every leaf contains an original port. Process children first. An offer containing \(T\) from a child permits either input on the parent's corresponding incidence. An isolated vertex has two inputs and one output. Even two inputs in \(X\) yield the full exterior offer there. To see this, fix an exterior state with bit zero. For a mixed exterior choose the saturated triple of zeros at the vertex. For a saturated exterior choose the mixed triple with free output bit zero and other bits zero and one, using capacities \(0,2,2\) respectively. Complement for bit one. The proposition and this singleton calculation propagate the claimed offer to the root.
