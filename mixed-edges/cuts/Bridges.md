# A connected incidence graph suffices, even with bridges

Use the component rules and notation of the mixed extension theorem in Mixed.tex. Let Q be the incidence multigraph of all variables \(A\) and all choice nodes, with one edge per position of a choice node. Free and parity components and edges between variables give no edges of Q. Assume Q is connected and there is at least one mandatory parity component. Q may have arbitrarily many bridges.

For a vertex set \(U\) of Q write \(r(U)\) for its number of variables minus its number of choice nodes. Consider each bridge and the shore of that bridge containing the variable endpoint. Keep this shore if \(r(U)=1\) and exactly two positions at its variables belong to parity components. Require these two positions to meet distinct parity components, and join the corresponding pair of parity components by an edge in a multigraph \(K_0\). Suppose \(K_0\) is the union of two forests. Parallel edges count as a cycle of length two.

**Theorem.** Under these conditions the mixed extension conclusion holds. It suffices even that the two-forest requirement hold for each pairwise disjoint subfamily of the retained shores. In the bare matching situation of TwoForests.md the resulting labeling has the stronger bound \(P_2\). In that situation if the cubic graph has no nonsingleton cut of size three (that is, every such cut isolates a vertex), the retained shores are exactly the individual double-contact variables. Indeed the boundary in the cubic graph is then the bridge together with two contacts, and the opposite shore includes the endpoints of two or more matching edges whenever these are distinct. Even without distinctness, at least both endpoints of one matching edge are present. A singleton variable cannot meet a matching edge twice by triangle exclusion.

## Proof

We prove the rank inequality used in Mixed.tex without the hypotheses involving L. Select any subfamily of choice nodes and take all variables and the selected nodes, with all their positions in Q. Write \(H\) for a component, \(r_H=r(V(H))\), and \(D\) for the space of combinations of mandatory equations whose coefficient rows sum to zero on the variables of each component. Let \(d=\dim D\) and \(J\) be its active coordinates. Put \(h_j\ge4\) for the number of positions at parity component \(j\). There are
\[
      \sum_{j\in J}h_j=4|J|+b,\qquad b=\sum_{j\in J}(h_j-4)
\]
active positions. Let \(t_H\) count those at variables of \(H\). The row counting these positions by coordinate modulo two annihilates \(D\), so \(t_H\ne1\).

If all choices were selected, Q is a single component. Its unused variable incidences number at most \(3r_H\) because each choice takes at least three incidences. Thus \(4d\le 4|J|\le3r_H\), with \(r_H>0\) since there are mandatory positions. Integrality gives \(d\le r_H-1\).

Otherwise every \(H\) has at least one exit in Q. Every exit leaves a variable of \(H\), since all positions of selected nodes have been used. Consequently \(r_H\ge1\) and \(t_H\le 3r_H-1\). Now \(t_H\le4(r_H-1)\) except in the two cases
\[
  (r_H,t_H)=(1,2)\quad\text{or}\quad(2,5).
\]
In either case equality in \(t_H\le 3r_H-1\) forces just one exit. Thus \(H\) is a bridge shore and all its mandatory positions are active.

Let \(e\) and \(f\) count the first and second exceptions. Their excess over \(4(r_H-1)\) totals \(2e+f\). The first exceptions give equations equating two coordinates on \(J\). Include isolated coordinates in their graph. In each connected component \(C\) let \(q_C\) and \(e_C\) denote its vertex and edge counts. Its equations have rank \(q_C-1\) and
\[
        \Delta_C=4(q_C-1)-2e_C\ge0
\]
by the two forests. Write \(d_0=\sum_C(q_C-1)\).

