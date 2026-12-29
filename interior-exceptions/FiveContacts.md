# One noncontact deviation with five contacts and no four-cycle

**Theorem.** Let \(C=(X,Y;E)\) be a finite connected simple bipartite
graph without four-cycles. Exactly five vertices, called contacts, have
degree two, and the others have degree three. One contact \(x\) lies in
\(X\) and four lie in \(Y\), with the classes named accordingly. Give
each contact an arbitrary exterior bit, counted in its sum. Prescribe
even sums on \(X\) and odd sums on \(Y\).

There is an internal binary edge weighting with unequal sums at the ends
of every internal edge and the prescribed parities except possibly at
one noncontact, with exactly the following exception.

* The graph has 11 vertices. Its two degree-three vertices in \(Y\)
  both neighbor \(x\). Their other neighbors form two disjoint pairs
  in \(X\). The four contacts in \(Y\) are subdivision vertices, one on
  each of the four edges between the two pairs.
* The exterior bit at \(x\) is zero, and precisely one of the other
  four exterior bits is zero.

Both requirements must hold for failure. Bridges are allowed.
In every successful case, comparisons on exterior edges also hold
whenever the exterior neighbors have the opposite prescribed parity.

## Setup

The difference of the contact counts is three times the difference
of class sizes, by counting edges. With five contacts this gives the
stated distribution and \(|X|=n,\ |Y|=n+1\). Since every pair of
vertices in \(X\) has at most one common neighbor,
\[
                \binom n2\ge4+3(n-3).
\]
As \(n\ge3\), necessarily \(n\ge5\).

If the sum of all exterior bits is congruent to \(n+1\) modulo two,
ordinary parity completion works. On any connected graph with
prescribed entering bits the total parity condition suffices. Set
all non-tree edges to zero and solve along a spanning tree from the
leaves. Adjacent vertices of the original bipartition then have
different parities. Assume henceforth that the total congruence fails.

If \(z\) is the sole exception and has prescribed color \(c\), all its
neighbors have parity \(1-c\), now also the parity at \(z\). Thus
\(s(z)=3(1-c)\). For \(c=0\), sum one would force all three neighbors
to have sum three, which is impossible. Complementation handles
\(c=1\). So all three incident bits are \(1-c\) and all other bits
at the three neighbors must be \(c\). This prescription is possible
if each adjacent contact has exterior bit \(c\). The neighbors now
have sums \(1+c\). The remaining total congruence holds since
exactly one target has changed. If \(C-N[z]\) is connected, parity
completion there finishes the construction. The same applies when
each remaining component passes its own congruence.

## Centers avoiding the unique contact of X

Consider the candidates
\[
                    A=\{j\in Y:\deg(j)=3,\ x\notin N(j)\}.
\]
Every such vertex is eligible for the prescription above regardless of
all five bits. If \(A\ne\varnothing\), select \(j\) maximizing the
order of the component \(D\) containing \(x\) in \(C-N[j]\).
The argument will also be used with one candidate excluded.

Every neighbor \(t\) of \(j\) meeting \(D\) sees every other allowed
candidate outside \(D\). Otherwise deleting the closed neighborhood
of a missed candidate preserves all of \(D\) and joins \(t\) to it.
Such a neighbor \(t\) exists by a shortest path from \(j\) to \(x\).
Thus outside \(D\) at most one other allowed candidate survives.
All noncontacts of \(Y\) adjacent to \(x\) belong to \(D\), since
\(x\) survives.

Call vertices in \(C-N[j]\) outside \(D\) exterior for the next
argument. Each exterior \(X\) vertex has all three neighbors exterior,
since it is neither \(x\) nor a neighbor of \(j\). Every surviving
\(Y\) vertex loses at most one neighbor by absence of four-cycles,
so each exterior contact of \(Y\) has at least one exterior neighbor,
and each exterior noncontact of \(Y\) at least two.

For now no candidate is excluded. There are at most five exterior
\(Y\) vertices. At most two exterior \(X\) vertices are possible,
because three triples with pairwise intersection at most one use at
least six vertices. If there are none, no exterior vertex exists and
\(j\) works.

### Two exterior vertices in X

Their neighborhoods have a union of size exactly five and intersect
in a single vertex. The four vertices meeting just one of them are
contacts, and the common neighbor is the remaining noncontact. Thus
five edges run from these five vertices to \(N(j)\), one at each.
There are only six incidences available at \(N(j)\) other than the
three edges to \(j\). Consequently exactly one edge joins \(D\)
to its complement, a bridge.

