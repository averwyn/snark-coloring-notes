# Proof dependencies and scope

[Paper](MixedLeaves.pdf) · [Source](MixedLeaves.tex) · [Reproduction](README.md)

## Theorem 1

The cut has induced uncut matching. Its remainder is connected and nonempty. The argument assumes the prescribed parity total is odd after disposing of the even case by a spanning tree.

1. Sections 2–3 establish the parity equations on the two sides of a bridge. A terminal can change parity if its remaining component equations are consistent. Both mate positions on the far side change the constant term by one.
2. Section 4 changes a leaf and its two incident terminals. The two membership indicators in the comparison must be counted together. An unmarked leaf with no successful change has a distinct full singleton neighbor with no other leaf.
3. Section 5 deals with regular contacts. The interval argument inside an end block and the one-exception filling require at least two external contacts per nontrivial end block under the failure assumption.
4. Section 6 gives local count tests. These already apply when there are no cut contacts.
5. Section 7 removes the unmarked leaves in the bridge tree and turns selected cut contacts into edges of a second tree. Reserve two distinct incidences at a branch for each leaf region with repeated sources. The resulting count leaves two regions without repetitions. In each such region a length-two path in the graph of leaves can replace a canceled coordinate by a distinct one. Both regions must contain paired cut contacts. If the two contacts are the sole pair, an outgoing row has support at least three, contradicting the bound two. Hence failure requires at least two paired terminals and at least eight cut contacts.

The proof does not give a counterexample when these two inequalities hold. In particular it does not prove or disprove the conjecture for arbitrary cuts with terminal adjacencies or disconnected remainders.

## Theorem 2

Section 8 constructs a bridgeless non-three-edge-colorable graph using the Petersen graph and two substitutions. It proves the cut minimum and uniqueness, excludes a single exception and supplies explicit weights attaining three. Its lower bound uses integer sums. The upper bound can also be obtained from Theorem 1 since there are no cut contacts.

The [standard-library checks](Verify.py) and [separate SAT check](CheckSAT.py) supply finite evidence for these constructions. The general proof has not been checked by a proof assistant or external referees.
