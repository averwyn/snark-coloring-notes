# Exact bipartite index and a uniform labeling of the chain

For the graphs \(T_k\) in Chain.md we can sharpen the bound on the bipartite index.

**Proposition.** For all positive \(k\), the bipartite index of \(T_k\) equals \(3k\), and the exhibited cut is maximum. These graphs have optimal mixed path bound two.

**Proof of the index assertion.** The bipartite index is the minimum number of edges with equally labeled endpoints in any assignment of sides to the vertices. For \(k\ge2\), each seam joins the four positions \((3,8,5,4)\) of the preceding block to \((16,19,8,12)\) of the next one. Index labelings of each ordered list by their four-bit integers with the first bit most significant. Minimizing over all other vertices separately in each block gives the first block costs \(a_i\), interior block costs \(B_{ji}\), and last block costs \(z_j\), with \(i\) the outgoing index and \(j\) the incoming index. In the interior, incompatible labels on the two occurrences of vertex 8 have infinite cost.

Write
\[
    E(x)_j=\min_i(x_i+4-\operatorname{wt}(i\mathbin{\mathrm{xor}}j)),
    \qquad F(y)=E\big((\min_j(y_j+B_{ji}))_i\big).
\]
The seam cost is the number of agreeing bits, so the index at \(k\ge2\) is
\[
                 \min_j \left( F^{k-2}(E(a))_j+z_j \right).
\]
The standard-library program ChainIndex.py computes these tables by eliminating the nonboundary vertices. Initially each edge gives its cost as a function of its two labels. At each elimination it sums the terms involving the current vertex and minimizes over its label. The result depends only on the remaining variables in those terms, so the minimum for every assignment to the remaining vertices is preserved. The program checks the index values \(3,6,9\) at \(k=1,2,3\). For \(b=F(E(a))\) it obtains
\[
                 b=(6,7,5,6,7,6,6,6,6,6,6,7,6,5,7,6)
\]
and verifies \(F(b)=b+3\mathbf1\). Since \(F\) commutes with translation by a common constant, the formula follows by induction. The cut in Chain.md has exactly this many uncut edges.

**Direct labeling.** Alternatively to the rank argument for \(P_2\), at each vertex of \(A\) use a uniform bit on all incident edges. Use bit one exactly at the following local labels.

| Block role | Local labels with bit one |
|---|---|
| Only block | 9, 10, 13, 15, 16, 19, 21 |
| First of at least two | 0, 5, 9, 13, 21 |
| Interior | 2, 5, 10, 13, 15, 16, 21 |
| Last of at least two | 1, 2, 5, 7 |

On each matching edge use bit one if its contacts have weight one and zero if they have weight three. The finite checks in ChainBits.py verify exactly these two possibilities, all adjacent sums, and the required saturation pattern. At any ordinary vertex or matching edge, the incident contact bits use only the role of its own block and the neighboring blocks. Even across a seam the matching edge \(4\,12\) sees contacts only in those two blocks. Thus \(k=1,\ldots,5\) cover all local configurations. The five-cycle excludes the one-vertex bound.
