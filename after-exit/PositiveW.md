# One repeated pair on the path side, positive and away from D

Use the hypotheses, notation, facts 1–3 and two-slot region of RepeatedW.md. Assume \(W\) meets exactly three maximal tight parts. Denote the repeated part by \(R\) and the two other spins by \(J,K\).

**Theorem.** Suppose the last slot of \(R\) is off \(D\), and some pattern on \(R\) gives equal spins to the two designated contacts. Then the terminal alternative holds. The last slot of \(R\) is allowed to be a mark or the free position of \(y\).

Write \(Q\) for the common spin of the positive pair in \(R\). Condition (1) of RepeatedW.md holds exactly when \(J,K,d\) are nonconstant and their majority is \(Q\). First impose
\[
                              J=-K,\qquad Q=d.
\]
These two product rows are independent because only the second uses \(R\). Failure of the rank test requires a phase subgraph \(C\) of difference two covering both supports. If all three positions in \(D\) occur in distinct phases this would require seven slots, impossible. Otherwise \(P_0\) carries two positions of \(D\), of product \(\delta\), and the remaining position has spin \(L\), so \(d=\delta L\). Now \(C\) covers \(W\) and \(L\), and cannot contain \(P_0\) by the same count. Adjoining \(P_0\) gives the two-slot region. As before the remaining slot at \(P_0\) is a mark or an outgoing edge, after the movable-defect reduction. If it is a mark, the remaining slot in \(C\) is at \(y\).

Throughout the forward constructions the remaining slots of \(P_0,C\) stay saturated. Two outgoing edges can be filled by the forward exterior construction of RepeatedW.md with arbitrary prescribed spins. Thus we can solve only the rows of the region.

The contracted \(C\) is connected. It has at least the three phases of \(W\) and each component of difference one could only be a singleton phase. In particular the last contact of \(R\) is an edge to an ordinary triple \(h\) in \(C\). Its other two positions \(H_1,H_2\) are in distinct phases. If \(\delta\) can vary over patterns of \(P_0\), set \(J=-K\) by one row in \(C\), then choose \(\delta\) for \(Q=d\). Assume henceforth that \(\delta\) is fixed in all patterns of \(P_0\).

## A rotation of three signs

Delete \(R,h\) from the contracted system in \(C\). This leaves difference two, and every nonempty set of remaining triples still has at least two more incident phases than triples. For any fixed choice of patterns on those phases, form a real matrix with the incidence signs and independent positive magnitudes. Deleting any two columns leaves a perfect matching by Hall's theorem, so the associated determinant is a nonzero polynomial. Choose magnitudes avoiding all these finitely many zeros. The kernel has dimension two and projects invertibly to every two coordinates. As a nonzero vector travels on a half-circle in the kernel, beginning and ending with no zero coordinate, the signs solve the remaining triples on each open interval between zeros. A single phase changes at each zero.

If \(J,K,d\) use three distinct phases, the majority changes somewhere. On the two intervals at that change the lists are both nonconstant, since a constant triple cannot change majority in a single step. On each interval set \(Q\) to the majority, using the fixed pattern on \(R\) or its complement. The third spin of \(R\) therefore changes too. If \(h\) were constant on both intervals, \(H_1,H_2\) would both have to change, impossible. This proves (1). If \(d=-J\) or \(d=-K\) in the chosen patterns, the list is always nonconstant and its majority changes when the remaining sign changes. The same argument applies.

Thus, up to exchanging \(J,K\), the position of \(L\) belongs to the part \(S\) of \(J\), and every pattern there has \(LJ=\delta\). By connectedness \(S\) has one more edge, to a triple \(g\) of \(C\). It may happen that \(g=h\).

## When \(P_0\) contains \(V,M\)

Here \(L=N\). First suppose that \(N,J\) are carried by different vertices. Apply the switch of Section 13 of Fixed.pdf in \(P_0\) at \(M\) keeping \(v\) saturated, and in \(S\) at \(N\) keeping the contact at \(J\) saturated. Ask in each case for the saturated product opposite the fixed one. This gives mixed contacts \(M,N\), with both other contacts in each part still saturated. The switches and their complements allow
\[
                     V=J=-A_0
\]
when \(a\) is saturated at \(A_0\). Use the switched pattern of \(S\) as a phase whose incidence to \(g\) and spin \(J\) complement together. Impose \(Q=J\) by one row in \(C\), then complement the switch of \(P_0\) to agree at \(a\). The vertex \(u\) is isolated mixed with two opposite inputs from \(a,v\). Set \(x\) to \(Q\) if \(K=Q\) and to \(-Q\) otherwise. This works for \(b,p,c\), whose four positions are \(Q,Q,Q,K\).

