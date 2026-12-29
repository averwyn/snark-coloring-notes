# Two or three repeated pairs

Use the seven positions \(b,c,i,j,k,Y_1,Y_2\) of FiveContacts.md. Thus \(i\) is at the vertex called \(a\) in Zone.md and \(j,k\) are at \(g,h\). In tables and lists of positions write \(y,z\) for \(Y_1,Y_2\). The contact list uses \(y\) as a position, whereas a reference to a vertex or edge uses \(y\) for the terminal. A reference to a part means a maximal tight part in the system on \(A-\{x\}\) with ordinary triples away from \(p,u,v,y\).

**Proposition.** Suppose no part has three listed positions, and two or three parts have two each. Assume no subgraph of difference two covers any of
\[
          bcijk,\qquad bcyz,\qquad ijkyz .
\]
Then \(r\) is saturable or its minority type attains capacity at least three.

A subgraph of difference two cannot contain six of the seven positions either. Otherwise all six slots are used, and adjoining \(p,x,u,v,y\) leaves a single edge to the remaining contact, a bridge. We count actual incidences separately even at the same vertex.

If \(b,c\) are together, the reversal at the end of AdjacentOnePair.md applies regardless of their product. Indeed the two contact vertices are different, since they both face \(p\). The three-contact identity gives a reverse assignment taking two equal inputs from the saturated \(p\). The third contact may repeat a vertex, in which case we retain the off-pair there, including the input from \(p\). At an ordinary third neighbor, its product row and the row splitting \(Y_1,Y_2\) cannot fail together by the exclusion of \(bcyz\). A marked neighbor costs no row. This leaves either sign at \(p\) and either exposed spin at \(y\) available for the path \(x,u,v\). Hence assume \(b,c\) separated. The positions \(Y_1,Y_2\) are separated by bridgelessness.

## A finite test on contact choices

We describe a finite enumeration with no graph size parameter. All choices are local to a part. Complementation multiplies every spin in a part by its phase. At a part carrying a pair, take the reference phase at its third position, which may occur in an ordinary triple outside the part. Thus the options in any one row below can be interchanged with the spin of that position **fixed**. A bare sign denotes a saturated contact. A subscript \(m\) denotes a mixed contact that must face a saturated neighbor. A position alone in its part has just the option \(+\) before the phase is applied.

\[
\begin{array}{c|l}
\text{code}&\text{available ordered pairs before complementation}\\\hline
+&(+,+)\\
L&(+,+),(-,+)\\
R&(+,+),(+,-)\\
N&(+,-),(-,+),(+_m,-),(+,-_m)\\
n&(+,-),(-,+),(+_m,-),(-,+_m)
\end{array}
\]

Here and in the table we order the two positions as they occur in \(bcijkyz\). The \(N,n\) codes are unrelated to a prescribed input. The sign convention at the third slot can be reversed by changing the reference phase there. For a part having just one listed position, fix any ordinary pattern and its complement.

If only positive products are possible in saturated patterns, use \(+\). If both products occur, orient one pattern of each product to agree at the third position. These two pairs differ in exactly one sign, giving \(L\) or \(R\). If the product is forced negative, the two opposite saturated pairs are independently available by fact 1 of RepeatedW.md. Apply the switch of Section 13 of Fixed to either designated contact, requesting equal spins. Only the mixed outcome can occur. Orient the first switch to give the pair \((+_m,-)\), fixing the reference phase. For the second switch the ordered pair then has one of the last two forms in the table. All third contacts stay saturated. These options therefore preserve the original phase system with fixed occurrence signs.

Write \(P_0,X,U,V,Y_0\) for the spin sums at \(p,x,u,v,y\). For each sign list and set of mixed contacts choose signs \(e,f,g,t\) for \(px,xu,uv\) and the common exposure at \(x,y\), respectively. Form
\[
 P_0=b+c+e,\quad X=e+f+t,\quad U=f+i+g,\quad
 V=g+j+k,\quad Y_0=Y_1+Y_2+t.
\]
Require different sums across the path edges and opposite statuses across all seven contact edges. If the two terminal statuses agree, this suffices. In the mixed case \(r\) is saturated and in the saturated case \(r\) is isolated mixed with a minority free position. If just one terminal is mixed, require its sum to be \(-t\) and that it be isolated mixed in \(H\). For \(x\) this requires \(p,u\) saturated. For \(y\) it follows from the contact test. Now \(r\) can use the spin \(-t\) at its free position and three units there. The new mixed paths away from \(r\) are subpaths of \(p,x,u,v\), isolated vertices or paths in the chosen parts. The switches join no mixed paths to these subpaths.

