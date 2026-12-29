# Minority capacity away from the exceptional edge

Assume that \(H=G-r\) is bridgeless, that deleting \(uv\) gives the parts \(A,B\) with \(x\in A,\ y,u,v\in B\), and that \(y\ne u,v\). Let \(p,q\) be the neighbors of \(x\) in \(H\).

**Theorem.** If \(p,q\notin\{u,v\}\) and at most one of \(u,v\) is marked, then either \(r\) is saturable or the minority type of \(r\) attains capacity at least three.

We strengthen the conclusions used in the six-distinct-vertices proof. Write \(\mathcal M\) for the disjunction of the following three outcomes.

1. The terminals are mixed with equal exposed spins.
2. The terminals are saturated at equal spins.
3. One terminal is saturated at \(X\) and the two other inputs of the isolated mixed terminal are both \(-X\). Either terminal may be the saturated one.

The first permits saturation of \(r\). The second gives minority capacity four. In the third use \(X\) on both edges at \(r\) and \(-X\) at its free position. The exit and the mixed terminal have opposite majorities and form an unmarked mixed edge, giving capacity three. The proof below takes \(x\) saturated in outcome 3, but the symmetric formulation will allow interchanging the terminal names in later applications. We invoke the constructions in Repeated and Fixed and specify all changes needed when the conclusion is \(\mathcal M\) in place of the original terminal alternative.

If a branch or defect end is marked, use Section 16 of Fixed for one marked branch, Sections 12 and 13 for two, and Section 11 for one marked defect end with unmarked branches. These constructions all give outcome 1. We may take all six named vertices cubic in \(G\). Use the incidence system of the six-vertex argument, on the variables \(A-\{x\}\) with unused contact lists \(W,Y,F\) at \(p,q\), at \(y\), and at \(u,v\), respectively.

## A region with two saturated contacts

The region arguments used in Section 3 and Section 6 of Repeated and in Sections 6–8, 11 and 14 of Fixed only need the following fact. Suppose a region containing \(u,v\) but none of \(p,q,x,y\) has just two outgoing edges, one to \(p\) and one to \(q\). Suppose there is an internal solution with both outgoing contacts saturated. Then \(\mathcal M\) holds.

Write \(b,c\) for the other two \(W\) spins. Outside the region use the ordinary triples away from \(p,q,y\), with patterns in maximal tight parts keeping their boundary vertices saturated. In this system \(Y_1,Y_2\) are in different parts, since otherwise adding \(y\) to such a part leaves at most one edge out toward \(x\). The two region spins may be complemented together.

If the region spins agree and \(b\ne c\), set the common spin to \(Y_1\). The path \(p,x,q\) uses \(t=-Y_1\), which is accepted by \(y\). If \(b=c\), make the whole list constant at \(b\). In general **constant \(W\) suffices** with no restriction on \(Y\). For a constant \(S\) use \(t=S\) if accepted by \(y\). Otherwise \(Y_1=Y_2=S\), so \(X=-S\) gives outcome 3.

Suppose the region spins differ. If \(b=c\) and either \(Y_i=b\), use the odd list with \(t=-b\). If \(Y_1=Y_2=S\) and either of \(b,c\) equals \(S\), use \(X=-S\). When \(b\ne c\), orient the region so that both branches have split pairs off \(x\). When \(b=c=S\), either orientation works.

Thus a failure forces
\[
 bcY_1Y_2=+1,\qquad b=c\ \Longrightarrow\ Y_1=Y_2=-b
\]
on every assignment. By the single-row rule the four positions must meet each part evenly. Hence up to indexing one part contains \(b,Y_1\) and another \(c,Y_2\). Both products are forced negative in every saturated pattern, since we can impose \(b=c\) by a row between their phases for any such patterns. In particular the vertices in each pair are distinct.

Apply the switch of Section 13 of Fixed at each \(Y_i\) vertex asking for a positive product. Only its mixed outcome can occur. Each of the remaining contacts stays saturated. With the new patterns and their complements impose \(b=c\) by one row. Take \(X=-b\), saturating both \(x,y\) at \(X\). Both switched contacts accept this input, and each of the isolated mixed branches sees \(X,-X\). This is outcome 2 and proves the region assertion.

## Distinct parts within each list

Suppose \(W\) and \(F\) each occupy four different maximal tight parts. Use Section 3 of Repeated through “Exhausting the rank failures”. The successful odd-list trial, the six-slot split with two positions of each list, and the split with all of \(W\) inside give outcome 1. For the six-slot split with all of \(F\) inside, use the preceding region assertion. This proves \(\mathcal M\) for at most two common parts.

For four common parts, if the two parity equations agree use the odd-list and split-\(Y\) trial of the same section. Otherwise impose constant \(W\), which makes \(F\) odd. The prescription works since no subgraph of difference at most three contains all of \(W,F\), by the bridge count there. Constant \(W\) gives \(\mathcal M\) as observed above.

