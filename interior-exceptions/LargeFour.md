# Four contacts with unrestricted four-cycles

Use the notation of [FourOrdinary.md](FourOrdinary.md). A contact is
favorable if its entering bit equals the color of its terminal.
The number of positions \(b(U)\) of a vertex set counts both edges to
the rest of the component and old positions at the four contacts.
The component is reduced if every connected induced set on at least
two vertices has at least four positions.

**Lemma.** Let \(C\) be a reduced component with four contacts and
at least twelve vertices. Arbitrarily prescribe its four incoming
bits, making at least one contact favorable. There is an internal
weighting giving all vertices their original sum parities except
possibly a single noncontact, with distinct sums along internal
edges. In particular the boundary comparisons hold against any
ordinary terminals. Four-cycles are unrestricted.

**Consequence.** The theorem in [FourOrdinary.md](FourOrdinary.md)
still holds if arbitrarily many components satisfying the hypotheses
of this lemma are also allowed. Indeed choose distinct labels by
Hall's theorem for **all** four-contact components at the same time.
After orienting each such ordinary label, every component has at
least one favorable contact.

## Preparations

Write \(x_1,x_2\) and \(y_1,y_2\) for the contacts in the two classes
\(X,Y\). Use color zero in \(X\) and one in \(Y\). The classes can
be exchanged by complementing all bits and sum parities. In this
orientation, a favorable \(X\) contact has entering bit one, and a
favorable \(Y\) contact has entering bit zero.

We may assume the total parity congruence fails, since otherwise
the ordinary spanning-tree completion applies. For a proposed
noncontact \(w\), write \(c=p(w)\). If every contact adjacent to \(w\)
is favorable, prescribe \(1-c\) on the three edges at \(w\) and
\(c\) on all other incidences at its neighbors. As in the earlier
lemma, the sums on the star are \(3(1-c)\) at its center and
\(1+c\) at its three neighbors. Only the center changes parity.
It remains to meet the congruence on each component of
\(C-N_C[w]\). The total congruence already holds.

We will use these consequences of reduction.

* A set with at most three positions must be a singleton if it is
  nonempty. Indeed two components would require at least six
  positions. In particular, the complement of any displayed set
  of at most ten vertices has at least four positions.
* Edges among contacts form a matching. A path on three contacts
  would leave only three positions on its complement.
* No three vertices have two common neighbors. Such five vertices
  together have at most three positions.

Let \(r\) be the number of contacts adjacent to \(w\).
The remainder has \(10-2r\) positions, of which \(2-r\) belong
to the class opposite \(w\). Every singleton in it is a contact
\(z\) in the same class as \(w\), with \(N_C(z)\subseteq N_C(w)\).
Indeed an opposite-class vertex loses no neighbors, and a noncontact
losing all three neighbors would give three vertices with two
common neighbors. Such a singleton satisfies its equation exactly
when \(z\) is **not** favorable. Its two prescribed internal bits
are \(c,c\), so its old bit must be \(c\).

Call \(w\) a private neighbor of a contact if it is a noncontact
adjacent just to that contact among the four.
If \(r=1\) there is at most one nonsingleton component. Otherwise
there would be two with four positions each, requiring two
positions of each class in each component by bipartite degree
balance, contrary to \(2-r=1\). Hence a private neighbor of a
favorable contact can fail only by isolating a favorable contact
in the other class. Each such contact can obstruct at most one
private neighbor, since three vertices cannot have two common
neighbors.

Call \(w\) neutral if \(r=0\). For neutral \(w\), once favorable
singletons have been excluded, failure requires precisely two
nonsingleton components and no singleton. Each has at most six
positions. A component containing an old contact of the class
opposite \(w\) then has at most five positions, since six positions
would require zero, three or six in that class, and only two are
available. A component containing both opposite-class contacts
must have exactly four positions.

## Independent contacts that are favorable

Call a contact isolated among the contacts if neither of its
neighbors is a contact. First suppose there is a favorable contact
of this kind. We treat equal neighborhoods separately.

### No two contacts have the same neighborhood

Each contact isolated among the contacts has at least one private
neighbor. If a private neighbor \(w\) of such a favorable contact
\(a\) fails, it isolates a favorable contact \(d\) in the opposite
class. Both neighbors of \(d\) must be noncontacts. Indeed \(w\)
has just one contact neighbor, namely \(a\), and \(a\) has no
contact neighbor. Thus \(d\) is itself isolated among the contacts.

Suppose all these candidates fail. The number of private neighbors
of the favorable contacts isolated among the contacts is at least
the number of these contacts, and each failure uses a different
member of the very same set. Equality follows. Every such contact
has exactly one private neighbor.

Say \(y_1\) has private neighbor \(w\) and obstruction \(x_1\).
Let \(s\) be the neighbor shared by \(y_1,y_2\), and let \(a\) be
the private neighbor of \(x_1\) and \(t\) the neighbor shared by
\(x_1,x_2\). Then \(N_C(w)=\{y_1,a,t\}\). The failure of \(a\)
must isolate \(y_1\): its two noncontact neighbors include \(w\),
whose only contact neighbor is \(y_1\). Thus
\(N_C(a)=\{x_1,w,s\}\). The four contacts together with \(w,a,s,t\)
now have at most two edges to their complement, only at \(x_2,y_2\).
This contradicts reduction.

### Two contacts have the same neighborhood

Then all contacts are isolated among the contacts, since contact
edges form a matching. A favorable contact whose same-class partner
does not share its neighborhood has a private neighbor. That private
neighbor cannot isolate a member of the equal-neighborhood pair in
the other class, by the prohibition on three vertices with two
common neighbors.

