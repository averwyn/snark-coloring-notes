# Mixing components with four and six contacts

Let \(G\) be a finite connected simple cubic graph with a cut \(p\)
whose uncut edges form a nonempty induced matching \(M\). Delete
the endpoints of \(M\) to obtain a nonempty graph \(H\) of minimum
degree at least two. Use the terminology of [Four.md](Four.md).

**Theorem.** If every component of \(H\) has at most six contacts and
meets each label in an even number of contacts, then \(G\) admits
bits on the edges with different sums at adjacent vertices. The cut
can be arbitrary. The components can have bridges and cut contacts,
and their numbers and orders are unrestricted.

## Incidences

The two contact counts of a component are even, since each label
attaches evenly and its contacts all have the same color. Their
difference is a multiple of three, and their sum is positive by
connectivity. Thus the counts are \(2,2\)
or \(6,0\) in some order. Group the contacts of a label in each
component. A local label attaches four times at one component.
Every other label joins two components by two contacts apiece.
It is split if each terminal meets both components and separated
otherwise.

Form the multigraph \(R\) with the components as vertices, the split
labels as edges and the local labels as loops. Call its connected
components regions. Form a connected multigraph \(J\) on the regions,
one edge per separated label, allowing loops. Counting all labels
before grouping into regions, each four-contact vertex has degree
two and each six-contact vertex degree three. Loops count twice.

## Six contacts without cut contacts

Here we record the small extension of the separating-set argument in
[SixContacts.md](SixContacts.md) needed
when bridges are present. Write \(Y\) for the class of the six contacts
and \(X\) for the other class in the given component. A minimal
separating set of contacts leaves two connected shores, each receiving
one edge from each deleted contact. Indeed restoring any one contact
restores connectivity, and that vertex has degree two. By hypothesis
the separating set has size at least two.

For a separating pair \(x,y\), each shore receives two new positions
in \(X\), so must contain exactly two of the four surviving contacts.
There cannot be a second separating pair. If it shares one vertex with
the first, the untouched shore and the other vertex of the first pair
retain three contacts together. If both its vertices belong to a single
shore, the opposite shore and the first pair retain four. Both counts
are impossible. If it has one vertex \(z\) in each shore, then removing
that vertex separates the two attachments in its own shore. Otherwise
\(x,y\) would remain connected and every remaining part of either shore
would attach to at least one of them, since the single contact deleted
there is not a cut vertex. But the two portions on either side of \(z\)
would each have two new positions in \(X\), demanding at least two
old contacts apiece when only one remains there.

For a minimal separating triple each shore has three new positions
in \(X\), so one shore has all three surviving contacts and the
other has none. Replace every nonsingleton contact-free shore of
this kind by a vertex in \(X\), one reduction at a time. The three
exterior ends are distinct contacts, so the reduction is simple.
The shore is connected and avoids every contact. Hence contracting it
preserves the connectivity relations after deletion of any contacts.
It lifts by three-position substitution. Iteration terminates and
makes the contact-free shore of each such triple a singleton.

## Six contacts with a cut contact

Here is a local assertion for a component with at least one cut
contact. Complement all bits and colors locally if necessary to
make all six contacts of color one, in class \(Y\). Prescribe at
some disjoint pairs of contacts the two states
\[
                        D=(1,3),\qquad C=(0,2)
\]
in an order to be chosen separately in each pair. All other
positions have arbitrary prescribed bits and consistent even
exterior sums. We claim that the orders can be chosen to fill
the component, **without any congruence condition**.

