# One central terminal adjacent to the defect

Let \(K\) be a connected simple bridgeless triangle-free graph with two distinct unmarked boundary vertices \(a,b\), each with two neighbors in \(K\) and a free boundary incidence. Every remaining vertex has degree three or has degree two with one prescribed mark. Suppose that \(K-uv\) has bipartition \(A,B\), where \(a,b\in A\), \(u,v\in B\), and \(u,v\) are cubic. Suppose \(au\) is an edge and \(bu\) is not. The edge \(bv\) is allowed.

**Proposition.** There is an assignment with \(a\) mixed and \(b\) either saturated or isolated mixed.

Use the tight-part contraction and the three-contact identity. We also use the balanced-piece theorem of Wire.md, the rigid boundary lemma of Four.md, and the opposite-color corollary of EvenDoubleMark.md. No mark in addition to the two free positions is required.

## A single row

Write \(p\) for the second neighbor of \(a\) and \(d\) for the third neighbor of \(u\) besides \(a,v\). Thus \(d\ne b\). Saturate \(B-\{u\}\) and use ordinary triples on \(A\) except at \(a,d,b\) and marked vertices. Write \(P,V\) for the saturated spins at \(p,v\), and \(M,N\) for the two other inputs of \(d\). The vertex \(b\) is isolated mixed by a choice of its free spin. The only mixed path of order greater than one is \(a,u,d\), whose center contact is \(V\). A sufficient equation is
\[
                              PVMN=+1.
\]
For \(M=N=V\) take both contacts at \(a\) equal to \(V\). For \(M=N=-V\) any \(P\) works by making the pair at \(a\) split. For \(M=-N\) take both contacts at \(a\) equal to \(-V\). A mark at \(d\) can always provide the equation and has the two available units.

Henceforth \(d\) is cubic. Simplicity and triangle exclusion give distinct \(v,p\) and distinct \(v,m,n\), where \(m,n\) supply \(M,N\). If the row test fails there are two maximal tight parts \(T_1,T_2\) each carrying two of the positions, with \(v\) in \(T_1\). Each part has one more position, necessarily an edge \(z_jh_j\) from \(z_j\in B\) in the part to an exterior \(h_j\in A\). Indeed \(b\) lies outside the two parts and outside \(a,u,d\). The union of the parts with \(a,u,d\) thus has a nonempty exterior and needs both edges by bridgelessness. In particular both parts are unmarked.

For either part we may replace an ordinary internal assignment by any assignment with saturated contact vertices and mixed paths of order at most three. The phase of each part can still be complemented. Any prescribed product of the two phases can be achieved by the single-row test on the contracted system. Variable positions coinciding physically are counted with their multiplicities.

* In the parallel arrangement \(T_1\) carries \(v,p\) and \(T_2\) carries \(m,n\). If \(M=N\) is available, impose \(M=-V\). Thus we may assume \(M=-N\) always and \(P=V\) always, since \(P=-V\) would give the row.
* In the crossed arrangement \(T_1\) carries \(v,m\) and \(T_2\) carries \(p,n\), after a possible interchange. If \(M=-V\) is available, impose \(N=-V\). Thus we may assume \(M=V\) always and \(P=-N\) always.

In particular the designated pair in \(T_2\) is forced opposite. Its three contact vertices are distinct. Indeed a repeated designated vertex would give equality, while a repetition at \(z_2\) allows equality by removing that doubled vertex and using the balanced-piece theorem in the remaining piece, as in the proof of Theorem 3 of PairAlternative.md.

In an ordinary reverse assignment of \(T_2\) we can arrange constant off-pairs at its designated contacts, both constant at the same spin \(E\). By the three-contact identity the mean product of the temporary inputs at those contacts is \(1/3\). Conditional on the internal spins and the third temporary input, the two input choices are independent, and a split off-pair gives conditional mean zero. Hence some assignment has both off-pairs constant at the same spin. Retain the temporary input at its last vertex \(z_2\) until it is replaced below.

## Restoring the interior with one part reversed

Keep \(T_1\) forward and use the reverse assignment in \(T_2\) just described. The interior is feasible for either relative phase.

In the parallel arrangement saturate \(d\) at \(-E\). Both inputs from \(d\) to \(T_2\) are accepted. The mixed edge \(au\) can be completed with the free spin at \(a\).

