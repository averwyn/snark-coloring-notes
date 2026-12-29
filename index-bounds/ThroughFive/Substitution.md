# Local substitution at two and three incidences

A **piece** here is a finite simple connected bipartite graph that is cubic
when its specified boundary positions are counted. A position is a missing
incidence. Several positions may occur at a vertex. Each position has a
prescribed bit \(c_i\) and a forbidden sum \(h_i\) in
\(\{c_i,c_i+1,c_i+2\}\). We seek bits on the internal edges so that
incident sums, including prescribed bits, differ across every internal
edge and the sum at position \(i\) differs from \(h_i\). There are no
conditions on the components of the mixed vertices. Complementation sends
each bit \(c\) to \(1-c\) and each sum \(d\) to \(3-d\).

**Proposition.** Each of the following conditions is sufficient.

1. There are three positions and \(c_1+c_2+c_3\ne h_i\) for each \(i\).
2. There are two positions and \((c_1,h_1)\ne(c_2,h_2)\).

In particular, replacing a vertex by a three-position piece or an edge by
a two-position piece preserves validity and permits every bit outside
the piece, including the bits on its attachments, to be kept. For an
edge, put its old bit at both positions. The local version allows the
two bits to differ even if the two forbidden sums coincide.

The proof proceeds in the order of the equal-bit case of part 2, part 1,
and then the unequal-bit case of part 2. No finite computer search is
needed.

## Preparations

The difference of the numbers of positions in the two classes is three
times the difference of the class sizes, by counting edges. Thus two
positions lie in opposite classes, and three lie in the same class.
Closing a piece by adding an edge in the former case or a new vertex
with three edges in the latter gives a connected cubic bipartite
multigraph. The same counting identity for a shore shows that no edge
of this closure is a bridge. It also has no cut vertex, since one
component after deleting a cut vertex of degree three would meet it
in only one edge.

On any connected graph, prescribed parities of the sums can be realized
exactly when their total agrees modulo two with the sum of the boundary
bits. Necessity follows by double counting internal edges. For sufficiency,
give bits zero to all edges outside a spanning tree, then process the
tree from the leaves to its root. When some vertices have been filled,
their edges to the rest become prescribed positions. Deleting the
filled vertices preserves the total congruence provided all their
target parities were realized. If the rest is disconnected, apply the
criterion on each component.

We also use a choice of vertex in a connected simple bipartite graph
with classes \(X,Y\), in which \(Y\) has maximum degree at most three.
Fix a root \(r\in X\) and a nonempty set of candidates in
\(X\setminus\{r\}\). Choose a candidate \(j\) to maximize the size of
the root component \(D\) after deleting the closed neighborhood \(N[j]\).
A shortest path to the root gives a neighbor of \(j\) meeting \(D\).
Every neighbor of \(j\) meeting \(D\) must see every other candidate
outside \(D\). Otherwise deleting the closed neighborhood of such a
candidate preserves all of \(D\) and joins that neighbor to \(D\).
Since a vertex of \(Y\) has degree at most three, there is at most
one other candidate outside \(D\).

## A filling lemma

Suppose a piece \(L=(X,Y)\) of order at least two has at most six
positions, all in \(Y\), all of bit one. Then there is a coloring with
unequal sums along internal edges and sum two at every position.

First prescribe odd sums on \(X\) and even sums on \(Y\).
The number of positions is \(3(|Y|-|X|)\), so the congruence holds
exactly when \(|Y|\) is even. Every position then has sum two.

Suppose \(|Y|\) is odd. Change the parity at one vertex \(j\in X\),
giving it sum zero and giving its three neighbors sum two by putting
ones on all their other incidences. The exceptional edges now have sums
zero and two, and all other edges join opposite parities. If
\(|X|=1\) this fills the graph.

