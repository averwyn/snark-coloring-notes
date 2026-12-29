# A repeated pair at the branch

Let \(C\) contain two of the \(W\) positions \(a,a'\). Write \(b,c\) for the remaining positions. Unless explicitly considering a second repeated pair, their parts are distinct. In this section we work under (E).

## A rule for pair equations

For a family of signed pair equations on the phases, add an ordinary edge on the two phases for each equation, counted as one extra row. Write \(k^*(S)\) for difference after these extra rows are counted. In particular \(k^*=k-s\) if \(s\) extra edges belong to the indicated subgraph. If every nonempty incidence subgraph satisfies \(k^*\ge1\), all equations and triples can be met.

Indeed the allowed differences of coordinate vectors for an ordinary triple are the three pair differences on its phases, and for a pair row there is just one. For any subfamily they span the even space on each connected component. Thus the stated count is the independent-representative condition of Section 2. Once independent differences have been chosen the signed right sides can all be realized.

Call a subgraph with \(k^*=1\) tight for the added equations. Such subgraphs are closed under union when they meet, by subtracting the difference of the intersection. Two phases joined by an added edge are in one maximal such subgraph. When the count holds but one more pair equation makes it fail, the two phases of this last equation already lie together in a tight subgraph. Indeed remove this equation alone from a violating subgraph, retaining all its phases. In particular the pair must lie together in a maximal tight subgraph containing at least one earlier equation, since the original tight phase subgraphs were singletons. These arguments count distinct occurrences of equations even if their left sides coincide.

## When a common spin is available

**Theorem.** If an ordinary assignment in \(C\) has \(a=a'\), the terminal alternative holds.

Use such an assignment internally. For either position \(j\) of \(Y\) outside \(C\), request the two equations
\[
                         b=-c,\qquad a=j .
\]
Their satisfaction suffices at the branch since \(W\) is odd with majority \(a\). The spin \(-a\) works at both terminals. For this choice of \(j\) call a subgraph of difference two carrying \(W,j\) the first obstruction. When there is no first obstruction, the two equations pass the count. A single one could only fail on a nonsingleton tight phase subgraph.

Suppose that adding either of the rows on \(I,D\) separately fails the count. If both pairs are in the same maximal tight subgraph for the two equations, this subgraph contains one or both added equations. With only the first equation it gives the region in exclusion 3. With only the second it would put seven positions in six slots. With both it would put nine positions in difference three. Otherwise the two maximal tight subgraphs have one added equation each. Removing these equations gives a second obstruction consisting of two disjoint subgraphs of difference two. They contain respectively \(b,c,L\) and \(C,j,L'\), where \(\{L,L'\}=\{I,D\}\).

If the other position of \(Y\) belongs to \(C\), the first obstruction is impossible and the second gives the six-position case. Suppose both choices lie outside \(C\). The first obstruction cannot occur twice, since the intersection contains distinct phases of \(W\), making the union of difference at most two with all of \(W,Y\). Neither can it occur opposite the second obstruction. Unite it with the subgraph carrying \(b,c,L\) to fit seven positions in six slots. Finally, if both obstructions are of the second kind, the subgraphs carrying \(b,c\) must contain the same requested pair. Otherwise their union is excluded by the region argument. The two subgraphs carrying \(C\) thus contain the same other pair and have intersection of difference at least two. Their union gives the six-position case. This proves the theorem.

**Corollary.** With two repeated pairs at \(W\), suppose both admit a positive product. Then the terminal alternative holds under (E).

Choose the indicated internal assignments in \(C_1,C_2\). At least one position \(j\) of \(Y\) lies outside these two parts, since they cannot share an outside neighbor. Indeed \(C_1,C_2,x,p,q\) together have only two spare positions, and adjoining a common outside neighbor would leave at most one edge to the rest of \(H\). Ask for equal \(W\) spins between the two parts, and for the opposite spin at \(j\). This gives constant \(W\) and the required sign at \(y\). A counting failure requires a subgraph of difference two containing \(W,j\). This cannot hold for both choices by the union argument, nor if one \(Y\) position is already in the two parts. Take a choice that passes. The two pair equations share a phase and belong to one maximal tight subgraph. Failure of both extensions puts nine positions in this subgraph of original difference three.

## When the product is negative

**Lemma.** Let \(b,c\) lie in distinct parts outside \(C\) and let \(a,a'\) be opposite in every internal assignment. If the conclusion fails under (E), one of the following subgraphs exists.

1. A subgraph \(J\) of difference two contains \(b,c,Y\).
2. A subgraph \(J\) of difference three contains \(b,c,Y,I,D\).

For each \(j\) at \(Y\), impose \(b=c=j\). This gives an odd \(W\) with acceptable exposed spin \(-b\). If \(j\) shares a phase with either \(b,c\), their two singleton phases have difference two and cover \(b,c,j\). Otherwise failure of the count for these two equations gives the same bound. If the count passes, the equations share a phase. The maximal tight subgraph containing them must capture both \(I,D\) when both extensions fail. It has original difference three. Compare the two choices of \(j\). Their subgraphs have intersection of difference at least two. When both have difference three this lower bound is three by exclusion 3, since \(b,c,I,D\) all lie in the intersection. Taking the union proves the assertion.
