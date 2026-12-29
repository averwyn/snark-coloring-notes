# A sufficient criterion for assemblies of Petersen fragments

All graphs below are finite. A weighting assigns a bit to each edge and
requires unequal incident sums at the two ends of every edge. On a cubic
graph this is equivalent to a locally irregular edge coloring with two
available colors, since the degrees of the complementary color are three
minus the sums.

## Fragments and statement

Number the two-element subsets of $\{0,1,2,3,4\}$ from 0 through 9 in
lexicographic order. Use disjointness as adjacency, giving the Petersen
graph. Take any number of copies of the following three fragments.
The ordering of the four degree-two vertices (ports) is part of the notation.

| Fragment | Deletion | Ports |
|---|---|---|
| A | vertices 0 and 7 | 8, 9, 3, 6 |
| B | edges 07 and 15 | 0, 7, 1, 5 |
| C | edges 07 and 16 | 0, 7, 1, 6 |

Join all ports by a perfect matching of new edges between distinct
fragments. In A and B, pair the first two ports and pair the last two.
In C, pair 7 with 6 (the near pair) and 0 with 1 (the far pair).
The near port corresponding to a far port is its former neighbor on the
deleted edge. Call all pairs except the far ones ordinary.

The local pairs and new edges form alternating circuits. Make a directed
multigraph on these circuits by drawing one arc per C, from the circuit of
its far pair to that of its near pair.

**Proposition.** Suppose every circuit having an ordinary pair and an odd
number of far pairs admits a directed path to a circuit having an even
number of far pairs. Then the assembly has a weighting, with all new
edges of weight zero. In particular **all** assemblies of A and B work.
There is no restriction on the number of fragments or the lengths of the
alternating circuits.

## Proof

The following are all terminal-sum strings when the joining bits are zero
and the internal comparisons hold. Only inclusion of the strings used below
is needed. A direct check enumerates $2^{10}$ bit strings for A and
$2^{13}$ each for B and C, adding each bit to the sums of its endpoints.
The attached program enumerates these without any graph library.

| Fragment | Strings |
|---|---|
| A | 0112 0121 1012 1021 1201 1210 2101 2110 |
| B | 0101 0110 0202 0220 1001 1010 1111 1212 1221 2002 2020 2112 2121 |
| C | 0102 0110 0120 0201 1001 1021 2001 2110 |

Initially give every ordinary pair the two labels 0 and 1 in either
order, to be chosen below. Give each far port the complement of the label of
its corresponding near port. In particular every far pair is also
alternating. The table allows the following independent finishing operations.

* In A, replace one of the two zeros by 2, choosing either zero.
* In B, keep the labels.
* In C, optionally replace either single far label by 2.

Choose traversal directions of the circuits. For a circuit with an ordinary
pair, start at an ordinary pair and maintain a phase bit $t$. Give each
ordinary pair the labels $t,1-t$ in traversal order, leaving $t$ unchanged.
At each far pair flip $t$, except for at most one specified witness pair
where the flip is skipped. These updates assign labels only to the ordinary
pairs. Far labels always follow from their corresponding near pairs.

For a circuit with an even number of far pairs, take no witness and start
with either phase. Process the remaining circuits with ordinary pairs in
increasing directed distance to the circuits with an even number of far
pairs. Choose as witness a far pair whose arc decreases the distance.
Its left label, meaning the first label in traversal order, is already
determined by an earlier ordinary pair. Choose the starting phase so that
the phase at this witness equals that left label. Both kinds of circuit
return to the starting phase since the number of flips is even.
A circuit made up entirely of far pairs needs no phase choice and cannot
be a target of any arc.

Consider consecutive ordinary pairs, with $r$ intervening far pairs,
including the wraparound interval. If the first ordinary pair has phase
$t$, then for **all** $r+1$ joins of the interval to have equal endpoints,
the $j$th far pair would have to start at
$1-t\oplus ((j-1)\bmod 2)$, where $1-t$ is taken as a single bit,
and the next ordinary pair would have to start at
$(1-t)\oplus(r\bmod 2)$. If there is no witness in the interval,
the latter contradicts its assigned phase $t\oplus(r\bmod 2)$.
If the $j$th far pair is the witness, its left label is
$t\oplus ((j-1)\bmod 2)$, again a contradiction.

