# Two unbounded families of snarks with no two-edge cuts

The theorem and its three-contact extension in TwoForests.md apply to the families below. Only ordinary graph edges are used. In each family the number of contacts at certain variables is too large to apply the earlier one-sided criterion requiring the graph left after deletion of the matching endpoints to be bridgeless.

**Proposition.** For all nonnegative integers \(r,s\) there is a simple 3-edge-connected snark of order \(26+20r+18s\), girth five, with \(P_2\) and with bipartite index at least \(1+r+s\). For \(r>0\) there are degree-one vertices left after removing the specified matching endpoints. For \(s>0\) there are both isolated vertices and degree-one vertices. In all cases the minimum mixed path bound is exactly two.

## Inputs

The three blocks \(G_{26},G_{22},G_{20}\) are given explicitly in Splices.py by the dictionaries A26, A22 and A20, and the three lists in blocks(). A key is a vertex of \(A\), and its value lists the three neighbors in \(B\). The lists in blocks() give the matching \(M\) on \(B\). This completely specifies each graph. The 26-vertex block is the previously used one-sided example from cuts/snark26.py. The others serve as attachments with multiple contacts.

The standard-library script checks all the following facts by running

~~~text
python -B Splices.py
~~~

Each input is simple, cubic and 3-edge-connected of girth five. Each \(L\) in the terminology of TwoForests.md is connected and bridgeless, of orders 20, 13 and 11 respectively. Each matching has size three. In \(G_{26}\), all 56 perfect matchings have a complement containing an odd cycle, so the graph has no proper three-edge-coloring. For each input the following table gives an entry vertex in \(A\) when used, an exit vertex in \(B\), and one five-cycle avoiding the indicated vertices. These entry and exit vertices have their three neighbors in \(L\) and are themselves in \(L\). They are nonadjacent whenever both are present.

| Block | Entry | Exit | Five-cycle | Rows on the three matching edges |
|---|---|---|---|---|
| \(G_{26}\) | unused | 12 | \(16,18,19,24,25\) | none |
| \(G_{22}\) | 0 | 10 | \(19,8,12,4,18\) | \(3,6,5\) |
| \(G_{20}\) | 0 | 9 | \(16,17,7,18,8\) | \(3,6,7\) |

Rows record the indicators of matching edges touched by each variable with at least two contacts. The three bit positions are in increasing lexicographic edge order, beginning with the low bit. In the second block they give a triangle, which is the union of two forests. In the last block they are independent. The script checks the stronger four-group condition after each of the eight possible column restrictions in each block, including the restrictions on which the projected rows need no longer be independent.

## Construction and proof

Start with \(G_{26}\). Append \(r\) copies of \(G_{22}\) and \(s\) copies of \(G_{20}\) in any order. For each append operation delete the previous exit and the new entry. Join the three neighbors on each side by an arbitrary bijection. These three new edges all run from \(A\) to \(B\). Each operation adds the order of the appended block minus two. It changes neither the matching edges nor their contacts. Thus the final contact rows are a direct sum over the blocks and satisfy the four-group condition.

Splicing two 3-edge-connected cubic graphs in this way preserves 3-edge-connectivity. Indeed, for a cut splitting both shores of the splice, each shore has at least two crossing edges internal to that shore. Otherwise restoring its deleted vertex on the side containing at least two of its three neighbors would give a cut of size at most two in that block. For a cut splitting just one shore, contract the unsplit shore back to the deleted vertex. The cut size is unchanged. Separating the two shores themselves costs three edges.

A cycle using splice edges crosses twice and on each shore uses a path between distinct neighbors of the deleted vertex. Those paths have length at least three by the original girth, so girth at least five persists. The displayed five-cycles are retained and pairwise vertex-disjoint. Thus the girth is exactly five and any edge deletion making the graph bipartite must hit at least \(1+r+s\) cycles.

The graphs \(L\) undergo the very same splice operation at cubic vertices. Connected bridgeless graphs stay connected and bridgeless under this operation. In fact, deletion of a cubic vertex from a connected bridgeless graph leaves a connected graph, since each resulting component would need at least two links to the deleted vertex. Hence a cut splitting both shores costs at least two edges. Cuts of the other kinds are covered by contraction or by the three joining edges.

Any proper three-edge-coloring on the result of one splice would give a proper three-edge-coloring of the preceding graph. Each of the three colors occurs an odd number of times on the joining edges by parity on the shore of odd order, hence once each. The deleted vertex can therefore be restored. Induction contradicts the failure of three-edge-colorability of \(G_{26}\). This proves that the resulting graphs are snarks.

The theorem in TwoForests.md and its extension now give \(P_2\). In a labeling with path bound one, the mixed vertices and the saturated vertices would each be independent, contradicting the retained five-cycle.