For three common parts, the remaining configuration in Section 3 of Repeated has a maximal subgraph \(C\) of difference two carrying the private \(W,F\) parts \(a,b\) and both positions of \(Y\). As there, it contains no common part by the six-slot split. Write \(a,b\) for the private spins and \(s_1,s_2,s_3\) for the common spins at \(W\), with \(a,s_1\) at \(p\) and \(s_2,s_3\) at \(q\). Write \(\prod F=\delta b s_1s_2s_3\). Fix any saturated internal patterns, allowing each to be complemented.

For **each** assignment of \(C\) impose
\[
                         s_1=\delta b,\qquad s_2=-s_3 .
\]
Indeed, contracting the assigned \(C\) to one phase produces no nonsingleton tight subgraph, by maximality. The two independent rows would require, in a failure, a subgraph of difference two containing that phase and all three shared phases. Expanding would give difference three containing \(W,F\), impossible. Complement globally to fit the chosen orientation of \(C\). The defect product is negative.

* For \(ab=\delta\), the pair at \(p\) is constant at \(a\). Failure of outcome 1 forces \(Y_1=Y_2=-a\).
* For \(ab=-\delta\), both branch pairs are split. If \(Y_1=Y_2=S\), we have outcome 3 with \(X=-S\).

Hence a failure forces \(abY_1Y_2=\delta\) identically on \(C\). A single row inside \(C\) shows that the phases \(a,b\) carry the two \(Y\) positions, one each. Indeed \(a,b\) are distinct phases, as are the two at \(Y\), and the only tight subgraphs of the phase system restricted to \(C\) are singleton phases.

Now use the remainder of the three-common-parts reduction in Section 3 of Repeated and Section 15 of Fixed through “The private phase in an active obstruction”. Its premise \(ab=\delta\Rightarrow Y_1=Y_2=-a\) holds for all admissible patterns as above. Its prescription \(s_1=s_2=s_3=-\delta b\) gives outcome 1 whenever realized. The reduction shows that an obstruction with four active phases requires that **\(b\) does not carry a position at \(Y\)**. In fact, if all four phases are active and \(b\) carries a position at \(Y\), the reduction there forces all contact signs equal within each part and \(\delta=1\). Then \(a=b\) contradicts \(Y_1=Y_2=-a\). This contradicts the preceding paragraph. Only the two three-active-phase configurations remain. The literal reductions and the two tables of Section 15 of Fixed give outcome 1 in both, with respective common exposed spins \(-1\) and bit one. The final construction of that section with potentially unequal saturated terminals is never used.

## Repeated parts within a list

For precision we trace the remaining uses of the original terminal alternative. The arguments cited here are used under the assumption of failure of \(\mathcal M\). Every earlier implication of a failure remains valid because its successful trial gives one of our outcomes, with the replacements specified below.

* Suppose \(F\) occupies four parts and \(W\) two parts. In Section 5 of Repeated permit all internal patterns with saturated boundary vertices in the initial product comparison. Different products give the odd-list trial. With two positive products use the same section or impose equality of the two \(W\) phases together with odd \(F\). The latter count passes since difference two cannot hold \(W,F\). With forced negative products neither third vertex can repeat a designated vertex, by Section 3 of Fixed. Thus “One reversed piece with an independent exit spin” in Section 5 of Repeated applies, giving outcome 1. The subsequent cases with repeated physical contacts are unnecessary.
* For \(F\) in four parts and \(W\) in three, use Sections 6–8 of Repeated. In Section 6 use the region assertion above for the second exclusion. Its other trials use a common exposed spin. In Section 7 the single switches use \(xq\) or \(xp\) with the same exposure as \(y\), the reversal uses the path of order five with this exposure, and the paired switches use \(t=c\) or \(t=b\). Section 8 uses the independently chosen spin at \(p\) to fit \(y\), or its specified equal-exposure paths in the cases of an attachment at \(q\) or \(y\). All are outcome 1.
* For \(F\) occupying three parts use Sections 5–10 of Fixed. In Section 6 replace exclusion 3 by the region assertion above, also whenever this exclusion is invoked later. The six-position construction in that section chooses a spin accepted by \(y\). The remaining trials of Sections 6–7 use odd or constant \(W\) with a common exposure, Sections 8–9 use the same exposure on the switched paths, and Section 10 uses a free branch or terminal spin to get the common exposure. Each is outcome 1.
* For \(F\) occupying two parts, Section 11 of Fixed uses precisely these same trials away from a simultaneous attachment at \(p,q\). With both attachments at the branches, use Section 13 there for the crossed case followed by the strengthened region assertion. In the parallel case Section 14 there gives outcome 1, first by \(t=c\) with split \(Y\) and otherwise by setting \(Z=-Ptc\) on the mixed edge \(xq\).

Three \(W\) positions or three \(F\) positions in a single part are excluded by the original bridge argument. This exhausts the six-distinct-vertices setting and proves the theorem.
