# Duality at three boundary contacts

The following counting identity applies to ordinary binary nonconstant triples (NAE). No mixed path budgets are involved in the counting argument.

**Lemma.** Let \(C\) be a bipartite incidence graph with variables in \(A\) and triples in \(B\), with exactly three spare positions on its variables. All vertices have three positions counting those spare positions, called boundary contacts and numbered \(1,2,3\). In the forward system all \(A\) triples are constant and all \(B\) triples are nonconstant. Suppose there is a forward assignment and in every such assignment the first two boundary bits differ.

Write \(a,a'\) for the vertices at those contacts. Reverse the roles of the two sides. There are bits on the vertices of \(B\) and a bit on the third boundary contact such that all \(A\) vertices except \(a,a'\) have nonconstant triples, and the two remaining positions at each of \(a,a'\) are all the same bit across both vertices. This common bit may be chosen by complementing the assignment. The conclusion includes a third boundary contact at \(a\) or \(a'\).

**Proof.** Use spins \(\sigma_i=(-1)^{b_i}\) for edge and boundary bits. At each vertex use the following two factors, each of mean one under independent uniform spins on its three positions:
\[
  F_\lambda(\sigma_1,\sigma_2,\sigma_3)
     =1+\lambda(\sigma_1\sigma_2+\sigma_2\sigma_3+\sigma_3\sigma_1).
\]
Here \(F_1\) is four times the constant-triple indicator, and \(F_{-1/3}\) is \(4/3\) times the nonconstant-triple indicator. Use the parameter \(1\) on the constant side and \(-1/3\) on the other. Take the product of factors and average over all independent uniform edge and boundary spins. Denote this average by \(Z\), and denote the same average with the additional factor \(\sigma_1\sigma_2\) at the first two boundary contacts by \(Z_{12}\).

Expand the product by selecting at each vertex either the constant term or a pair of its positions. A term survives averaging only when every internal edge is selected at both ends or at neither end. In \(Z\) no boundary contacts are selected. In \(Z_{12}\) exactly contacts \(1,2\) are selected. Let \(i,j\) count the vertices at which a pair is selected in \(A,B\), respectively. Counting selected positions gives \(2i-2j=0\) in \(Z\) and \(2i-2j=2\) in \(Z_{12}\), because all boundary contacts lie in \(A\).

Reversing the two sides changes the surviving term's coefficient from \((-1/3)^j\) to \((-1/3)^i\). Thus
\[
          Z^{\rm rev}=Z^{\rm fwd}>0,\qquad
          Z_{12}^{\rm rev}=-\tfrac13 Z_{12}^{\rm fwd}.
\]
The ratio \(Z_{12}/Z\) is the mean product of the two boundary spins under uniform feasible assignments, since every feasible assignment has the same positive weight in a given system. The forward ratio is \(-1\). The reversed ratio is therefore \(1/3\).

The vertices \(a,a'\) are distinct, since the forward bits differ. In the reversed system fix all the bits except the first two boundary bits, considering only partial choices that can be completed. The two remaining choices are independent and each is uniform on its allowed set. At a vertex with unequal other bits the boundary bit is free. At one with equal other bits it is forced to their opposite. Thus the conditional mean product is zero if either position is free, and is \(1\) or \(-1\) if both are forced. Since the unconditional mean is positive, some partial choice forces both bits to the same value. All four other positions then have the same opposite value. Dropping the two boundary bits proves the assertion.

Only simultaneous complementation is asserted. The bit on contact \(3\) may change upon complementation.
