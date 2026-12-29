# Four contacts in two classes and vanishing incidence matrix

Let \(p\) be any cut of a finite connected simple cubic graph \(G\).
Suppose the nonempty set \(M\) of uncut edges is an induced matching.
Delete its endpoints \(D\), called terminals, and write \(H=G-D\).
Assume that \(H\) is nonempty of minimum degree at least two. Each
vertex of degree two in \(H\) is a contact with one edge to a terminal.
Each matching edge, called a label, has four contacts, all of one color.

**Theorem.** Suppose every component of \(H\) has exactly four contacts
and meets every label in an even number of contacts. Then the edges of
\(G\) admit bits such that adjacent sums of incident bits differ.
There is no condition on bridges in the components, maximality of the cut,
the number of components, or their orders.

The proof uses the two- and three-position substitution proposition in
[Substitution.md](Substitution.md). A position
is an exterior incidence of a bipartite piece cubic counting positions.
Its state is the pair consisting of the bit at that incidence and the
sum at the exterior neighbor. A list is accepted if the interior can
be filled with adjacent sums different and all exterior comparisons
satisfied. A two-position piece accepts any two distinct states. A
three-position piece can replace a vertex while retaining all exterior
bits and comparisons. These operations work also at boundary positions.

## The cycle and the local states

In a bipartite piece the difference of its position counts in the two
classes is three times the difference of their sizes. Thus each component
has two contacts in each class and classes of equal size. By even
incidence the two contacts in each class carry the same label. Each
label therefore joins two different components, using two contacts
in each. The resulting multigraph is connected and 2-regular, hence
a cycle, possibly two parallel edges. Label colors alternate, so its
length is even. Call a label **split** if each of its terminals has
one contact on either side of this link. Otherwise call it **separated**.

On each component we may use either of its two bipartite colorings
\(q\), independently for now. Call the two positions of one class a
port. For a port of color zero use these states.

| Type | States at the two positions |
|---|---|
| Ordinary | Arbitrary bits with odd exterior sums consistent with the bits |
| T | \((0,0),(0,1)\) |
| N | \((0,0),(1,1)\) |
| F | \((0,2),(1,3)\) |

For a port of color one complement these definitions by
\((b,s)\mapsto(1-b,3-s)\). A nonordinary type allows a choice of
order. Only T has two equal bits among the nonordinary types.

**Four-position lemma.** Each component has a number
\(\tau\in\{0,1\}\), independent of the choice of \(q\), with this
property. Suppose the sum of the four position bits is \(\tau\)
modulo two, and suppose the two ports are ordinary, or just one
is nonordinary, or they have types T and N. The ordinary states
can be prescribed arbitrarily subject to these hypotheses. Both
orders at T and F are allowed. If N occurs, at least one order
at N works independently of the order at T.

## Using the lemma

In the original coloring an ordinary label of terminal color \(c\)
gets bit \(c\) on the matching edge. Give both attachments at one
terminal zero and both at the other one. The terminal sums are
\(c,c+2\). This supplies ordinary ports on both sides. A split label
contributes one at each end to the component bit sum modulo two,
a separated label zero. The initial discrepancy of a component is
its \(\tau\) plus the number of its incident split labels modulo two.
Changing the coloring of a component does not change this formula.

We specify certain labels to change, each with a designated target
component. Such a label changes the incoming parity at its target
only. Write the orientation bit of a component as zero if \(q=p\)
there and one if \(q=1-p\).

* An unchanged label requires equal orientation bits at its two
  ends. Use the ordinary rule with the corresponding terminal color.
* A changed separated label requires opposite orientations. If the
  target port has color zero under \(q\), give its terminal the two
  bits \(0,1\), the other terminal \(0,0\), and the label bit zero.
  The sums are one and zero. Both ports are ordinary. If the target
  port has color one, complement all five bits.
* At a changed split label with target port of color zero, give one
  terminal three zeros. Give the other terminal zero to the target
  and one to the other component. The sums are zero and one.
  The target port has type T. The other port has type N for equal
  orientations, F for opposite orientations. For target color one
  complement this pattern. Interchanging the two terminals realizes
  either order at the nontarget port.

All terminal comparisons on the matching edges have been checked.
If all labels are separated, alternate orientations around the cycle.
Extending each component coloring to the terminal with two attachments
there gives a bipartition of \(G\). A connected cubic bipartite graph
admits a weighting by the filling lemma with no positions in
[Substitution.md](Substitution.md).

