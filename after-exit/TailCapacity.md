# Capacities over a chain of bipartite pieces

**Theorem.** Suppose \(H\) as in Theorem 1 has a bridge. Then either \(r\) can be saturated or **both** mixed types at \(r\) have capacity four. Without assuming a bridge we still obtain a majority witness of capacity at least three whenever \(r\) cannot be saturated.

## Notation and two tail properties

Sections 14 and 15 allow us to assume that \(H\) is nonbipartite and that \(G\) cannot be made bipartite by removing at most one edge. All bridges of \(H\) separate the two terminals. The bridgeless pieces occur in a chain, exactly one of which, \(K\), contains every odd cycle. Write \(a,b\) for the two distinct boundary vertices of \(K\). They have two neighbors in \(K\), one free position each, and no mark. In the absence of bridges put \(K=H\) and use the original terminals. The parts of \(K-uv\) are \(A,B\), with \(u,v\in B\). No possible choice of exceptional edge is incident with a boundary vertex. Indeed flipping that vertex together with its tail would move the defect to its other edge in \(K\) and put the two terminals of \(H\) on the same side, contrary to our assumption on \(G\).

Each tail attaches to \(K\) by a single edge, from its near end to the corresponding boundary vertex. Its far end is a neighbor of \(r\). Say a tail is odd if its two ends have opposite bipartition colors, and even otherwise. An empty tail is odd. An even tail can be a marked singleton. A mark is an ordinary prescribed input, never a free position. The far ends are on opposite sides in \(H-uv\), so the two boundary vertices of \(K\) have opposite colors if and only if the tail parities agree.

Here are the properties used to saturate \(r\). An accepted state is always a state **on \(K\)** for which the tail can present a mixed far end with bit zero toward \(r\). We use the tail estimates of the one-edge supplement and the balanced-piece theorem in Section 3 of Fixed.

* A nonempty odd tail accepts every mixed state. With marks this is the opposite-color estimate. Without marks use the balanced-piece theorem to saturate the near end with the specified bit and make the far end mixed with bit zero. Moreover some saturated state is accepted. Indeed the opposite-color corollary of the two-mark theorem in the one-edge supplement makes both ends of the tail mixed. Complement to expose zero at its far end. An empty tail accepts every mixed state of bit zero.
* An even tail accepts both saturated states. It accepts either bit of the minority type at capacity four, and some bit of the majority type at capacity four. At capacity three it accepts both minority bits and at least one majority bit. These are statements about separate assignments.

If two states are accepted simultaneously, one on each boundary position of \(K\), give \(r\) bit zero throughout. This saturates \(r\). Complementation of an assignment of \(K\) preserves all types, capacities and input sets.

## Opposite colors in the central piece

Name the boundary vertices so that \(a\in B,b\in A\). For a defect with two marked ends, move the defect along the degree-two chain until at most one end is marked, renaming classes and ends if necessary. As in Section 1, a separate cycle and a defect meeting a boundary vertex are both excluded. We use the following construction, including for \(K=H\).

We can make \(a\) isolated mixed with its other two inputs split or constant, as prescribed. The exposed bit at \(a\) is free in the split case. For cubic defect ends this is the construction in Section 17 of Fixed, under opposite colors in the central piece, before any tail is used. In that argument the two-position row at \(a\) and a defect row of length four cannot fail together by the spare slot at \(b\). For a repeated pair, two failed trials would exhaust all six slots, again losing that spare position. The two-pair construction retains the part facing \(a\) when there is one. With one marked defect end the edge \(uv\) costs no row. Saturate \(A\) and prescribe the product at \(a\) by a single row. Its two neighbors are in different tight parts, since otherwise adjoining \(a\) would isolate the resulting piece or leave one edge toward the defect. No other vertex needs the exposed bit of \(a\).

For two even tails, the orientation witness of the one-edge supplement already gives exactly one isolated mixed and one saturated boundary vertex, since they have opposite colors. Complement to fit the mixed type at its tail. The other tail accepts either saturated bit, giving saturation at \(r\).

