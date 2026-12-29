# Simultaneous changes and an obstruction to uniform parity

## A linear test after choosing terminals

Use the cut notation of the extension in [MixedRank.md](MixedRank.md). Require only that the uncut edges \(M\) and the crossing edges \(E\) between their ends are matchings. This test permits leaves, isolated vertices, repeated contacts and edges between prescribed contacts. \(H=G-D\) may have any number of components. The test is sufficient for a locally irregular two-coloring.

Choose a set \(T\) of end vertices of path components of \(G[D]\). Do not select both ends of any one edge of \(M\). Introduce a bit \(x(w)\) on every vertex of \(D\), constant across \(E\) and opposite across \(M\). These bits are affine forms in a single free bit per component of \(G[D]\). Indeed the components are alternating paths and even cycles, and on any cycle the number of crossing edges, hence also of uncut edges, is even.

Ordinarily put \(p(w)\) on the matching edge at \(w\) and \(x(w)\) on its other two edges. For each \(d\in T\), write \(u\) for its mate. Give **all three** edges at \(d\) bit \(1-p(d)\). At \(u\) choose one edge to \(H\) and complement its ordinary bit. Such an edge exists since \(E\) is a matching. The two nonmatching bits at \(u\) are now opposite. These operations on different matching edges are compatible, as no crossing edge inside \(D\) has been edited.

Give each edge within \(H\) a separate unknown bit. Impose the following linear equations over the binary field.

* Each vertex of \(H\) has sum parity \(p(w)\).
* For each \(d\in T\) and every neighbor \(a\in H\) of \(d\), both edges of \(a\) other than \(ad\) have bit \(p(d)\).

All these equations, including those on shared edges, are solved jointly. One may fix the choice of which edge at \(u\) to complement. If \(u\) has two such edges its label is a single matching edge, and the free variable gives both orders.

**Claim.** Every solution yields a valid weighting. On unchanged matching edges the sums differ by two. On a changed one the sums are \(3-3p(d)\) and \(2-p(d)\), which differ. Every vertex in \(D-T\) has its original parity. No edge of \(E\) touches \(T\), so opposite parities handle those edges, every edge of \(H\) and every ordinary attachment. A contact prescribed by \(d\) has sum \(1+p(d)\), different from that of \(d\). This proves the claim. Conversely these equations implement exactly this specified construction. They do not exhaust all valid weightings.

A necessary check before elimination is
\[
                   |T|\equiv \sum_{v\in V(G)}p(v)\pmod2 ,
\]
since exactly the selected terminals have changed parity and the sum of all vertex sums is even. The script [Simultaneous.py](Simultaneous.py) tests this parity first. Gaussian elimination is polynomial for fixed \(T\). Trying all terminal subsets can take exponential time.

## What can go wrong even without local conflicts

Consider four copies \(B_0,\ldots,B_3\) of \(K_{2,3}\). In each copy put its two cubic vertices in \(A\) and its three degree-two vertices in \(Y\). Add six terminals in \(A\) joined in three matching edges. The entries in each row below list the blocks receiving the two attachments of the first terminal, then those of its mate. Use a new degree-two vertex at every occurrence.

| Matching edge | First terminal | Mate |
|---|---|---|
| 20–21 | 1, 3 | 0, 2 |
| 22–23 | 3, 1 | 1, 3 |
| 24–25 | 2, 0 | 0, 2 |

The prescribed cut has three uncut edges. Its binary matrix has just one nonzero column, the all-ones column, so the rank is one instead of three.

**Claim.** There is no valid weighting with every degree-two vertex of the four pieces odd and every cubic vertex inside a piece even. The assertion with all parities reversed fails as well, by complementing every edge bit.

Indeed a terminal of sum one would have a zero attachment, whose other end must have odd sum and hence sum one. Thus terminal sums belong to \(\{0,2,3\}\). Adjacent terminals cannot have sums zero and three because their common edge would need distinct bits. The pair of sums must therefore be zero and two, giving attachment bits \(00,11\) in some order of the terminals, or two and three, giving exactly three ones on the attachments.

Each piece needs an odd total incoming bit sum by summing the prescribed parities. The last two matching edges separately affect the groups \(\{1,3\}\) and \(\{0,2\}\). Within its group each supplies odd parity at both blocks, or at exactly one of them. Hence the first edge must contribute odd parity at **at most one** block in each group. Its two permitted types contribute at both blocks of a group or at three blocks in all. Neither is possible.

## Direct check and a valid weighting

[Obstruction.py](Obstruction.py) checks every allowed tuple after comparing the terminal sums. There are 20 choices per matched pair, including its own edge bit, giving 8,000 tuples. For each list at a block, all 64 assignments of its six internal edges are tried. The counts below refer to tuples admitting at least one extension. A tuple may have several extensions.

| Requirement inside the pieces | Extendible terminal tuples |
|---|---:|
| Original uniform parity | 0 |
| Reversed uniform parity | 0 |
| An independent choice of the two directions per piece | 96 |
| No parity prescription, only unequal adjacent sums | 1,312 |

The saved [assignment](Witness26.txt) uses different directions in different pieces. The file records all 39 edges and bits. Vertices \(5i,5i+1\) are the two cubic vertices of \(B_i\), and the next three vertices are its contacts in order of use in the table.

The graph has bipartite index two. To check this, fix each of the 64 choices of sides of the six terminals and minimize the number of uncut edges separately on each block using all 32 local choices. The displayed cut is therefore not maximum. The example rules out the uniform parity requirement for arbitrary one-sided cuts. It does not refute any theorem requiring a maximum cut or the conjecture for snarks.