We can therefore assume that \(x_1,x_2\) have common neighborhood
\(\{t,u\}\), with \(x_1\) favorable. If either \(Y\) contact is
favorable then they too have equal neighborhoods. If \(x_2\) is
also favorable, take \(t\) as the exception. With \(r=2\) the
six remaining positions give at most one nonsingleton component,
and neither \(Y\) contact can be isolated since it does not
meet \(x_1,x_2\). Thus assume \(x_2\) is unfavorable.

Write \(a,b\) for the third neighbors of \(t,u\), respectively.
They are distinct noncontacts by the three-vertex prohibition.
No neutral candidate can isolate a favorable contact, since each
favorable contact has a partner with the same neighborhood.

Suppose \(a\) has a noncontact neighbor \(v\ne t\) not adjacent
to \(b\). Then \(v\) is neutral. After deleting \(N_C[v]\),
the part containing \(x_1,x_2,t,u\) contains \(b\) as well.
If the test fails this part has just four positions, by the
neutral count with both opposite-class contacts. Removing the
four vertices \(x_1,x_2,t,u\) from it leaves a nonempty set
with two positions. The old positions and the edge to \(a\)
disappear and just one position at \(b\) is added. This is
impossible. Interchanging \(a,b\) gives the same conclusion.

Consequently we may assume the noncontact neighbors of \(a\)
other than \(t\) are exactly the noncontact neighbors of \(b\)
other than \(u\). Neither \(a\) nor \(b\) meets both \(Y\)
contacts. Otherwise the four contacts together with \(t,u\)
and that vertex would leave at most three positions on their
complement. If \(a,b\) each meet one \(Y\) contact and it is
the same contact, the set \(x_1,x_2,t,u,a,b\) and that contact
leaves at most three positions on its complement. If they meet
different contacts, take all four contacts, \(t,u,a,b\) and
the common noncontact neighbor of \(a,b\). Again at most
three positions remain outside.

It follows that \(a,b\) share two further noncontact neighbors.
Take \(w=a\). The part \(x_1,x_2,u,b\) of the remainder has six
positions. Its four new bits are zero and the two old bits differ.
Exactly one vertex there has prescribed odd sum, so its equation
holds. The other four positions lie in one part, which satisfies
the remaining congruence. This finishes the equal-neighborhood case.

## All favorable contacts have a contact neighbor

Take a favorable contact \(x_1\) adjacent to \(y_1\). Let \(t\)
be its other neighbor and \(s\) the other neighbor of \(y_1\).
They are noncontacts. We first give two observations about a
neutral candidate \(w\in X\) adjacent to \(t\). The statements
with the classes exchanged hold as well.

No neutral vertex can isolate a favorable contact, since that
contact has a contact neighbor. Thus if \(w\) fails, the part
containing \(y_1\) contains \(x_1,s\) and has at most five
positions. Removing the leaf \(x_1\) and then \(y_1\) lowers
the position count by two. The rest of this part must be just
\(s\). Therefore

1. \(s\) misses \(y_2\), since it has no neighbor in the part
   other than \(y_1\) and the deleted vertices are noncontacts.
2. The old bits at \(x_1,y_1\) agree. Indeed their part consists
   of three vertices with one odd target, and the three new bits
   are zero. Different old bits would meet the congruence there,
   and hence also on the other part.

### If \(t\) also meets \(x_2\)

The vertices \(s,t\) are nonadjacent. Otherwise
\(\{x_1,x_2,y_1,s,t\}\) would leave at most three positions
on the complement. If \(s\) misses \(y_2\), the two neighbors
of \(s\) other than \(y_1\) are noncontacts. Neither meets
\(x_1\), and at most one meets \(x_2\), since \(x_2\) is
already adjacent to \(t\). Choose a neutral one. The first
observation with the classes exchanged shows that it works,
since \(t\) meets \(x_2\).

If \(s\) meets \(y_2\), the third neighbor \(w\) of \(t\) cannot
meet \(y_2\). Otherwise the four contacts, \(s,t,w\) would
leave at most three positions on the complement. It cannot
meet \(y_1\) either, since \(w\ne s\). Thus \(w\) is neutral
and the first observation again proves that it works.

### If \(t\) misses \(x_2\)

The vertex \(t\) is a private neighbor of \(x_1\). For its test
to fail it must isolate \(y_1\), which must also be favorable.
Indeed the possible obstruction has a contact neighbor by the
case assumption, and \(x_1\) is the only contact adjacent to \(t\).
Thus \(s,t\) are adjacent. By the preceding case or its version
with the classes exchanged, the third neighbors \(a\) of \(t\)
and \(b\) of \(s\) are noncontacts. If either is neutral then it
works by observation 2, since \(x_1,y_1\) are both favorable
and hence have different entering bits.

We can therefore assume \(ay_2,bx_2\) are edges. Neither \(ab\)
nor \(x_2y_2\) is an edge, since either would leave at most two
positions outside the four contacts and \(s,t,a,b\). Write
\(u\in Y\) and \(v\in X\) for the third neighbors of \(a,b\).
At least one of \(u,v\) is neutral. Indeed \(u\) misses \(x_1\)
and \(v\) misses \(y_1\). If both \(ux_2,vy_2\) existed, the
ten displayed vertices would leave at most two positions on their
complement.

By symmetry take \(u\) neutral. After deletion of \(N_C[u]\),
the part containing the four-cycle \(x_1,y_1,s,t\) also contains
\(b,x_2\). If the test fails this part has at most five positions.
Remove the four-cycle. The two old positions and the edge to \(a\)
disappear and only the position at \(b\) is added. The remainder
has at most three positions and still contains the edge \(bx_2\),
a contradiction. This completes the proof.