If \(z\) is a cut contact, both incident edges inside the component
are bridges. Each side after its deletion has one new position in
\(X\), so its old contact count is one modulo three. The counts are
one and four. Let \(P_z\) consist of \(z\) and the whole side with
one contact \(w\). That side alone is a two-position piece. Call
\(z,w\) a group. These groups and their sets \(P_z\) are disjoint.
Indeed in the tree of bridge blocks each bridge separates the
contacts as \(1+5\) or \(2+4\), by degree balance. Direct each edge
towards the larger side. There is a unique sink since each node has
outdegree at most one. The sets \(P_z\) are subtrees on the smaller
sides of edges pointing from \(z\) towards the sink. Strict nesting
would add at least the larger subtree's cut contact to the two
contacts in the smaller one. The remaining central graph is connected
and nonempty since it contains the sink.

Write \(b\) for the bit from \(z\) to this central graph and \(c\)
for the old bit at \(z\). With \(b=0\), choose the bit to the
two-position piece to be \(1-c\), giving sum one at \(z\). This
avoids every possible old forbidden sum and differs from that at
\(w\), so the piece accepts. Call a group free if it has no \(D\),
or if the states at \(z,w\) in that order are \(C,D\). In a free
group one can also take \(b=1\), giving the edge into the piece bit
\(c\). The resulting odd sum \(1+2c\) works in the absence of \(D\).
In the case \(C,D\) it is one and differs from three. Thus a free
group can send either bit to the central graph while keeping the
sum at \(z\) odd.

We choose the orders so that there is a free group and at most two
central contacts have state \(D\), with their deletion preserving
central connectivity. All central contacts are noncut contacts in
the original component. Their separation properties are unchanged
when the groups are removed, since the groups are pendant and their
attachment ends in the center belong to \(X\). Among central contacts
there is at most one separating pair by the argument for pairs
above, which uses the noncut condition only for members of the two
candidate pairs.

* If some group has both its contacts in prescribed pairs, make it
  free by giving \(z,w\) the states \(C,D\). These choices agree even
  if the two form one prescribed pair. There are at most two more
  \(D\)'s and at most one of these has already been fixed. If the two
  would form a separating pair, change the order in one of their
  still free prescribed pairs.
* Otherwise there are at most two prescribed pairs, since every
  group misses at least one paired position. With one group, make
  it free by avoiding a \(D\) in it. This fixes at most one order,
  and the same separating-pair avoidance works. With at least two
  groups and at most one pair there is nothing to arrange. With
  three groups there cannot be two pairs in this case. With exactly
  two groups and two pairs, the four paired positions must be the
  two central contacts and one contact in each group. Choose one \(D\)
  in the center and one in a group. This is possible whether the
  central contacts form one prescribed pair or belong to different
  pairs.

Give each central \(D\) both inner bits zero, realizing sum one.
Prescribe the original color parities in the center and use the
bit from a free group to meet the total congruence, taking the other
group bits zero. Removing the prescribed central contacts leaves
a connected graph with the required congruence. The parity rule
completes the assignment, proving the assertion.

## Corrections within a region

Use the four-position lemma of [Four.md](Four.md) for each
four-contact component with the parameter \(\tau\) obtained there.
Call a six-contact component with a cut contact **free**. In all
other six-contact components make the reductions from the first
six-contact case and take \(\tau\) to be the number of vertices of
color one modulo two after reduction. This value is unchanged by
complementation, since the two class sizes differ by two.

Each component uses its coloring \(q=p\) or \(q=1-p\) as in
[Four.md](Four.md). Initially keep the choice between these two
orientations constant within a region. Once the bits at the separated
labels are specified, define the discrepancy of a nonfree vertex as
\(\tau\) plus the incoming bit sum from those labels plus the number
of incident split labels modulo two. Set the discrepancy of a free
vertex to zero, independently of its incoming bits.

Here are the rules, using the types in the four-position lemma.

* An unmodified split or local label uses the ordinary rule, with
  both attachments at one terminal zero and both at the other one.
  The matching bit is the common color of the terminals according to
  the component orientation. The incoming contribution modulo two
  is one at each end of a split label, zero at a local label.
* Modifying a split label toggles the contribution at its target
  only. Use the T and N rule of [Four.md](Four.md), with T at the
  target and N at the other end. The sole exception below will use
  F instead of N across a change in orientation.
