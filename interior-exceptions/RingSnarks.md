# Snarks with all remainder components of the exceptional eleven-vertex type

**Proposition.** For every integer \(h\ge0\) there is a connected
bridgeless simple cubic graph \(G_h\) of girth six, with no proper
three-edge-coloring, having
\[
       |V(G_h)|=162+54h,\qquad b(G_h)=15+5h.
\]
Here \(b\) is the minimum number of uncut edges. In a specified
maximum cut the uncut edges form an induced matching \(M\).
After deleting its endpoints the \(12+4h\) components are all copies
of the eleven-vertex graph \(C_{11}^{*}\) defined below. The graph
admits a binary edge weighting that gives unequal incident sums at
adjacent vertices.

We use the convention that a snark is a connected bridgeless cubic
graph with no proper three-edge-coloring. These examples have
cyclic three-edge cuts.

## The construction

A row is the graph \(C_{11}^{*}\), with vertices \(0,\dots,10\)
and bipartition \(\{0,\dots,4\},\{5,\dots,10\}\). In increasing
order the vertices of the second part have neighborhoods
\[
  \{1,3\},\quad\{1,4\},\quad\{2,3\},\quad\{2,4\},\quad
  \{0,1,2\},\quad\{0,3,4\}.
\]
Write \(x=0\). The five contacts are \(x,5,6,7,8\).
A label on two ordered pairs \(A,B\) of contacts adds two adjacent
terminals and joins the first to both contacts of \(A\) and the
second to both contacts of \(B\). The edge between the terminals is
called the middle edge.

Construct four pieces, indexed by \(0,1,2,3\), using respectively
\(3+4h,3,3,3\) rows. In each piece number the rows cyclically
beginning with zero. At each consecutive pair \(i,j\), including
wraparound, add a label
\[
 A=((i,5),(j,6)),\qquad B=((i,8),(j,7)).
\]
Here \((i,v)\) means vertex \(v\) in row \(i\) of this piece.
In piece zero group the rows after the first three into consecutive
groups of four. In each group \(a,b,c,d\) in order add a label
with \(A=(x_a,x_c)\) and \(B=(x_b,x_d)\).
Each piece now has three unused contacts, the \(x\)'s in its
first three rows.

For each of the partitions
\[
                 01\mid23,\qquad 02\mid13,\qquad 03\mid12
\]
in this order, add one label on the corresponding pairs of pieces.
Use the first unused contact of each piece for the first partition,
the second for the second and the third for the third.
All contacts are now used exactly once.

Give each row its displayed bipartition with \(x\) on side zero.
Put the two terminals of a label meeting contacts \(5,6,7,8\)
on side zero, and those of a label meeting \(x\)'s on side one.
Only the middle edges are uncut. There are \(12+4h\) labels of
the first kind and \(h+3\) of the second. This proves the order
formula and the assertions about the matching and the remainder.

## Connectivity and girth

The graph is simple and cubic by construction. The row is connected
and bridgeless. For instance the two six-cycles
\(1,5,3,7,2,9,1\) and \(1,6,4,8,2,9,1\) together with their
counterparts exchanging the two pairs \(\{1,2\},\{3,4\}\)
cover all edges except \(0\!-\!9,0\!-\!10\). Those two lie on
\(0,9,1,5,3,10,0\). A row has no four-cycle, as its six listed
neighborhoods intersect pairwise in at most one vertex.

Each middle edge between consecutive rows lies on a cycle through
either row, and these cycles cover the attachments as well. This
gives a connected bridgeless ring. Adding a label with both pairs
in the same ring preserves the property, since every edge of the
label lies on a path between two distinct old vertices whose internal
vertices are new. Contracting the four pieces gives a graph \(P\)
with four independent vertices \(0,1,2,3\), six vertices \(T_{ij}\)
adjacent to \(i,j\), and edges between terminals for complementary
pairs. This is the Petersen graph, obtained in the disjoint-pair
model on \(\{0,1,2,3,4\}\) by representing \(i\) by \(\{i,4\}\)
and \(T_{ij}\) by the complement of \(\{i,j\}\) in \(\{0,1,2,3\}\).
All edges of \(P\) are covered by the cycles
\[
             i,T_{ij},T_{k\ell},k,T_{ik},i
\]
over the permutations \(i,j,k,\ell\) of \(0,1,2,3\).
These cycles lift to cycles by connectivity of the pieces.