Otherwise fix any root in \(X\) and use all other vertices of \(X\)
as candidates in the maximizing choice of \(j\). After deleting
\(N[j]\), every surviving vertex of \(Y\) retains all its neighbors,
at least one. Thus the only possible component outside \(D\) consists
of one \(j'\in X\) and \(h\) leaves of \(L\) at \(j'\), where
\(0\le h\le 2\) by connectivity. Each leaf has two prescribed ones
and \(j'\) receives \(3-h\) ones from the deleted neighbors. This
component meets its congruence unless \(h=1\). If it meets the
congruence or is absent, the condition on \(D\) follows.

In the one-leaf case the other two neighbors of \(j'\) are shared with
\(j\). The third neighbor of \(j\) misses \(j'\), hence misses \(D\)
by the maximizing choice and must be a leaf. Repeat the choice with
\(j\) as root. A second failure gives another such pair avoiding \(j\).
Since each leaf uses two positions, there can be at most three leaves.
The second pair must consist of \(j'\) and a third vertex. The three
vertices in \(X\) share their two nonleaf neighbors, and together
with those neighbors and their three leaves they exhaust the connected
graph. Give every leaf edge zero. At each of the three vertices of
\(X\) give the edges to the common neighbors one and zero in the same
order. The sums are one in \(X\), two at the leaves, and three and zero
at the two common neighbors. This proves the lemma.

## Two positions with equal bits

Call the two ends \(x,y\). Complement so that both prescribed bits are
one. The two forbidden sums are distinct members of \(\{1,2,3\}\).
Name the ends so that \(x\) forbids one or two and \(y\) forbids one
or three. Give \(x\) sum three. Deleting \(x\) gives a connected
three-position piece, as the closure minus \(x\) is connected. Its
order is at least two since each class of the original piece has at
least three vertices by simplicity and the degrees. All positions have
bit one. Apply the filling lemma. The resulting sums at \(y\) and the
two internal neighbors of \(x\) are two, even when one of those
neighbors is \(y\). All required comparisons hold.

## Three positions

Write \(Q\) for the piece and \(C\) for its closure with the added
vertex \(w\). Induct on \(|V(Q)|\). The singleton satisfies the
statement immediately.

Suppose \(C\) has a two-edge cut. Choose a shore \(U\) maximal by
inclusion among such shores avoiding \(w\). Both shores are connected
by bridgelessness. On either shore the two cut ends lie in opposite
classes. Replace \(U\) by a new edge between the two retained ends.
The smaller closure is connected, cubic and bipartite, hence still
bridgeless. Removing \(w\) leaves a connected smaller piece. It is
simple, since an existing edge between the retained ends, if neither
were \(w\), would let us enlarge \(U\) by adjoining both ends, with at
most two edges out. Parallel edges at \(w\) amount to repeated positions.

Use induction with the same list on this smaller piece. If the new edge
survives deletion of \(w\), both sums incident to it are distinct. If
it meets \(w\), the sum at the retained end avoids the forbidden sum
at its position. Either way, apply the equal-bit case of part 2 to
restore \(U\), using the new edge bit or position bit at both ends.
This preserves all required inequalities.

We may thus suppose that \(C\) has no cut of size one or two. It is
simple, since parallel edges would give a cut of size at most two about
their ends unless \(Q\) were a singleton. Deletion of any two vertices
keeps \(C\) connected. Otherwise each remaining component has at least
three edges to the deleted pair. The pair must be nonadjacent and the
two remaining components have three outgoing edges each. Neither
deleted vertex is a cut vertex, so both meet both components.
Adjoining to a component the deleted vertex sending two edges into it
would leave exactly two edges out, a contradiction.

Write \(A\) for the class of the three distinct contacts of \(Q\),
\(B\) for its other class and \(m=|B|=|A|-1\).

### All bits equal

Complement so all prescribed bits are one. Each forbidden sum is one
or two. Remove the three contacts. Six edges go to the remaining
components, which have all their boundary positions in \(B\), so each
component uses at least three edges. If none is a singleton, give
the contacts sum three and use the filling lemma separately on the
components. Sums of two along their boundaries suffice.

If one component is a singleton \(g\), it is in \(B\) and adjacent
to all contacts. Exactly one other component remains, with three
positions. Temporarily replace this last component by a vertex,
obtaining \(K_{3,2}\) with the original three positions on its larger
side. If every forbidden sum is one, put ones on the three edges
to \(g\) and zeros on the three edges to the temporary vertex. This gives
contact sums two and inner sums three and zero. If some forbidden
sum is two, choose such a contact, give its two inner edges zero and
the four other edges one. The contact sums become one, three and
three, and the inner sums both equal two. In either construction
the temporary vertex can now be expanded by induction with its
three incident bits and the three adjacent contact sums.

### Mixed bits

Complement and permute to obtain bits \(1,1,0\). We will give each
contact sum two. Call the zero contact \(f\) and put ones on both its
internal edges to \(b_1,b_2\). The graph \(Q-f\) is connected by the
two-vertex deletion property of \(C\). Prescribe odd sums on \(B\)
and even sums on \(A\setminus\{f\}\). Four fixed ones enter the
remainder. For even \(m\) this suffices, since each other contact
receives a one and therefore has sum two.

Let \(m\) be odd, hence at least three. Apply the maximizing choice
in \(Q-f\) with root \(b_1\), using \(B\setminus\{b_1,b_2\}\) as
candidates. Give the chosen \(j\) sum zero and its three neighbors
sum two as in the lemma. The total congruence now holds.

After deleting \(N[j]\), every surviving vertex of \(A\setminus\{f\}\)
retains at least two neighbors. Outside the root component \(D\) the
only possible vertices in \(B\) are \(b_2\) and one further vertex
\(j'\). Any isolated vertex there belongs to \(B\) and receives
three ones. A nonsingleton component there consists of \(b_2,j'\) and
one or two common neighbors. Such neighbors have degree two in \(Q\)
and are therefore contacts receiving a one. With two common neighbors
the component has four fixed ones and two odd targets. Thus all
components satisfy their congruences, including \(D\) by the total,
except possibly in the case of one common neighbor.

Let \(r\) be that sole common neighbor. The other two neighbors \(a,c\)
of \(j'\) are neighbors of \(j\). The last neighbor \(d\) of \(j\)
misses \(j'\), so it misses \(D\) by maximality. As it retains at
least two neighbors in \(Q-f\), it must see \(b_2\) and have degree
two in \(Q\). Thus
\[
N_Q(j)=\{a,c,d\},\qquad N_Q(j')=\{a,c,r\},\qquad
N_Q(b_2)=\{f,d,r\}.
\]
The contacts are \(d,r,f\). Each of \(a,c\) has one more neighbor
in \(D\). The third edge into \(D\) is \(fb_1\).

Change the temporary assignment. Give \(a,c,b_2\) sums three, zero,
three respectively. Give \(jd,j'r\) bit zero and keep both internal
edges at \(f\) equal to one. The sums at \(j,j'\) are one, those
at all three contacts are two, and the three bits entering \(D\)
are \(1,0,1\) from \(a,c,f\). Retain even targets on \(A\cap D\)
and odd targets on \(B\cap D\). There are \(m-3\) odd targets,
an even and positive number since \(b_1\in D\). Give the neighbor
\(a'\) of \(a\) in \(D\) sum one to distinguish it from \(a\).

Indeed, the three edges entering \(D\) have distinct ends there,
since deletion of a repeated end would leave a nonempty set with
at most two outgoing edges in \(C\). Also \(D-a'\) is connected,
since its four outgoing edges cannot supply two components requiring
three each. Set both internal edges at \(a'\) to zero. This realizes
its target parity, so the congruence holds on \(D-a'\). Parity
completion gives the remaining inequalities. This proves part 1.

## Two positions with unequal bits

Let the bits at \(x,y\) be \(e,f\) and the corresponding forbidden
sums \(E,F\). Choose
\[
 d\in\{e,e+1,e+2\}\setminus\{E,F+e-f\}.
\]
Give the two internal edges at \(x\) bits \(b,c\) with \(b+c=d-e\).
The connected piece obtained by deleting \(x\) has three positions in
one class with bits \(b,c,f\) and forbidden sums \(d,d,F\). The
vertex \(y\) may carry two of these positions. Their bit total
\(d-e+f\) differs from \(d\) because \(e\ne f\), and from \(F\) by
the choice of \(d\). Part 1 therefore fills the piece, and restoring
\(x\) gives the required sum \(d\ne E\). This proves part 2.
