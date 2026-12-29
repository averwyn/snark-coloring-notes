# Six-contact components with even incidence counts

Let \(G\) be a finite connected simple cubic graph with a maximum cut
\(X,Y\) whose uncut edges form a nonempty matching \(M\) in \(X\).
Write \(D\) for its endpoints and \(H=G-D\). Suppose \(H\) has
minimum degree at least two. Its contacts, the vertices adjacent to
\(D\), all lie in \(Y\) and each has just one neighbor in \(D\).
For \(e\in M\), let \(Q_e\) be its four distinct contacts.

**Theorem.** Suppose every component of \(H\) is bridgeless with
exactly six contacts. Suppose also that
\[
                  |V(C)\cap Q_e|\equiv0\pmod2
                 \quad (C\text{ a component of }H,\ e\in M).
\]
Then \(G\) has a binary edge weighting with unequal sums at adjacent
vertices. There is no bound on the number or orders of the components.

This is the case where the usual role choices at the uncut edges
have no effect on the component parity equations. The proof uses
the local substitution proposition for two and three positions.

## Preparation inside one component

Fix a component \(C\). We regard its six edges to \(D\) as positions.
We may reduce \(C\) internally as follows. If a nonempty connected
induced set containing no contact has two edges out, choose such a
set maximal by inclusion and replace it by an edge between the two
exterior ends. The ends are in opposite classes by degree balance.
If already adjacent and neither a contact, adjoining them would give
a larger such set. If already adjacent and one a contact, the enlarged
set has only one edge to the rest of \(C\), contrary to bridgelessness.
They cannot both be contacts, since all contacts are in \(Y\).

If no such two-edge reduction is available and a connected induced
set of order at least two containing no contact has three edges out,
contract it to one vertex. The three inside ends are all in one
class by degree balance. A repeated exterior end would, on adjoining
it, give either a bridge in \(C\) if it is a contact or a reducible
two-edge shore otherwise. A triple repetition would disconnect the
set and its exterior vertex from the other contacts. Hence the
contraction is simple and bipartite.

Each operation preserves connectedness and bridgelessness, since
contraction of a connected set and suppression of degree two preserve
those properties. It also preserves all six distinct contacts and
their classes. The new vertex at a contraction takes the common
class of the three attaching incidences. Any weighting found
downstairs lifts while keeping the exterior bits and comparisons,
by the local substitution proposition. Repeating until neither
operation applies, we may assume that every connected contact-free
set with three edges out is a singleton. Only the incidence pattern
of the six contacts, unchanged by these reductions, is used below
in applying maximality of the original cut.

## Separating sets of contacts

A single contact does not disconnect \(C\), since it has degree
two and \(C\) is bridgeless. For a minimal separating set of
contacts, each surviving component must meet every deleted contact,
as otherwise restoring that contact would not reconnect the graph.
Thus there are exactly two components and each has one edge to each
deleted contact.

There is at most one separating pair of contacts. Indeed, let \(x,y\)
be such a pair. Each of the two remaining components has two new
positions in \(X\) and some of the remaining four contacts in \(Y\).
The two counts differ by a multiple of three. Each component therefore
has precisely two of the four contacts. A second separating pair
cannot share just one contact with the first. For example, if it
is \(x,p\) with \(p\) in the first component, the second
component and \(y\) stay connected and already contain three
surviving contacts, whereas each side needs exactly two.
A second separating pair cannot lie in one of those components, since the other component
together with \(x,y\) stays connected and the separated side would
have no contacts left. If the second pair has one member \(p\) on one
side and one member on the other, \(p\) must separate the two
attachments to \(x,y\) on its side. Otherwise \(x,y\) remain
connected after deletion of the second pair, and every surviving
piece touches \(x\) or \(y\) because deletion of a single contact
does not disconnect \(C\). But separating the attachments by \(p\)
cuts its side into two portions each with two outgoing edges to
deleted contacts, one at \(p\) and one at \(x\) or \(y\).
Each portion has its two new positions in \(X\) and hence needs
at least two contacts in \(Y\). There was only one besides \(p\)
in this side, a contradiction.