Now abandon the tentative choice at \(j\). The induced graph on
\(D\) is a two-contact piece. One position is at \(x\) and the other
is the new position at the bridge end in \(Y\). All four original
\(Y\) contacts are outside \(D\). The opposite shore is connected.
Choose the bridge bit so that ordinary parity completion succeeds in
that shore. On \(D\) apply the [two-contact theorem](TwoContacts.md).
It keeps both boundary parities, with at most one noncontact exception.
The bridge therefore compares opposite parities.

### One exterior vertex in X

Write \(u\) for that vertex. All three of its neighbors are contacts
\(c_1,c_2,c_3\) of \(Y\). Each has one further neighbor in \(N(j)\).
Those three neighbors are distinct by absence of four-cycles, so they
exhaust \(N(j)=\{t_1,t_2,t_3\}\), with \(c_i\) adjacent to \(t_i\).
Write \(d_i\) for the third neighbor of \(t_i\), besides \(j,c_i\).
The three \(d_i\) are distinct by absence of four-cycles and do not
belong to \(\{j,c_1,c_2,c_3\}\).

This configuration requires \(n\ge7\). Seven vertices of \(Y\)
are listed already. For \(n=6\), at least two of the \(d_i\) are
noncontacts. Both would need their two other neighbors among the two
vertices of \(X\) outside \(\{u,t_1,t_2,t_3\}\). This gives a four-cycle.

Moreover at most one vertex \(j\) can play this role. Any two possible
vertices \(u\) would share at least two of the four contacts, hence
coincide. The same three \(c_i\) then determine the same \(t_i\), which
cannot have two common neighbors.

Exclude this one \(j\) and repeat the maximal choice, now with center
\(h\). There is another candidate, since \(|A|\ge n-5\ge2\).
Write \(D'\) for the new root component. We claim \(j\in D'\).
If not, \(j\) survives outside \(D'\), and at least two of the \(t_i\)
survive there as well, since \(h\) and \(j\) share at most one
neighbor. The vertex \(u\) is not adjacent to \(h\), so it survives
and links all three \(c_i\) to the same outside component. The two
surviving \(t_i\) give two distinct surviving \(d_i\) outside \(D'\).

There can be at most six exterior \(Y\) vertices for this new choice,
namely four contacts, the excluded \(j\), and at most one other
candidate. The six just found therefore exhaust them. The vertices
\(j,c_1,c_2,c_3\) have no neighbors except \(u,t_1,t_2,t_3\), so
no further \(X\) vertex can have three neighbors among the six.
Yet at least one of the two surviving \(d_i\) is a noncontact, and
must have at least two surviving exterior neighbors. It can only
meet its own \(t_i\) among \(u,t_1,t_2,t_3\). This contradiction
proves the claim.

With \(j\) now in the root component, the bound of five exterior
\(Y\) vertices applies again. The one-exterior-vertex configuration
in \(X\) is excluded by uniqueness, and both other cases have already
been settled.

## When A is empty

Here \(n=5\), and both noncontacts \(d,e\) in \(Y\) are adjacent
to \(x\). Their remaining neighbors form two disjoint pairs. Each
contact in \(Y\) joins different pairs, and no two contacts have the
same two neighbors, proving the stated form of the graph.

If the exterior bit at \(x\) is one, use \(d\) as the exception.
Its neighbors accept the required prescription and deleting its
closed neighborhood leaves a connected graph. Otherwise the original
incompatibility implies that either one or three of the four exterior
bits in \(Y\) equal one. In the first case choose any degree-three
vertex of \(X\) not adjacent to the unique such contact. Both its
contact neighbors receive zero from outside. Deleting its closed
neighborhood leaves the other member of its pair joined, through the
two remaining subdivision vertices, to the opposite pair, whose
common neighbor is still linked to \(x\). Thus parity completion
works. In the second case every degree-three vertex of \(X\) sees
a contact with bit one and both noncontacts of \(Y\) see \(x\) with
bit zero. Every possible exception violates the necessary local
prescription. This proves the exact obstruction.

## Reproduction

Run `python -B CheckFive.py` with assertions enabled. The script
places the unique \(X\) contact in row zero and the four \(Y\)
contacts in columns zero through three. Sorting row and column
classes in descending binary order retains at least one representative
per orbit, namely a lexicographically greatest row-major matrix.
Within a class of equal column prefixes, the next row must have its
ones first. A repeated pair of one positions in two rows would form
a four-cycle and is rejected. The retained matrices can still
contain isomorphic duplicates. For each connected matrix and each
of the 16 incompatible boundary choices the checker tries every
possible noncontact center until it finds one passing the necessary
and sufficient component congruences. The theorem does not depend
on the finite calculation.
