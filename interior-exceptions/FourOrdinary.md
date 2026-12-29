# One internal parity change in a four-contact component

Let \(p\) be a cut of a finite connected simple cubic graph \(G\).
Suppose its nonempty set of uncut edges \(M\) is an induced matching.
Call a matching edge a label and its endpoints terminals. Delete all
terminals to form \(H\), with \(\delta(H)\ge2\). Its contacts are the
degree-two vertices in \(H\), each having one terminal neighbor.
There are four distinct contacts per label. All four lie in the
same color class of \(p\).

For a component \(C\) of \(H\), count all missing incidences at the
contacts as positions. For \(U\subseteq V(C)\) put
\[
 b(U)=|\delta_C(U)|+|\{\text{contacts in }U\}|.
\]
Thus \(b(U)=|\delta_G(U)|\). Call a component reduced
here if \(b(U)\ge4\) for every connected induced \(U\) with at least
two vertices.

**Theorem.** Suppose every component of \(H\) has four contacts
and satisfies one of these conditions.

1. The component contains no four-cycle.
2. The component is bridgeless and no four-cycle contains a contact.

There is a binary edge weighting with unequal sums at adjacent vertices. Every label can
use the ordinary rule, and at most one vertex per component changes
its sum parity from \(p\). Every changed vertex is a noncontact in
\(H\). There is no restriction on the rank of the contact matrix or
on maximality of the cut.

In particular, girth at least five in \(G\) suffices with arbitrary
bridges in \(H\). The second condition permits internal four-cycles.

## Ordinary labels and one exceptional vertex

Give a label of color \(c\) bit \(c\), both attachments at one
terminal bit \(c\), and both at the other terminal bit \(1-c\).
The two terminal sums are distinct with parity \(c\). Call a
contact favorable when its incoming bit is the color of its
terminal. Every label can make either terminal's two contacts
favorable.

In \(C\) write \(X,Y\) for the classes of colors zero and one.
Their contact counts are two apiece, since the difference must be
a multiple of three. We first try sum parities \(p\). They are
realizable precisely when the incoming bit sum equals \(|Y|\)
modulo two. This follows by counting internal edges twice and,
for sufficiency, solving the parity equations from the leaves
of a spanning tree after setting nontree bits to zero.

If this congruence fails, choose a noncontact \(w\) such that all
contacts adjacent to \(w\) are favorable. For \(w\in X\), set all three bits
at \(w\) to one, and all other incidences at its neighbors to zero.
The latter is consistent with the incoming bits by favorability.
The sums at the center and neighbors are three and one respectively.
Only the center changes parity. For \(w\in Y\) complement this
local assignment. Removing the assigned closed neighborhood
retains the corrected total congruence, so the spanning-tree rule
completes the component if the remainder is connected. If there
are two parts, it suffices to check one congruence. All other
comparisons are between opposite parities, including comparisons
with the terminals. Throughout the proof the two classes can be
interchanged by complementing bits and parities. This preserves
favorability.

## A small cut inside the component

If \(C\) is not reduced, choose by inclusion a minimal connected
induced \(Q\) with at least two vertices and \(b(Q)\le3\).
It contains a cycle, since a tree on \(m\) vertices has \(m+2\)
positions. Every proper connected induced subset of \(Q\) with
at least two vertices has at least four positions. In particular
\(Q\) has no leaf, since deleting one would decrease its number
of positions by one. Bipartite degree balance and connectivity
give \(b(Q)\in\{2,3\}\). If there were only two positions, deleting
a degree-two vertex would leave three positions in total on the
remaining graph. Each component would need at least three positions,
and any nonsingleton at least four. Since at least three vertices
remain this is impossible.

The three positions of \(Q\) are all in one class, say \(X\), at
distinct vertices. First suppose \(Q\) is not \(K_{3,2}\), so that
at least four vertices are in \(X\cap Q\). Choose \(w\in X\cap Q\)
without a position. All three neighbors of \(w\) are cubic in \(Q\),
so no contact of \(C\) is in \(N_C[w]\). The graph \(Q-N_Q[w]\)
has nine positions, all in \(X\). Each nonsingleton component needs
at least four positions by minimality and hence at least six by
degree balance. All three original positions of \(Q\) survive.

When \(C\) contains no four-cycle, there cannot be an isolated vertex
after this deletion. A surviving \(Y\) vertex retains all its
neighbors. A surviving \(X\) vertex would have to share at least two
neighbors with \(w\) to become isolated. Thus \(Q-N_Q[w]\) is
connected, and so is \(C-N_C[w]\).

Now let \(C\) be bridgeless. The graph \(C-Q\) is nonempty and
connected, since each of its components needs at least two edges to
\(Q\) and at most three such edges exist. Isolated vertices of
\(Q-N_Q[w]\) cannot be contacts of \(C\), since that would give a
four-cycle through such a contact. Nor can a cubic vertex of \(Q\)
become isolated. Such a vertex together with \(w\) and their three
common neighbors would give a proper set of five vertices with
three positions, against minimality. Hence every isolated vertex
attaches to \(C-Q\). If a nonsingleton component exists, there is
just one, and at most one isolated vertex. At least two original
positions lead to \(C-Q\), so this component also attaches there.
This proves connectivity of \(C-N_C[w]\).