In the crossed arrangement use the mixed path \(p,a,u,d,n\), whose endpoint off-pairs are both constant at \(E\). Its three interior contacts are \(-E,V,V\) in order, the first being free at \(a\). Use successive edge spins
\[
                             -E,\ E,\ -V,\ -E .
\]
This gives majorities \(E,-E,E,-E,E\). The five vertices carry no marks. The third vertex \(z_2\) is distinct from both endpoints, so neither a change at its last slot nor a new mixed edge there joins this path.

## Joining to the exterior

Suppose \(h_2\ne b\). Keep \(B\) saturated in the exterior. At a marked \(h_2\), the mixed edge \(z_2h_2\) can be completed using its mark. At an unmarked \(h_2\), prescribe on its other two contacts the product opposite that of the retained off-pair at \(z_2\), dropping the temporary input. These two contacts belong to distinct original phases since \(h_2\) was an ordinary triple incident with the maximal part \(T_2\). Removing \(T_2,h_2\) cannot create a new nonsingleton tight phase subgraph. Thus the single row on this pair is available. At \(b\) we still have an isolated mixed vertex. This proves the proposition in this case.

Suppose \(h_2=b\) and \(h_1\ne b\). Let \(g\) be the other neighbor of \(b\) besides \(z_2\). After removing the two parts and \(a,u,d,b\), the remaining graph has two free positions at \(h_1\in A,g\in B\). It is connected and every bridge separates these positions, since a component or bridge shore with only one edge to the rest would violate bridgelessness of \(K\). It is bipartite. Use the opposite-color corollary to make both positions mixed. Saturate \(b\) at the spin entering \(g\) and independently complement the two parts to fit \(h_1\) and the input from \(b\) to \(z_2\). Finish the interior as above.

## Both attachments at \(b\)

It remains to consider \(h_1=h_2=b\). This exhausts \(K\) and can occur only when there are no ordinary marks. We reverse both parts and saturate \(b,d\) at spins \(X,D\), respectively. We will obtain opposite constant off-pairs at \(v,p\). If the pair at \(v\) is \(C,C\) and that at \(p\) is \(-C,-C\), take free spin \(D\) at \(a\) and successive edge spins \(-C,-D,C\) along \(v,u,a,p\).

The two designated contacts of \(T_1\) have forced equal spins in both arrangements. They are distinct vertices by triangle exclusion. In an ordinary reverse assignment we can arrange opposite constant off-pairs at them by the earlier conditional argument, this time with reverse mean \(-1/3\). This allows the third position to repeat one of these vertices. Denote by \(C\) the constant at \(v\) and by \(X\) the third temporary input, to be retained at the saturated \(b\).

In the parallel arrangement this already gives the two required off-pairs at \(v,p\). Complement the reverse assignment in \(T_2\) with constant designated off-pairs to supply the required input \(X\) at \(z_2\). Both inputs \(D=-E\) to \(T_2\) are accepted, using the value of \(E\) after complementation.

In the crossed arrangement the other off-pair in \(T_1\) is at \(m\), constant at \(-C\), so \(D=C\) works there. We need a reverse assignment of \(T_2\) with input \(C\) at \(n\), input \(X\) at \(z_2\), and constant off-pair \(-C,-C\) at \(p\).

Write \(P',N',Z'\) for the three reverse inputs under the uniform measure. Since \(P=-N\) always forward, the reverse pair means are
\[
   \mathbb E[P'N']=1/3,\qquad
   \mathbb E[N'Z']=\lambda,\qquad
   \mathbb E[P'Z']=-\lambda.
\]
Here \(|\lambda|<1/3\). Otherwise the third forward spin has fixed ratio to \(N\) and the rigid boundary lemma supplies a pattern with the designated spins equal, already settled. By complement symmetry these moments give
\[
\begin{aligned}
 \Pr(P'=C,N'=C,Z'=X)&=1/6,\\
 \Pr(P'=-C,N'=C,Z'=X)&=(2/3+2CX\lambda)/8 < 1/6 .
\end{aligned}
\]
If every assignment of the first kind had a split off-pair at \(p\), flipping its temporary input would inject this set into the second. Consequently one assignment of the first kind has constant off-pair \(-C,-C\) as required. This finishes the proof.
