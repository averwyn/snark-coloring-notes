# Two common parts in the adjacent case

Use the same seven positions. Suppose that \(W,D\) are each internally distinct in the phase system and have just two common parts. Use \(s_1,s_2\) for the common spins as read at \(W\), and \(I,J\) for its private spins. Write \(G\) for the private part of \(D\), \(g\) for its spin there, and
\[
                       d=\delta s_1s_2g ,
\]
where \(\delta\) is the product of the two within-part ratios.

**Theorem.** The terminal alternative holds in this case.

## A forced separation at the private part

Use the reservation test of Adjacent.md on \(G\), with negative product on the four \(W\) positions. A single restored obstruction of difference two would contain all seven slots. This is impossible. Thus in a failure there are two restored subgraphs of difference two, meeting precisely in \(G\), and each carries two \(W\) positions. Each uses one triple incidence of \(G\).

Now reserve the part of \(I\). The second reservation test asks for
\[
                   d s_1s_2J=-1,\qquad\text{that is,}\qquad
                   \delta gJ=-1 .
\]
Failure gives a subgraph of difference two containing \(I,J,G\), as a row on two distinct phases cannot split between two shortened tight components. Hence the two private positions \(I,J\) must lie in the same restored subgraph of the first failure. Otherwise this new obstruction intersects each restored subgraph in two phases, giving a common difference-two enlargement containing all seven positions. Call the first restored subgraphs \(P,Q\), with \(I,J\) in \(P\) and the two common parts in \(Q\). In \(Q\) the six spare slots are exactly the four occurrences of the common parts and the two remaining positions of \(G\). The latter are the private contact and the edge leading into \(P\). In particular each common part has precisely one ordinary triple incidence inside \(Q\).

The union has difference three. After expansion and the addition of \(x,p,u,a,b,c\) we have the two-slot region of RepeatedW.md. Its two spare slots belong to the side of \(P\) away from \(G\). Thus in forward assignments the two systems can be solved independently subject only to agreeing on the pattern and phase of \(G\). Any exterior supports the two outgoing saturated spins.

## Reducing the common parts

Either of the following conditions suffices for the four-out-of-five test.
\[
\begin{array}{ll}
 I=J=-\delta g,&\text{at least one of }s_1,s_2\text{ equals }I,\\
 I=-J,&s_1=s_2=\delta g .
\end{array}                                                   \tag{6}
\]
Each of \(I=J\) and \(I=-J\) is available in \(P\) by one row, with any fixed internal patterns. Given the phase of \(G\), either one of \(s_1,s_2\) can be prescribed in \(Q\) by the same rule and complementation. Therefore both common ratios are fixed in all patterns in a failure. Otherwise solve \(I=J\) first, choose \(\delta\) to fit the first line and prescribe \(s_1=I\).

Use \(I=-J\) and the second line of (6). As in ThreeShared.md, each common part must be a singleton. In detail, prescribe the other one together with the phase of \(G\). If the remaining part can vary its third sign freely for fixed designated spins, this completes the prescription. If its signs are rigid, all are equal. A nonsingleton can then be changed at the third contact by the local change of Section 15 of Fixed.pdf when the remaining triple would be constant. Thus both common parts are literal and \(\delta=+1\).

Remove these two vertices and the expanded part \(G\) from the expansion of \(Q\). All remaining free positions are on the old triple side, three in total. The remaining graph is a tight piece in the reverse direction. Indeed every component contributes positive difference on that side, by the degree count and the exclusion of a closed component. If it has more than one vertex, Corollary 2 of Fixed.pdf accepts the three prescribed inputs with all three contact vertices mixed. This permits the second line of (6). Hence we have a single triple \(h\), adjacent to the two literal vertices and to the contact of \(G\) on this side.

The input from \(G\) to \(h\) must always equal \(g\) in patterns. Otherwise choose such a pattern, impose \(I=-J\) in \(P\), and take \(s_1=s_2=g\). Finally \(G\) itself must be a singleton. To see this, prescribe \(I=J\) in \(P\) and try to set \(g=-I\). Its only ordinary incidence in \(P\) can again be met by third-sign freedom or, in a nonsingleton rigid part, the same local change. On the side of \(Q\) set \(s_1=I\), already making \(h\) nonconstant and completing the first line of (6).

## The remaining four layouts

Thus the three vertices \(v,m,n\) are literal and all adjacent to \(h\). Call the private one \(g\) as well, and let \(k\) be its neighbor toward \(P\). The other two vertices attach to the \(W\) branches. Up to symmetry we have four layouts. The private vertex is \(v\) or \(m\), and the two attachments either both go to \(b\) or go one each to \(b,c\). In the second case use the order of the two remaining letters in the list \(v,m,n\) to choose the one going to \(b\) first.

Use the opposite orientation outside the local edges. These edges are
\[
              xp,\ xu,\ ua,\ uv,\ pb,\ pc,\ am,\ an,\ hv,\ hm,\ hn
\]
and the two indicated attachments. Every branch receiving a private \(W\) position is saturated. Include each such branch among the exterior \(A\) variables, leaving its local incidences unused. Saturate also \(k\) and the other exterior \(A\) vertices. Use the ordinary isolated mixed triples on the exterior \(B\) side, apart from \(y\) and any marks. The vertex \(y\) is exterior, including the possibility that it supplies a private \(W\) position. When the private positions lie at different branches, set \(b,c\) opposite by one row. A tight obstruction cannot contain both variables, since each has at least two unused slots. When they both lie at \(c\), leave \(b\) for the local calculation. In either case choose any exposure making \(y\) mixed.

Give \(x\) this same exposure and \(g\) the spin of \(k\) at its last position. Require \(x,g\) mixed. For each of the four layouts the listed local edges can now be filled for either exposure, either spin at \(k\), and either choice of the prescribed branch signs. TwoShared.py checks all \(32\) signed boundary cases by enumerating the edge spins and verifying the mixed path budgets. No internal vertex of the calculation carries a mark. This proves the theorem.
