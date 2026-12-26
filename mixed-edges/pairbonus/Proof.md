# An optional extension of paired18

In the theorem from paired18 call an odd cycle exceptional if it has length at least five and all its labels are 25. The restriction on such cycles can be replaced by the following two sufficient conditions together.

1. Some exceptional cycles are paired by a matching between distinct cycles, using direct edges.
2. In each remaining exceptional cycle there is a vertex whose direct mate is incident with no edge of J.

Take the two ends of each matching edge as the unpaired vertices in their respective cycles. Use the vertex in condition 2 for each remaining cycle. Other choices are the same as in paired18. A three-vertex path with both interior labels 25 must occur around an unselected unpaired vertex in an exceptional cycle. Both boundary labels are also 25. The middle vertex's direct mate C is selected. It cannot occur in any of the endpoint equations. Indeed the only unselected vertex matched directly to C is a middle vertex. In case 2 there are no neighbors of C in J. In case 1, C is itself unpaired on the opposite cycle. Any unselected neighbor of C on that cycle has its other neighbor selected because these last two vertices form a pair. So this unselected neighbor is an isolated vertex.

For each such triple include the usual two candidate equations with parity zero. Use the rank argument in paired18 for all paths at once. At the end assign the bit of C opposite to the common bit prescribed at the chosen endpoint of its triple. Different triples use distinct such variables. The supplementary test proves that the path then extends from either choice of endpoint. All remaining path tests continue to apply because their equations never used any of these variables.

Run `python -B verify.py` with the neighboring paired18 directory intact.
