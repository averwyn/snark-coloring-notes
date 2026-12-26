# Arbitrary directed wiring of the 26-vertex blocks

For a cubic graph put a bit on each edge and let \(d(v)\) be the sum of
the three incident bits. The labeling is valid if these sums differ
across every edge. Call a vertex saturated if all its incident bits agree.
Two adjacent saturated vertices would share a bit and have equal degrees,
so the saturated vertices form an independent set. Call such an independent
set feasible if it is exactly the set of saturated vertices of some valid
labeling. Write \(s(G)\) for its maximum possible size, \(\alpha(G)\) for
the ordinary independence number and \(b(G)\) for the minimum number of
uncut edges over all two-side assignments.

**Theorem.** Let \(D\) be a finite nonempty weakly connected directed
multigraph with indegree and outdegree two at each vertex. Loops and
parallel arcs are allowed. Write \(k=|V(D)|\) and define

\[
g(D)=\min\{|T|:\ T\subseteq V(D),\ \text{each }u\notin T
\text{ has an arc }u\to v\text{ with }v\in T\}.
\]

Use one 26-vertex block defined below per vertex of \(D\).
Assign the two outgoing arcs bijectively to the ports \(5,11\),
and the two incoming arcs bijectively to \(1,19\), independently at
each vertex. Add an edge for each arc between its assigned ports.
For **every** such wiring the resulting graph \(G\) is a snark of
girth five, with

\[
\alpha(G)=11k,\qquad s(G)=11k-g(D),\qquad
b(G)=\begin{cases}
5k & D\text{ has an even directed cycle},\\
5k+1 & \text{otherwise}.
\end{cases}
\]

An optimal feasible independent set can be chosen maximal under inclusion.
If the underlying undirected multigraph of \(D\) is 4-edge-connected
and \(k\ge2\), then \(G\) has cyclic edge connectivity exactly four.
In particular the independence gap is at least \(\lceil k/3\rceil\),
since each vertex of \(T\) can receive at most two arcs from outside \(T\).

## Graph properties

Let \(B(a,b,c,d,e,f;x,y)\) be the six-cycle \(abcdefa\) with two
additional paths \(bxe\) and \(cyf\). Its four degree-two ports are
\(a,d,x,y\). Each block has vertices \(0,\dots,25\), with two disjoint
copies

\[
L=B(0,4,2,7,3,8;5,9),\qquad R=B(21,18,23,22,13,20;1,19).
\]

On the other ten vertices put the graph \(C\) given by the paths

\[
(24,25),\quad (24,6,10,12,25),\quad (24,14,17,16,25),\quad
(10,15,17),\quad (15,11).
\]

Add the five edges \((0,12),(7,6),(9,11),(21,14),(22,16)\).
These complete the 37 internal edges of the block.

Distinct ports are assigned to distinct arc ends and there are no internal
edges between an outgoing and an incoming port. Thus even loops or parallel
arcs give a simple cubic graph. In each of \(L,R\) the four ports have
four distinct external neighbors and are pairwise nonadjacent. A cycle
using a port edge must have at least two edges inside that copy and at
least three outside, counting both port edges. Both \(B\) and \(C\)
have girth five, and deleting all \(B\) copies leaves just the disjoint
copies of \(C\). Hence \(G\) has girth five.

To see the connectivity of a block, first close it to a cubic graph \(H\)
with edges \((5,1),(11,19)\). We claim that cuts of \(H\) of size at
most three isolate a vertex. For any \(U\) contained in one of \(L,R,C\)
with \(|U|\ge2\), its boundary has size
\(|U|+2c-2\beta\), where \(c\) and \(\beta\) are the number of components
and cycle rank of \(H[U]\). Each of \(L,R,C\) has cycle rank three.
Rank one requires at least five vertices, rank two at least six since a
pentagon cannot have a chord, and rank three requires the entire cyclic
core. Indeed every edge of that core lies on a cycle, so deleting even one
reduces the rank. The cores are \(L,R,C-11\), with orders \(8,8,9\).
In each case the boundary has size at least four.

A cut splitting \(L\) uses at least two edges there because \(L\) is
bridgeless. The remainder \(H-L\) is connected and bridgeless as well.
Its bridgeless parts \(C-11\) and \(R\) are joined by the three paths
\((14,21),(16,22),(15,11,19)\). Here \(C-11\) consists of three
internally disjoint paths between 24 and 25 plus the ear \((10,15,17)\).
Consequently a cut of size at most three that splits \(L\) puts all of
\(H-L\) on one side. The previous paragraph applies, and the same holds
for \(R\), with joining paths \((6,7),(12,0),(15,11,9)\).
If neither part is split, the four edge-disjoint paths

\[
(5,1),\quad (9,11,19),\quad (7,6,24,14,21),\quad (0,12,25,16,22)
\]

force \(L,R\) onto the same side of any cut of size at most three.
The other side lies in \(C\), proving the claim. Since the two removed
edges of \(H\) are disjoint, deleting them reduces each singleton cut
by at most one and every other cut by at most two. Every proper cut in
the block therefore has size at least two.

