# An induced matching of arbitrary direct edges

**Theorem.** Let the core be any finite simple cubic graph. Keep the edges of any induced matching direct. Replace every other edge by a nonempty two-terminal piece. If it shares a vertex with a direct edge, allow any eligible piece of order at most 14. Elsewhere allow any eligible piece of order at most 18. The resulting graph admits a locally irregular two-edge-coloring with the mixed vertices inducing disjoint paths on at most five vertices each.

An eligible piece is a simple connected triangle-free graph with two distinct vertices of degree two as ordered terminals and all other vertices cubic. Every bridge separates the terminals. Replacing an edge means deleting it and joining its two original endpoints to the two terminals of a disjoint piece. An induced matching is a set of disjoint edges such that no edge joins endpoints of two distinct members. The core itself may contain triangles. There is no bound on the number of direct edges.

## The input theorem, also for multigraphs

Use the local capacity criterion, notation and proof in fullseeds/Proof.md. A legal word gives the three incidence states at a cubic vertex. The states are numbered 0 through 21, with each state specifying a bit, a sum and an incidence capacity. Write \(C\) for the direct relation on two states. For a replacement we need only an entrywise lower bound for its exterior relation, in the direction in which the endpoint states are read. Different edges have disjoint interiors. Any successful solution on lower bounds gives a solution on the actual pieces.

Let \(\mathcal R\) consist of the 27 matrices from fullseeds/seed218.txt listed in that proof. Matrices are closed under transposition. The proof there gives a word assignment for any finite loopless cubic **multigraph** carrying a member of \(\mathcal R\) on each edge. We specify why it extends to parallel edges. Keep the vertex set and count incidences with multiplicity. Leave every two-cycle off the list of candidate cycles, even when both its edges are row 25. Each candidate therefore has at least three vertices, as used in the Hall count. An exterior two-cycle always works by the length-two check in fullseeds/check.py. In cycles(), the first iteration tests every second step, including the case (Q,25), against every minimal first step. Every ordinary path argument uses incidences separately. Independent choices at a common saturated neighbor are valid even for repeated contacts, because its complete word is fixed. No assertion in the selection of the independent set, the Hall count or the final directed choices requires distinct ordinary neighbors. If the multigraph is disconnected each component may be solved separately.

A graph with free incidences and degree three counting them also works. Cap each such incidence by a new edge to the subdividing vertex of a fresh copy of \(K_4\) in which a single edge has been subdivided once. Give each added edge an arbitrary matrix in \(\mathcal R\). Solve the resulting cubic multigraph and forget the additions.

## The local operation

Fix a direct edge \(uv\). Each of its endpoints has two arms, meaning edges on which pieces have been put. Label the outside vertices of these arms \(a,b\) at \(u\) and \(c,d\) at \(v\). These outside vertices are not endpoints of any direct edge. Distinct such configurations have disjoint central vertices and arm edges, although their outside vertices may overlap. In this section all four arm matrices \(I,J,K,L\) are directed **from outside toward the central edge**.

For the arms we use the 26 matrices formed by omitting records 3, 18 and 25 from \(\mathcal R\) and adjoining rows 29 and 30 in a14.txt. The program verifies that every oriented seed through order 14 contains a matrix on this list. The file a14.txt gives the two orientations of the 67 retained seed records for this smaller order bound. For the remaining edges one uses the full order-18 list \(\mathcal R\). More generally the theorem still holds for larger pieces whenever the indicated oriented lower bounds hold. Arm choices need not be closed under reversal, since the direction of every arm is specified.

Let \(O(X,Y)\) denote the possible third states of a legal word with first two states in \(X,Y\). Write \(I_x\) for row \(x\) as a set. Define
\[
 T(x,y,z,w) \iff C[O(I_x,J_y)]\cap O(K_z,L_w)\ne\varnothing .
\]
Here \(C[S]\) denotes the forward image. Thus \(T\) is sufficient for extending four states at \(a,b,c,d\) through the arms and the central edge. Its four arguments are distinct incidence positions even if two positions occur at the same outside vertex.