* Modifying a local label gives it the same pattern as a modified
  split label, assigning one attachment of the nonsaturated
  terminal the target bit and the other the nontarget bit. Its
  contribution changes by one, and its two pins are the contacts
  of the saturated terminal. The two choices of this terminal give
  disjoint alternative pairs of pins.
* A separated label between components of equal orientations uses
  the ordinary rule. It contributes zero at both ends. Between
  opposite orientations it uses the changed separated rule of
  [Four.md](Four.md), contributing one at either chosen end and
  zero at the other. All these states are ordinary at both ends.
  A single extra option involving two pins will be given later.

For a tree region it suffices to have discrepancy zero at a vertex
that is a leaf, a singleton or a six-contact vertex. Root the tree
there and direct its edges away from the root. For a region with a
free vertex, one can always use a spanning tree rooted at that
vertex. For a region containing a cycle, take a connected spanning
subgraph with exactly one cycle. A loop or two parallel edges can
serve as this cycle. Direct the cycle consistently and all other
retained edges away from it.

In each case, every vertex of discrepancy one modifies its unique
incoming label with itself as target. All other split and local labels
are left ordinary. At each four-contact vertex there is at most one
outgoing retained edge. Thus the required port types are allowed,
and the N order can be chosen independently of any T order.
A free vertex never has an incoming modification. After normalization
to contact color one, each modified outgoing pair has states
\(D,C\), in either order, and the remaining positions have even
exterior sums. The free-vertex assertion therefore applies.

At a nonfree six-contact vertex there are at most three pins, one
for each modified split label and two for a modified local label.
Normalize to contact color one. The ordinary positions and the
unpinned positions have even forbidden sums. At each pin the state
is \(D\). Prescribe both inner bits zero there to give sum one.
It suffices to avoid pinning both members of the possible separating
pair described above. Indeed, after this avoidance, any separating
triple of pins has a singleton shore in \(X\), whose three zeros
meet its parity requirement. The total congruence suffices for
completion.

The order at an incoming split label can be left unrestricted.
On a modified local label choose the saturated terminal to avoid
at least one member of the forbidden pair if the pair meets that
label. On an outgoing modified split label, if exactly one of the
possible pins belongs to the forbidden pair, avoid it. If both
belong to the pair, they cannot both be pinned anyway. This leaves
the forbidden pair avoided, since an incoming split label can
supply at most one pin. Thus every modified split order can be
chosen by its nontarget component without restricting any other
choice.

## Coordinating the regions

First fix only the contributions modulo two, the orientations and the
targets. All actual bits, orders within ports and internal assignments
are chosen after the last possible reversal. Keeping a contribution
does not require keeping the individual boundary bits.

Take a spanning tree of \(J\), and give its regions alternating
orientations, keeping each orientation constant inside its region.
For each nontree separated label use any permitted ordinary-state
choice for now. A special label outside the tree can be reserved
as described below. Starting at the leaves of the spanning tree
of \(J\), process each nonroot region after its children. Its
parent label joins opposite orientations and can send its unit
contribution to either region. If the current region is a tree
of \(R\) without a free vertex, use this choice to give discrepancy
zero to the component at its end of the parent label. This component
is an allowed root. Indeed a four-contact vertex incident to a
separated label has degree at most one in \(R\). In other regions
choose either way.

If any region has a cycle or a free vertex, make that region the
root of the spanning tree of \(J\). It can absorb all remaining
choices. We are done in this case. Hence assume all regions are
trees with no free vertex.

### Selecting a special separated label

If every region is a single four-contact vertex, all labels are
separated and [Four.md](Four.md) applies. Otherwise one can select
a vertex \(v\) of one of the following types, incident with a
separated label \(e\) which is not a bridge of \(J\).

1. A four-contact leaf of a nontrivial region, with \(e\) its
   unique separated label.
