# Proof dependencies and audit points

## Theorem 1

| Step | Input | Output | Independent check |
|---|---|---|---|
| Sections 1–2 | The 22 incidence states and 74 vertex words | Path budgets, edge and three-vertex rules, incidence rank criterion (I) | Bipartite.py and Six.py |
| Sections 3–4 | Rank selection and independent complementary phases | Bridges, marks at distance at most two, and any incidence subgraph of difference two covering all four arm positions are settled | NearMarks.py checks the small local configurations |
| Section 5 | The remaining two bipartition orientations | Forced opposite contact bits in each of two tight subgraphs | Entry.md gives the direct rank argument without contracting signed triples |
| Section 6 | Constant and nonconstant triple indicators | Reversal multiplies a pair correlation by −1/3. A forced opposite pair yields four equal off-contact bits | AuditThreeContacts.py tests 5,859 small multisets and a split Fano example |
| Section 7 | The forced opposite contacts | Minimal incidence subgraphs of difference two and their crossing counts | K.md. The case of neither inclusion is also in Entry.md |
| Section 8.1 | Six positions, normalized signs, and independently selectable first two leaves after fixing the third | The permitted equality cases of the 32 moment equations | K.py uses fractions. AuditK.py and Audit.py recompute the integer checks on physical columns |
| Sections 8.2–8.3 | The two equality cases, minimal and maximal boundary pieces | Two mixed edges or one mixed path of order three plus a mixed edge, with both terminals saturated | AuditK.py checks the local words. The changes of pieces use structural arguments |

The rank criterion is a sufficient selection test. Failure of that test is used to locate a dense subgraph. It is never used as proof that the underlying labeling is infeasible. The third boundary spin of a reversed tight subgraph can change during complementation. Section 8 fixes it before testing independence of the other two. Both coincident and distinct contact vertices at the last step are included.

## Independent results

- Section 9 combines exact serial composition, a sufficient family of mask pairs and suppression of marked paths. Transfer.py checks the masks, singleton transitions, two-witness certificates and table containment. Relay.cpp covers the ordered kernels and boxes of possible labels.
- Corridor.md and Universal.md use local incidence words, the supplied binary relations and a separate closure on three open positions. Corridor.cpp computes the closure. Universal.cpp checks pairs of terminal witnesses.
- TwoSides.md gives the local signed-list argument. Rank.md gives a sufficient cut test. Petersen.md uses the independent-representative theorem cited in that file. Each corresponding Python script checks its finite examples or local tables.

A counterexample to the general terminal alternative would have an odd cycle in the deletion graph and a bridge piece with at least ten vertices of degree three inside the piece. These are necessary conditions. The proof says nothing about whether such a graph actually fails the alternative.