Now perform the replacement in every A. This preserves all previously
unequal joins, since their endpoints were 0 and 1. In each interval fix
one unequal join. On each equal join before it replace the label of the
right endpoint by 2, and on each equal join after it replace the label of
the left endpoint by 2. Each selected endpoint belongs to a far pair,
with at most one endpoint selected per far pair. Equal joins at this stage
have value 0 or 1, so each replacement fixes that join. The matching
property ensures that no other join changes. On a circuit of far pairs
alone, always replace the left endpoint of an equal join. This also uses
at most one replacement per pair. Realizing the resulting local strings
proves the proposition.

## An infinite family of snarks

For $n\ge3$ arrange $A,B,C^{n-2}$ cyclically, with two joins between
successive fragments. Use the first pair on the left and second pair on
the right in A and B, and the near pair on the left and far pair on the
right in C. Either bijection is allowed between successive pairs.
Each interface is one alternating circuit. The arcs from the far pairs
point successively back toward the B–C interface, which has no far pair.
The proposition applies.

For completeness, the graph is simple and cubic. The local Petersen
girth is five. A cycle of length at most four meeting more than one
fragment must use exactly two joins and contain an adjacent pair of
ports on each side. Only the near pair in C is adjacent, and no
interface here joins two near pairs. Thus the girth is at least five.

A proper three-edge-coloring of the assembly would use each color an
even number of times at the four joins of every fragment. Indeed each
color has one incidence at each vertex and the fragment orders are even.
In A the two colors at the joins of either paired set of ports must be
equal. Otherwise the other pair would use the same two distinct colors,
and restoring the deleted vertices and their common edge using the third
color would give a proper three-edge-coloring of the Petersen graph.
In B the colors on the two ports of each deleted edge must be distinct.
If one pair had the same color, the other pair would too, and both edges
could be restored. Thus the A–B interface rules out such a coloring.
The accompanying script directly checks the absence of a proper
three-edge-coloring of the Petersen graph and the cut property used next.

The assembly is cyclically 4-edge-connected. To see this, every nonempty
proper cut of the Petersen graph has size at least three and size at
least four if both sides have at least two vertices. Each fragment has
every internal nontrivial bipartition crossed by at least two internal
edges. For B or C this follows by restoring its two disjoint deleted edges
and treating a singleton separately. For A, put the two deleted vertices
on the side opposite the part with fewer port incidences. At most two
edges are added to the cut, and again the singleton case follows from
minimum degree two.

Consequently a cut of size at most three splits at most one fragment.
If there are intact fragments on both sides, round the split fragment,
if present, to the side giving at most two crossing incident joins. The
cut size cannot increase, contradicting edge-connectivity four of the
doubled cycle of fragments. Otherwise one shore lies inside a single
fragment. Restoring the Petersen graph, placing any deleted vertices
outside that shore, yields a cut no larger than the given cut. A
nonsingleton shore in A is therefore impossible. In B or C it would have
to omit at most one vertex of the fragment, and would contribute at least
three joins plus at least two internal edges if one vertex was omitted,
or all four joins if none was omitted. Thus every cut of size at most
three isolates a single vertex. This proves the asserted connectivity.

## Reproduction and limitations

Run `python -B PairPoles.py` using Python 3. The solver works with labelled
ports, constructs an actual edge weighting and recomputes every vertex
sum and every edge comparison. The tests visit all labelled matchings
between distinct fragments for two and three ordered fragments of the
three allowed types. The criterion applies in 148 of 216 and 29,776 of
46,656 cases respectively. The other cases are **outside the criterion**,
with no claim of impossibility. The script also checks doubled cycles
with 3, 4, 5, 10, 101 and 1,000 fragments. All statements here concern
these assemblies. They give neither a decomposition theorem for general
snarks nor a universal selection theorem under a prescribed cut.
