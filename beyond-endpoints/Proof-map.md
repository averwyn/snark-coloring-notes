# Proof dependencies and limits

Write \(M\) for the uncut edges of a cut, \(D\) for their ends and
\(H=G-D\). The entry \(P_{i,e}\) counts, modulo two, attachments
from label \(e\) to component \(i\) of \(H\). A valid weighting
assigns bits to edges and has unequal integer sums on adjacent
vertices. The positive results below are separate sufficient
conditions. No reduction of arbitrary snarks to those conditions
is asserted.

## The obstruction and exact upper bound

The proof of Theorem 1 of [BeyondEndpoints.pdf](BeyondEndpoints.pdf)
is self-contained. It uses no classification of snarks, no finite
graph database, and no positive criterion from the other notes.

| Manuscript | Logical use |
|---|---|
| pp. 2–4, Lemma 2 | The cost of a two-port insertion enforces a unique optimum on the core |
| pp. 3–4, Lemma 3 | Odd contacts prevent a side-zero terminal from having sum one, and the strong port prevents sum three |
| p. 4, two rows | Explicit witnesses for the upper bound, independent of the obstruction argument |
| pp. 5–7 | Cycle counting, insertion, the expanded Petersen graph, all optimal cuts, the remainder components and the column rank |
| p. 8 | Disjoint groups give independent lower bounds despite completely free parities at all matching terminals |
| pp. 8–9 | Compatible sums in the blocks, lifting the Petersen weighting and joining with an equal bit attain the bound |

[FixedParity.md](FixedParity.md) includes shorter examples and
the boundary table. It calls the 32-vertex piece \(B\), whereas
the paper calls it \(W\). The 120-vertex example has a successful
change of maximum cut. In the paper's family every maximum cut
has the same positive minimum. [Audit194.md](Audit194.md)
describes independent elimination on the first example.

## Sufficient conditions for many corrections

1. [Substitution.md](Substitution.md) proves the two- and three-position lifting rules. A lift preserves boundary comparisons. It can change the local parity pattern.
2. [Four.md](Four.md) gives the four-position lemma, including the cases with bridges, and the elementary label rules.
3. [FourSix.md](FourSix.md) uses those rules, substitution, and the separation analysis for six contacts. The proof includes the needed extension of [SixContacts.md](SixContacts.md). The conclusion holds for an arbitrary cut with induced nonempty \(M\), nonempty \(H\) of minimum degree at least two, at most six contacts per component and \(P=0\). No bridge restriction is imposed. Independent component reversals and substitutions are allowed.
4. [Representatives.md](Representatives.md) uses the independent representatives argument proved in [Coordination.md](Coordination.md). A common choice of possible saturated ends and a budget for ordinary-only labels suffice even with both cut sides represented. This result preserves the remainder parities.
5. [LocalSix.md](LocalSix.md) uses only the initial reductions of [SixContacts.md](SixContacts.md), with [Substitution.md](Substitution.md). It removes the need for even incidence counts in the local step. Its final example shows a pair that cannot simply be ignored.
6. [Coordination.md](Coordination.md) combines that local step with the rank argument for a one-sided maximum cut with six contacts per bridgeless component. It explains which changes can be selected independently.
7. [Conflicts.md](Conflicts.md) gives a weighted test for groups of mutually incompatible choices. [ThreePairs.md](ThreePairs.md) handles a formula with at most three occurrences per label and at most three unavoidable violations. Its corollary uses the number of clauses. [EqualCoordinates.md](EqualCoordinates.md) gives another test for arbitrarily many groups using the repeated coordinate forms of a putative rank obstruction. Its final section reduces the numerical test to one maximum flow, also with mixed contact counts.

Only the first manuscript concerns the exact minimum for every
maximum cut. The positive results can yield other valid weightings
without preserving that cut. In particular, \(P=0\) and small
component contact counts suffice for existence even where prescribed
remainder parities fail.

## Independent checks and provenance

The [verification guide](README.md) distinguishes exhaustive tests
from samples. The program for 194 vertices reads the graph from its
edge list and uses a different algorithm from the construction.
All larger instances are checked as witnesses. Their optimality
follows from the proof. The supplementary finite tests cover selected
local cases, not the complete proofs of the auxiliary lemmas.
OpenAI Codex assisted with the analysis, independent internal checks,
code and exposition. The drafts await external review.
