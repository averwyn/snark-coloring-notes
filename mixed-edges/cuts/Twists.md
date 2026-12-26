# Independently twisted chains

**Theorem.** For each \(k\ge2\) there are at least \(2^{k-1}\) pairwise nonisomorphic cyclically four-edge-connected snarks of girth five and order \(24k+2\), of bipartite index exactly \(3k\), whose optimum mixed path bound is two.

Take the chain in Chain.md and at each seam independently choose whether to interchange the right ends of the two links \(3\,16\) and \(8\,19\). Call an interchange a twist. All the connectivity and Tait arguments in Chain.md use only the grouping of the two links, so apply in either order. The matching edges and double-contact variables do not change, since the two new links run between ordinary vertices of \(B\) on the left and variables of \(A\) on the right. The surviving links of \(L\) still enter the next block at the same two vertices, either \(16,8\) or \(16,19\). Both enter from the preceding connected graph, so the same inductive bridge argument applies. Hence the two-forest theorem gives \(P_2\) for every sequence of twists. The explicit bit table of ChainIndex.md is only needed for the untwisted chain.

In the notation of ChainIndex.md let \(\pi\) exchange the first two incoming bits, acting by permuting the sixteen entries of a vector. For a twisted seam use \(\pi E\) in place of \(E\). The vector \(a'=E(a)\) satisfies \(\pi a'=a'\) and gives cost six at the final block. Write \(b=F(a')\). Both \(b\) and \(\pi b\) give cost nine at the final block and both map to \(b+3\mathbf1\) under \(F\). Translation by a uniform constant commutes with \(F\) and \(\pi\), proving the exact index for all lengths.

## Recognizing the seams

We show that the twists are invariants of the graph without any prescribed partition into blocks. The standard-library script Twists.py verifies all local computations in this proof from Chain.py, Splices.py and ChainIndex.py. Run it in the directory containing those files.

No cycle of length at most six crosses more than one seam. Indeed such a cycle would cross each of two seams twice and would need at least one internal edge in its leftmost block and at least two in the rightmost block, by the distances between terminals. With three or more seams there are at least six crossings before those internal edges. The script enumerates the short cycles in every pair of consecutive blocks for both twists. There is no crossing five-cycle and precisely one crossing six-cycle at an untwisted seam, none at a twisted seam. The first block contains eight five-cycles, and every other block contains seven.

For each \(1\le m<k\), the last \(m\) blocks together form a vertex set \(S\) satisfying
\[
       |S|=24m,\qquad |\delta(S)|\le4,\qquad
       \#\{\text{five-cycles inside }S\}\equiv0\pmod7.
\]
We certify that no other set has these properties. Label the vertices of \(S\) with one and all others with zero. Within each block choose at most four edges whose endpoint labels differ. Since the block is connected, each choice determines the labels up to complementation or is inconsistent. The script propagates both possibilities and retains every consistent assignment. There are 230, 510 and 224 such assignments on the first, interior and last blocks respectively.

Track a prefix by its four outgoing bits, its number of ones modulo 24, its numbers of ones and zeros each capped at 24, the total number of differing edges, the number of all-one five-cycles modulo seven, and a flag for any block with both labels. On appending a block add its counts and the smaller Hamming distance between the outgoing and incoming words under the two seam choices. This is enough because the twists are independent and the desired bound on differing edges is an upper bound. Discard costs above four. In particular all sequences admitting such a cut are represented. Five-cycle counts are additive by the local check above.

Starting with the first block we get 90 prefix states. Closing under arbitrary interior extensions stabilizes at 145 states. For each such state append a last block. Whenever the total number of ones is divisible by 24, both labels occur at least 24 times, and the five-cycle residue is zero, the flag for a split block is false.

Thus every block is monochromatic in any qualifying cut. Exactly one seam separates unlike blocks since each change costs four. The first block cannot be on the side of size divisible by 24, since its order is 26 and all others have order 24. This proves uniqueness of the last \(m\) blocks as a set. Each seam is therefore identifiable by its tail size. The number of six-cycles crossing that cut recovers its twist. All \(2^{k-1}\) graphs are consequently pairwise nonisomorphic.
