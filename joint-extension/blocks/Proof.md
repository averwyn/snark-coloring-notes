# Propagating an open incidence through a cubic graph

Write \(\mathcal P_k\) for an assignment of bits to edges such that adjacent vertices have distinct incident sums and the vertices of sum one or two induce a union of paths of order at most \(k\). Bits on the attachments count toward the sums. In a cubic graph distinct adjacent sums give a locally irregular two-edge-coloring.

## Local convention

An incidence has a state \((b,d,h)\), ordered lexicographically starting at index zero. Here \(b\) is a bit, \(b\le d\le b+2\) is the vertex sum and \(h\) is a capacity in \(\{0,\ldots,k-1\}\). Put \(h=0\) for a saturated vertex, whose sum is 0 or 3. A legal word gives all three incidences the sum of their three bits. If the vertex is mixed, require that the three capacities sum to \(k-1\) and have minimum zero. The direct relation \(M\) requires identical bits, distinct sums and total capacity at least \(k\) when both ends are mixed.

These conditions characterize \(\mathcal P_k\). Each mixed vertex has at most two mixed neighbors. Each mixed component of order \(p\) and size \(e\) satisfies \(ke\le(k-1)p\), so it is a path of order at most \(k\). In the reverse direction, give vertex \(i\) along each path capacities \(i-1,k-i,0\) in the previous, next and remaining directions, with spare incidences at the ends.

Use \(k=5\) unless specified. There are 22 states and 74 words. A mask is the sum of \(2^i\) over its allowed indices. Write \(P=3995577\), \(Q=2097150\). For masks \(A,B\), let \(O(A,B)\) collect all third entries of words beginning with entries in \(A,B\), and let \(M[A]\) denote the relational image. Use \(M[i]\) for a single row. For a piece replacing an edge, its exterior relation records the two states at the core incidences that extend across the attachments and the entire piece. If this relation contains \(A\times B\), we may delete that edge and give the corresponding independent offers to its two endpoints.

## A sufficient condition for bridgeless cores

**Theorem.** Let the core be a connected bridgeless simple cubic graph, and replace at least one edge by a disjoint two-terminal piece. Let \(D\) consist of all core vertices and all unreplaced edges. Assume \(D\) is triangle-free. Split every replacement using a contained rectangle with each factor in \(\{P,Q\}\). A vertex of degree two in \(D\) must receive \(P\). A vertex of degree one in \(D\) must receive two equal masks. In particular every replacement can use \(P\times P\) whenever available.

Remove the bridges of \(D\) and call each resulting component a block. Count degrees **inside** each block. Assume that every block with an edge satisfies at least one of the following conditions.

1. It has at most eight vertices of degree three.
2. It has exactly two vertices of degree two. Viewed as a two-terminal piece with those two vertices as terminals, its exterior relation contains any row of the supplied tables \( \text{profiles.txt},\text{seed218.txt},\text{a14.txt}\).

Then the graph after substitution has \(\mathcal P_5\). Both the number of blocks and the lengths of their degree-two paths can be arbitrarily large.

**Proof.** A nonsingleton block has minimum degree two because every edge it retains lies on a cycle. It has at least two vertices of degree two. Otherwise it either has no edge to the rest of the core, contrary to connectedness and a nonempty replacement set, or has just one such edge, a bridge of the core. In this argument a split edge internal to the block would consume two incidences. Call the free incidences at degree-two vertices its ports. A port is supplied by a split offer or by a bridge.

Contract the blocks of a component of \(D\) into a tree. Root this tree at a block containing a split incidence. Such a block exists by connectedness of the core and nonemptiness of the replacement set. In each other block designate the parent bridge as output. The objective is to allow every state of \(P\) at the parent end, given offers containing \(P\) at each other port. In the root block designate a split port as output for the same test. If that port itself requires \(P\), the test guarantees a solution there by prescribing state 3 at a fictitious parent, since \(3\in P\) and \(M[3]\subseteq P\).

A singleton can be processed separately. With two inputs \(P,P\), its outgoing offer \(M[O(P,P)]\) is full. The offer from \(Q,Q\) includes \(P\). This covers all nonroot singletons because a vertex of direct degree one with two split masks has equal inputs. A root singleton admits a word for every triple of \(P,Q\) offers.

For condition 2, take
\[
 S=\{i:M[i]\subseteq P\}=2063358,\qquad M[S]=P.
\]
For every supplied row \(R\), the set \(R[S]\) contains \(4126653\), which includes \(P\). For the 218-row and 134-row tables, \(R[S]\) is full. This test is valid in both directions. Each table is closed under transposition, as checked by the verifier. An exterior state in \(S\) forces the corresponding interior state into \(P\). Thus the opposite exterior offer contains \(P\).