2. A six-contact leaf of a nontrivial region or a six-contact
   singleton. Both contacts of \(e\) there may be pinned together
   without pinning a separating pair, even if an arbitrary single
   pin is also supplied by the possible split edge at \(v\).

To see this, remove the bridges of \(J\) and take a leaf block in
the resulting tree of blocks, or the whole graph if it has no
bridges. At most one incidence in the block is on a bridge of
\(J\). This block contains a region other than a four-contact
singleton. Otherwise all its vertices have degree two in \(J\),
so the number of outgoing edges of the block is even, forcing the
block to be the whole graph, a case excluded above.

If the region is a nontrivial tree choose a leaf of that tree
missing the possible bridge incidence. There are at least two leaves.
For a four-contact leaf use its separated label. For a six-contact
leaf both its separated labels are nonbridges in \(J\). At least one
of them has the property in item 2. To be unsafe, its two contacts
together with one possible split pin must cover the unique forbidden
pair. This cannot happen for both disjoint pairs of separated
contacts, since then the forbidden pair would either have to lie
inside the split pair, which supplies only one pin, or meet both
separated pairs, which cannot be covered simultaneously in the test.
Finally a six-contact singleton has at least two nonbridge incidences,
and at most one pair can be forbidden. This proves the selection.

Choose a spanning tree of \(J\) avoiding \(e\), possible also when
\(e\) is a loop. Give alternating orientations on this tree. Write
\(w\) for the other end of \(e\) at the component level, distinct
from \(v\) even for a loop in \(J\).

### The six-contact option

Normalize so that the two contacts of \(e\) at \(v\) have color one.
In addition to the ordinary-state options, we can give the terminal
at \(v\) three ones. This gives two pins at \(v\), permissible by
the selection above. There is no local label there, and the only
other possible pin is from its sole possible split label.

* If the orientations at \(v,w\) agree, give the other terminal
  bits \(0,1\) on its attachments. The sums are three and two,
  and the bit parities into \(v,w\) are \(0,1\). The ordinary
  option gives \(0,0\). Thus the contribution at \(w\) is free,
  independently of all other choices. Root the tree of \(J\)
  at the region containing \(w\).
* If the orientations differ, give the other terminal two zeros
  on its attachments. Its sum one differs from three and has
  parity opposite to the contacts at \(w\). The contributions
  are \(0,0\). The ordinary-state option targeting \(v\) gives
  \(1,0\). Root the tree of \(J\) at the region containing \(v\).

In either case the contribution to any nonroot region from \(e\)
is fixed. Process the nonroot regions as above. Choose the option
at \(e\) to obtain discrepancy zero at the specified end in the
root region. This end is an allowed root there, so all regions
are settled. The extra pins have no effect on the allowed orders
of the split labels.

### The four-contact option

Root the tree of \(J\) at the region containing \(v\). Give \(e\)
zero contribution at \(w\), hence one at \(v\) exactly if the
orientations differ. Process the other regions as above. If the
root region already has any allowed vertex of discrepancy zero,
finish by the usual rule.

Otherwise start at \(v\) and follow its unique neighbor in \(R\).
Continue past vertices of discrepancy zero as long as encountered.
Every such vertex is an internal four-contact vertex of tree degree
two, hence has a unique next neighbor and no separated label.
The walk reaches a first vertex other than \(v\) of discrepancy
one, since every leaf has discrepancy one.

Complement the component orientations along this initial path from
\(v\) up to but excluding that first new vertex of discrepancy one.
The only two labels across this change are \(e\) and the final
split label of the walk. Give \(e\) zero contribution at \(w\)
again. This toggles its contribution at \(v\), making \(v\) a
root of discrepancy zero. All other discrepancies are unchanged.
Use the tree rule rooted at \(v\). The split label across the
change of orientation is modified since its target has discrepancy
one. It gives F at its nontarget end, whose other port is ordinary.
All other local conditions hold as before. This completes the proof.
