# Allowing a cycle in a tree of banks

Use the forest rule in `Proof.md` together with the two terminal types from the ring note. Retain the basic split hypotheses or their version with \(Q\). The following theorem replaces the condition on the forest links. A link is called ordinary here if it is direct or a table piece and has not been split.

**Theorem.** The ordinary links may form a pseudoforest, so each component has at most one cycle. On each cycle require the following.

* The nodes are banks or single vertices.
* At least two banks receive an offer containing one of \(A,B,U,J\) on their third incidence. At one of these banks the offer must contain \(U\) or \(J\).

The third incidence is the one off the cycle. An attached tree supplies at least \(U\) automatically. Thus for \(P\times P\) substitutions the second condition reduces to at least two banks on every cycle.

**Proof.** Components without cycles and trees attached to cycles obey the forest proof. It suffices to consider the unique cycle in each other component. Type 0 denotes a saturated state, type 1 a mixed state. A pair of types at a two-port side is supported if realized, and is free if realizable with all four assignments of the two bits.

Restrict the off-cycle port at an ordered bank to \(X\) and examine the remaining ordered pair. The verifier checks the following on each of the 6,110 bank representatives.

1. If \(X\in\{A,B,U,J,Q\}\), the support includes a permutation.
2. If \(X\in\{A,B,U,J\}\), at least three pairs are supported and at least one is free.
3. If \(X\in\{U,J\}\), either all four pairs are supported or at least two are free.

These tests pass to the full bank class by exterior tensor inclusion. In fact \(X=M[S_X]\), and the four possible combinations of a bit with a type are exactly \(M[1], M[11], M[0], M[21]\). The first two force the saturated state of bit zero and bit one respectively, and the last two force the corresponding mixed states. Restricting the three exterior coordinates to these masks of testing states is equivalent to testing the corresponding inner classes. Complementing all three bits and replacing each sum by its complement preserves these off-cycle masks. Thus both bit parities suffice to certify freedom.

At a single vertex the off-cycle offer contains one of \(A,B,U,J\). The equal type pairs are supported. Choose all-zero bits for the saturated solution. For a mixed solution, use state \((1,1,4)\) on the off-cycle incidence and \((0,1,0)\) at the two remaining positions. Every table piece on the cycle also supports a permutation by `rings/ringrows.py`. A direct seam between any two consecutive sides can use opposite types with matching bits.

Choose distinguished banks \(v,w\) as in the theorem, with \(X_v\) containing \(U\) or \(J\). Use the indicated lower offers at those two banks. If all four type pairs at \(v\) are supported, select a free pair at \(w\). The route from \(w\) back to itself through \(v\) supports all pairs, since all other sides and direct seams can implement permutations. Hence the selected pair closes. Otherwise \(v\) has at least two free pairs. The route from \(v\) back to itself through \(w\) supports at least three pairs. It can miss at most one of the two candidate closures. With the resulting consistent cyclic types, open the ring at the selected free pair. Complement successive solutions along the remaining route to agree on the seam bits, then prescribe both bits at the free pair. Fill attached trees and split links independently.

**Verification.** Run `python -B banks/unicycle.py` in place of `python -B banks/check.py` to check both notes with a single bank enumeration. The supporting log is `unicycle.txt`. The two-terminal permutation check is shared with the ring note.