Let \(D\) consist of all sign vectors on the listed phases for which **none** of the available local choices passes this test. In a counterexample every ordinary phase assignment must restrict to a vector of \(D\). Hence the following checks are necessary.

1. The set \(D\) is nonempty. For each phase some pair of vectors of \(D\) differ at that phase alone.
2. For every triple of phases and any one of them, the projections on that triple of pairs in \(D\) differing at the indicated phase alone cover all eight vectors, unless some subgraph of difference two contains the triple.
3. Record every triple failing check 2. Merge sets having at least two phases in common until no more merging is possible. Each recorded set after merging is still contained in a subgraph of difference two, so its positions must respect the four slot exclusions above.

Check 1 is the single reservation of FiveContacts.md. For check 2 use the matching proof there. In the absence of such a subgraph, match ordinary triples to phases avoiding all three specified phases. Direct arcs from each matched phase to the other two in its triple. Every matched phase can reach an unmatched phase different from the one to be flipped, since otherwise the unreachable matched phases and that one phase would give a nonsingleton tight subgraph. By choosing spins toward the unmatched phases in order of increasing distance, we can meet every prescription on the three phases with the chosen phase flippable. Check 3 uses the fact that the intersection of subgraphs covering two distinct phases has difference at least two.

## The list remaining after these tests

DualContacts.py computes the local acceptance table both by the sums above and by the 74 words after restoring the exit. They agree on all 312 accepted sign and status records. To reproduce the enumeration, partition the seven ordered positions into pairs and single positions. Discard a pair \(bc\) or \(yz\) and any partition for which two groups cover an excluded list. Identify partitions under interchanges within \(bc,jk,yz\). For each representative, take the Cartesian product of the five codes over all pairs. Use both phase signs for every group, recording failures and applying checks 1--3. There are eleven partitions with four phases and seventeen with five, giving \(1375+425=1800\) choices. Nine remain, listed here with the two variants \(N,n\) abbreviated by a minus sign. The last column gives a required set in check 3 when used below.
\[
\begin{array}{c|l|l}
 &\text{groups and codes}&\text{required positions}\\\hline
1&b,\ (cj)^+,\ (ik)^+,\ y,\ z&\\
2&b,\ (cj)^+,\ i,\ (kz)^+,\ y&\\
3&b,\ c,\ (iz)^+,\ (jk)^-,\ y&\\
4&b,\ (ck)^+,\ (iz)^+,\ j,\ y&bijz\\
5&(bj)^+,\ (cy)^-,\ i,\ (kz)^+&bijkz\\
6&(bj)^+,\ (ck)^+,\ (iz)^+,\ y&\\
7&(bj)^+,\ (ck)^+,\ i,\ y,\ z&
\end{array}
\]

## The first four rows

In row 1 the contacts \(i,k\) are distinct vertices by triangle exclusion. Apply the switch of Section 13 of Fixed at \(i\), asking for a negative product. We obtain \(i\) mixed at \(U\) from the saturated \(u\), with \(k=-U\) saturated, so \(v\) is mixed. Split \(Y_1,Y_2\) by one row. The mixed edge \(px\) uses \(t=-Ubc\).

In row 2 repeat the test allowing the extra success
\[
                 b=c,\qquad j=-k,\qquad Y_1=-Y_2
\]
from AdjacentOnePair.md. Its proof only needs the part of \(i\) to have no other designated position. Take ordinary patterns for this part. No other selected part contains an ordinary neighbor of the vertex of \(i\), since it would then also contain \(i\). Thus the same proof applies with our two pairs. The last check in DualContacts.py eliminates row 2.

In row 3 reverse the part containing \(j,k\), now taking \(v\) saturated with selectable spin \(V\). Use the reversal at \(b,c\) from the start of this section with \(j,k\) in their place. If splitting \(Y_1,Y_2\) and the exterior row at its third neighbor fail together, the resulting subgraph of difference two contains \(j,k,Y_1,Y_2\). It also contains \(i\), since that phase holds \(Y_2\). This violates the third exclusion. For any \(b,c,i\) a choice of \(V\) makes \(b,c,i,V\) odd. Thus the path \(p,x,u\) works with its center spin accepted by \(y\).

