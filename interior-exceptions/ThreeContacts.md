# One noncontact deviation with three contacts

**Theorem.** Let \(C=(X,Y;E)\) be a finite connected simple bipartite
graph with three degree-two vertices, called contacts, and all other
vertices of degree three. The contacts lie in one class, say \(Y\).
Assign an arbitrary bit to one exterior incidence at each contact.
Prescribe even sums on \(X\) and odd sums on \(Y\). There is a binary
edge weighting with unequal sums across every internal edge, counting
the three exterior bits toward the sums, and with the prescribed
parities except possibly at one noncontact, unless \(C=K_{2,3}\)
and exactly two exterior bits are one. That case is impossible.

Bridges and four-cycles are allowed. In particular there is no
exceptional instance for graphs without four-cycles. Complementation
gives the statement for contacts prescribed even sums.

## Preparation

By counting edges the contacts are in a common class and
\(|Y|=|X|+1=n+1\), with \(n\ge2\). If the sum of the exterior bits
agrees with \(n+1\) modulo two, use parity completion. On any
connected graph with prescribed entering bits the total congruence
suffices, by setting non-tree edges zero and solving up a spanning
tree. Adjacent vertices then have opposite parities. Assume from
now on that the congruence fails.

A chosen noncontact \(j\) of prescribed color \(c\) may be given
sum \(3(1-c)\) by assigning bit \(1-c\) on its edges and bit \(c\)
on all other incidences of its neighbors. Thus every neighbor has
sum \(1+c\). This is consistent provided every contact adjacent
to \(j\) has exterior bit \(c\). The remaining total congruence
is now correct. It suffices to check the separate congruences on
all but one component of \(C-N[j]\). All further comparisons are
between opposite parities. This pattern at \(j\) is also necessary
for a sole exception. Indeed if \(c=0\), sum one would force all
three neighbors to have sum three, which is impossible. The other
case follows by complementing all bits.

For \(n=2\) we have \(K_{2,3}\), and the only incompatible numbers
of exterior ones are zero and two. With two ones, neither noncontact
can realize the required pattern. With zero ones give one noncontact
sum three and the other sum zero, leaving each contact of sum one.
Assume henceforth \(n\ge3\).

In the following choices fix a root \(r\) which survives deletion
of the closed neighborhood of every candidate center. All candidates
belong to one class. Maximize the order of the root component \(D\)
of \(C-N[j]\) among the candidates. A shortest path from \(j\)
to \(r\) gives a neighbor of \(j\) meeting \(D\). Every such neighbor
must be adjacent to every other surviving candidate outside \(D\).
Indeed deleting the closed neighborhood of a missed candidate would
preserve \(D\) and attach that neighbor to it. Its degree allows
at most one surviving candidate outside \(D\).

## At most one exterior one

When there is a unique exterior one, take its contact as root and all
vertices of \(X\) not adjacent to it as candidates. There is at least
one. All excluded vertices of \(X\) belong to \(D\) since they
neighbor the root. With no exterior one choose any root in \(X\)
and take all other vertices of \(X\) as candidates. In either
case there is at most one surviving \(X\) vertex outside \(D\).
Every surviving \(Y\) vertex retains at least two neighbors, so
the only possible other component is a single \(X\) vertex. Its
three entering bits are zero as required.

## At least two exterior ones

Let the root be the contact of exterior bit zero when it exists,
and any contact otherwise. All \(n-2\) noncontacts of \(Y\) are
candidates. Both nonroot contacts receive exterior ones. At most
three vertices of \(Y\) survive outside \(D\), namely these contacts
\(c_1,c_2\) and possibly one candidate \(j'\). Any surviving vertex
of \(X\) outside \(D\) must meet all three, since it retains degree
three. If there is no such \(X\) vertex, each isolated \(Y\)
vertex outside \(D\) receives three ones, counting any exterior
bit, as required.

Otherwise let \(k\) be the number of these common neighbors. Then
\(k\in\{1,2\}\). The component outside \(D\) has three odd targets
and \(3(3-k)\) entering ones, so only \(k=1\) can fail. In that
case let \(z\) be the sole common neighbor. The two other neighbors
of \(j'\) belong to \(N(j)\). Write \(t\) for the third vertex of
\(N(j)\). Since \(t\) misses \(j'\), it has no neighbor in \(D\)
by maximality. Thus it meets \(c_1,c_2\), which consequently have
identical neighbor sets \(\{z,t\}\).

With three exterior ones, repeat the choice with root \(c_1\). A
second failure would force the other two contacts to have identical
neighbor sets as well. All three contacts would then exhaust their two
neighbors and form a component \(K_{2,3}\), contrary to \(n\ge3\).

With exactly two exterior ones, use the two contacts with common
neighbors \(z,t\) to change the choice of center. Take \(c_1\) as
root and \(X\setminus\{z,t\}\) as candidates. All have only exterior
zeros at any adjacent contacts. The two excluded vertices belong to
the root component. As in the first case, at most one isolated
\(X\) vertex remains outside it, and its entering bits are all zero.
This proves the theorem.
