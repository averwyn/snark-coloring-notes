# A route with one suitable leaf needs no restriction at its other end

Use the notation of PathRanks.md and SwitchLeaves.md. Assume the split \(P\times P\) on every substitution. Suppose \(H=D[F]\) is a forest with the bipartition \(A,B\) chosen as in SwitchLeaves.md. Mark each route between two incidences of \(A\) having sequence \(2\,3^*\,2\). Call \(u\in A_1\) **eligible** if its neighbor in \(H\) belongs to \(B_3\) and has no other neighbor in \(A_1\).

**Theorem.** Suppose every marked route has at least one eligible end. Then the split instance admits the five-vertex bound. There is no condition on the other outside incidence of an eligible leaf.

For example, if \(H\) has minimum degree one, has no vertex of degree two and has no \(K_2\) component, the only possible endpoints of marked routes are \(A_1\) vertices adjacent to \(B_3\). If each \(B_3\) has at most one leaf neighbor, all lengths and arrangements of the links are allowed. Such trees can have arbitrarily many adjacent branch vertices. Take an alternating path of vertices in \(A_3,B_3\) with ends in \(A_3\), and attach leaves to make every path vertex have degree three.

This theorem is an alternative to CoverRoutes.md. Its proof permits adjacent changed endpoints of a marked route and uses no four-bit blocks.

## Selecting leaves

Build a multigraph on the eligible vertices with an edge for each marked route whose ends are both eligible. A marked route with just one eligible end forces that end to be selected. Each eligible vertex has only two outside incidences, so this graph has maximum degree two, counting a loop twice. A vertex of degree two cannot be forced.

On each path with at most one forced end, select an alternating set that includes the forced end if present. For a single vertex choose it if forced. On a path with both ends forced, select the whole path. Also select the whole of every cycle, including loops and double edges. Write \(W\) for the selected set. Every marked route has a selected end. Moreover, if both ends are selected, both outside incidences of each endpoint belong to marked routes. This last property will keep the bit equations on the fully selected paths and cycles separate from the choices on ordinary routes.

## Ordinary constraints and the new endpoint masks

Make \(W\) mixed. On the length-three link graph on \(A\setminus W\) carry out the changes \(Z,Z'\) of SwitchLeaves.md. At each \(w\in W\) its neighbor \(v\in B_3\) has two other neighbors in \(A_2\cup A_3\). Both remain saturated and the different \(w\)'s have distinct neighbors \(v\).

Omit the triples at those vertices \(v\). As in the forest proof of SwitchLeaves.md, solve all remaining triples and all signed lists between \(B_2\) endpoints on all-two routes. No omitted bit occurs in these lists. For completeness, a nonempty subfamily of \(c\) lists uses a subforest with the number of edges exceeding its number of \(B\) vertices by \(2c\). Thus it uses at least \(2c+1\) vertices of \(A\), and at least \(c+1\) variables since the length-three identifications group at most two positive-degree vertices per variable. The rank argument applies without change.

For each selected \(w\) let \(t\) denote the sum of the two already fixed bits at its neighbor \(v\). Write \(x\) for the bit on \(vw\) and \(b,c\) for the two outside bits at \(w\). We need
\[
                     t+x\in\{1,2\},\qquad x+b+c=3-t-x.
\]
Give the edge \(vw\) capacity four at \(v\) and the other two incidences there zero.

Suppose \(w\) lies at just one marked incidence, with bit \(c\). Its other incidence can offer every mixed state \((b,s,a)\) with \(a\le3\) for which some \(x,c\) solve the displayed equations with \(x+b+c=s\). Give the marked incidence capacity zero and \(vw\) capacity \(4-a\) at \(w\). The resulting three masks in order of \(t=0,1,2\) are
\[
                      984000,\qquad 983070,\qquad 30750.
\]
An ordinary route using such an endpoint always succeeds. The finite check in QualifyingLeaves.py starts from these three masks and closes under one link followed by either version of a \(B_1\) transition from SwitchLeaves.md. Only seven different masks occur. For every possible last link the arriving set meets every ordinary endpoint mask, including all three additional masks. A terminal with no intervening link admits every state.

Thus we can solve every ordinary route before assigning states along the marked routes. At a selected leaf with only one marked incidence, choose \(x,c\) according to the state on its ordinary incidence. Its other end on the marked route cannot have been selected.

## Bits on marked routes

At a selected leaf with two marked incidences give both capacity zero and give \(vw\) capacity four at \(w\). The displayed equations admit \(x\) exactly when
\[
                              b+c+t \equiv 1\pmod2.
\]
Thus the two bits there are related by a permutation, either equality or complementation.

Across a link of length two any two mixed states are compatible exactly when their bits agree. Thus a selected end offers all mixed states of the prescribed bit at the first \(B_1\) along a marked route. This is the same as a second saturated neighbor of that bit. We may regard this \(B_1\) as a \(B_2\) endpoint. When its actual neighbor in \(H\) was changed to mixed by the \(Z\) step, reserve positive capacity toward that neighbor and restrict the outgoing state to capacity at most three, as in SwitchLeaves.md.

With just one selected end, the remaining links have sequence \(3^*\,2\) and lead to a saturated state or an unrestricted mixed endpoint from \(A_0\). This always works by the verified route table. With two selected ends and at least one intervening three, we have an all-three route between two \(B_2\) endpoints, again without restrictions. With two selected ends and no intervening three there is just one \(B_1\). Its incidence bits must be nonconstant, with one of the three already prescribed by its neighbor in \(H\). This excludes exactly one pair of outside bits. If positive capacity is needed toward its neighbor, put four there and zero on the two link incidences.

It remains to satisfy these binary restrictions and the permutations at selected leaves with two marked incidences. Their incidence graph consists of paths and cycles, with no fixed bits on these components by the selection rule. On paths every relation extends either input. On a cycle there is at least one relation forbidding just one pair, alternating with permutations. A Boolean relation on two bits with at least three allowed pairs retains that property when composed in either order with a permutation or another such relation. It has a diagonal entry. Therefore every cycle closes, including the case of one selected leaf and a marked route returning to it. Set the bits \(x\) accordingly and complete all routes and remaining changed leaves. This proves the result.

Run python -B QualifyingLeaves.py alongside PathRanks.py. The additional assertions check the endpoint masks, the closure, the bit equations and the binary compositions.
