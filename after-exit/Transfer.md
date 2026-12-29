# Replacing a cubic vertex by a three-contact bipartite piece

A tight piece here is a finite connected simple bipartite graph with three positions on one side, with every degree three when the positions are counted. Its closure joins one new vertex to these positions. A replacement of a cubic vertex \(q\) attaches its three old incidences to the three positions of the piece, in any specified order. The rest of the graph is untouched. In a cubic coloring the degree in color one at a vertex is the sum of its three incident bits. A coloring is locally irregular exactly when adjacent sums differ. A vertex of sum zero or three is saturated. The other vertices are mixed. Write \(\mathcal P_k\) for the additional requirement that the mixed vertices induce paths of order at most \(k\).

## Positive transfer

**Theorem.** Suppose the closure is simple, 3-connected and det-extremal. The following hold for any attachment, irrespective of the order of the piece. We use the classification of Funk, Jackson, Labbate and Sheehan below.

1. Every locally irregular coloring extends, preserving all exterior bits including the three joining bits. All three contact vertices may even have the old sum at \(q\).
2. For each \(k\ge1\), every \(\mathcal P_k\) coloring extends to a \(\mathcal P_k\) coloring with all exterior bits preserved. In this statement the contact sums can change.
3. For the 74-word rule, every triple of **exterior states** compatible with a word at \(q\) is still compatible with the replacement. The exterior states themselves, including capacities, need no change. This is the direction of inclusion needed to lift an assignment from the contraction.

The last two assertions use the same table. Assertion 3 concerns states across the three edges, and does not require exact equality with the old ordered word on the inside. The 74-word rule is the capacity test of Section 1 of Fixed.pdf. A mixed vertex assigns nonnegative integer capacities of sum four and minimum zero to its incidences. A mixed edge needs sum at least five from its two ends. This enforces the path bound five. A saturated vertex has all capacities zero.

### The base replacement

Only a Heawood graph with one vertex removed is needed. Write line \(j\) for the triple of points \(j,j+1,j+3\) modulo seven. A translation of coordinates and, if needed, the duality exchanging point \(i\) with line \(-i\) put the removed vertex at line zero. The three contact points in order are \(0,1,3\). The map \(i\mapsto2i+1\) on points sends line \(j\) to line \(2j\), cycling these contacts. Thus complementation and rotation reduce every incident list to \(111\) or \(110\).

Each group in the following table gives the bits of one remaining line in the order displayed above. The rightmost column gives the three contact sums, counting the external bits.

| Incoming bits | Line 1 | Line 2 | Line 3 | Line 4 | Line 5 | Line 6 | Contact sums |
|---|---|---|---|---|---|---|---|
| 111 | 100 | 010 | 100 | 001 | 001 | 010 | 333 |
| 110 | 111 | 111 | 111 | 001 | 100 | 100 | 222 |
| 110 | 111 | 111 | 111 | 000 | 000 | 000 | 122 |
| 110 | 000 | 111 | 111 | 000 | 000 | 111 | 212 |
| 110 | 100 | 010 | 100 | 001 | 001 | 010 | 332 |

The first two rows prove the unrestricted assertion. In row one all points are saturated, and every line has sum one. In row two all points have sum two and the lines have sums three or one.

For the strengthened assertion use row one at a saturated \(q\). At a mixed \(q\) with input \(110\), the two majority bits are at contacts zero and one. If either goes to a saturated vertex, use row three or four to change just that contact sum to one. All contact vertices are now mixed and isolated within the piece. Outside, every old mixed neighbor sees an unchanged sum. Its component extends to a distinct mixed endpoint in place of \(q\), so no mixed path gets longer. For the capacity rule assign four units toward the exterior at each contact. Every old mixed neighbor had positive capacity on its incidence.

Otherwise both majority positions go to mixed neighbors. A third mixed neighbor is impossible in the path setting and also under the capacity rule. Use row five. The two majority contacts are saturated and the old path is cut at \(q\). The minority contact is mixed with two mixed neighbors inside the piece. These three form an isolated path, and all other internal mixed components are singletons. The old path already had order at least three. For the word rule assign two units along each internal path edge at its center and four at each endpoint. The center uses zero at its exposed minority position, which faces a saturated vertex. No choice on a previously assigned exterior edge changes.

### Iteration

By the structure theorem of Funk et al. used in Section 3 of Fixed.pdf, the closure is obtained from Heawood graphs by vertex sums. The vertex sum deletes one vertex from each summand and joins their neighborhoods by a bijection. A graph so obtained with a specified vertex \(w\) removed can be inserted by successive base replacements. Indeed, in a final sum let \(w\) lie in the first summand, and let \(d\) be its summing vertex. First insert the first summand minus \(w\). Then replace \(d\) by the other summand minus its summing vertex. This also works when \(d\) was adjacent to \(w\), since the corresponding old incidence is then carried through the second replacement. Induction proves all three assertions.

The path construction also yields another proof of the equal saturated ends lemma in PositiveD.md. Its Heawood example has paths of order at most three. When the deleted edge lies in one summand successively replace the summing vertex there. For a joining edge first use the corresponding edge in the first summand, whose summing vertex is then saturated at the desired spin. The first row of the table keeps all replacement contacts saturated at that spin.

### Ports and two terminals

An input \(P\) or \(N\) accepts a saturated state and any mixed state of capacity four. Thus such a position can be treated as a position without a mixed neighbor in the table. If a mixed vertex carries two actual mixed edges, its remaining position cannot carry a \(P\) or \(N\) mark because all three capacities would be positive. For a single exposed position at a mixed vertex, the choice in rows three and four changes only a mixed sum to another mixed sum, and row five can put that exposure only at its minority contact. Mixed status and exposed bit are preserved. At a saturated vertex row one preserves the entire exposed state.

In particular take a bipartite two-terminal piece whose two free positions lie in the same class, allowing arbitrary other \(P,N\) inputs. For any given assignment and any det-extremal replacement, the set of pairs of compatible **exterior states** can only increase. This follows by freezing the two chosen exterior states and applying the table, treating each imposed \(P,N\) input as above. The two free positions need not have equal bits. The bipartition is preserved by putting the three contacts in the class of the replaced vertex. If both terminals are required to be saturated, or both mixed with equal exposed bits, this alternative is preserved as well for distinct terminal vertices. This last statement is about statuses and bits. Equality of an arbitrary exact inside state at a free position is a stronger demand.

For the original conjecture this gives a lifting step whenever the contracted instance has the desired coloring. Whether a particular contraction is still a simple triangle-free snark is a separate graph question. The theorem makes no assumption of three-edge-uncolorability on the contracted graph.
