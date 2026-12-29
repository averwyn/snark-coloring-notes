# Three common parts in the adjacent case

We continue the seven-position argument. Suppose the four positions in \(W\) belong to distinct parts, the three in \(D\) to distinct parts, and every part in \(D\) occurs in \(W\). Write the actual spins in \(W\) as \(s_1,s_2,s_3,Z\), indexing the common parts first, and put
\[
                      d=\delta s_1s_2s_3 .
\]
Thus \(\delta\) is the product of the three within-part ratios. We use the pattern convention, signed phases and two-slot region from RepeatedW.md. No condition is imposed on the marks.

**Theorem.** The terminal alternative holds in this case.

If any choice of patterns gives \(\delta=-1\), reserve the part of \(Z\) and set \(Z\) to the majority of the other three spins after solving the shortened system. This is the second reservation test of Adjacent.md. Thus all three ratios are individually fixed in patterns, and their product is positive. It suffices for the forward construction to obtain
\[
                        s_1=s_2=s_3=-Z .                    \tag{3}
\]

## Minimal obstructions to the prescription

Apply the prescription rule on the four phases. We recall its proof. If every subgraph has difference at least its number of prescribed phases, match each remaining triple to a different phase outside the prescription by Hall's theorem. Direct arcs from the matched variable to the two other variables of that triple. Each matched variable can reach an unmatched one, since a closed set of matched variables would give a nonempty incidence subgraph of difference zero. Give arbitrary permitted values to the unmatched variables, then choose a value opposite in signed spin to a successor nearer that set. This works for signs on the contacts as well.

Choose a minimal subset failing the count, and a subgraph \(K\) witnessing the failure. The only possibilities are as follows.

* Three phases lie in a subgraph of difference two. They consist of two shared phases and the private phase, as six of the seven positions cannot occur in such a subgraph.
* All four phases lie in a subgraph of difference three, and every proper subset passes the count.

Each shared phase in the minimal subset is called active. Each has just one triple incidence in \(K\), since it has two designated slots, and an isolated phase could be deleted to give a smaller obstruction. The same argument and minimality show that \(K\) is connected. In the first case \(K\) has five designated positions and one remaining slot. The omitted shared part \(R\) has two designated positions and one remaining slot. Together they give the two-slot region, as does \(K\) alone in the second case. In particular the two remaining slots are both free, at \(y\) and a mark, or both are edges to the exterior. In the latter case any two saturated outgoing spins are allowed, by the exterior argument of RepeatedW.md. In the first case the phase of \(R\) is independent of \(K\).

Every active part is a singleton in a failure. Here are the details of the reduction. Prescribe the other active phases and the private phase as required by (3), extending to \(K\) by the proper-subset count. The inactive shared part, when present, can be set separately. If the third spin in the selected active part can vary with its two designated spins fixed, use that freedom to keep its triple nonconstant. Otherwise all three ratios are fixed, and Section 12 of Fixed.pdf implies that all three actual spins are equal. For a nonsingleton part use the change of Section 15 of Fixed.pdf, under “Every active part is a single vertex”. More explicitly its closure is simple, 3-connected and det-extremal by that argument. If the required common spin \(S\) would make the unique incident triple constant, both other inputs there are \(S\). The local change at a neighbor of the third contact keeps the two designated contacts saturated at \(S\) and substitutes that incident triple for the last vertex of a three-vertex mixed path. It affects no other prescription. Hence only literal vertices can be active. The inactive ratio, if present, is then positive as well.

The positions at \(v,m,n\) are the ones at \(v\) toward \(u\) and at the two neighbors of \(a\) away from \(u\). Label the branches so \(Z\) faces \(c\). Up to interchanging \(m,n\) there are just two layouts. If all three common parts are literal vertices, the local edges are
\[
 xp,\ xu,\ ua,\ uv,\ pb,\ pc,\ am,\ an,\ cz,\quad
 \begin{cases}
 cv,\ bm,\ bn &\text{in layout I},\\
 bv,\ bm,\ cn &\text{in layout II}.
 \end{cases}                                                \tag{4}
\]
Here \(z\) is the actual vertex at the private position. For a nonliteral part the same diagram specifies its two attachments.

## The literal calculation

