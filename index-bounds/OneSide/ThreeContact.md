# Any number of three-contact components

Let \(X,Y\) partition the vertices of a finite connected simple cubic
graph \(G\). Assume \(Y\) independent and \(G[X]\) a matching \(M\)
together with isolated vertices \(X_0\). Put \(H=G[X_0\cup Y]\).
Call a degree-two vertex of \(H\) a contact.

**Theorem.** Suppose \(\delta(H)\ge2\) and each component of \(H\)
has exactly three contacts. There is a bit weighting with unequal sums
at adjacent vertices. There is no restriction on bridges in \(H\), the
number or order of its components, or maximality of the cut.

All contacts are in \(Y\), and each has one edge to a terminal of
the matching \(M\). The proof uses the local substitution proposition
for two and three positions. No numerical profile tables are needed.

## Four boundary states

A position is a missing incidence counted in the cubic degree.
Its state is a pair consisting of its prescribed bit and the forbidden
sum at its contact. The forbidden sum is the sum on the exterior
neighbor. An internal weighting accepts a list of states if it has
unequal sums along internal edges and avoids each forbidden sum at
the corresponding position. Write
\[
             S=(0,0),\qquad A=(1,2),\qquad
             a=(0,1),\qquad B=(1,1).
\]

**Local lemma.** A connected simple bipartite piece with three positions
in one class and all three contacts distinct has one of these two
guarantees. Position orders are arbitrary.

1. It accepts all lists in \(\{A,S\}^3\), and all lists in
   \(\{A,a,B\}^3\) containing at least one \(B\).
2. It accepts all lists in \(\{A,a,B\}^3\).

A piece may have both guarantees.

## Global construction from the lemma

For each matching edge take one terminal as active, either way.
Put bit zero on the matching edge and bit one on the two edges from
its other terminal to \(H\). This terminal has sum two and gives
state \(A\) on both contacts. The active terminal can give \(SS\)
or \(aB\) in either order. Indeed its incident pair of bits can be
\(00,01,10\), and its sum is zero or one.

Build a multigraph with one vertex per component of \(H\) and one
edge per active terminal, connecting the components of its two
contacts. Loops are allowed. Consider each connected part of this
multigraph separately.

If all its vertices have guarantee 1, choose \(SS\) on each edge.
Otherwise root a spanning tree at a vertex with guarantee 2 and
orient the tree away from the root. Orient any remaining edges
arbitrarily. Put \(a\) at the tail and \(B\) at the head of each
edge, using one of each for a loop. Every vertex except possibly
the root now receives at least one \(B\). Vertices with guarantee 1
accept their lists, and so do those with guarantee 2.

Fill the components independently. The terminal comparisons have
already been enforced, so all edges meet the required condition.

## Reductions for the local lemma

We use the following facts about a piece cubic counting its positions.
The counts of positions in its two classes differ by a multiple of
three. A three-position piece closes to a bridgeless cubic bipartite
multigraph by adding a vertex \(w\) at the positions. Bridgelessness
follows by applying the same counting identity to a shore of any
cut. Replacing a vertex of a valid assignment by a three-position
piece preserves the exterior bits and inequalities, by the local
substitution proposition. The same holds for a two-position piece
replacing an edge. Such a piece can also be inserted between two
ends with different prescribed bits, even if the two forbidden sums
coincide.

First delete all bridges of the given three-position piece and take
the tree of the resulting components. Each tree edge separates the
three positions into one and two, since a side with no position
would be separated by a bridge also in the closure. Choose the
median node for the locations of the three positions, allowing two
or all three locations to agree. Each branch away from this node
contains one original position and forms a two-position piece,
counting its joining edge. The central block has three positions
when the joining edges are cut. Every list it accepts lifts through
the branches by equal-bit substitution on their joining edges.

If the central block is a singleton, at least two of the positions
have such branches, since the original contacts were distinct.
Retain two branches and treat the third position as direct.
Each list in either of the two families in the lemma works. If the
direct position has bit \(c\) and forbidden sum \(h\), one may
choose bits \(i,j\) towards the two branches so that
\[
            d=c+i+j\ne h,\qquad
            (i,d)\ne(c_1,h_1),\qquad (j,d)\ne(c_2,h_2)
\]
where the branch lists are \((c_1,h_1),(c_2,h_2)\).
To see this, the possible branch states
\(\{S,A,a,B\}\) have second entries at most two.
If \(c=1\), choose \(i=j=1\), giving \(d=3\).
If \(c=0,h=0\), choose \(i=j=1\) unless a branch is \(A\).
When a branch is \(A\), take \(i+j=1\), choosing the bit at the
other branch to avoid its state at sum one.
If \(c=0,h=1\), the direct state is \(a\), so the lists under
consideration contain no \(S\). Take \(i=j=0\).
The two branches therefore accept by two-position substitution,
and a possible third branch lifts afterwards.