Suppose next that \(N,J\) occur at one vertex \(s\), and \(S\) is nontrivial. Deleting \(s\) leaves a balanced piece with one end at the remaining position of \(S\) and the other at the internal neighbor of \(s\). By Section 3 of Fixed.pdf the spin \(J\) can be chosen independently of the saturated spin entering \(g\). In the system with \(R,h\) deleted impose \(H_1=-H_2\) by one row, then choose \(J=-K\) while keeping the spin entering \(g\). Set \(Q=J\). As \(\delta=+1\), we have \(d=J\), giving (1).

We can now assume \(S=\{s\}\), so \(s\) is adjacent to \(a,g\) and, say, \(b\). We again have \(\delta=+1\).

### Different triples \(g,h\)

Delete \(R,S,g,h\) from the contracted system in \(C\). The positions \(H_1,H_2\) remain in distinct phases, so impose \(H_1=-H_2\) by a single row. Let \(G_1,G_2\) be the other two inputs at \(g\). Restore \(R\) in its positive pattern. Use the switch at \(M\) in \(P_0\) as above, with \(a\) saturated at \(A_0\) and \(v\) saturated at \(-A_0\). Thus \(u\) is isolated mixed, and \(x\) may take either saturated spin \(T\).

Use the five-vertex mixed path \(g,s,b,p,c\). Its off-lists in the two layouts are
\[
 (G_1,G_2),(A_0),(Q),(T),(Q,K)
   \quad\text{or}\quad
 (G_1,G_2),(A_0),(K),(T),(Q,Q).
\]
The following choices work in both layouts.
\[
\begin{array}{c|ccc}
\text{condition} & Q & A_0 & T\\ \hline
G_1=-G_2 & K & -K & -K\\
G_1=G_2=K & K & -K & K\\
G_1=G_2=-K & -K & K & K
\end{array}
\]
The spin from \(R\) automatically completes \(h\) since \(H_1,H_2\) differ. All positions away from the five-vertex path are filled independently as above.

### A common triple \(g=h\)

Reverse \(P_0\) by fact 3 with the input \(A_0\) from the saturated \(a\) at \(M\) and off-pair \(A_0,A_0\) at \(v\). Use the first row of (2) in RepeatedW.md with \(b,c\) both saturated at \(-A_0\) and \(t=A_0\) the common exposed spin at \(x,y\). Saturate \(g=h\) at \(A_0\). The singleton \(s\) receives \(A_0,-A_0,A_0\), and \(R\) accepts \(-A_0,-A_0,A_0\) by fact 2. Deleting \(R,S,g\) from \(C\) leaves difference one, hence a connected tight piece. Its inputs include the opposite spins at \(K\) and from \(g\), so fact 2 accepts any last input. This includes \(t\) if the last position is at \(y\). A mark of \(P_0\) is on an isolated mixed vertex, and in the exterior case only the prescribed input of \(P_0\) and \(t\) are required.

## When \(P_0\) contains \(M,N\)

Here \(S\) carries \(V,J\), and both remaining slots lead to the exterior. In \(S\) use an ordinary reversal with a constant off-pair \(E,E\) at \(v\), retaining the inputs at \(J\) and from \(g\). This is possible by fact 3 if \(V,J\) occur at distinct vertices. If they coincide, omit \(v\) from the reverse triples, solve the remaining triples with an artificial leaf for the input from \(g\) if needed, then set the input at \(J\) equal to the other off-spin at \(v\). For a singleton choose the two off-inputs equal directly.

Use the second row of (2) in RepeatedW.md, with \(A_0=-E,\ t=E\) and \(b,c\) saturated at opposite spins, fitting the retained input at \(J\). The part \(R\) accepts these inputs and either spin from \(h\) by fact 2. Indeed in the parallel layout it is nontrivial by simplicity, and in the crossed layout the two inputs are opposite. At \(P_0\), fact 2 accepts \(A_0,A_0\) and the arbitrary input from outside since \(M,N\) are distinct vertices.

It remains to fill \(C\) after deleting \(R,S\), now in its original vertices. Use the reverse orientation, with \(g,h\) saturated, and distinct artificial leaves for the incoming spins at \(K\) and at the remaining exterior position. We need only specify the spin at \(g\) and the input at \(K\). If the single row prescribing their relative sign passes the count, complementation fits them both. If it fails, a tight piece contains \(g\) and the leaf for \(K\). The leaf costs two slots, and \(g\) costs one at the edge to \(S\). Thus no further position is used, in particular \(h\) does not belong to this piece. Removing the leaf leaves a balanced piece with ends \(g\) and the vertex carrying \(K\) in opposite classes. By Section 3 of Fixed.pdf we can prescribe both spins there, with \(g\) saturated and the vertex at \(K\) mixed. The rest of the reverse system is solvable by the ordinary forest rule, since the tight piece used no other slot. Finally the exterior can supply the input chosen for the remaining position of \(C\) and the bit \(t\) at \(y\).

The finite substitutions in this argument are checked in PositiveW.py and RepeatedW.py. The graph and rank arguments are independent of these checks.