If all labels are split, direct the cycle consistently. Every component
of discrepancy one changes its preceding label with itself as target.
Use equal orientations everywhere. There is at most one T and at most
one N at each component.

In the remaining case, delete the separated labels from the cycle,
giving paths, possibly single vertices. Choose a direction around
the original cycle. On each path, change its entering separated label
with the first vertex as target exactly if this vertex has discrepancy
one. For every later vertex of discrepancy one change its preceding
split label with that vertex as target. All congruences now hold, with
at most one T and at most one N at a component if split labels keep
equal orientations.

If the number of changed separated labels is even, these orientation
requirements are consistent. If it is odd and some split label was
changed, choose the first changed split label on one such path and
require opposite orientations there as well. Its nontarget vertex
has no T, so this uses F only with an ordinary port. If no split
label was changed, choose a path with at least two vertices, reverse
the decision at its entering separated label and change its first
split label with its first vertex as target. This restores all
congruences and leaves an even number of orientation reversals,
with T at the first vertex and N at the next.

Thus the orientations exist in every case. On a changed split label
choose the order allowed by its nontarget component. The local lemma
allows these decisions simultaneously since the corresponding T
orders are unrestricted. Filling each component independently proves
the theorem once the lemma is established.

## Proof of the four-position lemma in the bridgeless case

Recall that on any connected remainder with prescribed entering bits
one can realize prescribed sum parities if and only if their sum
matches the entering bit sum modulo two. Give nontree edges zero and
work up a spanning tree. Deleting vertices whose parities have already
been realized preserves the total congruence.

Write \(X,Y\) for the classes of colors zero and one. When using the
parities \(q\), ordinary positions require no further attention.
At a port of type T or N in \(X\), the contact with state \((0,0)\)
must have both inner bits one, giving sum two. At F the contact
with state \((0,2)\) must have both inner bits zero, giving sum zero.
At the other contact the exterior sum is odd. Complement these rules
on \(Y\). Call the contact with forced inner bits a pin.

First reduce contact-free connected induced sets with two edges out.
Choose one maximal by inclusion and replace it by an edge between
the two exterior ends. These ends have opposite colors by degree
balance. If adjacent, adjoining both to the set gives a larger such
set if neither is a contact. If just one is a contact it gives a
bridge, and if both are contacts it gives a whole component containing
only two contacts. All are impossible. This reduction preserves
simplicity, colors, distinct contacts, connectivity and bridgelessness.
For the last assertion one can contract the connected set and
suppress the resulting vertex of degree two. All assignments lift by
two-position substitution. Repeat until no such set exists.

If the four contacts contain a path on three vertices, shrink the
rest to a single vertex by three-position substitution. Indeed the
rest has the fourth position and two new positions, all in the same
class, so it is connected by degree balance. This gives a four-cycle.
In all other cases the edges among the contacts form a matching.

On the reduced component, including the possible four-cycle, take
\(\tau=n\bmod 2\) for the common class size \(n\). This value is
unchanged by interchanging colors. With zero or one pin the parity
assignment just described works, since removing one degree-two vertex
from a bridgeless component preserves connectivity. With T and N
the entering bit sum is odd, so \(n\) is odd and the four-cycle
is excluded.

Nonadjacent pins of opposite colors can both be deleted without
disconnecting the component. Otherwise there are two shores, each
meeting both pins once, because restoring either pin alone restores
connectivity. Each shore gets two new positions of opposite colors.
The two remaining original positions must be on the same shore by
degree balance. The other shore is a contact-free set with two edges
out, contrary to reduction. Thus any two nonadjacent pins work. If
there is at most one contact edge we can choose the N pin to avoid
that edge for both choices of the T pin.

It remains to treat the case of two disjoint contact edges with
adjacent pins. By complementation and interchanging class names we
may put T in \(X\) and N in \(Y\). Write the edges as \(xy,x'y'\)
with \(x,x'\in X\) and \(y,y'\in Y\), and \(x,y\) the two pins.
The states at \(x,y,x',y'\) are respectively
\[
                     (0,0),\ (1,3),\ (0,1),\ (0,2).
\]
Denote their other internal neighbors respectively by \(u,v,f,g\).
All four are noncontacts and \(f\in Y,g\in X\). We allow \(u=f\)
or \(v=g\).