The contacts in a row are independent. A cycle with two or more
visits to rows, counting maximal segments in a row, therefore has
length at least eight. A cycle with a single such segment and some
terminal must pass through one middle edge, since no terminal has
two contacts in the same row. Its two contacts in the row must be
\(5,8\) or \(6,7\), which have distance at least four. Such a cycle
has length at least seven. The row cycles give girth six.

## No proper three-edge-coloring

Each piece has odd order, namely \(39+54h\) for the first and
\(39\) for the other three. In a proper three-edge-coloring of a
cubic graph each color occurs an odd number of times on the boundary
of every odd vertex set. This follows by counting incidences of
that color inside the set. Each piece would therefore have three
distinct boundary colors. Contracting the pieces would give a proper
three-edge-coloring of \(P\).

For completeness, each color in \(P\) would be used on four
attachments, one at each independent vertex, leaving two incidences
at the six terminals. Thus the middle edges of the three partitions
would receive distinct colors. Name the colors in the order of
these partitions. At each independent vertex the three attachments
in partition order form a derangement of the three colors. There
are only two such derangements. Any two independent vertices share
one terminal and hence must have distinct derangements, an
impossibility.

## Optimality of the specified cut

Measure changes relative to that cut by switching vertices. With
the switches of all terminals fixed, one of the two constant switch
choices on a row loses at most two of the five attachments. Any
nonconstant switch loses at least two internal edges by
bridgelessness. Thus the minimum can be attained with constant
switches in each row.

For a label let \(a,b\) be the numbers of switched contacts in its
two pairs. Minimizing the number of uncut edges of the label,
including its attachments, gives
\[
 \min_{i,j\in\{0,1\}}
 \big(a+(2-2a)i+b+(2-2b)j+[i=j]\big)=1+\Delta(a,b),
\]
where \(\Delta=1\) when \(a=b=1\), \(\Delta=-1\) when
\(\{a,b\}=\{0,2\}\), and \(\Delta=0\) otherwise.
The variables \(i,j\) denote switches of the two terminals.

In a piece let \(d\) count changes between consecutive row switches
around the ring. Its consecutive labels contribute a total change
of \(d\). A four-row label can contribute minus one only if the
four switches alternate. This uses three distinct changes within
that group. The groups use disjoint changes. Thus for nonconstant
row switches in a piece the internal cost increases by at least
\(d-\lfloor d/3\rfloor\ge2\). Replacing all row switches there by
the majority of the first three changes at most one exterior
attachment and costs at most one outside. We may therefore minimize
with a constant switch on each whole set of rows in a piece.

All internal labels now cost one apiece. On the last three labels
the remaining problem is the minimum number of uncut edges of \(P\).
If none or one of the four pieces switches, each partition costs
one. If two switch, one partition costs zero and each other
partition costs two. Complementation covers the remaining cases.
Thus the minimum is three, proving the claimed index.

## An explicit weighting

For a label whose terminals have side \(c\), give the middle edge
bit \(c\). In the indicated order give the two attachments of
\(A\) bits \(c,1-c\), and those of \(B\) bits \(1-c,1-c\).
The terminal sums are \(1+c,2-c\) and differ.

Use state numbers \(0,\ldots,5\) for the ordered pairs
(exterior bit, adjacent terminal sum)
\[
       (0,0),(0,1),(0,2),(1,1),(1,2),(1,3)
\]
respectively. Contacts \(5,6,7,8\) have states \(1,3,4,4\) in
every row. The state at \(x\) is \(1,2\) or \(4\). The following
internal bit words are in increasing lexicographic edge order
with the smaller endpoint first. The last column gives all row
sums including attachments, in vertex order.

| State at \(x\) | Internal edge bits | Sums |
|---|---|---|
| \(1,2\) | `00011110011110` | `02222033311` |
| \(4\) | `00010110010110` | `11212033300` |

In both lines the row sums differ on every internal edge and
differ from the adjacent terminal sums at the contacts. This
also supplies a direct construction for every \(h\).

## Reproduction

[Ring162.txt](Ring162.txt) gives the side string and all 243 edge
bits for \(h=0\). Vertices are numbered from zero with the rows
first in piece order, followed by the consecutive labels in piece
and row order, then the four-row labels, then the last three labels.

Run [RingSnarks.py](RingSnarks.py) with Python 3 and assertions
enabled. The default run reconstructs and checks this file,
including all adjacent sums, cubicity, the induced matching,
the components left after deletion, girth and connectivity after
every edge deletion. It separately verifies the row cut bound,
the nine entries of the label formula, and both Petersen claims.
The option `--extra h` checks any chosen nonnegative parameter.
The option `--write` saves the corresponding edge list.