Now let both tails be odd. If the tail at \(b\) is nonempty, request a split at \(a\). The state at \(b\), up to complementation, is accepted. The spin at \(a\) can still be chosen as required, even for the empty tail. Thus \(r\) can be saturated.

Suppose only the tail at \(a\) is nonempty and \(r\) cannot be saturated. In **each** of the two constructions at \(a\) the vertex \(b\) must then be saturated. Otherwise complement to give zero at \(b\) and use the acceptance of every mixed state at \(a\).

In the tail at \(a\), saturate the color class of its far end and leave the near end isolated mixed. Complete ordinary triples as usual, with the near position free. If the near end has a mark, it can choose the marked bit as well. Fix the two inputs at the near end other than the joining edge. First note whether this pair is constant, and choose the construction on \(K\) accordingly. After fixing that assignment we may complement the tail, prescribing either relative bit at the saturated far end. The choice whether this pair is constant is unchanged.

* For a constant near pair use the split construction at \(a\). The near end has a forced minority bit. Select that same bit as a majority at \(a\).
* For a split near pair use the constant construction at \(a\). The minority bit at \(a\) is forced. The near end can take that same bit as a majority.

This matching of bits does not require complementing \(K\) after the relative sign of the two saturated ends has been chosen. A marked near end has at least two units available, and \(a\) has four, so the joining edge fits. Both relative signs of the saturated ends have now been realized. Upon restoring \(r\) they give the two isolated types, as claimed.

If both tails are empty and \(r\) cannot be saturated, use the split construction. Were \(b\) mixed we could copy its bit at \(a\). Thus \(b\) is saturated, say at spin \(S\). Put \(S\) in the free position of \(r\) and \(-S\) on \(ra\). The pair off \(ra\) at \(r\) is constant, whereas the pair at \(a\) is split. This is an unmarked mixed edge, so \(r\) can use three units on its majority free position.

## Different tail parities

Here the two boundary vertices are in the same color class. Name the odd tail's vertex \(a\). If the class is \(B\), make \(a,b\) both mixed, keeping \(b\) isolated mixed. This is Section 17 of Fixed for cubic \(u,v\). For a marked defect end use the ordinary orientation with \(A\) saturated and \(u,v\) a mixed edge. The only possible extra equation, for two \(P\) marks, puts opposite spins at their remaining neighbors. These neighbors are distinct and cannot be in one tight part. Adding \(u,v\) to such a part would leave at most one edge toward \(a,b\). Complement if needed at \(a\), and use either the forced minority bit or the available majority bit at \(b\). This saturates \(r\).

For \(a,b\in A\), if a defect end is marked, changing its class moves the defect to the class of \(a,b\), just treated. Thus \(u,v\) are cubic. If the odd tail is nonempty, use the orientation witness of the one-edge supplement. With two saturated boundary vertices complement to fit the state accepted by the odd tail. With both mixed choose the orientation keeping \(b\) off the exceptional mixed path, if that path occurs. The even tail accepts the isolated mixed state after a possible bit choice or complementation. Again \(r\) can be saturated.

Finally let the odd tail be empty. If \(a\) avoids the defect, use statement 2 in Section 21 of Fixed. It gives \(a\) mixed, with \(b\) saturated or isolated mixed, or on an unmarked mixed edge with the bit at \(a\) adjustable. In the first two cases complement to give zero at \(a\), and use the observation about the even tail at \(b\). In the last case complement to fit the accepted type and bit with three units at \(b\), then adjust \(a\) to zero. If \(a\) meets one defect endpoint and \(b\) does not meet that endpoint, Section 19 of Fixed gives \(a\) mixed and \(b\) saturated or isolated mixed. If \(a,b\) meet the same defect endpoint and at most one of the two other neighbors of the opposite endpoint is marked, Section 20 of Fixed gives both mixed with \(b\) isolated mixed. The remaining case is proved in Section 18 below. In all these cases \(r\) can be saturated. This proves the theorem.
