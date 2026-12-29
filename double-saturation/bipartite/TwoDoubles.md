# Absorbing both pairs of contacts

Assume the setting of TightPairs.md. This is a sufficient criterion for a saturated exit which also covers two repeated pairs across the two neighbors of one terminal.

**Theorem.** Take variables \(A\setminus\{x\}\) and ordinary triples at the cubic vertices of \(B\setminus\{p,q,y\}\). Suppose some incidence subgraph \(K\), not necessarily connected, has two more variables than triples and contains all four variable contacts at \(p,q\), counted with multiplicity. Then \(r\) can be saturated. In particular this holds for two disjoint tight subgraphs each containing one contact at \(p\) and one at \(q\).

**Proof.** Take \(K\) maximal by inclusion with the stated properties. It has six unused positions, four going to \(p,q\). In \(H\), the set
\[
                  U=V(K)\cup\{p,q,x\}
\]
does not contain \(y\). Thus it has at least two edges out by bridgelessness and connectedness. Both remaining positions must be actual edges, say \(zh,z'h'\), with \(z,z'\) variables of \(K\), and \(h,h'\in B\setminus U\). No vertex of \(U\) carries a mark. We have \(z\ne z'\), since otherwise \(U\setminus\{z\}\) has at most one edge out. Likewise \(h\ne h'\). Indeed \(U\cup\{h\}\) would have at most one edge out if \(h=h'\), so it would equal \(H\). In that case \(h=y\), a cubic vertex of \(G\), and there is no mark anywhere.

Reverse the roles in \(K\). Use \(p,q\) and all triples of \(K\) as saturated variables. At each old variable in \(K\) other than \(z,z'\), now mixed, impose a nonconstant triple on the new variables. Also impose the row \(p+q=1\) modulo two. Failure of the sufficient one-row criterion in Bipartite.md would put \(p,q\) in one tight subgraph \(F\) of this reversed system. Two of its three spare positions go to \(x\), so \(F\cup\{x\}\) has at most one edge to its nonempty complement in \(H\), impossible. This supplies the inner assignment. It makes \(x\) isolated mixed with either saturated bit \(t\) on \(r\).

Outside \(U\), retain the old variables and impose ordinary triples at all cubic vertices of \(B\) outside \(U\) except \(y,h,h'\). Their neighbors are all exterior variables. The two crossing edges \(zh,z'h'\) will be the only mixed edges of \(H\). For each of \(h,h'\) that is unmarked and different from \(y\), prescribe the parity on its two exterior variable neighbors to give odd parity on the four off-edge positions of the corresponding mixed edge. Each row has weight two by simplicity.

We prove that these zero, one or two prescribed rows satisfy the incidence lemma's sufficient criterion. For a single row to fail, some exterior tight subgraph \(D\) must contain the two variable contacts of the corresponding vertex, say \(h\). Then \(K\cup D\), together with the original ordinary triple \(h\), still has difference of counts two, contrary to maximality of \(K\).

Suppose both rows occur and they fail jointly. Consider a violating exterior incidence subfamily with all exterior variables retained. No tight component can contain both contacts of a single row by the preceding maximality argument. The dimension \(d_I\) in the incidence lemma is at most two.

* If \(\sum_C(k_C-1)=0\), all components are tight. Some nonzero combination of the two rows has even multiplicity on every component. Only their sum can do this. The two distinct components met by the first row must then also be met by the second. Together they have difference of counts two and contain all four exterior contacts.
* If \(\sum_C(k_C-1)=1\), one component has difference two, all others are tight, and \(d_I=2\). Each row individually has both contacts in one component. Both must use the component of difference two.

No larger sum permits failure. In either case let \(D\) be the exterior subgraph of difference two just found. Adjoin \(D\) and the two original ordinary triples \(h,h'\) to \(K\). The new difference is \(2+2-2=2\), again contradicting maximality. This reasoning allows repeated contacts even when the two rows coincide.

Solve the resulting exterior system. If \(y\notin\{h,h'\}\), choose \(t\) to make \(y\) isolated mixed. Otherwise choose \(t\) to meet the remaining odd parity of its mixed edge. A marked exterior endpoint at either crossing imposes no equation by the one-mark rule of Bipartite.md. Thus both mixed edges can be completed, all remaining mixed vertices are isolated, and \(r\) is saturated. The proof is symmetric under exchanging the terminals.