It remains to prove the rooted test for condition 1. A chain of length \(j\) between retained vertices with an offer \(P\) on every internal third incidence has relation \(T_j\) defined by
\[
 T_1=M,\qquad T_{j+1}[i]=M[O(T_j[i],P)] .
\]
A cycle block rooted at one port gives a full exterior offer for every length at least four. To check this, pair the first two entries at the root by \(T_j\), then take the direct image of the third entries. It suffices to check \(j=4,5,6,7\) since \(T_6=T_7\) is full.

Otherwise keep the output vertex and the \(b\) cubic vertices and suppress the remaining degree-two vertices. Here \(b\in\{2,4,6,8\}\) by the handshake lemma. The resulting connected bridgeless multigraph has one distinguished degree-two root and \(b\) degree-three vertices. It has no loop, since a loop at the root isolates it and a loop at a cubic vertex leaves a bridge. Triple edges would use an entire component without the root.

The calculation gives \(T_2\subseteq T_4\), \(T_3\subseteq T_5\), and all lengths at least six give the full relation. Hence each retained edge needs only lengths 1, 2, 3. For a pair of parallel edges with one length 1, retain 3 and 4 for the other edge. The original length there is at least three, and length four is retained to avoid introducing a triangle. For other parallel pairs use unordered lengths 2 and 3 with repetition. No triangle may have three lengths 1. These reductions preserve the presence of a length greater than one, since the original block has another port besides the root.

The program `blocks.cpp` enumerates the resulting cases, including possible repeats. The enumeration starts at the root, with labels given to new vertices as they are first encountered. In row \(v\) choose the remaining neighbors in nondecreasing order, either from existing larger labels or from the next new label. No future vertex has more than three neighbors counted with multiplicity. If the discovered labels run out before all vertices have appeared, connectivity would fail. Two consecutive future vertices with identical columns in the assigned rows are interchangeable when choosing the next neighbor. Swapping their unfinished incidences preserves the prefix. This justifies skipping the larger candidate when the smaller one is also within the allowed range. A depth-first search using edge indices tests for bridges, so a parallel return edge is handled correctly.

For each assignment the program restricts the root word at its third position to \(M[i]\) for each of \(i=0,3,7\). The simultaneous complement \((b,d,h)\mapsto(1-b,3-d,h)\) supplies \(21,18,12\), respectively. Every \(M[j]\) with \(j\in P\) contains at least one of these six rows. At each step choose a word at one vertex, intersect the remaining domains at neighboring vertices with all corresponding chain relations and backtrack on an empty domain. Parallel incidences impose separate restrictions. The last vertex succeeds precisely when its remaining domain is nonempty.

| \(b\) | Rooted kernels | Assignments | Prescribed states tested |
|---|---:|---:|---:|
| 2 | 1 | 43 | 129 |
| 4 | 3 | 3,879 | 11,637 |
| 6 | 16 | 512,720 | 1,538,160 |
| 8 | 128 | 105,221,425 | 315,664,275 |

The header `audit.hpp` independently checks coverage. The root must have two distinct neighbors since otherwise the third edge at the common neighbor is a bridge. Fix these neighbors at labels 1 and 2. Generate all multiplicity matrices with the required residual degrees by filling every upper triangle entry in turn, testing all nonempty cuts with the root outside. Compare the entire set with the relabelings of the main search, allowing interchange of the two neighbors. Equality holds for each value of \(b\). The counts are 1, 5, 270 and 51,300 labeled matrices, corresponding to 1, 3, 12 and 64 rooted isomorphism classes. For each retained kernel the checker independently counts the length assignments. A single edge has three choices of which one is direct, and a doubled edge has five of which two contain a direct edge. Inclusion-exclusion over the events that all three adjacencies of a triangle contain a direct edge gives the count after removing forbidden triangles. Exclude the one all-direct assignment when the kernel is simple and triangle-free. Every count matches the search.

All 105,738,067 assignments pass. This proves the rooted test. Restore each bridge by choosing a compatible child solution for its prescribed state, expand the compressed chains and realize the independent rectangle choices on the split edges. This proves the theorem.

## What fails for cores with bridges

**Proposition.** There is a connected simple triangle-free cubic core on 92 vertices and a single eligible non-Tait replacement of order 14 containing \(P\times P\) whose insertion gives a graph without \(\mathcal P_5\). The core and the resulting graph each have \(\mathcal P_6\). Both have bridges.