If a triple of contacts separates and contains no separating pair,
each remaining component has three new positions in \(X\).
The three remaining contacts must therefore all be in one of
the two components. The other is a contact-free set with three
edges out, hence a single vertex in \(X\) after our reductions.

## Choosing one label per component

For an uncut edge, its two terminals give two pairs of contacts.
The even-incidence hypothesis gives three possibilities.

* A local edge has all four contacts in one component.
* A split edge has contacts in two components, with both terminal
  pairs running between the components.
* A separated edge has contacts in two components, with one whole
  terminal pair in each.

At every component the number of incident split edges is at least
the number of incident separated edges. To see this, switch the
entire component in the original maximum cut. For each separated
edge switch the terminal having both contacts in the component.
This gains one crossing. For each split edge switch either terminal.
The uncut edge becomes crossing but exactly two attachments are lost,
a net loss of one. For a local edge in the component switch both
terminals, giving no net change. All other vertices keep their
colors. The asserted inequality follows by maximality.

Choose a local edge for every component having one. It has just
one such edge and one further incident edge, which must be split.
Each component without a local edge has three incident edges, at least
two of them split. We can choose a different incident split edge for
each such component. Indeed a set of \(k\) of these components has
at least \(2k\) incidences to split edges, each edge counted at most
twice, so Hall's condition holds. Call the selected edges the
representatives of their respective components.

## Correcting parity and choosing the pins

In the reduced graph prescribe odd sums on \(Y\) and even sums on
\(X\setminus D\). For an ordinary uncut edge give it bit zero and
put bits \(00\) on the two attachments of one terminal, \(11\) on
the other two. The terminal sums are zero and two. Their neighbors
will have odd sums, so the comparisons at attachments hold.
For each component the parity of the entering bits is independent
of the order \(00,11\). A split edge contributes one and all other
edges contribute zero modulo two.

A component needs correction if this parity differs from its number
of \(Y\) vertices modulo two. Calculate these counts **after** the
internal reductions. Change the representative of each component
needing correction, all other uncut edges retaining the ordinary rule.

For a representative being changed, choose either terminal \(v\)
to be saturated. Denote the other by \(u\). Give the uncut edge
bit one and give both attachments of \(v\) bit one. At \(u\) give
one attachment bit one and the other zero, choosing the one to go
into the represented component. This is possible for either choice
of \(v\) because the representative is local or split. The new
terminal sums are three at \(v\) and two at \(u\). Relative to the
ordinary choice with \(11\) at \(v\), exactly one incoming bit
changes and it goes into the desired component. Consequently all
component congruences now hold, independently of the choice of \(v\).

Call the two contacts of \(v\) pins. Force their two internal edges
apiece to zero, giving both contacts sum one and ensuring the
inequality against \(v\). A component without a local edge receives
at most three pins, one from each split edge. A component with a
local edge receives at most two pins from it and one more from its
only split edge.

We can choose the saturated terminals so that no separating pair
of contacts is pinned together. Each component has at most one
such pair. If it can be simultaneously pinned, avoiding that event
forbids either one value of one binary choice or one joint value of
two different choices. A one-variable restriction can come only
from a local representative, and that variable occurs nowhere else.
A two-variable restriction involves two choices, each applicable
in at most two components. The two-variable restrictions therefore
have distinct representatives among the choices, again by Hall's
theorem, counting two incidences per restriction and at most two
per choice. Set the assigned choice of each restriction to avoid
its forbidden value. The one-variable restrictions can be met
independently. Unused choices are arbitrary.

## Completion

Deleting the pinned contacts with their incident bits fixed preserves
the total parity congruence in each component, since each deleted
contact realizes its odd target. The remainder stays connected unless
three pins separate it. In the latter case one side is a singleton
in \(X\) receiving three zeros and requiring even parity, so both
sides satisfy their separate congruences. In each connected remainder
set the bits outside a spanning tree to zero and process the tree
from the leaves, with the total congruence guaranteeing the last
equation. Every internal edge has endpoints of opposite parity.
All terminal comparisons were checked above. Lifting the reductions
finishes the proof.

The maximum-cut hypothesis in this argument can be replaced by
the stated numerical comparison between incident split and separated
edges at every component.
