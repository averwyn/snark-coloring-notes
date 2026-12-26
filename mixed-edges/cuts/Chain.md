# Cyclically four-edge-connected examples of unbounded bipartite index

**Proposition.** For every \(k\ge1\) there is a snark \(T_k\) of order \(24k+2\) and girth five with \(P_2\) and bipartite index at least \(k\). Its smallest cyclic cut has size four when \(k\ge2\). In the one-sided cut used for the labeling, removal of the matching endpoints leaves \(4(k-1)\) leaves. The auxiliary multigraph of TwoForests.md reaches the two-forest limit on each of its nontrivial components.

## Building the graph

Take the 26-vertex block given by A26 and edges \(3\,8,\ 22\,23,\ 24\,25\) of Splices.py. Those are its unique edges within \(B\), and \(A\) is given by the keys of A26. Use the indices of Splices.py, starting at zero. Take \(k\) copies. At each seam from copy \(i\) to the next remove the edges \(3\,8,\ 5\,4\) on the left and the adjacent vertices \(0,18\) on the right. The added edges, written from left to right, are
\[
                       3\,16,\quad 8\,19,\quad 5\,8,\quad 4\,12.
\]
These are the indicated attachments since the neighbors of 18 other than 0 are 16 and 19, and the neighbors of 0 other than 18 are 8 and 12. In an interior copy the deletions at its two ends involve disjoint vertices. Thus the order is \(26k-2(k-1)=24k+2\).

Run the standard-library command below in the directory containing Splices.py and Chain.py.

~~~text
python -B Chain.py
~~~

It verifies the base graph's simplicity, cubicity, girth at least five, absence of any nontrivial edge cut of size at most three, and absence of a proper three-edge-coloring by checking the complements of all 56 perfect matchings. Every block keeps the five-cycle \(22,13,6,15,23\), giving \(k\) vertex-disjoint odd cycles. Thus at least \(k\) edge deletions are necessary to make the graph bipartite.

## The seams

We justify induction when a new block is appended. Work with graphs of girth at least five having no cuts of size one or two and only singleton cuts of size three. Removing two independent edges on the left leaves a connected bridgeless graph. Otherwise a cut of size at most three in the original graph would use both removed edges and so could not isolate a vertex. Removing two adjacent vertices on the right likewise leaves a connected bridgeless graph. A component of a disconnected remainder using at most two links to the deleted vertices would violate edge connectivity. For a bridge take the shore with at most two such links. Its original boundary would have size at most three. It would have to be a single vertex adjacent to both deleted vertices, impossible by the girth.

A new cut splitting both remainders thus has size at least four. A cut separating the two remainders costs four. If only the right remainder is split, restore its deleted vertices on the side containing the full left remainder. This leaves the cut size unchanged, so a cut of size at most three isolates a vertex in the right remainder. If only the left remainder is split, restore the two removed edges and discard the full right remainder. This cannot increase the cut size. For a cut of size at most three, the restored graph has a singleton side. That singleton cannot have been on the side of the full right remainder, because it touched at most one new edge, leaving at least three crossing links besides at least two internal cut edges. Thus all cuts of size three still isolate a vertex. The seam itself separates two cyclic shores.

New cycles crossing exactly twice use at least one old edge on the left and at least two on the right. Indeed two neighbors of the deleted pair cannot be adjacent, by the original girth. Crossing four times also costs at least five edges, since the eight link endpoints are distinct. Hence the girth remains five.

In a proper three-edge-coloring each color occurs an even number of times on the four linking edges by parity on the right remainder. If the two links corresponding to one deleted vertex have different colors, then the opposite pair has the same two distinct colors. Restoring the deleted vertices and using the third color on the connecting edge would color the new block, impossible. Thus both pairs are monochromatic. Restoring the removed edges on the left then gives a coloring of the preceding graph, also impossible.

## Applying the two-forest theorem

In the inherited partition the matching in \(B\) has three edges per block on average. Each removed \(3\,8\) is replaced by the new \(4\,12\) across the seam. The double-contact variables at that seam are 19 and 21 on the left, 10 and 13 on the right. On the left both touch the seam matching edge and the local edge \(24\,25\). On the right both touch the seam matching edge and the local edge \(22\,23\). No other variables have more than one contact. Thus each seam contributes a three-vertex path with both edges doubled in the auxiliary multigraph. These paths are disjoint since an interior copy uses different local matching edges for the two seams. One copy of each doubled edge in each forest gives the required partition.

In the graph \(L\) of TwoForests.md the surviving edges across each seam are \(3\,16\) and \(5\,8\), except at the last seam where they are \(3\,16\) and \(8\,19\). The first block restricted to \(L\) is connected and bridgeless. Every later block restricted to \(L\) is connected and becomes bridgeless upon adding a virtual edge between the two vertices linking to the preceding block. Chain.py checks these assertions with the full list of double-contact variables. To see that this is a finite check of all block roles, deletion of vertices and edges internal to one copy depends only on whether its left and right seams exist. The matching and double contacts are specified by the same local rules. All single-copy roles and ordered consecutive pairs of roles occur for \(1\le k\le4\). The virtual edge in each appended block has a replacement route through the preceding connected graph. The two new links lie on a common cycle and the preceding graph stays bridgeless. This proves by induction that \(L\) is connected and bridgeless.

Theorem TwoForests.md gives \(P_2\). The retained five-cycle excludes the one-vertex bound because the saturated and mixed vertices would then be two independent sets.
