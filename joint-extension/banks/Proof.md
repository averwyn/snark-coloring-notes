# Forests of three-terminal pieces

Use the conventions for \(M,P,Q\) and \(\mathcal P_5\) in the rooted block theorem. All pieces below are disjoint. A port is one free incidence. A legal solution gives one of the 74 words at each vertex. The **offer** of a piece at a designated output port is the set of states at the other end of a direct edge to that port, with the input offers at all other ports enforced.

A **bank** has three ordered distinct degree-two terminals and all other vertices cubic. It is connected, simple, triangle-free and has at most 15 vertices. Every bridge separates the three terminals into two nonempty groups. Place a free incidence at each terminal. These are the banks from the three-link supplement of the companion paper.

**Corollary for the rooted block theorem.** A block with exactly three ports and at most 15 vertices needs no bound on the number of vertices of degree three. With \(P\) on two of the three ports the third offer includes \(T=4126653\supset P\). In particular, the bound on cubic vertices inside such a block rises from eight to twelve.

## A more general assembly rule

Use the masks
\[
 A=3729201,\quad B=3733425,\quad U=3991353,\quad J=4097085,
 \qquad {\cal L}=\{A,B,U,J\}.
\]
We have \(A\subset U\subset P\subset T\). A table piece has an exterior relation containing a row of any of the three files in the rooted block supplement. Orientations are arbitrary.

**Theorem.** Take a graph of nodes with the following possible nodes.

1. A bank.
2. A single vertex with three free incidences.
3. A connected triangle-free simple bridgeless block with at least two ports at distinct degree-two vertices, all other vertices cubic, and at most eight cubic vertices.

Join all ports in pairs, either directly or through two-terminal pieces. Assume the resulting graph is simple and cubic. Designate some links for splitting. Each must contain the chosen product of its two offers in its exterior relation. The remaining links must form a forest on the nodes. Each such forest link can be direct or a table piece, independently.

Choose split offers by these rules.

* At a bank allow any member of \({\cal L}\) on each split incidence.
* At a single vertex allow any member of \({\cal L}\) on each split incidence, using \(A\) at most once there.
* At a node of kind 3 use \(P\) on each split incidence.

Then the result has \(\mathcal P_5\). If nodes of kind 3 are absent, one may additionally use \(Q\) on one split incidence per bank provided all its other split incidences use \(U\). In particular, an available \(P\times P\) rectangle works under the basic rule by using \(U\) at a bank or a singleton and \(P\) at a node of kind 3.

For example, choose any spanning tree of a cubic graph and expand every vertex to a bank. The tree links can be direct or arbitrary table pieces. The other links can use any \(P\times P\) replacements. The number of banks is unbounded, and each bank may contain many adjacent vertices of degree three. No Tait condition is required. The resulting theorem applies to a triangle-free snark whenever the assembled graph separately has the defining properties.

## Verification and proof

For a mask \(X\) let \(S_X=\{i:M[i]\subseteq X\}\). All the masks in \({\cal L}\cup\{P,Q\}\) have \(M[S_X]=X\). For a bank with inner ternary relation \(I\), its offer on port 3 under \(X,Y\) is
\[
   M[\{k:(i,j,k)\in I,\ i\in X,\ j\in Y\}].
\]
Equivalently, restrict the first two coordinates of the exterior tensor \(M^{\otimes 3}I\) to \(S_X,S_Y\) and project onto the third coordinate. Consequently, the inclusion tests on the exterior tensors in the bank enumeration preserve every offer needed here.

The computer check gives the following results for every ordered bank.

* For inputs \(P,P\) the offer contains \(T\).
* For arbitrary \(X,Y\in{\cal L}\) the offer contains \(T\).
* With inputs \(U,Q\) in either order it contains \(U\).

For a single vertex, the offer \(M[O(X,Y)]\) is full for any \(X,Y\in{\cal L}\) except \(X=Y=A\). For a node of kind 3 the rooted block theorem gives an offer containing \(P\) under inputs containing \(P\).

We also need transmission across a table piece. For every supplied row \(R\), in either direction, \(R[S_U]\supseteq T\). Suppose a child node has feasible inner output mask \(L\) and its direct offer \(M[L]\) contains \(U\). The true relation of the table piece is \(D=M I' M\) for some inner relation \(I'\). Since \(M[S_U]=U\subseteq M[L]\),
\[
       D[L]\supseteq D[S_U]\supseteq R[S_U]\supseteq T .
\]
This step uses the true factorization of the edge relation. It requires only the specified lower row for the last inclusion.

Root each tree of the forest arbitrarily. Under the basic rule propagate \(P\) from children to parents. At a bank or singleton use the contained \(U\) offer from each child. All available tests apply, and even the smallest direct output under the basic rule contains \(P\). If using the version that admits a \(Q\) at a bank, propagate \(U\) throughout instead. A nonroot bank with \(Q\) then has \(U\) at the other input, as required. A table link always preserves the propagated offer by the preceding calculation.

At a root bank with \(Q\), use that incidence as the output. At any other root bank or singleton choose any incidence for this role. The other two inputs give an offer containing \(T\), and \(S_X\cap T\ne\varnothing\) for every mask \(X\) that can occur on the chosen incidence. Prescribe an exterior state in this intersection to satisfy \(X\). At a root of kind 3 all its ports have offers containing \(P\), so the analogous assertion uses \(P\cap S_P\ne\varnothing\). Finally choose the child solutions agreeing with the states just obtained and realize the split rectangles independently. This proves both forms of the theorem.

## Reproduction

Run `python -B banks/check.py` from the main verification directory. Python 3.10 or later and a GNU-compatible C++20 compiler with unsigned 128-bit integers are needed. The program uses `Mixed.zip` and the three tables in `blocks`. It extracts `links/three.cpp` and `links/profiles.txt` into a temporary directory and regenerates the 6,110 ordered representatives. The graph generation, length indexing and containment argument are detailed in `links/ThreeLinks.md` in that archive. The script converts mixed lengths \(l\) to capacities \(5-l\). It checks 97,760 ordinary ordered input pairs and 12,220 with \(Q\), in addition to the original \(P,P\) case. The supporting log is `verified.txt`.