After identifying coordinates in each \(C\), a second exception gives a row of odd weight, since its five entries before reduction modulo two contribute odd total parity. Let the matrix of these rows have rank \(d_1\). Choose \(d_1\) columns spanning its column space. Each row is nonzero and therefore meets at least one chosen column. A chosen column \(C\) meets at most
\[
  \sum_{j\in C}h_j-2e_C
      =4+\Delta_C+\sum_{j\in C}(h_j-4)
\]
rows because the first exceptions already use \(2e_C\) positions in it. The two types of components are pairwise disjoint. Thus
\[
        f\le4d_1+\sum_C\Delta_C+b.
\]
Taken together, the equations have rank \(d_0+d_1\), by restriction of the second equations to the kernel of the first. They all annihilate \(D\) on \(J\). Hence
\[
       2e+f\le4(d_0+d_1)+b\le4(|J|-d)+b.
\]
Summing the component bounds now gives
\[
  4|J|+b=\sum_Ht_H
       \le4\sum_H(r_H-1)+2e+f
       \le4\sum_H(r_H-1)+4(|J|-d)+b.
\]
This is the required inequality \(d\le\sum_H(r_H-1)\). Independent representatives and consistency follow as in Mixed.tex or TwoForests.md.

## A disconnected incidence graph

The theorem remains true if Q has several components, provided that at most one component of Q has \(r\le2\). For each bridge use only its variable side within its own connected component in the definition of \(K_0\).

Indeed, every component \(H\) of the selected incidence graph that is a proper subset of its component in Q still has at least one exit and obeys exactly the previous argument. For a full component of Q we have \(r_H\ge1\). Otherwise three incidences at every variable would be used, every choice would have exactly three positions, and this would give a closed part of the connected core missing all parity components. We always have \(t_H\le3r_H\). When \(r_H\ge4\) there is no excess over \(4(r_H-1)\). At \(r_H=3\) the only excess occurs at \(t_H=9\), and it equals one. Count these cases together with the second exceptions in \(f\). Their rows still have odd weight after identification and the same column bound holds. Finally a whole component with \(r_H\le2\) contributes excess at most \(4-r_H\le3\) and there is at most one. The final inequality becomes \(4d\le4\sum_H(r_H-1)+3\). Rounding gives the same conclusion.

## Allowing one extra edge

When Q is connected, or all its connected components have \(r\ge3\), we may allow one more edge of \(K_0\) beyond two forests. Even one loop is admissible as that extra edge, dropping the requirement that its two positions touch distinct parity components. A loop gives a zero equality row and still uses two positions. Removing the extra edge leaves a union of two forests, so among all the components \(C\) of the equality graph we have
\[
            \sum_C\max(0,-\Delta_C)\le2.
\]
In the column bound one now sums the positive parts of the \(\Delta_C\) to account for possibly omitting a negative term. This raises the final upper bound for \(4d\) by at most two. Rounding again gives the desired rank inequality. This allowance and an exceptional small full component in disconnected Q are separate sufficient conditions.

## A cut that fails the earlier bridgeless condition

Use the chain \(T_2\) of Chain.md, numbering the blocks 0 and 1. Delete vertex 19 of block 0. From a fresh base block numbered 2 delete vertex 4. Add the three edges
\[
    (0,4)(2,5),\qquad (0,18)(2,19),\qquad (0,24)(2,21).
\]
Keep the inherited partition. This is a vertex splice and is a simple cubic graph with girth five and edge connectivity three. A proper three-edge-coloring would have to use each color once across the three-edge cut by parity, giving such a coloring of the original base block on restoring its vertex 4. This is impossible by Chain.md.

The script Bridges.py checks the 74-vertex example using the standard library and the files Chain.py and Splices.py. There are nine mandatory matching edges. Q is connected with seven bridges, including two whose shores have \(r\) values \(7,5\) and \(8,4\). The five retained shores are singletons, and their five edges split into two forests. Deleting the double-contact variables leaves both nonsingleton bridges in place. Hence L fails the earlier hypothesis for this partition and yet the theorem gives \(P_2\). The example distinguishes hypotheses on a given cut. It makes no claim about other possible cuts of the same graph.