The host is strongly connected since its indegrees equal its outdegrees
and its underlying graph is connected. Each new edge belongs to a cycle
obtained by following a directed cycle of the host through connected blocks.
Together with the internal cut bound this proves bridgelessness.

Suppose the underlying multigraph is 4-edge-connected and \(k\ge2\).
It then has no loops. A proper union of whole blocks has boundary at least
four, and splitting two blocks costs at least four internal edges. If only
the block \(v\) is split, with the others all on one side, let \(U\)
be the opposite side contained in \(v\). Its boundary has size
\(|\delta_H(U)|\) plus two per removed edge internal to \(U\).
If \(U\) omits only one vertex of \(v\), at least one removed edge lies
in \(U\). Thus only a singleton can cost less than four. Otherwise the other
blocks fall in two nonempty classes \(X,Y\). The sum of their boundaries
in the host is at least eight. At most four of these incidences go to
\(v\), leaving at least two edges between \(X,Y\). Together with the
internal cut of \(v\) this gives four. The four edges leaving \(L\)
witness equality.

## The obstruction to a Tait coloring

In a proper three-edge-coloring of a cubic graph each color class is a
perfect matching. Each color therefore appears on the boundary of a
vertex set with the same parity as the size of the set. Applied to
\(B\), this forces the two outgoing edges at \(a,d\) to have equal
colors. Indeed, if they had distinct colors, the two at \(x,y\)
would use that same pair. Add one vertex adjacent to \(a,d\), a
second adjacent to \(x,y\), and join the two vertices with the missing
color. This would give a proper three-edge-coloring of the Petersen graph.

For completeness, the resulting graph is a hexagon numbered \(0,\dots,5\),
a common neighbor \(m_j\) for each opposite pair \(j,j+3\), and a center
\(z\) adjacent to all three \(m_j\). In any perfect matching let \(z\)
be matched to \(m_0\) by symmetry. The hexagon vertices matched to
\(m_1,m_2\) must have opposite parity to leave a matchable remainder,
so by symmetry we may take 1 and 2. Then the matching uses \((3,4)\)
and \((5,0)\). Its complement contains the odd cycle
\((z,m_1,4,5,m_2,z)\), impossible if it is the union of two color
classes.

The five edges leaving \(C-11\) include two equal-color pairs, one
from \(L\) and one from \(R\). Only one color can have odd multiplicity,
though all three must do so because \(|C-11|=9\). Hence \(G\) has
no Tait coloring.

## The feasible independence number

In an independent set call a part \(L\) or \(R\) full if all four ports
are selected. Four is the maximum number of independent vertices in \(B\)
and is attained only this way. Selecting neither \(x\) nor \(y\) leaves
the six-cycle, selecting one deletes an opposite pair of hexagon vertices
and leaves two disjoint edges, and selecting both leaves only \(a,d\).
A triple avoiding \(a,d\) is either \(\{b,e,y\}\) or \(\{c,f,x\}\).

In \(C\), the paths \((6,10,12),(14,17,16)\) and the edge \((11,15)\)
give at most five independent vertices if neither 24 nor 25 is selected.
If one is selected each path loses an endpoint, so the bound drops to
four. Thus attaining five requires all of \(6,12,14,16\). If one pair
\(\{6,12\}\) or \(\{14,16\}\) is excluded, at most four vertices can
be selected. Excluding 11 as well brings this down to three, since
the remaining middle vertex of the excluded path is adjacent to 15.

If neither part is full then at most \(3+3+5=11\) vertices are selected.
If \(L\) is full then \(6,12,11\) are excluded, giving at most
\(4+4+3=11\). If just \(R\) is full, the vertices \(14,16\) are
excluded, giving at most \(3+4+4=11\). The independent set

\[
\{3,4,6,9,12,13,14,15,16,18,19\}
\]

avoids both outgoing ports, so repeating it attains \(\alpha(G)=11k\).

Now let the selected vertices be precisely the saturated ones of a valid
labeling, with common bits \(q(v)\). If adjacent unselected vertices
have their other neighbors selected, their four outer bits have odd
sum. Indeed their two degrees are 1 and 2 and their shared edge is
counted twice.

Suppose 11 vertices are selected in a block and neither part is full.
Then each part contributes three and \(C\) contributes five.
In particular \(6,12,14,16\) are selected and each \(B\) avoids \(a,d\).
For the triple \(\{b,e,y\}\), the two unselected pairs \(a,f\)
and \(d,c\) see the same three bits from \(b,e,y\) besides their
respective outside neighbors at \(a,d\). Their odd-sum equations
force these outside neighbors to have equal bits. The other triple
\(\{c,f,x\}\) gives the same conclusion from the pairs \(a,b\)
and \(d,e\). Applying this to \(L,R\) gives

\[
q(6)=q(12),\qquad q(14)=q(16).
\]

Yet the unselected adjacent pair \(24,25\) requires these four bits to
have odd sum. This contradiction shows that every block with 11 selected
vertices has \(R\) full and either \(L\) full or vertex 11 selected.
In particular both incoming ports and at least one outgoing port are
saturated. The latter cannot lead to another 11-vertex block, since
adjacent saturated vertices are impossible. Hence the set \(T\) of
blocks with fewer than 11 saturated vertices meets the out-neighborhood
of each block outside it. Thus \(s(G)\le11k-g(D)\).