Choose a bit \(r\) below. On \(xy,xu,yv\) put \(1-r,r,r\).
On \(x'y',x'f,y'g\) put \(0,0,1\). At \(f,g\) give every remaining
incidence bit one. If \(u=f\) or \(v=g\), require \(r=1\).
The six sums at \(x,y,x',y',f,g\) are
\[
                         1,\ 2,\ 0,\ 1,\ 2,\ 3 .
\]
They satisfy all prescribed comparisons, including a possible
edge \(fg\). On the remaining vertices prescribe **odd** sums in
\(X\) and **even** sums in \(Y\). These give the correct comparisons
against \(x,y,f,g\). The remaining total is even since \(n-3\)
vertices in \(X\) remain. The entering bit sum is even as well.
It starts with two copies of \(r\) and four ones, with both copies
of each edge shared inside this list omitted.

There are at most six entering edges. Every remaining component
has at least three edges out by bridgelessness and the first reduction.
If there are two components, all six edges occur and each component
receives three edges in one class by degree balance. Three of the
six incidences are in each class and one in each class carries \(r\).
Thus \(r\) is free and toggles both congruences, so both can be met.
If there is just one component or none, take \(r=1\). The parity
completion finishes this case.

## Components with bridges

A bridge separates the four positions into \(1+3\) or \(2+2\),
as a shore without a position would violate degree balance. In
the latter case the two positions in each shore have the same
color, also the color at the end of the bridge in that shore.

If no \(2+2\) bridge exists, contract each bridgeless block to a node
and direct the tree edges toward the side with three positions.
Each node has outdegree at most one, so there is a unique sink.
Each branch at the sink has one original position and one joining
position. It can be reduced to one position on the central block
of the same color as the original position, by two-position
substitution. The sink cannot be a singleton because it would then
have four incidences. Hence its block is nontrivial and bridgeless
with four distinct contacts. The preceding proof applies.

Now suppose there is a \(2+2\) bridge. All these bridges lie in
order on the path between any fixed \(X\) contact and any fixed
\(Y\) contact in the bridge tree. Retain the \(X\) shore of the
first and the \(Y\) shore of the last, and join them by a single
bridge. If the first and last are different, the intervening graph
is a connected contact-free two-position piece, so assignments lift
by substitution. Each retained shore has two old positions and a
bridge position all of one color \(a\).

If an old contact \(z\) in a retained shore is a cut vertex of the
whole component, its two internal edges are bridges. On deleting
\(z\), one side has just one old position and the other two.
The side with one has the other position of color \(a\), since
the bridge enters that side in class \(1-a\). Thus \(z\) is the
endpoint of the outermost \(2+2\) bridge for its pair, namely the
retained bridge. In particular at most one old contact per shore
is a cut vertex. The shore then consists of \(z\) with its old
position and its bridge position, joined to a two-position piece
carrying the other old position.

For each shore define a bit \(t\). If neither old contact is a
cut vertex take \(t\) to be the sum of \(q\) on the shore modulo
two. Otherwise take \(t=1-a\). Let \(\tau\) be the sum of the
two shore bits modulo two. Switching the coloring flips each
shore bit because every three-position piece has odd order.
Thus \(\tau\) is well defined.

Prescribe the bridge bit as \(t\) plus the two old bits on its
shore modulo two. The two prescriptions agree by the hypothesis
on the four entering bits. We will give the bridge ends their
respective color parities. In a shore with no cut contact, the
ordinary parity completion works with any required single pin.
Indeed deleting that pin leaves the shore connected, and the
total congruence holds by construction.

Consider a shore with cut contact \(z\), and complement bits and
colors for this local verification if necessary so \(a=0\).
Complementation flips the prescribed bridge bit as well. Here
\(t=1\). Write \(b\) for the bridge bit, \(c\) for the bit at
the old position on \(z\), and give the edge into the two-position
piece bit \(j=b+c\pmod2\). The sum \(d=b+c+j\) at \(z\) is even.
The two-position piece has state \((j,d)\) facing \(z\), and the
other old state of this port at its far position.

* At an ordinary port the two old forbidden sums are odd. This
  gives the comparison at \(z\) and distinct states at the piece.
* At T the bridge bit is one, \(c=0,j=1,d=2\). Either order works
  since both old bits are zero and their forbidden sums are zero
  and one.
* At N the bridge bit is zero. Choose \((1,1)\) at \(z\). Then
  \(j=1,d=2\), and the far state is \((0,0)\).
* At F the bridge bit is zero. With \((0,2)\) at \(z\) we have
  \(j=d=0\) and far state \((1,3)\). With \((1,3)\) at \(z\)
  we have \(j=1,d=2\) and far state \((0,2)\).

Every required pair of states is distinct, so two-position
substitution applies. The N choice does not depend on any T
choice in the other shore. The bridge joins opposite parities.
This proves the lemma and completes the proof.
