# A matching replaced by Petersen graphs

Write \(J\) for the Petersen graph with one edge removed. A core consists of disjoint cycles together with an arbitrary matching joining vertices of the cycles. The matching may have edges within a cycle. Assume the core is simple and triangle-free. Replace each matching edge by its own copy of \(J\), attaching the ends of the edge to the two vertices of degree two in the copy. Leave each unmatched core vertex as a port.

**Theorem.** The following statements hold.

* If the matching is perfect, the expanded graph admits a locally irregular binary edge coloring whose mixed components have order at most three.
* With arbitrary \(P,N\) inputs and one exit port \(r\), there is a solution with \(r\) saturated. There is also a solution with \(r\) isolated mixed, with capacity four. Thus both exterior offers hold. Deleting \(r\) in the second solution gives simultaneous saturation of its two neighbors.

In particular the first statement applies to an infinite family of triangle-free snarks, by starting with any connected simple bridgeless triangle-free cubic core and one of its perfect matchings. Each substituted edge lies on a cycle in the core, and \(J\) itself is bridgeless. The expansion is connected, simple, cubic and triangle-free. A proper three-edge-coloring would use the same color on both attachment edges of \(J\), by counting each color at its ten vertices. This would color the Petersen graph, an impossibility.

## The two-terminal calculation

For this calculation use the capacity convention for paths of order three. Write a state as \((b,d,h)\), with bit \(b\), sum \(d\), and \(h=0\) at a saturated vertex. At a mixed vertex the three capacities sum to two and have minimum zero. Across a mixed edge require capacities summing to at least three, in addition to equal bits and unequal sums. These conditions make mixed degree at most two and give \(3e\le2v\) on every mixed component. Thus all such components are paths of order at most three.

The following pairs of external states can be joined by \(J\).

1. Two saturated states always work. A saturated state works with a mixed state whenever its capacity is positive or the two bits agree.
2. A mixed state of capacity zero works with a mixed state of capacity two of the same bit.
3. Two mixed states of positive capacity work if their types are opposite, or if one has capacity two and their bits agree.

Here type means whether the free bit is majority or minority. For a short direct certificate label the vertices of \(J\) from 0 to 9 and take the edges in order
\[
 02,\ 03,\ 14,\ 15,\ 26,\ 46,\ 27,\ 57,\ 38,\ 48,\ 78,\ 39,\ 59,\ 69.
\]
Write the attachment bits at 0 and 1 first, followed by the fourteen edge bits. The following strings give internal witnesses.

| State at 0 | State at 1 | Bits |
|---|---|---|
| \( (0,0,0) \) | \( (0,1,1) \) | 0000011000100111 |
| \( (0,0,0) \) | \( (0,2,1) \) | 0000110011000110 |
| \( (0,1,2) \) | \( (0,2,2) \) | 0001110101110110 |
| \( (0,1,2) \) | \( (1,1,2) \) | 0101000000101101 |

The list is completed by complementing and interchanging ends. Interchanging ends is a symmetry of the Petersen graph fixing the deleted edge setwise, as seen in the model on two-element subsets of a five-element set with adjacency by disjointness. Every internal mixed component has order at most two. The first two lines give a saturated end and a mixed end of either type with the same bit. The other lines give two isolated mixed ends of opposite types with arbitrary bits. To check the claimed joins, a mixed state of capacity zero must meet a saturated end. A mixed state of capacity one may meet a saturated end or an isolated mixed end of opposite type. A mixed state of capacity two may also meet the mixed end of the first two lines with opposite type. Saturated external states may meet any mixed end with the same bit. These choices give all three rules.

## Selecting two adjacent vertices on every odd cycle

Write \(m\) for the partial matching involution, undefined at ports. Select an ordered pair \(p_i,q_i\) of consecutive vertices of each odd cycle \(C_i\), requiring that **no selected \(p_i\) has its mate among the selected \(p_j,q_j\)**. One ordered pair may be prescribed in advance.

First select the vertices \(p_i\). The auxiliary graph on the odd-cycle vertices joins two candidates if they are mates, or if their respective mates are two steps apart on the same odd cycle. Its maximum degree is at most three. The edges of the second kind alone form a subgraph of disjoint odd cycles. Indeed on each odd cycle the distance-two edges form a single odd cycle, and we restrict to images of candidates and pull back by the matching. The auxiliary graph contains no \(K_{3,3}\). Otherwise each of its six vertices would use one matching edge and two edges of the second kind inside that copy, forcing an even cycle of the second kind.

If \(p_i,q_i\) have been prescribed, remove their cycle from consideration. Forbid the mates of \(p_i,q_i\) and the mates of the two possible vertices two steps away from \(m(p_i)\) on an odd cycle, whenever defined. This removes at most four vertices from the remaining cycles in total. All remaining parts have original size at least five.