Suppose the central block is nontrivial. It is bridgeless and
has three distinct contacts, since its internal minimum degree is
at least two. In its closure a two-edge cut cannot use an edge at
\(w\), since the remaining cut edge would be a bridge after deletion
of \(w\). Take a maximal shore away from \(w\) of such a cut, if
one exists. Suppress it to an edge. The retained ends are in
opposite classes and cannot already be adjacent, as adjoining both
would give a larger such shore. The smaller piece is bridgeless
and still has distinct contacts. All lists found there lift by edge
substitution. Repeat until the closure has no two-edge cut.

For a nontrivial three-edge cut of the closure, contract the shore
away from \(w\). The three cut ends on either shore are distinct,
since moving a repeated end to the other shore gives a smaller cut.
In particular at most one contact is inside the contracted shore.
The new closure is simple, cubic, bipartite, and still has edge
connectivity at least three. All accepted lists lift by vertex
substitution, including when an original position lies in the
contracted shore. Iterate. We have reduced to a simple cubic
bipartite closure \(C\) in which every cut of size less than four
isolates a vertex.

## Direct assignments in the reduced closure

Write \(Y'\) for the class containing the three contacts, \(X'\)
for the class containing \(w\), and \(n=|X'|=|Y'|\). We have
\(n\ge3\). Assign the positions in \(C-w\). If the sum of the
prescribed bits differs from each forbidden sum, use the
three-position substitution proposition directly.

The parity rule on a connected graph allows prescribed parities
of incident sums precisely when their total equals the total of
the prescribed bits modulo two. Give zero to nontree edges of
a spanning tree and solve from the leaves to the root. Deleting
vertices whose assigned bits realize their parities preserves the
total congruence on the remainder.

For \(n\ge4\) we will use that \(C-N_C[u]\) is connected for
any contact \(u\). Otherwise the six outgoing edges would have to
serve two singleton components, giving \(n=3\).
One can also remove a second contact \(v\) after this closed
neighborhood. Indeed \(v\) is adjacent to \(w\), so at most seven
edges now leave the remainder. No vertex of \(Y'\) becomes isolated
because it keeps its neighbors from the preceding connected graph.
Each remaining vertex of \(X'\) loses at most \(v\) among its
three original neighbors. Hence disconnection would require at
least eight edges out.

When \(n\) is even, all \(A,S\) lists are accepted. If the bit sum
is odd it differs from every forbidden sum. If it is even, prescribe
odd sums on \(Y'\) and even sums on \(X'\setminus\{w\}\).
The \(n\) odd targets meet the total congruence. Every comparison
and every position is then valid.

We finish by considering \(A,a,B\) lists. For even \(n\) assume
there is at least one \(B\). For odd \(n\) there is no such restriction.
If the bits are constant their total is zero or three, so direct
substitution works.

* Suppose the bits are \(0,0,1\). The first two states are \(a\).
  When \(n\) is even, the last state is \(B\). Give \(Y'\) even
  targets and \(X'\setminus\{w\}\) odd ones. The \(n-1\) odd
  targets meet the congruence, and all forbidden sums are one.
  For odd \(n\) give the contact with bit one sum three, putting
  sum one on its two internal neighbors by setting their other
  bits to zero. Prescribe even sums on the rest of \(Y'\) and
  odd sums on \(X'\setminus\{w\}\). The total number of odd
  targets is now \(n\). Complete on the connected remainder.
  For \(n=3\), the closure is \(K_{3,3}\), and the two contacts
  left after the assignment already have sum zero.
* Suppose the bits are \(0,1,1\). The state with bit zero is \(a\).
  If both other states are \(B\), all forbidden sums are one, so
  use direct substitution. Otherwise, for even \(n\), the list is
  \(a,A,B\) up to order. Give the \(A\) contact sum three and its
  two internal neighbors sum one. As before, make the other
  \(Y'\) sums even and the \(X'\setminus\{w\}\) sums odd. The
  \(n\) odd targets meet the required congruence.
  For odd \(n\) give the \(a\) contact sum zero and its two
  internal neighbors sum two by setting their other bits to one.
  Prescribe odd sums elsewhere in \(Y'\) and even sums on
  \(X'\setminus\{w\}\). If one state is \(B\), give that contact
  sum three as well, consistently even at shared neighbors.
  The \(n-1\) odd targets meet the congruence, so the connectivity
  facts above permit completion. At \(n=3\) the two contacts
  of bit one already have sum three.

In these assignments, the exceptional sum-zero or sum-three contact
is distinguished directly from its neighbors. Other adjacent sums
have opposite parities. Thus even \(n\) gives guarantee 1, and odd
\(n\) gives guarantee 2. This proves the local lemma and the theorem.
