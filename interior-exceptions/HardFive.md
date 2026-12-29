# Ordinary labels can fail for five-contact components

The examples concern binary edge weightings of simple cubic graphs
with distinct incident sums at adjacent vertices. For a cut \(p\),
let \(M\) be its uncut edges, \(D\) their endpoints (terminals),
and \(H=G-D\). At an **ordinary** label \(uv\in M\) of color \(c\),
give \(uv\) bit \(c\), and give the two other incidences of one
terminal zeros and the two of the other terminal ones. Both
terminal sums have parity \(c\). Conversely if both sums have
parity \(c\) and differ, they are \(c,c+2\), forcing this rule.

**Proposition.** There is a connected bridgeless cubic graph of
order 108 and girth six, of bipartite index ten, with a maximum
cut for which \(M\) is an induced matching and \(\delta(H)=2\).
All eight components of \(H\) have exactly five contacts. Every
assignment using only ordinary labels fails, even with no parity
condition anywhere in \(H\). There is a valid weighting preserving
all prescribed parities in \(H\) and changing only four terminals.

There is also a connected bridgeless cubic graph of order 166
and girth six with no proper three-edge-coloring, of bipartite
index thirteen. In this graph the same failure of ordinary labels
holds for **every maximum cut with an induced uncut matching**.
There are five such cuts up to complementation. All five have
\(\delta(H)=2\), and all five admit valid weightings preserving
all parities in \(H\) and changing only four terminals. This second
graph has a two-edge cut. Its remainder components need not all
have five contacts.

The proof includes small exhaustive checks made by
[HardFive.py](HardFive.py) and explicit edge lists with weights.

## A block with five positions

Use vertices \(0,\ldots,10\), color zero on \(0,\ldots,4\) and
one on \(5,\ldots,10\). The neighborhoods of vertices 5 through 10
are respectively
\[
 \{1,3\},\quad\{1,4\},\quad\{2,3\},\quad\{2,4\},\quad
 \{0,1,2\},\quad\{0,3,4\}.
\]
The positions are at \(0,5,6,7,8\) in that order. An ordinary
label with incoming bit \(b\) forbids \(1+2b\) at position 0,
and \(2b\) at the other positions, because its terminal is
in the class opposite the contact.

Call a position favorable when its incoming bit is the color of
its terminal. For position 0 this means one, for the remaining
four it means zero. All four lists with **unfavorable** position
0 and exactly one favorable position among the other four are
impossible. Every other list is possible. The function
`local` checks this by considering all 32 lists of five bits.
For each list it adds in each of the \(2^{14}\) internal bit
vectors, compares the five sums against the forbidden sums,
then compares the ends of every internal edge. No condition on
the parities of internal sums is imposed.

## The four-row obstruction

Each row represents one block. A letter means that the corresponding
position is favorable exactly when its Boolean variable is true.
An overbar reverses that convention. For each variable add a
matching edge with terminals of the appropriate common color.
Attach the two positive occurrences to its first terminal and
the two negative occurrences to its second. The first terminal
gets both attachments of its own color exactly when the variable
is true. The two occurrences in the column headed \(5,8\) occupy
positions \(5,8\), and those in the last column occupy \(6,7\).

| Row | 0 | 5, 8 | 6, 7 |
|---|---|---|---|
| 1 | \(x\) | \(y,y\) | \(a_1,\bar a_1\) |
| 2 | \(x\) | \(\bar y,\bar y\) | \(a_2,\bar a_2\) |
| 3 | \(\bar x\) | \(z,z\) | \(a_3,\bar a_3\) |
| 4 | \(\bar x\) | \(\bar z,\bar z\) | \(a_4,\bar a_4\) |

Exactly one of the last two positions is favorable. The block
test therefore requires
\[
 (x\lor y)\land (x\lor\bar y)\land
 (\bar x\lor z)\land(\bar x\lor\bar z).
\]
The first two clauses force \(x\) and the other two force its
negation. This obstruction is independent of all the \(a_i\).

For a preliminary graph identify \(a_1=a_3\) and \(a_2=a_4\),
so every variable occurs twice with each sign. This gives
[54 vertices](Five54.txt) and five uncut edges. The displayed
cut is not maximum, since the index is four. There is a valid
weighting for the displayed cut changing only terminals 46 and
50, with all other prescribed parities retained.

## The eight-row graph

Instead keep the four \(a_i\) distinct and append these rows.