The excluded case \(Q=K_{3,2}\) can occur only under condition 2.
No vertex of \(Q\) is a contact of \(C\), since each lies on a
four-cycle. Use either \(Y\) vertex of \(Q\) as the exception.
The other \(Y\) vertex is isolated in the remainder. Its three
fixed ones give it the right parity. The connected exterior \(C-Q\)
then has the required congruence. This completes the small-cut case.

## Deletions in a reduced component

In a reduced \(C\), deleting the closed neighborhood of any
noncontact \(w\in X\) leaves no isolated vertex. A surviving vertex
in \(Y\) loses no neighbors. A contact in \(X\) cannot share both
neighbors with \(w\), and a noncontact sharing all three would
again give a five-vertex set with only three positions. Thus every
remaining component needs at least four positions.

Whenever \(w\) has precisely one contact neighbor, there are eight
positions in the remainder, seven in \(X\) and one in \(Y\).
Indeed three old positions remain, and five edges enter from
the deleted neighbors of \(w\). If there were two or more components,
exactly two would remain with four positions each, necessarily two
of each color. This contradicts the count in \(Y\), so such a \(w\)
always has a connected remainder.

## Independent contacts

For each reduced component whose contacts form an independent set, choose a
distinct incident label. This is possible by Hall's theorem, since
any \(s\) such components have \(4s\) positions and a label meets
at most four of them. Orient each chosen ordinary label to make
one of its contacts in the corresponding component favorable.
Other labels are arbitrary.

Suppose \(y_1\in Y\) is such a contact. Its two neighbors are
noncontacts, and at most one of them meets the other contact
\(y_2\in Y\). Choose the other as \(w\). It has precisely one
contact neighbor, which is favorable. Thus the preceding argument
applies.

## Two adjacent contacts

In this case we can always find a noncontact \(w\) with no contact
neighbor, independently of the choices of ordinary labels. Write
the contacts as \(x_1,x_2\in X\) and \(y_1,y_2\in Y\) with
\(x_1y_1\) an edge. No contact has two contact neighbors. Otherwise
deleting the three contacts on that path leaves three positions
in one class. The remainder is connected by degree balance and a
singleton by reduction, giving a forbidden four-cycle.

Write \(t\) for the second neighbor of \(x_1\), and \(s\) for the
second neighbor of \(y_1\). Both are noncontacts. We claim, after
possibly interchanging the two classes, that some neighbor
\(w\ne x_1\) of \(t\) is a noncontact with no contact neighbor.
If \(t\) misses \(x_2\), its other two neighbors are noncontacts.
Neither can meet \(y_1\), and at most one meets \(y_2\), by
four-cycle exclusion. The symmetric argument applies if \(s\)
misses \(y_2\).

Otherwise let \(w\) be the third neighbor of \(t\), and \(z\) the
third neighbor of \(s\). They are noncontacts. No four-cycle allows
\(w=s\), \(z=t\), \(wy_1\) or \(zx_1\). If the claim fails in
both directions, \(wy_2\) and \(zx_2\) are edges. Then \(wz\)
is impossible by the four-cycle through \(w,t,x_2,z\).
The set of the four contacts and \(t,s,w,z\) has just two edges
to its complement, which has no old positions. Each component
of that complement would have at most two positions, contrary
to reduction or to cubic degree for a singleton.

Use the resulting \(w\in X\) and delete \(N_C[w]\). There are ten
positions in the remainder, eight in \(X\) and two in \(Y\).
Suppose it is disconnected. The component \(U\) containing \(y_1\)
also contains \(x_1\) and \(s\). It has at most six positions
because any other component needs at least four. A six-position
piece has either zero, three or six positions in \(Y\), whereas
this one has one or two. Thus \(b(U)\le5\).

Inside \(U\) the vertex \(x_1\) is a leaf at \(y_1\), whose other
neighbor is \(s\). Deleting \(x_1,y_1\) leaves a connected nonempty
set with two fewer positions. Indeed the two old positions and
the edge to \(t\) disappear, and one position at \(s\) appears.
By reduction the set must be the singleton \(s\). Its other two
neighbors are both in \(N_C(w)\). In particular \(s\) misses \(y_2\).
This already finishes the proof if all four-cycles are excluded.

Otherwise \(U=\{x_1,y_1,s\}\) has five positions, and there is
exactly one other component. If the two old bits at \(x_1,y_1\)
differ, they give the needed odd total in \(U\) since the three
new bits are zero. Both component congruences then hold.

Suppose the two old bits agree, so precisely one of \(x_1,y_1\)
is favorable. If it is \(y_1\), use \(s\) as the exception, since
its only contact neighbor is \(y_1\). If \(x_1\) is favorable
and \(t\) misses \(x_2\), use \(t\) instead. Both choices give
connected remainders as proved above.

Finally suppose \(x_1\) is favorable and \(t\) meets \(x_2\).
Since \(s\) misses \(y_2\), the symmetric choice of a neutral
exception through \(s\) exists. If that deletion also disconnects,
the same argument with classes interchanged implies that \(t\)
misses \(x_2\). This contradiction completes the proof.
