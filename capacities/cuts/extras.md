# Two consequences for paths of order at most two

## A 26-vertex snark and arbitrary bipartite cores

The following graph6 string and vertex subset (numbered from zero) specify a concrete instance of Theorem 1 in cut.md.

    Y??W?eO?G?GB_A?_g_?C@???_OK??OO?C`??A??I?A??@A@G??O??AC_
    A = {0,1,2,5,7,9,10,13,15,16,19,21}

The uncut edges are \(3\,8,\ 22\,23,\ 24\,25\), all on the complement of \(A\). The graph remaining after deletion of their endpoints is connected and bridgeless. The script snark26.py checks simplicity, cubicity, triangle exclusion and bridgelessness. It lists all 56 perfect matchings and checks that each complement has an odd cycle, ruling out a proper three-edge-coloring. Of \(2^{12}\) assignments on \(A\), exactly 32 yield \(P_2\) with precisely this saturated set. The first word in the script's order is

    000000000001011001101111111111111111100

where the edges are ordered by their increasing endpoint pairs.

Remove the crossing edge \(0\,12\). This gives a two-terminal piece whose deletion of the defect endpoints also gives a connected piece. For any connected simple bridgeless cubic bipartite core, replace a nonempty selection of edges by disjoint copies of the piece. At a replaced edge, join the core vertex on the saturated side to 12 and the other one to 0. The graph remains simple and triangle-free. Each old core cycle lifts through the inserted pieces. Within each piece all edges on internal cycles stay on cycles, and every bridge separates the two terminals since the edge removed from the 26-vertex graph restored bridgelessness. Thus the graph is bridgeless. The identical argument after deletion of all defect endpoints proves that the remainder is connected and bridgeless. The new cut has all defects on the same side, so Theorem 1 gives \(P_2\).

A proper three-edge-coloring would give equal colors to the two external links of any inserted piece by the even cut parity rule, so one could restore \(0\,12\) in that color, a contradiction. Likewise one may put any positive number of copies into a ring, joining \(0_i\) to \(12_{i+1}\). The same assertions hold, with the original graph for a single copy. Each piece contains an odd cycle, since a bipartite piece on 26 vertices with two degree-two terminals and all other degrees three must have those terminals on opposite sides. Restoring the edge would then give a cubic bipartite graph, which has a proper three-edge-coloring by repeated perfect matching extraction. This proves that the bipartite index of the ring grows at least linearly in the number of pieces. The path bound two is best possible because \(P_1\) would partition the graph into two independent sets.

## Bipartite index three with cyclic cuts of size at least seven

**Proposition.** Every connected triangle-free cubic graph of bipartite index three whose cyclic cuts have size at least seven satisfies \(P_2\).

**Proof.** In a maximum cut the uncut edges are a matching, all on one side \(B\), by the side degree identity \(3(|A|-|B|)=2(a-b)\) where \(a+b=3\). The girth is at least seven by the argument in high.md. Use the notation and sufficient condition (2) of that file with \(a=0,b=3,c=0\). We need
\[
                     \sum_C (r_C-1)\ge\dim D,
\]
where \(D\) is the space of dependencies among the three mandatory parity rows after projection onto the selected components. Every component has \(r_C\ge1\) by its positive boundary \(3r_C\). A component containing a cycle has \(r_C\ge3\), unless its complement is a forest. That latter case satisfies the claimed bound by the forest matching argument in high.md.

A cyclic component can therefore cause a failure only when \(r_C=3\), all other components have \(r=1\) and \(\dim D=3\). Those other components are singletons since they are trees. Each uncut edge has four different contacts by triangle exclusion. When every projected row vanishes none of its contacts can be a singleton variable. Thus all twelve links would have to reach the cyclic component, whose boundary has size nine. This is impossible.

If all components are trees and \(s\) is the number of selected singleton triples, then the left side is \(s\). Suppose \(\dim D>s\), so \(s\le2\). Call an uncut edge active if its coordinate is nonzero somewhere in \(D\). At any singleton variable touched by an active edge there is another active edge, by the parity equation at that variable. No two uncut edges can share two contacts, which would give a cycle of length at most six. Therefore each active edge can have at most two contacts on singleton variables. For \(s=0\) this is impossible, and for \(s=1\) its only nonsingleton component can contain at most one contact of the edge, since the opposite assumption gives a cycle of length at most five.

Finally \(s=2\) forces \(\dim D=3\), hence each projected row vanishes. No contacts can then be on singleton variables. If the two selected triples are disjoint each receives at most one contact of any uncut edge as above. Otherwise their tree has a common central variable and four others in two pairs. Any three of those five variables include two in one triple, again giving a cycle of length at most five if they are contacts of the same edge. Four contacts per edge are impossible. This proves the proposition.