| Row | 0 | 5, 8 | 6, 7 |
|---|---|---|---|
| 5 | \(t\) | \(a_1,\bar a_1\) | \(b,\bar b\) |
| 6 | \(\bar t\) | \(a_2,\bar a_2\) | \(b,\bar b\) |
| 7 | \(t\) | \(a_3,\bar a_3\) | \(d,\bar d\) |
| 8 | \(\bar t\) | \(a_4,\bar a_4\) | \(d,\bar d\) |

Every variable occurs twice with each sign. The eight blocks,
followed by the labels in order \(x,y,z,a_1,a_2,a_3,a_4,b,d,t\),
give [108 vertices](Five108.txt), numbered from zero. The displayed
cut has ten uncut edges. The matrix of contacts modulo two has rank
two. Its only nonzero columns are the two disjoint columns of \(x,t\).

### Maximum cuts

In a new cut let a vertex be switched if its side has changed.
For fixed switches at the terminals of a block's five attachments,
one of the two constant switch choices inside the block loses at
most two crossing edges there. Every nonconstant choice loses at
least two internally. Equality at two internal losses isolates a
single contact, as checked by `boundary_cuts` over \(2^{10}-1\)
nonconstant partitions up to complementation. In that case if
no attachment is lost, changing this contact back to match the
other block switches costs only one attachment. Thus in any
maximum cut all blocks have constant switch indicators.

For fixed block switches, write \(h,k\) for the numbers of switched
contacts at the two terminals of a label. The least change in
its number of uncut edges, counting its attachments, is
\[
 \Delta(h,k)=\min_{i,j\in\{0,1\}}
 \bigl(h+(2-2h)i+k+(2-2k)j-[i\ne j]\bigr).
\]
This is \(+1\) at \((1,1)\), \(-1\) at \((2,0),(0,2)\), and zero
elsewhere. At \((1,1)\) an optimal label has the two terminals
on opposite sides, each incident with one uncut attachment. Their
adjacency rules out an induced uncut matching.

Let \(s=(s_1,\ldots,s_4)\) be the switches of the first four
blocks and \(u=(u_1,\ldots,u_4)\) those of the last four. The
total change at \(x,y,z\) is zero if \(s\) is constant, and
\(-1\) otherwise. Indeed a singleton switch or its complement
loses one unit at \(y\) or \(z\). With two switches in one of
the pairs \(12,34\), the change is \(-1\) at \(x\). With one
switch per pair it is \(+1\) at \(x\) and \(-1\) at each of
\(y,z\).

The total change at \(b,d,t\) vanishes for constant \(u\),
and is at least one otherwise. For a singleton or its complement
one of \(b,d\) contributes one. For a two-set \(12\) or \(34\)
the contribution at \(t\) is one. The other two-sets get two
from \(b,d\) together and at least minus one from \(t\).
Finally the \(a_i\) contribute \(\sum_i[s_i\ne u_i]\).
These bounds give a nonnegative total, proving the index.
For an induced uncut matching at optimum every contribution
must vanish, since \(+1\) is excluded. Consequently \(s,u\)
are constant and equal. At every label the unique optimal
terminal switches then agree with this constant. This proves
uniqueness up to complementation under the induced condition.

The routine `cut_minima` also tries all uniform block switches
up to complementation and all locally optimal terminal switches
on minimizing rows. For the orders 54 and 108 respectively the
numbers of maximum cuts are two and 27, the numbers having an
induced uncut matching zero and one.

## A two-edge joining with an expanded Petersen graph

Write the Petersen graph on the two-subsets of
\(\{0,1,2,3,4\}\), with adjacency given by disjointness. Use the
six pairs not containing 4 in lexicographic order of their complements
in \(\{0,1,2,3\}\), then the four
pairs \(\{i,4\}\) in increasing \(i\). Replace each of the last
four vertices by a copy of the Heawood graph minus a line.
In local coordinates a copy has points \(P_0,\ldots,P_6\) and
lines \(L_1,\ldots,L_6\), with
\[
                   N(L_i)=\{P_i,P_{i+1},P_{i+3}\}
                   \quad\text{modulo seven}.
\]
Attach the three former neighbors in increasing order to
\(P_0,P_1,P_3\). The resulting graph \(Q\) has 58 vertices,
the original six followed by the four copies in order, points
before lines in each copy. Number from zero. Let \(f=P_2L_1\)
in the first copy, thus \(f=\{8,13\}\) in these indices.

In the 108-vertex graph delete \(e=\{45,53\}\), the edge \(\{1,9\}\)
inside row 5. In \(Q\) delete \(f\). Add 108 to the indices in
\(Q\) and join \(45\) to \(116\) and \(53\) to \(121\).
This gives the [166-vertex graph](Five166.txt).

### All induced maximum cuts

