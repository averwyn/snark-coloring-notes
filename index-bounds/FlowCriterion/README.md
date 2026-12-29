# A flow criterion for locally irregular two-colorings of cubic graphs

[Research note](FlowCriterion.pdf) · [LaTeX](FlowCriterion.tex) · [Internal review](FlowReview.md) · [Run log](FlowChecks.txt)

Theorem 1 gives a sufficient max-flow condition for a prescribed independent set to be exactly the saturated vertices of a valid weighting. A saturated vertex has sum zero or three. The hypotheses on the forest outside that set, the four distinct neighbors at each single-edge component and their pairwise disjointness matter.

Theorem 3 constructs triangle-free snarks of order 140n and bipartite index at least n for every even n at least ten. The construction uses three-edge cuts. The cut displayed in the proof need not be maximum. The index is bounded from below by vertex-disjoint odd cycles. This family has unbounded index. The paper does not prove that the test succeeds for some independent set in every snark.

## Reproduce

Run standard Python 3.10 or later with assertions enabled, in this directory. The scripts have no third-party dependencies.

```sh
python -B verify_flow.py
python -B verify_flow.py --read witness1400.txt
python -B CrossCheckFlow.py
```

The first command contrasts the flow test with direct subset enumeration on 630 networks, then constructs and checks graphs of orders 1,400, 1,680, 2,240 and 2,800. The second reconstructs the smallest example, checks the edge list, all 2,100 comparisons, the cut-independent graph properties and the exact saturation set. In the text file the first two lines record the order and the set. Each row after the header gives a pair of zero-based vertex numbers and an edge bit. The last command adds 120 positive networks and 42 cubic graphs with longer odd paths and a repeated external neighbor. These checks are finite illustrations of the proofs.

For another graph run `python -B verify_flow.py --t 2 --write example1960.txt`. Here n equals 10 plus twice the nonnegative parameter t. The script checks the written file again.

## Dependencies

* Section 1 turns the inequalities into max-flow instances. The implementation is `flow_test` in `flow.py`.
* Section 2 counts the rank lost to the equations for single edges. It selects independent equations for the odd trees and extends the assignment. See `quotient`, `representatives` and `color`. For a graph specified by a list of neighbor sets and a set S of vertex numbers, use `color(graph,S)` after checking the structural hypotheses. Failure of this sufficient test is inconclusive.
* Section 3 first proves nonexistence of a proper three-edge-coloring by projecting a hypothetical one to the base. It proves the index lower bound separately, then verifies the inequalities by explicit routings. See `family.py` for construction and structural checks. The finite tests do not replace the projection argument.
* Section 4 describes computation of the edge bits. The flow and algebra tests are independent of the finite search in the paper on bipartite index at most five.

The paper and internal review await external assessment. The software is available under the [MIT License](LICENSE-MIT). Other materials have separate [terms](LICENSE.md).
