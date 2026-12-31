# Proof dependencies

The reference is [the working paper](ThreeChanges.pdf). The diagrams use section numbers.

```text
§2  Parity completion and terminal change
  |-- §3  One change in a piece with two or three positions
  |-- §4  Leaf graph and the two local tables
  |     |-- Square gives three changes directly
  |     |-- Three-edge path forces a separation
  |           |-- §5  Two charges per three-edge path
  |           |-- §6  Private labels and the sectors of a block
  |-- §5  Degree and tree count
  |-- §6  Local bound, using §3 in small cases
  |-- §7  Reserved bridge incidences, using §3
            |-- Theorem 1 by the total count

§8  Petersen graph and vertex replacement
  |-- Auxiliary graph with a spanning bipartite tree
  |-- Two-attachment replacements give triangle-free snarks
  |-- Odd cycles and the local cut minimum give a unique maximum cut
  |-- Forced sums exclude every single change
  |-- §2 plus row S1 gives a weighting with three changes
            |-- Theorem 2
```

The second theorem can use Theorem 1 for the upper bound, or the explicit construction at the end of Section 8. No classification by a computer or replacement preserving unspecified internal parities is needed for Theorem 1.

## Points for independent review

* In Section 2 an ordinary label loses its freedom when its terminal shares a leaf with the changed terminal. The possible unit row accounts for exactly that label.
* In Section 5 the exceptional off-path incidence is charged only to a full singleton. The path flip in row P5 changes the parity at the source. It preserves the parities at the two ends of the toggled path because their inputs change as well.
* In Section 6 the private-label parity conclusion uses the separator at the middle leaf. The mark weights are one on the even side and two on the odd side.
* Section 7 pays for the two-unit deficit of each exceptional block at a different unused incidence. Multiple such incidences at the same full vertex are allowed.
* The maximum cut statement in Section 8 uses the spanning tree as well as the two-attachment lower bound. A minimizer inside a piece with unrestricted attachment sides need not be unique.

