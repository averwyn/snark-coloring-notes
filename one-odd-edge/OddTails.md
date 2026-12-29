# Two odd tails and a prescribed parity at a mixed terminal

Use the notation of *Orientation witnesses at the nonbipartite piece*. Suppose both tails are odd, with at least one nonempty. For a nonempty odd tail its \(Y\) contains at least one saturated state by the mixed-endpoint corollary of *Removing the two-mark exceptions in an even tail*. Its \(X\) accepts either bit of at least one mixed type at capacity four by the opposite-color bound.

Discard the cases resolved by moving the exceptional edge. Suppose \(K-f\) has parts \(A,B\), with \(f=uv\) inside \(A\) and terminals \(a\in A,\ b\in B\). The initial assignment keeps \(B\) saturated and \(A\) mixed. Use ordinary triples at all cubic vertices of \(A\setminus\{u,v\}\). In particular \(a\), a terminal with a free incidence, imposes no triple. Cubic degrees are counted within \(K\).

**Proposition.** Each of the following suffices for the terminal alternative.

1. An exceptional edge can be chosen incident to a mark in \(K\).
2. The endpoints \(u,v\) are cubic and their four contacts outside \(f\) meet four different maximal tight subgraphs of the ordinary system.

**Proof.** The terminal \(a\) has two distinct neighbors. No tight subgraph can contain both. Indeed two of its three spare positions would go to \(a\), and adding \(a\) leaves at most one outgoing edge, while \(u,v\) are still outside. Thus the parity of this pair can be prescribed by the one-row test.

If the exceptional edge has an incident mark, move it if necessary to an edge with exactly one marked endpoint. This is possible by following an odd cycle through degree-two vertices. If the first nonmarked vertex is a terminal, the movable-edge reduction already settles the problem. In the other cases a cubic vertex is reached, since \(K\) has the two unmarked terminals and is connected. Rechoose labels according to the resulting partition. The single mark suffices to complete the mixed edge \(f\) independently of the two-contact parity at \(a\).

In case 2, request odd parity at the four positions of \(f\) together with either prescribed parity at the two positions of \(a\). In a violating all-tight subfamily, a nonzero combination of these rows must be even on every component. The four positions of the first row meet four distinct components and the second meets two, so that is impossible. The only other possible failure is one component of difference two with all others tight, both rows being even on each component. No tight component could carry a position, so all six would lie in that component. Adding \(u,v,a\) would close a component of \(K\) not containing \(b\), which needs a separate spare position. This proves joint feasibility.

Now \(a\) can be made isolated mixed with either type and capacity four. If its tail is nonempty, choose the type accepted in \(X\). The odd tail at \(b\) accepts both saturated states in \(X\). If the tail at \(a\) is empty, take any saturated state in \(Y\) at \(b\), complement the solution in \(K\) to match it, and use the majority type at \(a\) with free bit zero. Both \(Y\) conditions hold.
