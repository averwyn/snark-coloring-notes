# Parity choices in the components outside a matching

These working notes treat several sufficient conditions for a valid binary edge weighting in cubic graphs. A valid weighting gives different integer incident sums at adjacent vertices. No bound on the bipartite index is assumed. The notes are independent of the enumeration for bipartite index at most five.

## Proof map

For the one-sided results the uncut edges of a cut are a matching M in one class and the other class is independent. The remainder H is obtained by deleting the ends of M. A contact of H is a vertex incident with an edge to a deleted endpoint. The following hypotheses are separate.

| Note | Additional hypotheses and conclusion |
|---|---|
| [OneSide](OneSide.md) | In a connected simple triangle-free cubic graph, a nonempty connected H suffices, with arbitrary bridges and leaves. The cut need not be maximum. See the internal [review](LeafReview.md). |
| [ThreeContact](ThreeContact.md) | H has minimum degree two or more and every component has three contacts. Bridges and arbitrarily many components are allowed. |
| [SixContacts](SixContacts.md) | H has minimum degree two or more and each component is bridgeless with six contacts. The cut is maximum and each matching edge has an even number of contacts in every component. The last paragraph gives a local numerical alternative to maximality. |
| [Singleton](Singleton.md) | For a one-sided maximum cut of a triangle-free graph, no degree-one vertices in H guarantee consistency of the matching parity equations. This alone does not settle the other constraints. When H consists entirely of isolated vertices, the weighting and the classification both follow. |
| [MixedRank](MixedRank.md) | For k bridgeless components of minimum degree two, possibly of different sizes and contact counts, rank k−1 of the contact parity matrix suffices. A separate usability condition allows bridges. The last two sections give variants for uncut edges on both sides and for simultaneous changes. |
| [Simultaneous](Simultaneous.md) | A linear system tests a specified set of changed terminals. The final example exhibits the failure of a uniform parity prescription for a cut that is not maximum. |

The first three proofs use the [local substitution proposition](Substitution.md). The remaining notes use separate parity and counting arguments. The manuscript on distance from maximum cuts gives a different family of genuine snarks in which unboundedly many deviations are necessary. The 26-vertex example here has index two and is not such a snark.

## Reproduce the finite checks

Use Python 3.10 or later with assertions enabled. These tests require only the standard library.

```sh
python -B CheckLeaf.py
python -B AuditLeaf.py OneSide.md
python -B TestRank.py
python -B Obstruction.py
```

* The first two programs independently enumerate 253 small interface trees. The second reads the displayed assignments in the manuscript and checks their use. See [LeafChecks.txt](LeafChecks.txt).
* [MixedRank.py](MixedRank.py) implements the one-correction test, including the basis exchange. [Simultaneous.py](Simultaneous.py) solves a joint binary system and can iterate terminal choices. Both accept neighbor sets with consecutive zero-based vertex numbers and a list of side bits. A return value of `None` is inconclusive.
* [TestRank.py](TestRank.py) compares full rank with a direct test over unions of components on generated inputs, then checks each constructed weighting by direct integer sums. The two orientations of a cut are counted separately. The tests try a fixed basis in the crossing case. Eight oriented cases are inconclusive for that sufficient test. The separate simultaneous search allows at most five changes on these samples. Its two inconclusive cases are the two orientations of the example covered in the last note.
* [Obstruction.py](Obstruction.py) enumerates the 8,000 tuples after the three terminal comparisons and all local assignments, recomputes the index, and checks [Witness26.txt](Witness26.txt). See [RankChecks.txt](RankChecks.txt).

The tests illustrate the arguments and check local computations. They do not formally certify the proofs. These are working notes awaiting external review. OpenAI Codex assisted with the arguments, scripts and drafting. The original programs have an [MIT License](LICENSE-MIT). Other materials have separate [terms](LICENSE.md).
