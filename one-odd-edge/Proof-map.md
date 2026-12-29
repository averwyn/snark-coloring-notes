# Proof dependencies and evidence

Sections refer to OddEdge.pdf. The principal question has the hypothesis that \(H=G-r\) is nonbipartite but \(H-f\) is bipartite. All three parts of Theorem 1 allow arbitrary inputs at all other ports.

| Conclusion | Dependencies | Verification and limits |
|---|---|---|
| Terminal alternative and capacity four | Section 1, local edge and three-vertex rules in Section 2 | OneEdge.py checks 74 words and local completions. |
| Moment identity with arbitrary same-part edges | Section 3, expansion in edge signs | Moments.py compares 3,224 coefficients by direct enumeration, with 8 additional physical edge comparisons. The proof works for all orders. |
| Same-side terminals | Sections 2–4, OneEdge.md | OneEdge.py checks 56 complete witnesses. Signed.md records the optional parity variant. |
| Exceptional edge incident with a terminal | Section 5, Near.md | Near.py includes two explicit bridge examples blocking the direct row choices. |
| No cyclic cut of size at most five | Sections 4–7, plus Section 10 below twelve cubic vertices | Near.py and Critical.py check the local choices, including the alternative six-position row and the four-vertex paths. Both.cpp checks all input strings through ten cubic vertices by the path reduction in Section 10. |
| Separated contacts | Sections 2, 3, 8 and 9, Separated.md and Region.md | Critical.py tests 2,560 choices for the split into pairs. Region.py covers 5,698 small tight systems and three larger tests. AuditRegion.md and AuditRegion.py examine overlaps and the scope of the signed variant. |
| Additional bridge criteria | BipartiteTails.md, Orientation.md, IndependentTerminals.md, EvenTail.md, EvenOneInside.md, EvenOneOutside.md, EvenDoubleMark.md | TailAudit.py, TailPaths.py, EvenChecks.py and EvenSmall.py test profiles, paths and small examples. The earlier sufficient conditions in EvenTail.md supply the initial reductions for the stronger induction. |
| Additional tests inside the central piece | OddTails.md, CoreRows.md and CoreFour.md | CoreFour.py checks the short path completions. These additional criteria are separate from the three parts of Theorem 1. |

## Four examples at the cut threshold

Examples.py starts from the 14-vertex incidence graph with edges \(i(7+j)\) when \(i-j\) belongs to \(\{0,1,3\}\) modulo seven. It checks each nontrivial cut up to complementation and finds minimum cyclic boundary six. Inserting degree-two vertices on edges preserves this minimum. Indeed a cycle on either shore of a cut in the subdivided graph contracts to a cycle on the corresponding shore of the core. Each separated core edge requires at least one crossing. Conversely a core cut can be lifted with the same size.

The script constructs four graphs of orders 21 and 23 with exceptional edge \((0,7)\). It checks nonbipartiteness after removing the exit and the opposite terminal colors for every single edge whose further deletion suffices. It records complete witnesses in Examples.txt. The word indices are zero-based in base.py, with neighbors in the insertion order of Examples.py. Each witness uses only the intersection of P and N at every input, so a single assignment covers every input choice on that example.

## Boundary of the results

The two-channel identity for a negative edge sign counts an auxiliary constraint. The legal mixed-edge calculation in Section 3.1 is separate. Failure of the linear rank test alone gives no impossibility result. The finite checks neither prove the unrestricted terminal alternative nor establish the other capacity bound at an unsaturable exit. The motivating question appears in [Botler and Lomenha, Conjecture 2, page 15](https://arxiv.org/pdf/2612.37965).