Use \(A\) saturated outside \(x,a,b,c\), with the remaining exterior \(B\) vertices isolated mixed. Before any balanced-piece replacement leave \(x,v,m,n,z\) mixed in (4). Their six off-positions in order are
\[
                         x,\ v,\ m,\ n,\ z,\ z.
\]
A mark in this list is free subject to its charge. The bit at \(x\) is to agree with that at \(y\). If \(y\) is outside, its neighbors are exterior variables, and a single row can make them different. A tight obstruction would leave at most one edge out on adjoining \(y\), so either exposed bit is available. At most one of \(v,m,n\) has a free position, because at least two are active. In the only cases still at issue here the two-slot region has at most one mark in it. Also \(y\ne v\).

Here and below all finite statements are checked by ThreeShared.py. We specify the entire test to make the proof reproducible. On each edge assign a spin. Require unequal sums at its ends, the stated saturated or mixed statuses, and mixed paths with order plus mark charges at most five. A mixed mark must be at an endpoint. The spin at a separate \(y\) can be chosen after this test. For both layouts the test succeeds for every exterior input if \(y\) is separate or \(y=z\), including a possible mark among \(v,m,n,z\). When \(y=m\) or \(n\), it succeeds whenever the two off-spins of \(z\) differ, with \(c\) saturated. A mark at \(z\) can be set to obtain this split, with \(z\) isolated mixed.

For the last assertion with \(z\) unmarked, impose the split by one row on its two exterior neighbors. If the row fails, these lie in a tight piece whose last position is an edge. Otherwise adjoining \(z\) leaves only \(zc\) out. The piece with \(z\) is balanced. Use Section 3 of Fixed.pdf with the other cut end saturated and \(z\) mixed. Its saturated spin can be chosen first. If this edge goes to one of the literal vertices it simply supplies its input, and otherwise it can keep its old spin. Choose \(c\) by the split calculation, and prescribe its spin as input to the mixed \(z\) in the balanced piece. This replaces only the isolated mixed \(z\) of that calculation and the interior of the piece. This finishes (4).

## A nonliteral inactive part

Now \(K\) has difference two. Let \(R\) be the inactive part, let \(w,f\) be the contacts facing the \(W,D\) sides respectively, and let \(e\) be its third contact. In every pattern \(w=f\) in spin. If \(e\) coincides with exactly one of these vertices, Section 3 of Fixed.pdf allows either product, already sufficient. If \(w=f\) as vertices, deleting that vertex leaves a balanced piece whose other ends are the internal neighbor of the deleted vertex and \(e\). By Section 3 it can supply any saturated spin to the vertex \(w=f\), taken mixed, with arbitrary input at the mixed end \(e\). The latter can come from the exterior, be the exposure of \(y\), or be a mark. In this construction and in Corollary 2 of Fixed.pdf a mixed contact used for a mark is isolated or an endpoint of a path of order at most three. Indeed the ordinary construction isolates it and the local change has its centers in the other class. Thus the literal calculation with a free choice of this one ordinary off-spin applies. When \(y=e\), it simply accepts the exposed bit chosen at \(x\).

Suppose \(w,f,e\) are distinct. If \(f=v\), use the same literal test, now requiring both neighbors of \(v\) in (4) to be saturated. Ignore the off-spin of \(v\), allowing either in the test. For arbitrary other off-spins the test succeeds with \(x\) freely completed or with \(y=z\) and matching exposure. In the first case this means there exists a choice of the exposure, which a separate \(y\) can copy. The case \(y=e\) also allows this freedom. Replace \(v\) by \(R\) via Corollary 2 of Fixed.pdf, which accepts the two incident spins and any third input with all contacts mixed. This works also when \(z\) is marked.

It remains that \(f\) faces \(a\). Denote its label in (4) by \(j\in\{m,n\}\), with other label \(l\). These labels specify the attachments only. The active literal vertices are \(v,l\), and their respective third neighbors are ordinary triples \(H,J\) in \(K\). Let \(q\in\{b,c\}\) face \(w\). We first choose the following inputs in the forward system of \(K\), complementing so \(Z=+1\).

* If \(H\ne J\), delete the two literal phases and the two triples. Make the other two inputs at \(J\) split. This single row passes since those two phases were distinct and deleting triples creates no nonsingleton tight subgraph on phases. The other two inputs at \(H\) must then be \((-1,-1)\), since otherwise \(v=l=-1\) is allowed, giving (3).
* If \(H=J\), delete the two phases and this one triple, solving the remaining ordinary system. The third input at the common triple is necessarily \(-1\) by the same argument.