In row 4, if the two contacts of \(iz\) are distinct, use the switch at \(i\) as in row 1, with \(Y_2=-U\). Ask for \(b=-c\) and either \(j=-U\) or \(k=-U\). Both two-row counts cannot fail since their union would contain \(b,c,i,j,k\) in difference two. Thus \(t=U\) works at \(x,y\).

Otherwise \(i\) is the actual vertex at \(Y_2\), and has one other neighbor \(m\) besides \(u,y\). Indeed a mark at \(i\) or at this other neighbor makes \(i\) an isolated phase. Removing it from the required subgraph through \(b,i,j,Y_2\) would leave a tight subgraph containing the distinct phases of \(b,j\). Prescribe
\[
                          j=-b,\qquad c=j.
\]
Failure would put the phases of \(b,j,c\) in difference two. Its union with the required subgraph for \(b,i,j,Y_2\) would have difference at most two and contain six listed positions, counting \(k\) along with \(c\). Thus these prescriptions are possible. Use ordinary spins in the part of \(i\).

Write \(B=b\), so \(j=k=c=-B\). If \(i=B\) works, the path \(p,x,u,v\) with successive spins \(B,-B,B\) has \(t=-B\), accepted by \(y\). Otherwise the two inputs at \(m\) off \(i\) are both \(B\), since we could have changed just this vertex. The vertex \(m\) cannot be \(p\), as \(i\) would then also occur in the first two positions. It is unmarked, since a mark could adjust.

If \(Y_1=-B\), keep \(i=-B\) and saturate \(x\) at \(B\), with \(p\) isolated mixed and \(uv\) a mixed edge. This gives the minority witness. If \(Y_1=B\), make \(i\) mixed and saturate \(u\) at \(B\). The path \(m,i,y\) has all off-path inputs \(B\) for \(t=B\). The vertex \(v\) is isolated mixed and \(px\) is a mixed edge since \(b,c\) are split. This saturates \(r\).

## Row 5

Let \(L\) be the required subgraph of difference two through \(b,i,j,k,Y_2\), expanded to its actual tight parts. Its five specified positions leave one slot. The part \(C\) of \(c,Y_1\) is outside \(L\) and has one remaining position. Adjoin \(p,x,u,v,y\) to these two pieces. By bridgelessness, the two slots are either both marks or both edges to the exterior. In the edge case the two outgoing spins may be set arbitrarily when their vertices are saturated. Indeed treat these inputs as two artificial leaves, whose relative spin can be specified by one row since a common tight part would need four spare positions. Marked neighbors need no row. If the two incidences lead to the same ordinary neighbor, it may be handled in this same way. Thus the two pieces may be oriented separately.

If \(b=i=k=S\) can be achieved in \(L\), then \(j=Y_2=S\) also. Take \(c=-S,Y_1=S\) by the negative pair, \(x\) saturated at \(-S\), and the mixed edge \(uv\). This gives the minority witness.

Otherwise impose \(b=i=-1\) in \(L\) by one row and complementation. We necessarily have \(k=Y_2=+1\). The part \(T\) containing this positive pair has a third position leading to a triple \(m\) in \(L\). An isolated phase of \(L\) would leave a tight subgraph containing the two other phases. If the third spin could be specified independently of the common sign of the pair, we could change that sign alone, a contradiction. Thus the three spins are rigid, necessarily all equal by Section 15 of Fixed. The same section permits us to take \(T\) to be a single vertex. For clarity, in a nonsingleton rigid piece change the common sign to \(-1\). If this fails at \(m\), its other inputs are both \(-1\). The local change under “Every active part is a single vertex” in that section keeps the designated pair saturated at \(-1\) and makes the third contact mixed on a path ending at \(m\). Thus \(b=i=k=-1\) succeeds as before. This use of the earlier construction needs only the three rigid contacts and the one ordinary attachment.

Write \(d\) for that single vertex. The two other inputs at \(m\) must both be \(-1\), since otherwise flipping \(d\) would give the successful common sign. Apply the switch to \(C\) at \(Y_1\), requesting equal signs with \(c\). Only the mixed outcome occurs. Orient it to take \(+1\) from \(y\), with \(c=-1\) and its remaining contact saturated. Now saturate both \(x,y\) at \(+1\) and make \(d\) mixed. The vertex \(p\) is isolated mixed. On \(u,v,d,m\) take successive spins \(+1,-1,+1\), giving alternating sums \(+1,-1,+1,-1\). The two remaining slots still have saturated contacts. This gives the isolated minority witness and finishes row 5.

Rows 6 and 7 are the two positive pairs at opposite ends of the path, treated next.
