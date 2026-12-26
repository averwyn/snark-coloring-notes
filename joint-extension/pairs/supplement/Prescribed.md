# Prescribed saturated vertices and binary constraints

This extends the branch matching theorem. The split assumptions at degree-two vertices and the exclusion of direct triangles are unchanged. At leaves either split mask may be used, subject to the charge condition below. In the application with only \(P\times P\) substitutions there is no charge from a leaf.

## An extension test

Choose a set \(A\subseteq F\) with a prescribed bit \(c_a\) at each \(a\in A\). Require no pair edge inside \(A\), and opposite prescribed bits on every length-three chain inside \(A\). The pair edges outside \(A\) must form a matching. Here a pair edge means any edge of \(D[F]\), including those between \(A\) and its complement. The term *pair* below refers to a surviving pair outside \(A\).

For each chain from \(a\in A\) to a vertex outside \(A\), impose one of the following rules at its outside incidence. A charge means that a mixed incidence must receive capacity at least three. An uncharged position carries no capacity condition.

| Chain length | Outside bit | Charge |
|---|---|---|
| 1 | \(c_a\) | no |
| 2 | \(1-c_a\) | yes |
| 3 | free | no |
| 4 | \(1-c_a\) | no |
| 4, alternative | free | yes |
| at least 5 | free | no |

Only single vertices outside \(A\) may receive fixed bits. At a single vertex with exactly two fixed bits they must be opposite. At one with all three bits fixed they must be nonconstant. A chain from a leaf is free. Charge its position if it has length one and the leaf carries \(P,Q\) or \(Q,Q\).

For the second stage a vertex outside \(A\) is eligible if all its positions other than its possible surviving pair edge are either charged or on length-three chains between vertices outside \(A\). Choose a maximal independent set of eligible vertices with respect to surviving pair edges and these length-three chains. Saturate it, discard all its charges, and group the remaining pairs as in the branch matching proof. A vertex with two original length-three positions or other charged positions on one side of a surviving pair must have lost at least one of them if both sides remain unselected. Indeed that side was eligible, and its only possible selected neighbor was across one of those length-three chains. The same argument holds at an unselected single vertex with all three positions of this kind. Thus the graph of remaining length-three chains between unselected vertices has maximum degree two even counting the charges as extra positions.

Require that each component of this last graph has at most one charge. This is automatic if there are no charges. It suffices to check at most one charge per component even before the second stage, using both length-three and pair edges on the vertices outside \(A\). With these conditions the expanded graph satisfies the five-vertex bound.

## Proof

The length conditions between vertices in \(A\) follow from the tables of the branch matching theorem and the fact that \(T_3\) admits opposite saturated bits. Every chain from \(A\) to a leaf admits the prescribed saturated bit. All entries of the table above follow from the chain relations. A second-stage selected vertex with a fixed or free position facing \(A\) can have only a charged length-two or charged length-four position there. Both allow arbitrary saturated pairs, so the fixed-bit requirement for a length-two position is dropped at a newly saturated vertex. The same applies to charged leaves. Its saturation bit remains free for its possible mate, which had no first-stage fixed bits. Every vertex with an uncharged prescribed or free position is excluded from second-stage selection.

Orient the residual length-three chains as in the original proof, orienting away from any charged end of a path and counting the charge itself as a mark. Use the same capacity assignments. For bit constraints, first regard a pair as a four-incidence vertex of prescribed odd parity. An unselected mate of a second-stage selected vertex has two free bits. Use the following rules for every other single vertex.

* With zero fixed bits, use the original nonconstant condition on three positions.
* With one fixed bit \(c\), use odd parity on the other two positions. There is an extra option of using \(1-c,1-c\) instead.
* With two fixed opposite bits, the remaining position is unconstrained.
* With all three fixed bits there is no residual position.

In this list the two bits at a mate of a selected vertex are unconstrained by its vertex equation. Each still has to satisfy the sign of its chain, if it has one. Similarly, fixed bits are removed from the signed graph, without leaving free positions in their place.

A component with a free position or an unconstrained vertex is solvable by the original tree argument. A closed component containing a nonconstant three-incidence vertex is solvable by the original cycle argument. Vertices of degree two with odd parity fit that argument because they give bijections, and degree-three vertices remain the only odd vertices.

In a closed component with just two- and four-incidence parity vertices, the sole consistency condition is that the sum of prescribed parities equal the sum of edge signs modulo two. If it fails and a two-incidence vertex is present, change the parity to zero at one such vertex. A spanning tree now gives a solution. Complement every residual bit of this component if necessary to make the two equal bits there both \(1-c\). This operation preserves every edge sign and all the other parities, since every degree is even. It leaves the fixed bits outside the signed graph untouched.

Finally a closed component containing only four-incidence vertices is exactly of the original kind. It cannot touch \(A\), as a crossing to \(A\) would have left either a free bit or a fixed position, the latter forbidden on a pair. Nor can it carry a leaf charge. The original six repairs therefore apply without alteration.

## A structural consequence

Suppose \(D[F]\) consists of isolated vertices, edges, three-vertex paths, and stars with three leaves. Choose the centers of the paths and stars for \(A\). All vertices outside \(A\) with a direct contact to it are single vertices receiving exactly one such bit. Suppose the one remaining incidence of each path center runs to a leaf, to another center by any chain of length at least two, or to a noncenter by a chain of length three or at least five. The length-three chains between centers form a matching, so opposite saturated bits exist on them. All other chains between centers allow both saturation bits independently. There is no charge or additional fixed position from the centers. Under the original \(P,P\) requirement for leaves adjacent to \(F\), the conclusion is unconditional for these configurations, including any mixture of the listed components.

In particular the direct graph on \(F\) may consist of arbitrarily many three-leaf stars and arbitrary disjoint edges and isolated vertices, with no further restrictions on the chain lengths.

The additional local assertions are checked by Prescribed.py.
