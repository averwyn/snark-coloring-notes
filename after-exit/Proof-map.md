# Reading the two-set proof

The main results and the case split are in Section 1 of AfterExit.pdf. In this file T denotes the terminal alternative, A and B denote the two lower bounds of three for majority and minority capacity conditional on failure of saturation, and M denotes existence of a mixed assignment. When the exit cannot saturate, T gives a witness of capacity four without specifying its type.

    T (Theorem 1) ──> Corollary 2 ──> maximum capacity 4 ─┐
    A (Sections 17,20) ─┐                                 │
    B (Sections 14–31) ─┴───────────> minimum at least 3 ─┼─> Theorem 3
    M (Section 16) ───────────────────────────────────────┘        │
                                                               Corollary 4

The vertical combination is a case division. M and saturation give the full exterior set. In the absence of saturation use both capacity bounds. The same assignment need not attain both maxima.

| Goal and hypotheses | Argument | Finite tests, if any |
|---|---|---|
| Definitions and bridge tree | Sections 1–2, PN Theorem 2 | Root, LocalWords |
| T for bipartite H, same-side terminals or a defect meeting a terminal | Double Theorem 1, OddEdge Sections 4–5 | Earlier archives |
| T when H has bridges | Fixed Section 21 | Earlier archives |
| T, adjacent, marked branch or common contact | Repeated Section 11 and Section 3 here | MarkedAdjacent |
| T, adjacent, W in two parts or a forced negative pair | Sections 4–5 | RepeatedW, NegativeY |
| T, adjacent, W in three parts with equal pair possible or third contact on defect | Sections 6–7 | PositiveW, PositiveD |
| T, adjacent, W in four parts | Sections 8–10 and Repeated Section 11 | ThreeShared, TwoShared |
| T, six distinct vertices | Fixed and Sections 11–13 | Distinct, CheckR |
| Saturation for bipartite H and stronger alternative for bipartite G minus one edge | Sections 14–15 | ExtraCapacity |
| M | Section 16 with Sections 11–13 and Fixed | ExtraCapacity |
| A and B with bridges | Sections 17–18 and earlier tail results | EvenDirected |
| B away from adjacent case | Section 19, strengthening specified parts of Fixed and Repeated | ExtraCapacity, AuditCaps |
| A in the bridgeless case | Section 20 via Section 15 | ExtraCapacity |
| B in the adjacent case, reduction to two counts | Section 21 | Incidence and rank arguments |
| B, difference two covering Z | Sections 22–24 | Zone, ExteriorV |
| B, difference two covering i,j,k,Y1,Y2 with x omitted | Section 25 | MarkedP |
| B, seven parts | Section 26 | FiveContacts, AuditCaps |
| B, six parts | Section 27 | AdjacentOnePair, AuditCaps |
| B, three contacts in a part | Section 28 | TripleContacts |
| B, two or three pairs | Section 29 | DualContacts, AuditDual |
| B, last two positive pairs and lifting | Sections 30–31 | PositiveBC, Transfer |
| Exact graph audits, separate from proof | Section 32 | CheckAdjacent, CheckR, ExteriorV |

The positions in Sections 3–10 and Sections 22–30 belong to different incidence systems. The former starts with the class containing the exceptional edge, with two variables set aside. The latter starts with the opposite class. In the latter system the list at the terminals has three positions while x is retained. After removing x and p, the seven positions are the two at p, the one at u, the two at v, and the two at y.

The finite reductions in Sections 26–29 use tables on **all** abstract sign lists within the stated scopes. AuditDual keeps labels until after testing. Its two lines of counts report the number of pairs, the number of partitions, the number of models and the number retained. The other programs cover local identities, checks of individual constructions and auxiliary finite tests. The structural steps include contractions, graph cuts, the incidence lemma and the passage from solution patterns to phase freedom. None is derived from enumeration by order.

## Needed auxiliary results

- Double gives the base bipartite alternative and the example excluding unconditional simultaneous saturation.
- OddEdge provides orientation, near-terminal and whole-block results, and the tail estimates. The auxiliary pieces are BipartiteTails, EvenDoubleMark and the other tail supplements in OddEdge.zip.
- Repeated supplies the initial adjacent reduction and the six-vertex analysis when four defect parts are distinct.
- Fixed supplies balanced bipartite pieces (Section 3), the three-contact identity and incoming triples (Section 4), defect trials (Sections 5–11), rigidity and the switch (Sections 12–15), and the two-ended reductions (Sections 16–21). Section 19 of the new paper details which earlier successes must be strengthened.
- PN supplies the interpretation of the two thresholds. The word test and the propagation step are also given directly in Section 1. The external classification of det-extremal closures appears in the bibliography of the main paper.