**Proof.** Let \(H\) be \(K_{3,3}\) with one edge subdivided once. The new vertex has a free incidence, giving a one-port graph on seven vertices. For four one-port graphs \(B_1,\ldots,B_4\), let \(C(B_1,\ldots,B_4)\) attach them by separate edges to vertices \(1,2,3,4\) of a pentagon in cyclic order \(0,1,2,3,4\). Vertex 0 is left as the new free incidence. Use fresh disjoint copies throughout. Put
\[
 V=C(H,H,H,H),\qquad A=C(V,H,H,V).
\]
Then \(V\) has 33 vertices and \(A\) has 85. Form the core by joining \(A\) to one more \(H\) by a bridge. Replace that bridge by the piece with graph6 string `MSP@PGOC?Q?o?M?L?` and terminals 0 and 1. It is connected, triangle-free and bridgeless. Its two terminals have degree two, and its remaining vertices have degree three. The script tests all proper edge-color choices recursively and finds no proper three-edge-coloring.

The **inner** mask of a free incidence records states on the one-port graph. Its **offer** to a neighbor is the direct image of that mask. For a pentagon with four given offers, start with the direct relation for edge \(01\). As each successive vertex is incorporated, take \(O\) of the incoming row with its prescribed offer and apply the direct relation toward the next vertex. After edge \(40\), use the resulting relation between the two incidences at 0 to compute the possible third states there. The script obtains the following masks.

| \(k\) | \(H\) offer | \(V\) offer | \(A\) inner | Replacement exterior pairs |
|---|---:|---:|---:|---:|
| 5 | 3991353 | 3179553 | 0 | 480 |
| 6 | 65511033 | 67108863 | 67108863 | 672 |

An empty inner mask at \(A\) rules out \(\mathcal P_5\) with any attachment whatsoever. For \(k=6\) the script finds compatible inner states for the two sides, both directly and through the replacement. It also checks \(P\times P\) containment at \(k=5\).

For completeness, the small-piece computation assigns the eight possible bit triples at successive vertices of \(H\) and the replacement, rejecting disagreement on assigned edges and equal sums on adjacent vertices. On a complete assignment reject any mixed component other than a path of order at most \(k\). The maximum capacity available to a free mixed endpoint of a path of order \(p\) is \(k-p\). Indeed the internal edges require at least \(k(p-1)\) capacity units from a total of \((k-1)p\), and the path construction attains the remaining \(k-p\) at a specified endpoint. An internal vertex of a path has zero capacity on its free incidence. When two free endpoints belong to one path, enumerate every split of \(k-p\) between them. Each split is realized by adding its first summand to all left capacities in the path construction and subtracting that amount from all right capacities. Considering only these maximal budgets suffices because compatibility across an edge is monotone in capacity for fixed bit and sum. Thus these masks retain all extension possibilities.

The example shows why the two-port requirement matters. A bridgeless cubic core cannot have such a one-port block. The 106-vertex graph has bridges and admits a locally irregular two-edge-coloring, so it does not refute the triangle-free snark conjecture or its five-vertex strengthening for snarks.

## The four-leaf configuration

Take an edge between two centers with two additional direct leaves at each center. Complete the leaves by a cycle of replacements giving each leaf offers \(P,Q\). At the level of prescribed rectangles each leaf gives its center
\[
 X=M[O(P,Q)]=3729201.
\]
Now \(O(X,X)\) consists entirely of the two saturated states, which cannot meet across a direct edge.

This failure disappears if even one leaf has one of its two independent masks enlarged by any additional state. It also disappears if just one edge of the replacement cycle is allowed a row of the supplied tables containing its prescribed rectangle, while the other three edges still use their rectangles. The checks cover all four ordered rectangle types.

To see the latter test, take a pair \((i,j)\) in the selected row and give its two leaves those singleton offers on that edge. Use the original other offer at each leaf and let \(Y,Z\) be their resulting offers to the centers. For leaves with a common center test
\[
 M[O(Y,Z)]\cap O(X,X)\ne\varnothing .
\]
For leaves with different centers test
\[
 M[O(Y,X)]\cap O(Z,X)\ne\varnothing .
\]
For each row and each position there is at least one successful pair. The test concerns the specified four-leaf configuration only.

## Reproduction

Use Python 3.10 or later and a GNU-compatible C++20 compiler supporting unsigned 128-bit integers. Keep assertions enabled. From this directory run the following commands.

~~~text
python -B bridge.py
python -B tables.py
g++ -O3 -std=c++20 -march=native blocks.cpp -o blocks
./blocks
~~~

The bridge example and the kernel checks do not need the three profile files. The table checks use them as fixed lower relations. These files are copies of the 131-profile table, the 218-row oriented seed table and the 134-row oriented order-14 table from the companion mixed-substitution project. The theorem using such rows requires actual exterior containment. The supplied programs do not regenerate the tables.


