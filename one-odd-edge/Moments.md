# Reversing the counting identity in the presence of odd cycles

At this stage the vertices have three positions, some paired as edges, others left open as boundary positions. A partition \(A,B\) is arbitrary. Denote by \(D\) the set of edges within parts. Use spins \(z=(-1)^b\), with \(b\) a bit, and the weight
\[
 F_\lambda(z_1,z_2,z_3)=1+\lambda(z_1z_2+z_2z_3+z_3z_1).
\]
At \(\lambda=1\) this is four times the constant-triple indicator. At \(\alpha=-1/3\) it is \(4/3\) times the nonconstant-triple indicator. Use parameters \(1,\alpha\) on \(A,B\) in the forward system, interchanging them in the reverse system.

For each edge of \(D\) choose a sign \(s_e\). Its endpoint spins are related by the factor \(s_e\), so negative sign means complementation. All other edges identify their spins. Use independent uniform spins, one per edge and one per boundary position. Let \(P_S(s)\) be the mean product of all vertex weights and the spins of a boundary subset \(S\) in the forward system. Let \(R_S(s)\) denote the reverse mean. For \(T\subseteq D\), write \(\widehat P_S(T)\) for the average of \(P_S(s)\prod_{e\in T}s_e\) over all signs, and analogously for \(R\). These are unnormalized moments. Odd orders vanish by global complementation.

**Theorem (signed moments).** For even \(|S|\), write \(d=(|S_A|-|S_B|)/2\), where the subscripts refer to boundary positions. Then
\[
 \widehat R_S(T)=\alpha^{d+|T_{AA}|-|T_{BB}|}\widehat P_S(T).
\]
In particular, for a single exceptional edge inside \(B\),
\[
 \binom{R_S(+)}{R_S(-)}
 =\alpha^d\begin{pmatrix}-1&2\\2&-1\end{pmatrix}
 \binom{P_S(+)}{P_S(-)} .
\]

**Proof.** In each factor select the constant or a pair. A term survives spin averaging only if the chosen boundary positions are exactly \(S\) and the two ends of each edge are selected together or neither is selected. Sign averaging then retains exactly the terms using \(T\) among the exceptional edges. If \(i,j\) pairs were selected on \(A,B\), counting their positions gives \(2i-2j=2d+2|T_{AA}|-2|T_{BB}|\). Reversal changes the coefficient from \(\alpha^j\) to \(\alpha^i\). This proves the formula even if the original graph has any number of odd cycles. With one edge inside \(B\), the two multipliers after removing \(\alpha^d\) are \(1,-3\), giving the matrix by addition and subtraction.

**A forced pair under both signs.** Let the exceptional edge lie in \(B\) and the two distinguished boundary positions be at distinct vertices in \(A\). Write \(p_\pm=P_\varnothing(\pm)\), and assume that there is some feasible forward configuration. Positivity of the two reverse partition functions gives
\[
  p_+>0,\qquad \tfrac12p_+\le p_-\le 2p_+ .
\]
Suppose that for each sign the product of the two boundary spins is forced to a value \(\epsilon_\pm\) in the forward system. Within each orientation and sign all feasible assignments have equal weight.

* If both values equal \(\epsilon\), the mean reverse product in every nonempty sign class is \(-\epsilon/3\).
* If they differ, then \(p_+=p_-\), and in each reverse class the product is forced to exactly \(\epsilon_\pm\). Indeed the absolute signed moments of order two in the reverse classes are \((p_++2p_-)/3\) and \((2p_++p_-)/3\). They cannot exceed \(2p_--p_+\) and \(2p_+-p_-\), respectively. These inequalities give equality of the weights and substitution gives the asserted signs.


In the reverse orientation, condition on everything except the two boundary bits. At either vertex the omitted spin is free if its other two spins differ, and otherwise is forced opposite their common spin. These choices are conditionally independent. Hence a nonzero mean implies an assignment with both other pairs constant and with product of their common spins equal to the sign of that mean. If the mean has absolute value one this holds for every assignment. When there is no exceptional edge the same reasoning applies with reverse product mean equal to \(-1/3\) times the forward mean. This covers the three-contact identity used below. A boundary triple in a reversed tight piece accepts a prescribed spin vector \(s\) unless every forward vector lies in \(\{s,-s\}\). In fact its probability is
\[
 2^{-3}\left(1-\tfrac13\sum_{i<j}s_i s_j\,\mathbb E_{\rm fwd}[z_i z_j]\right),
\]
by expanding the three indicators. It vanishes exactly in the stated case. In these tight pieces all boundary positions are on the forward constant side.

## Enforcing the actual mixed edge

The signed identity compares local triple constraints. It does not require unequal sums on an edge within a part. There is a separate exact identity for a physical mixed edge. Suppose \(u,v\in B\) are unmarked cubic endpoints of the only exceptional edge. Remove both vertices, retaining their four other positions as contacts \(F\) on the \(A\) side. Use \(P^0,R^0\) for moments on this bipartite remainder. Let \(S\) be a disjoint even boundary set with imbalance \(d\). In the forward system the mixed edge extends uniquely exactly for \(\prod_{i\in F}z_i=-1\), by the two-vertex rule. With the same weights on the remaining vertices, the moment restricted to this legal connection is
\[
 L_S=\frac{P^0_S-P^0_{S\cup F}}2
     =\frac{\alpha^{-d}}2\left(R^0_S-9R^0_{S\cup F}\right).
\]
The coefficient nine comes from the four new positions on a single side.


If there are ordinary assignments, the reverse four-contact product therefore has mean at most \(1/9\), with strict inequality exactly when the forward mixed edge is attainable. In the equality case, conditioning on the other spins gives a reverse assignment with all four off-pairs constant and their common spins of positive product. The four vertices are distinct by simplicity and triangle exclusion.

For several disjoint unmarked exceptional edges in \(B\) the legal moment is the reverse average with insertion
\[
 \alpha^{-d}\prod_{i\in S}z_i
       \prod_j\frac{1-9\prod_{i\in F_j}z_i}{2}.
\]
Indeed expand the indicator product and apply the bipartite identity to every subset of edges. Contacts in distinct lists are distinct positions even if they are at the same vertex. The formula assumes the other positions at every deleted endpoint face the constant side. It counts the matching of mixed edges in this fixed orientation. The inserted factors can be negative, so the identity alone gives no general positivity proof.