For equality, fix a minimizing \(T\). Call vertices of \(T\) low and the
others high. Use bit zero on every interconnection. Give each edge
corresponding to an arc \(u\to v\) the following endpoint degrees

| Type of \(u\) | Type of \(v\) | Outgoing degree at \(u\) | Incoming degree at \(v\) |
|---|---|---|---|
| Low | Low | 1 | 0 |
| Low | High | 1 | 0 |
| High | Low | 0 | 1 |
| High | High | 1 | 0 |

At a low block the two outgoing degrees are 1 and the incoming degrees
can be arbitrary bits. At a high block the two incoming degrees are 0
and the outgoing degrees are bits with at least one zero. In the
lexicographic order of the 37 internal edges \((u,v)\) with \(u<v\),
the following table realizes all cases.

| Type | Degrees at \(1,19,5,11\) | Internal edge bits |
|---|---|---|
| High | 0000 | 1110011100101110001001100100100100010 |
| High | 0010 | 0000011100011111001011001000011100101 |
| High | 0001 | 0000010100100101111011110011100100010 |
| Low | 0011 | 1110010011101000000111110011100100010 |
| Low | 0111 | 0000011100010001011100111110101001010 |
| Low | 1011 | 0001011100010001011100111110100000110 |
| Low | 1111 | 0001011100010001011100111110100001010 |

Direct summation verifies all comparisons, with 11 saturated vertices
in every high block and 10 in every low block. Every unsaturated vertex
has an internal saturated neighbor. This gives \(11k-g(D)\) saturated
vertices forming a maximal independent set.

In fact any superset of a minimizing \(T\) still meets the
out-neighborhood of every vertex outside it. Applying the same
construction gives a maximal feasible independent set of every size
from \(10k\) through \(11k-g(D)\), inclusive.

## Bipartite index

Each part \(B\) costs at least two uncut edges. If the six-cycle
alternates then each two-edge path between opposite vertices loses
one edge. Otherwise the six-cycle itself loses at least two.
The pentagons in \(C\) cost at least one further edge.

At exactly five losses the unique uncut edge of \(C\) must be
\((24,25)\), common to its two pentagons. All other edges of \(C\)
and all five links to the two parts cross, so \(0,7,21,22,11\) have
the same side and 9 is opposite. In each part \(a,d\) are on the
same side, so the six-cycle incurs two losses and the two additional
paths cross throughout. The six-cycle sides thus repeat a nonconstant
triple. At least one of \(x,y\) must have the side of \(a,d\).
It follows that both outgoing ports have the same side and at least
one incoming port has that side. Conversely every pattern of this kind is
realizable at cost five. Here are the three side words with outgoing
side zero in vertex order, complemented for side one.

| Sides at \(1,19,5,11\) | Vertex sides |
|---|---|
| 0000 | 00011010010011111010100100 |
| 0100 | 00011010010011111011000000 |
| 1000 | 01011010010010111000100100 |

Thus equality at \(5k\) is possible precisely when one can give each
host vertex an outgoing side so that every vertex has a predecessor
on the opposite side. Indeed, in that case set each incoming port
opposite to the outgoing side of its predecessor. Conversely such a
predecessor must exist if all interconnections cross and each block
costs five.

Following opposite-side predecessors until the first repetition gives
an even directed cycle. Conversely, if an even directed cycle exists,
alternate sides around it. Extend the assignment by repeatedly reaching
a new vertex via an arc from an already assigned vertex and assigning
the opposite side. Strong connectivity guarantees that this process
covers the host. If there is no even directed cycle, begin instead
with an odd directed cycle, alternating except at its closing arc.
The same extension gives the required predecessor everywhere except
possibly at the head of that closing arc. At that vertex one may put
the incoming port of the closing arc on its own outgoing side, costing
one interconnection instead. This also works for a loop. The formulas
follow.

## A ring with a larger gap

Take two arcs from each \(i\) to \(i+1\bmod k\). Then no two consecutive
vertices can be outside \(T\), while choosing alternate vertices suffices
with one additional choice at the seam for odd \(k\). This includes the
single-vertex host with two loops. Hence \(g(D)=\lceil k/2\rceil\).
The only directed cycles have length \(k\). It follows that

\[
\alpha(G)=11k,\qquad s(G)=10k+\lfloor k/2\rfloor,\qquad
b(G)=5k+(k\bmod2).
\]

For \(k\ge2\) the underlying doubled cycle is 4-edge-connected. For \(k=1\)
the closure giving \(H\) has the same conclusion by the direct argument
above. Thus the gap can be at least \(|V(G)|/52\) within cyclically
4-edge-connected snarks of girth five.

The companion verifier verify_wiring.py reads the seven degree patterns
and three side patterns from this document. It checks the internal sums,
port compatibility, maximality, minimum side costs, the small cuts of \(H\),
and the local exclusions among maximum independent sets of an open block.
It also checks connectivity, girth and attainment of the bipartite index
bound on all connected wirings with up to three labeled blocks.