Test the three possible pairings of the four positions. A pairing works if one can assign matrices from \(\mathcal R\) to its two pairs such that every quadruple admitted by these two matrices satisfies \(T\). For example the straight pairing requires
\[
       A(x,y) B(z,w)\ \Longrightarrow\ T(x,y,z,w).
\]
When the paired positions are at different vertices, one can now delete \(u,v\) and their arms and replace them by two virtual edges with the chosen matrices on the paired positions. This keeps all outside incidences.

The program pairs.cpp checks these implications by deleting all matrix pairs that admit a forbidden quadruple. For the straight case it groups the 484 pairs of states on each side by their common \(O\) set. Every two groups having no compatible central states forbid the Cartesian product of their two lists of accepting matrix indices. For a crossed pairing it checks individual quadruples within those same forbidden groups. No other quadruple can violate the implication. Swapping the arms on either side or exchanging the endpoints of the direct edge permutes the pairing options, using transpose closure of \(\mathcal R\). Hence there are \(26\cdot27/2=351\) unordered arm pairs and \(351\cdot352/2=61776\) local cases with two such pairs. The straight pairing works in 61,726 cases. In each of the remaining 50 at least one crossed pairing works.

## Shared outside vertices

To avoid loops the program makes further checks. The core is simple, so \(a\ne b\), \(c\ne d\), but an outside vertex may occur on both sides. A straight pairing remains loopless. If some working crossed pairing remains loopless use it. Otherwise relabel arms so \(a=c\). The other two positions can coincide only by \(b=d\). The coinciding positions have a legal vertex word constraint. Eliminate them locally as follows.

Call a set \(S\) of states universal at one end if \(M[S]\) contains every state for every \(M\in\mathcal R\). In particular \(S\) is nonempty. If \(a=c\) and \(b\ne d\), test for a virtual matrix \(A\in\mathcal R\) on \(bd\) and a universal set \(S\) on the third incidence of \(a\) with
\[
 \forall s\in S,\ \forall(y,w)\in A,\quad
 \exists x,z:\quad (x,z,s)\text{ is a word and } T(x,y,z,w).
\]
For each of the 27 choices of \(A\) take the full set of allowed \(s\) and test universality. A successful case leaves a leaf at \(a\) with just its third incidence. For \(a=c,b=d\) instead require universal sets \(S,U\) on the two remaining incidences such that for each \((s,t)\in S\times U\) there are words \((x,z,s),(y,w,t)\) with \(T(x,y,z,w)\). Form the matrix of feasible pairs \((s,t)\). Take every intersection of its rows as a candidate \(U\) and all rows containing \(U\) as \(S\). Enlargement preserves universality, so these candidates suffice. All 66 one-vertex and 33 two-vertex tests pass. These counts are residual tests after the loopless pairing check.

Perform all local operations. An outside vertex used in a shared-vertex elimination loses precisely two incidences and cannot be used twice in this way. Its last incidence can be an arm in a different operation, in which case it ends on a virtual edge. Every remaining edge carries a member of \(\mathcal R\), whether original or virtual. The result is loopless and has cubic vertices and leaves with universal sets. Delete the leaves. Treat incidences at their cubic neighbors as free and apply the multigraph argument. Given a chosen state at a cubic neighbor, the leaf can be completed by universality. If two leaves are adjacent, fix a state in one allowed set and use universality at the other. The definitions of the local operations now give the missing words at all shared vertices and all central edges simultaneously, with all constraints respected. The capacity criterion proves the theorem.

## Reproduction

Use Python 3.10 or newer and g++ with C++20. Run

~~~text
python -B verify.py
~~~

This enumerates the order-14 seeds, regenerates a14.txt, recomputes the order-18 exterior relations from the stored seed list, runs the arbitrary-core local checks, and checks all local operations above. Set CXX to a compatible compiler if needed. The option --full first recomputes the order-18 seed list too, using the same source and order limit as fullseeds/recheck.txt. The two copies of export.cpp differ in the accepted number of seed lines. The output verified.txt records the default run. All checks use standard libraries alone.
