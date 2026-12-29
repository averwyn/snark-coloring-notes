# One repeated pair among the four positions at the terminal

Use the setting of Zero.md. Suppose the four positions of \(F\) lie in four distinct maximal tight parts. Suppose one maximal tight part \(C\) contains two positions of \(W\), with vertices denoted by \(a,a'\), possibly identical. The other two positions have vertices \(b,c\) in distinct maximal parts outside \(C\). The two contacts of \(y\) lie in distinct maximal parts by bridgelessness of \(H\). A named vertex may also stand for its position, part or spin as appropriate.

**Theorem.** If some ordinary assignment inside \(C\) has \(a=a'\) in spins, the terminal alternative holds.

We work in the contracted system of phases of maximal tight parts as in Zero.md. Every expansion of a collection of phase components has difference equal to the sum of their differences and captures all the positions in their parts. The difference of an intersection including two distinct maximal parts is at least two. Indeed every nonempty incidence subgraph has positive difference, and one of difference one would be connected and tight. Incidence subgraphs need not be connected.

## Three exclusions

* A subgraph of difference at most three cannot contain all of \(F,W\). Its at most nine slots would leave at most one edge out on adjoining \(u,v,p,q,x\), with \(y\) still outside. In the same way a subgraph of difference two cannot contain \(W,Y\), since adding \(p,q,x,y\) closes a component missing \(u,v\).
* We may exclude a subgraph \(D\) of difference two containing all four positions of \(F\) and the two at \(b,c\). These use all its slots. Make \(F\) odd using the incidence lemma inside \(D\), possible since the four positions belong to distinct maximal tight parts. Then \(D\cup\{u,v\}\) is unmarked with only two edges out, its inside ends \(b,c\) saturated. They must go to different vertices of \(p,q\), since adding a common neighbor would give a bridge in \(H\). The region lemma, including the equal-spin variant, applies. Neither contact of \(Y\) can lie here since no slot remains. The region is connected, since any separate component would need at least two edges out. This proves the terminal alternative in the excluded case.
* We may also exclude a subgraph \(D\) of difference two containing \(C\), both \(Y\) positions and two positions of \(F\). All six slots are used. Hence its incidence system and the remaining system are independent. Use the chosen assignment with \(a=a'\) within \(C\) and impose a split pair on \(Y\) by one row on the phases in \(D\). The two \(Y\) positions belong to distinct parts. The resulting product on the two \(F\) positions in \(D\) determines the required product on the other two, realizable by one row in the remaining system. The contacts \(b,c\) are in that remaining system. If they differ, \(W\) is odd. If they agree, complement the remaining system to make all four positions of \(W\) constant. In either case \(F\) is odd and the split pair at \(y\) accepts the required exit spin. Here and below expanded phase subgraphs contain their maximal parts whole.

## Two possible obstructions for a chosen contact

Fix the stated assignment within \(C\) and arbitrary internal solutions in the other parts. Choose a contact \(j\) of \(Y\) outside \(C\). At least one exists. Request the following three rows, adjusting right sides for the chosen internal spins:
\[
           bc=-1,\qquad a j=+1,\qquad \prod F=-1 .
\]
The supports in phase coordinates are \(\{b,c\},\{C,j\}\) and the four parts of \(F\). Success gives an odd \(W\) with majority \(a\), so \(t=-a\) works at \(x,y\) and the defect is legal.

We claim failure of the rank test implies at least one of the following alternatives.

1. A subgraph of difference two contains \(C,b,c,j\).
2. There are two disjoint subgraphs of difference two. The first contains \(C,j\) and two of the positions of \(F\), the second contains \(b,c\) and the other two positions of \(F\).

In counting, remember the nine positions of \(W,F\) and the chosen position \(j\) of \(Y\). The part \(C\) carries two of the counted positions even though its phase occurs in only the second equation.

If the rows are dependent, the size-four row must be the sum of the two size-two rows. Thus their supports are disjoint and taken together are exactly the four parts at \(F\). Taking the two pairs of parts separately gives alternative 2.

Suppose the rows independent. Write \(d\) for the dimension of row combinations even on every component of a violating subfamily. The tight components can only be singletons. Thus \(d=1\) cannot give a violation.

If \(d=2\) there is one component of difference two and all others are singletons. Every nonzero coefficient column on the singletons is the same, by orthogonality to the two-dimensional space. At least three counted positions occur on these singletons, and they must come from at least two parts, since adding just one part to the component of difference two cannot cover \(W,F\) by the first exclusion.

* If the common column involves neither size-two row, the component contains \(C,b,c,j\), giving alternative 1.
* If it involves the first size-two row, both \(b,c\) are outside. They cannot both meet the second row, so neither meets it. Both carry an \(F\) position to supply at least three counted positions. Taking those two parts and the component of difference two gives alternative 2.
* If the common column involves the second size-two row, both \(C,j\) are outside and neither meets the first row. Either both carry an \(F\) position and we have alternative 2, or the component of difference two contains \(b,c\) and all four positions of \(F\), already excluded.

If \(d=3\), every used part belongs to a nonsingleton component. A single component of difference at most three is excluded. Thus there are two components of difference two. Each size-two support lies in a single component. If together, this gives alternative 1. If separate, the four positions of \(F\) are evenly distributed on each component. They cannot all be with \(C,j\) since that requires seven slots, and cannot all be with \(b,c\) by the region exclusion. Thus alternative 2 holds.

## Comparing the two choices

If one \(Y\) position lies in \(C\), either alternative for the other would give a subgraph of difference two containing \(W,Y\) or containing \(C,Y\) and two positions of \(F\). These were excluded. Hence assume both positions \(j,k\) lie outside \(C\).

If alternative 1 holds for both, the two subgraphs intersect in at least \(C,b,c\), so their union has difference at most two and contains \(W,Y\), impossible. If alternative 1 holds for one choice and alternative 2 for the other, take the first subgraph and the subgraph in alternative 2 containing \(b,c\). Their intersection has difference at least two. Their union therefore has difference at most two and would capture at least seven positions, namely \(W\), the first chosen position and two of \(F\).

It remains that alternative 2 holds for both choices. Write \(J_j,J_k\) for the two subgraphs containing \(C\), and \(K_j,K_k\) for the respective companions containing \(b,c\). Let \(F_j,F_k\) be the two-element subsets of positions of \(F\) assigned to \(J_j,J_k\), respectively.

If \(J_j,J_k\) share any part other than \(C\), their union has difference at most two and contains \(C,Y\) and at least two positions of \(F\), impossible. Thus any common position of \(F_j,F_k\) must lie in \(C\), which can hold at most one. The union \(K_j\cup K_k\) has difference at most two since the intersection contains the two distinct parts of \(b,c\). If \(F_j,F_k\) are disjoint, this union contains \(b,c\) and all of \(F\), excluded by the region lemma. If their intersection is a single position, the union captures \(b,c\) and the three other positions of \(F\). Adding the tight part \(C\) now gives difference at most three containing \(W,F\), again excluded. This proves the theorem.

## When the repeated pair is always opposite

Here is a further necessary condition in the case left by this theorem. Assume \(a=-a'\) in every ordinary solution of \(C\), and that the terminal alternative fails. Then at least one of these subgraphs exists.

* A subgraph of difference two contains \(b,c\) and both positions of \(Y\).
* A subgraph of difference three contains \(b,c\), both positions of \(Y\) and all four positions of \(F\).

All subgraphs may be chosen as unions of whole maximal tight parts and additional triples. For this assertion we use the first two exclusions only, which do not assume \(a=a'\).

For each contact \(j\) of \(Y\) try to impose \(b=c=j\) and odd parity on \(F\). This suffices since \(t=-b\) works. If \(j\) is in either of the two parts of \(b,c\), their two parts alone give a subgraph of difference two containing \(b,c,j\). Otherwise the equalities are two independent phase equations on three parts, and the four-position row is independent of them. In a violating subfamily let \(m\) be the number of components meeting these three parts. The subspace of combinations even on every component from the two equality rows has dimension \(3-m\). Indeed their span is the full even space on three coordinates.

If no combination involving the \(F\) row is even on every component, the rank violation implies that the sum of the differences over the \(m\) components is less than three. Otherwise the sum is at most three. If the sum is exactly three, all remaining components must be singletons, and none can meet \(F\) since their \(F\) positions are in distinct parts. Thus either a subgraph of difference two covers \(b,c,j\), or a subgraph of difference three covers \(b,c,j\) and \(F\).

Repeat for the second contact of \(Y\). The two resulting subgraphs have intersection of difference at least two since they both capture \(b,c\). If they both capture \(F\) as well, the intersection has difference at least three by the region exclusion. The union therefore has the claimed size bound, with \(F\) captured whenever a difference-three subgraph was used. A union of difference two already gives the first outcome.

In the second outcome the part \(C\) is outside the subgraph, since all ten positions require at least ten slots. Adjoining \(C\) and the six named vertices \(p,q,x,y,u,v\) leaves only two spare positions, one each on the subgraph and on \(C\). Either the entire graph has been exhausted with exactly two marks on the variable side, or the remaining graph is an even bipartite tail on the other side of a two-edge cut. In the latter case it is connected and all its bridges separate its boundary vertices, by bridgelessness of \(H\).
