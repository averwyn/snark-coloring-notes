# Orientation witnesses at the nonbipartite piece

Assume the hypotheses and notation of *Reduction of arbitrary bipartite tails*. Write \(a,b\) for the two terminals of \(K\). Both are unmarked in \(K\). The tails \(L_a,L_b\) may be empty. Say a tail is **even** if its two boundary vertices have the same bipartition color and **odd** otherwise, with the empty tail taken to be odd. This convention gives the correct parity of the distance from the terminal of \(K\) to the terminal of \(H\), since a nonempty tail is joined by a bridge and an empty tail contributes distance zero.

The following results use the one-edge theorem and its proof in *A single edge whose deletion makes the block bipartite*, and the independent-terminal lemma in the bipartite deletion proof. Throughout let \(f\) be an edge of \(K\) whose deletion makes \(K\) bipartite. Write \(A,B\) for the parts of \(K-f\), with both ends of \(f\) in \(A\).

## Movable exceptional edges

If some such choice of \(f\) gives equal colors for \(x,y\) in \(H-f\), the one-edge theorem on \(G\) settles the terminal alternative. Hence suppose this never happens. In particular \(a,b\) cannot be incident with any such \(f\). Indeed if \(a\) is such an endpoint, flip the color of \(a\) and its entire tail. The other edge of \(K\) at \(a\) becomes the unique monochromatic edge of \(H\). The colors of \(x,y\) change from different to equal. The same reasoning applies to any two-edge cut of \(K\) containing \(f\) that separates \(a,b\). Flip a shore and its tail.

## A precise consequence of the one-edge proof

There is a feasible assignment in \(K\) with the following properties. On the two terminals either use the color \(A\) for mixed vertices and \(B\) for saturated vertices, or use the reverse rule. Each mixed terminal is isolated among mixed vertices, so its free position can take four units. The only exception allowed is when \(K\) has no marks and \(a,b\in B\). Then the reverse rule may give one terminal on a mixed three-vertex path. We may insist in advance that either specified terminal is off that path. The other mixed terminal merely requires a free position with no input condition.

Here is the verification, since the one-edge theorem alone only controls a single exit. Use the ordinary one-edge construction in \(K\) with the two terminal positions treated as available free positions. All other marks have their prescribed input. The graph \(K\) is simple bridgeless and triangle-free. It has at least two degree-two vertices. Neither \(a\) nor \(b\) lies on \(f\), by the preceding reduction.

* In the initial construction only \(f\) is a mixed edge. This includes the case of a marked endpoint of \(f\). If its two endpoints are both marked \(P\), failure of the one-row test would put their remaining neighbors in a tight subgraph. Adding the endpoints of \(f\) leaves at most one outgoing edge. Bridgelessness forces the whole graph, which has room for only one more free position in that case. This cannot accommodate the two terminals.
* For a failed four-contact row with two tight subgraphs each containing both contacts of one endpoint, the construction reverses one tight subgraph and that endpoint of \(f\). Neither terminal is inside, since all three spare positions of the subgraph are edge positions. Its third edge \(zh\) replaces \(f\) as the sole same-color edge after this reversal. Thus neither terminal lies on \(zh\). The assignment uses the original terminal statuses, and \(zh\) is the only mixed edge.
* If each tight subgraph contains one contact at each end of \(f\), its remaining position and the remaining position of the other subgraph are either both edges or both free. In the edge case the one-edge proof applies to the exterior, which contains both terminals and hence at least two ports. The final construction reverses the terminal statuses. The possible mixed three-vertex path lies entirely inside the union of the subgraphs and the two endpoints of \(f\). In the free case the two remaining positions must be exactly the two terminals, so \(K\) is unmarked and \(a,b\in B\). The one-edge proof permits selecting either endpoint of \(f\) as center of the three-vertex path. Since the four contacts at \(f\) are distinct, we can avoid a specified terminal. This proves the exception as stated.

On an isolated mixed terminal, two equal internal bits force a minority exposed bit, while two unequal bits allow either majority bit. The internal bits at any saturated vertex all agree. An entire assignment can be complemented without changing any status, type or capacity.

## Bridge consequences

The terminal alternative holds in each of the following cases, for arbitrary orders of the nonbipartite piece and the attached tails.

1. Both tails are even.
2. Both tails are odd and both have a mark.
3. One tail is even, the other odd and the odd tail has a mark.
4. One tail is even and the other odd, and an orientation witness as above has both \(a,b\) mixed. This includes the exceptional three-vertex path case.
5. Both tails are odd and the tail at the mixed terminal of an orientation witness has a mark.

For the proof assume the movable-edge reduction did not already finish the problem. Thus \(x,y\) have distinct colors in \(H-f\). When both tail parities agree, \(a,b\) are in opposite parts of \(K-f\). Write the statuses of an orientation witness as \(S,Q\), using \(S\) to mean saturated. The mixed terminal is isolated. If both tails are even, both corresponding \(Y\) sets accept saturated states of both bits. At the mixed terminal \(Y\) accepts at least one bit of either type with capacity four. Complementing the witness if necessary proves case 1. If the tails are odd instead, both \(X\) sets accept saturation. The \(X\) at any marked tail accepts either bit of either mixed type with capacity four. This proves cases 2 and 5.

For tails of different parities, \(a,b\) are in the same part. If both are saturated, the even tail accepts either saturated state in \(Y\). If the odd tail has a mark, the independent-terminal lemma on that tail makes its two boundary vertices mixed. Complement to set its outer free bit zero. Thus its \(Y\) contains at least one saturated state, so we can finish by complementing \(K\) if necessary. If both terminals are mixed, insist that the one at the even tail is isolated. The odd tail accepts all mixed states of at least one bit in \(Y\); complement the witness to meet this condition. At the even tail, if the two internal bits are equal, its \(Y\) accepts the forced minority bit of capacity four. Otherwise it accepts at least one majority bit of capacity four and we can choose that bit freely. This proves cases 3 and 4.

For example, if \(a,b\in A\) and the two tails have different parities, case 4 holds whenever the initial orientation succeeds. It also holds if the failure is paired with two contacts at one end. A split pair of tight subgraphs with a reversal of the entire exterior remains to be considered separately. If an exceptional edge \(f\) can be chosen incident to a mark, then case 4 always applies for tails of different parities. If \(a,b\in B\), move \(f\) across its marked endpoint of degree two in \(K\). The new defect is in the color of \(a,b\), and it still has a marked endpoint. Thus the initial assignment succeeds with both terminals mixed.

In particular every remaining counterexample having a bridge must have at least one empty or unmarked odd tail. This last conclusion is only a necessary condition. It includes chains with one nonempty even tail, and also chains made of unmarked bipartite links with all marks inside \(K\).