Deleting \(e\) does not decrease the lower bound ten on the
uncut edge count. In the opened block a nonconstant switch still
costs at least two internally by `boundary_cuts`. A constant
choice costs at most two counting the five attachments, so we may
optimize using only constant choices, and the same lower bound holds.

In \(Q-f\) each expansion, including the opened one, is connected
and bridgeless. The routine `all_five` checks the latter by
enumerating all \(2^{12}-1\) nonconstant partitions of that copy
up to complementation. Relative to its bipartition any nonconstant
switch therefore costs at least two internal edges. One of the
two bipartitions loses at most one of its three external edges.
It follows that each copy is properly bipartitioned in every
maximum cut. Contracting the copies with each new vertex taking
the color of its three ports reduces the problem exactly to the
Petersen graph. Its index three is checked over the \(2^{10}\)
vertex colorings in `petersen`. In particular the ends of \(f\)
are opposite in every optimum of \(Q-f\).

Together the lower bound is thirteen. It is attained by the
displayed cut on the 108-vertex part, putting the six surviving
Petersen vertices on side zero and all the points of the copies
on side one. Both joining edges cross. Equality always requires
both joining edges to cross and both parts to be optimal. Hence
the ends of \(e\) are opposite and restoring both \(e,f\) gives
maximum cuts in both closed parts. In the closed 108-vertex part
the ends of \(e\) are noncontacts in a block with constant switches.
Thus restoration cannot introduce any new adjacency between
terminals there. If the uncut matching of the joined graph is
induced, this part must have the displayed cut or its complement.
In particular the first four rows are intact, proving the ordinary
obstruction for every such maximum cut.

Fixing the displayed coloring on the 108-vertex part forces the
first copy's points to have color one. Exactly five Petersen
maximum cuts have this sign. For each of these five, the checker
expands the coloring and directly verifies the induced matching
and minimum degree condition on the joined graph, also after
complementation.

### Why the graph is a snark

All three example graphs are verified to be simple cubic, connected
after deletion of every edge and of girth six by direct searches
in `inspect`. The graphs of orders 54 and 108 have Tait colorings.
The program outputs their color lists in edge order and checks each
vertex. The order-166 graph has none.

Indeed in a proper three-edge-coloring of a cubic graph, every
color appears on a vertex-set boundary as many times modulo two
as the number of vertices in the set. Each color gives one
incidence per vertex and internal edges count twice. The two edges
at the boundary of \(Q-f\) would therefore receive the same color,
and restoring \(f\) would give a proper three-edge-coloring of
\(Q\). Each 13-vertex copy would have three distinct colors at
its three attachments. Contracting them would give a proper
three-edge-coloring of the Petersen graph. The elementary search
`tait` checks its impossibility by fixing the three colors at
vertex zero, propagating the colors of singleton domains and
branching on every possible color at an undecided edge.

## Witnesses and reproduction

Run `python -B HardFive.py` with assertions enabled. The three
files of orders [54](Five54.txt), [108](Five108.txt) and
[166](Five166.txt) give all vertex sides, followed by the
lexicographically sorted edge list with a bit on every edge.
The function `check` sums those bits directly, verifies every
inequality and checks that no nonterminal parity changes.
The changed vertices in each of the latter two displayed
examples are \(91,94,96,98\). The first four-row obstruction
therefore disappears when corrected terminal assignments are
allowed.

For the five induced maximum cuts of the joined graph, the file
[FiveAll.txt](FiveAll.txt) gives the ten Petersen sides in the
order above and one bit per edge in [Five166.txt](Five166.txt)
order. The 108 original sides are unchanged. At a replaced
Petersen vertex the points have its side, the lines the opposite
side. Each weighting has the same four changed vertices. The
other orientation of each cut is covered by complementing all
bits, since every degree is three.

The witnesses can also be generated directly. For fixed vertex
parities impose the parity equations over the binary field. At
an edge with both ends of parity \(c\), insist that its bit be
\(c\) and that one other incidence at each end have opposite
bits to each other. By parity, the two other bits at each end
then agree internally. This gives the required different sums
\(c,c+2\), and the conditions are necessary as well. Thus binary
elimination suffices. For the first two examples `witness` tries
subsets of labels on which one terminal changes parity, and both
choices of that terminal. For the five Petersen cuts `all_five`
keeps every parity in \(Q\). To match the bits at \(e,f\) one
can toggle the six-cycle
\[
            45,\ 50,\ 48,\ 52,\ 46,\ 53,\ 45
\]
in the 108-vertex part if needed. The two joining edges get that
common bit. The checker verifies the final integer comparisons
for every constructed list. The separate option `--write`
regenerates the four certificate files.