Use Aharoni, Holzman, Howard and Sprüssel, [*Cooperative Colorings and Independent Systems of Representatives*](https://doi.org/10.37236/2488), Theorems 3.5 and 4.3 ([author PDF](https://holzman.technion.ac.il/files/2015/06/cooperativeejc.pdf#page=6)). For any \(s\ge1\) remaining parts their union has at least \(5s-4\) vertices. The induced graph still has degree at most three and contains no \(K_{3,3}\). By Theorem 4.3 the homological connectivity parameter of its independence complex is at least \((5s-4)/5>s-1\). It is integral or infinite, hence at least \(s\). Theorem 3.5 gives an independent representative from every part. Together with any prescribed \(p_i\) these are the required first vertices. For every unprescribed \(p_i\), its two cycle neighbors cannot both have mates among selected first vertices, by the distance-two exclusions. Choose \(q_i\) among the available neighbors. A prescribed \(q_i\) is already available by construction. This proves the selection assertion.

On a cycle containing the exit, we may place it at a saturated position or an isolated mixed position in the construction below. On an odd cycle of length \(2k+1\ge5\) prescribe the pair so that \(r\) occupies the desired position in the alternating remainder of \(2k-1\) vertices. On an even cycle just choose the alternating phase.

## Assigning the bits

On even cycles alternate saturated and isolated mixed vertices. On an odd cycle leave \(p_i,q_i\) mixed, and alternate saturated and isolated mixed vertices on the remaining path, starting and ending saturated. The saturated neighbors of \(p_i,q_i\) outside the pair are distinct. Write \(X_i,Y_i\) for their respective bits. Initially set all saturated bits to zero. The rules below change at most one saturated bit on each odd cycle. Saturation fixes the bits on both cycle edges and on the third incidence. An isolated mixed vertex has third bit one by default. Its two saturated neighbors have bits \(0,0\) or \(0,1\) in either order. In the second case the third bit is freely adjustable. Give each such isolated vertex capacity two on its third incidence.

At each pair \(p_i,q_i\) give the third incidences capacities zero and one, respectively, and use capacities two and one on the edge joining them. All other capacities there are zero. We will use two choices, with \(b_i\) the third bit of \(p_i\).

| Choice | \(X_i,Y_i\) | Third bits at \(p_i,q_i\) | Bit on \(p_iq_i\) | Type at \(q_i\) |
|---|---|---|---|---|
| A | \(0,0\) | \(b_i,1-b_i\) | \(1\) | majority |
| B | \(b_i,1-b_i\) | \(b_i,b_i\) | \(1-b_i\) | minority |

In either case the sums are \(1+b_i\) and \(2-b_i\), and \(p_i\) has majority type.

Whenever two \(q\)'s are mates require one of the two cycles to take choice A and the other B. When \(p_i,q_i\) are both ports, take B for identical prescriptions and A for different prescriptions. All remaining unpaired cycles take A. In particular a pair with two ports never participates in a pairing of \(q\)'s.

Choose \(b_i=0\) if \(p_i\) is a port. Otherwise \(m(p_i)\) is saturated or isolated mixed by the selection assertion. Require \(b_i\) to be its third bit, which is one in the isolated case. To ensure these requirements have a simultaneous solution, form a digraph on the cycles involved in matched \(q\)-pairs. Put \(i\to j\) if \(m(p_i)\) is either of the saturated flanks of pair \(j\). Outdegree is at most one. Self-loops are excluded by simplicity and triangle-freeness of the core. The directed cycles are disjoint and have length at least two. Match each directed cycle to a distinct matched \(q\)-pair meeting it. Hall's condition holds because \(s\) disjoint directed cycles contain at least \(2s\) indices and each pair contains at most two. In each matched pair choose an index on its directed cycle for A, and complete the remaining A/B choices arbitrarily subject to one of each in a pair. The subgraph on indices using B is acyclic. Determine their \(b_i\)'s starting with the sinks, since only flanks of other B choices can introduce unknown bits. The B choices with both vertices ports already have fixed bits. Finally determine \(b_i\) for all A choices. Their saturated bits are fixed independently of \(b_i\).

The third bit at each isolated mixed vertex with unequal saturated neighbors may now be changed to agree with its mate if that mate is a \(q\). No value used in determining a \(b_i\) changes. Every matching edge can be replaced using the three join rules. In detail, an edge incident with \(p_i\) has equal end bits and a saturated or capacity-two mate. Paired \(q\)'s have opposite types. A \(q\) mated to an isolated mixed vertex either sees its opposite type when the latter's saturated neighbors are both zero, or sees its own bit by the adjustment. An edge between two isolated mixed vertices has equal bits. The remaining joins involve a saturated vertex with a positive-capacity mixed or a saturated mate. All cycle edges also satisfy the rules. This completes the proof for a perfect matching.

## Input charges

A mixed input owes one or two units of slack according to its type. A core port at an isolated mixed vertex lies on a singleton. A mixed port in a pair has mixed degree one. If it is the only port of the pair its component has order at most three, so it can pay either charge from the five-vertex budget. Distinct pairs cannot belong to the same mixed component, since that would require at least four mixed vertices. When both members are ports, their component is just the pair. If the prescriptions agree, choice B gives one majority and one minority, with total charge three. If the two prescriptions differ, choice A gives two majority bits, again of total charge three.

Consequently every component has order plus input charges at most five. The path formulation of the five-vertex capacity rule gives the required words. The designated exit is saturated or an isolated mixed vertex as prescribed. This proves the theorem. \(\square\)

**Verification.** Petersen.py enumerates all \(2^{16}\) bit strings on one copy and checks all \(14^2\) ordered external pairs against the three rules using witnesses with internal mixed components of order at most two. The graph checks reconstruct expanded graphs and inspect the actual sums and mixed components, without using the capacity inequalities as a proxy.

