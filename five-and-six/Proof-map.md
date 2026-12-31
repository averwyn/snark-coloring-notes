# Proof dependencies and checks

[Paper](FiveAndSix.pdf) · [Verification instructions](README.md)

## Logical dependencies

```text
Section 2   Ordinary assignments, tree completion, terminal and interior changes
    |
    +-- Section 3   Lemma 3 with at most three external contacts
    |       |
    |       +-- Section 4   Theorem 4, forest and incidence count
    |               |
    |               +-- Theorem 1, one exception through five components
    |               |
    |               +-- Section 5   Theorem 5, existence through six
    |                        |-- contract the two forests in the parity calculation
    |                        |-- reduce to a triangle and a pendant edge
    |                        |-- switch a tree or use the final two repair rows
    |
    +-- Section 4 switch inequality and Section 2 change --> Corollary 6
    |
    +-- Section 6   Construction in Theorem 2
            |-- structural checks and reduction to the Petersen graph
            |-- fractional packing of odd cycles proves maximum cut
            |-- impossible single exception and explicit three-terminal repair
```

The numbering follows the manuscript. Theorem 2 does not depend on Lemma 3 or Theorem 5 for the lower or upper bound on the specified cut. The further observation about one exception on another cut uses the switching construction.

## Points to check in a review

1. In Lemma 3 the extremal argument uses candidates on just one side and a root surviving every proposed deletion. The one-contact argument repeatedly changes the candidate region in the original graph. The crossing argument uses equality of cycle membership, including the descent into a gap containing only one external contact.
2. In Theorem 4 the indispensable column criterion is applied only where the mate is split. The label with three contacts in the same component is directed **towards** that component. A source is needed to apply Lemma 3.
3. In Theorem 5 the tree collapse refers only to ordinary parity differences within each tree. Each tree has at most one prescribed contact with fixed internal bits when it is completed. The new cut is maximum by direct edge count. Its new uncut matching need not be induced.
4. In the middle case of Theorem 5, the two table rows with repeated pin index 4 both fix the same two contacts in the source. A pin shared between two candidate plans has the same internal bits. The surviving input differences at y and h lie in separate pieces when that distinction is needed.
5. In Theorem 2 the odd-cycle packing uses only reserved paths. Cube splices change neither the packing nor the parity data. The lower bound ranges over all individual vertices, including contacts. It concerns one chosen cut.

## Finite checks

The proof does not require computational enumeration. [Switch.py](Switch.py) checks the relay calculation for all independent four-edge projections on four vertices, the eight possible directions, and the hand-written repair table. The example checks apply two encodings from [Affine.py](Affine.py). For fixed vertex parities an equal-parity edge must have that bit. The two remaining bits at each end coincide, and these repeated values at the two ends must be opposite. The first encoding uses the edge variables. The second reduces the equal-parity subgraph to binary choices and counts tree completions. Both call the same binary elimination routine.

[Local.py](Local.py) tests the local conclusion without using the structural case analysis. It enumerates bipartite incidence matrices, putting degree-two vertices first in each shore. Sorting within each degree class on both shores is harmless. A lexicographically greatest binary matrix in the orbit under these permutations has the required ordering. This ordering does not always give unique isomorphism representatives. The smaller shore is labeled zero. Interchanging the shores and complementing all bits preserves the problem. The two interior counts have the same parity, and the odd discrepancy requires both to be odd. The number of external contacts fixes how many contacts are left over on each side after grouping into fours. Each group has three possible pairings.

The test adds the terminals of local labels, fixes the external inputs, changes the parity of one terminal or one interior vertex, and solves the edge equations. Each first successful assignment is checked by input bits and integer sums. The program stops testing further exception sites for that instance. Thus the terminal-first and interior-first counts depend on test order. They are not counts of mutually exclusive possibilities.

[Audit.py](Audit.py) imports none of the other sources. The optional SAT encoding forbids each assignment making the two sums equal after their common edge is canceled. It does not impose an ordinary form on any label. A separate CNF uses a binary shore variable at each vertex and a flag for every uncut edge. The coloring test assigns at least one of three colors to each edge and disallows the same color on incident edges. Cubicity makes that equivalent to a proper three-edge-coloring.