The following is the second finite test. Remove \(j,z\) and their incident edges in (4). Add \(vH,lJ\), identifying \(H,J\) in the second case. Supply \(+1\) at \(c\), and supply the indicated off-spins at \(H,J\). Keep \(c,H,J\) mixed. The remaining free positions are at \(x,a,q\). In all cases, including both choices of \(j\) in layout II, the following completions exist.
\[
\begin{array}{c|c|c}
 &\text{required statuses}&\text{spins on the three free positions}\\ \hline
 1& x,a\text{ saturated},\ q\text{ mixed}&
          \text{opposite at }a,q\\
 2& x,a,q\text{ mixed}&
          \text{equal at }a,q,\text{ either ratio between }x\text{ and }q
\end{array}                                                  \tag{5}
\]
In particular if \(q=c\), the two off-positions there are kept distinct.

If \(y\notin R\), apply the switch of Section 13 of Fixed.pdf at \(f\) with second contact \(w\), asking for opposite saturated spins. This is excluded, so \(f\) is mixed with input opposite the saturated spin of \(w\), and \(e\) stays saturated. Use row 1 of (5), complementing the switch as needed. The exterior, if present, has \(B\) saturated and accepts the two outgoing spins. In both versions \(y\) is saturated.

Finally suppose \(y=e\). Use the following lemma with \(Q=R\). Complement to set the common spin of \(w,f\), preserving its ratio with the exposure at \(y\). Row 2 of (5) realizes that ratio. This proves the theorem.

## Freeing the third contact

**Lemma.** Let \(Q\) be a tight piece with three distinct contacts \(w,f,y\). Suppose \(w=f\) in spin in every pattern. There is an assignment with \(w,f\) still saturated at equal spins, \(y\) mixed, and every mixed path of order at most three. No spin is prescribed at \(y\).

We argue by induction on the number of vertices. If a proper tight subpiece contains \(w,f\), its last position goes to a neighbor \(h\) in the rest, since all three positions of \(Q\) cannot be internal to a proper subpiece. This rest is connected and balanced with cut ends \(h,y\). It is connected because its only attachment to the subpiece is that one edge. By the balanced-piece theorem every pattern on the subpiece extends with \(h\) mixed and \(y\) saturated, so the same equality is forced there. Its third vertex differs from \(w,f\), by the repeated-vertex argument of Section 4 of Fixed.pdf. Apply induction and then the balanced-piece theorem in the opposite orientation, with \(h\) saturated at the resulting input and \(y\) mixed. No two mixed paths join.

Assume there is no such proper subpiece. In any pattern obtained by changing only tight parts away from \(y\) and its two neighboring triples, consider the pairs off \(y\) at those triples. If at least one is constant, every constant pair there has spin \(B=-y\). Make \(y\) the center of the path through its two neighbors, with center input \(B\) for two constant pairs and \(-B\) for one. This leaves \(w,f\) unchanged. We show that such a pattern exists.

Delete \(y\) and its two neighboring triples. A solution of the remaining ordinary system with negative product on the four off-positions has one constant and one split pair and extends by restoring \(y\). If this product is impossible, the single-row criterion gives two maximal tight parts each carrying two of the four positions. Fix patterns inside the parts. Their two phases can be prescribed independently by the prescription rule. If the products on their designated pairs differ, the same negative-product construction works. If both are positive, set all four spins equal, which also works. Consequently both products must be negative in every pattern in a failure. Their third spins can each vary independently of the other two by the rigid boundary lemma, and all corresponding contact vertices in each part are distinct.

Now impose \(w\ne f\) by a single row in the remaining ordinary system. This is possible because a tight obstruction would be a proper tight subpiece of \(Q\) containing both. If the two parts each supply a whole off-pair, both pairs are already split. If they cross between pairs, change the designated spins in one part together as necessary to split both pairs, preserving the spin at its third slot. This preserves \(w,f\) even if one occupies that third slot. No designated vertex can itself carry \(w\) or \(f\), by distinctness of the contacts in each part. Restore \(y\) saturated at any spin. The result is a pattern on \(Q\) with \(w\ne f\), a contradiction. This proves the lemma.
