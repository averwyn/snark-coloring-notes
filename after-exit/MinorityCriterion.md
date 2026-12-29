# Conditions for a capacity-three minority witness

Retain the assumptions of the theorem of Majority.md. In the initial system of triples on \(A\) use \(Z=(x,z_1,z_2)\) for the three positions at the free contact of \(x\) and at the neighbors of \(y\) toward \(y\). Write \(F\) for the four contacts of \(uv\) when \(u,v\) are cubic. All counts are on expanded incidence subgraphs of this system. A saturated pattern means a pattern with all its boundary vertices saturated.

**Proposition.** Suppose none of the following conditions holds.

1. The three positions of \(Z\) belong to distinct phases and a subgraph of difference two contains \(Z\).
2. Both defect endpoints are cubic and a subgraph of difference three contains \(Z,F\).

Then either \(r\) is saturable or there is a solution with \(x\) saturated and \(y\) isolated mixed with a minority exposure equal to the spin of \(x\). In the latter case the minority type at \(r\) attains at least three.

Indeed, prescribing \(z_1=z_2=-x\) in the saturated assignment leaves \(y\) with the required exposure. After restoring \(r\), use spin \(-x\) at its free position. Both its edge spins are \(x\), and the mixed edge \(ry\) admits three units at the free position of \(r\).

If \(x,z_i\) belong to one part \(C\), request opposite saturated spins there by the switch lemma of Section 13 of Fixed.pdf. This part cannot carry two positions of \(F\), since this would require four slots. In the first outcome the proof of Majority.md prescribes the row on \(X_j=(x,z_j)\) with either sign for \(j\ne i\), preserving this pattern. Indeed \(C\) remains outside every reversed defect part. It is represented by one complementary phase with the chosen contact signs, and changing the target in the row on \(X_j\) does not affect any count. If a paired defect part supplies \(z_j\), set its free phase for the required negative sign as well.

In the other outcome \(x\) is mixed with exposure \(t\), and \(z_i\) is saturated at \(-t\). The third contact stays saturated, so the changed part and its complement still give a phase. Use the same defect construction with no additional row on \(X_j\), retaining \(z_j\) saturated. The isolated mixed \(y\) now accepts \(t\), so \(r\) can be saturated. The shared-part argument needs neither exclusion.

We may therefore suppose that the three phases in \(Z\) are distinct. With no defect row, the two rows prescribing \(Z\) work by the exclusion of condition 1. This covers a marked defect endpoint.

## A three-row count

Let \(L\) be any nonempty even list of distinct phases in a system containing \(Z\). Demand a specified product on \(L\) in addition to the two rows on \(Z\). If the rank count fails, either a subgraph of difference two contains \(Z\) or one of difference three contains \(Z,L\).

To prove this, first note that dependence of the three rows requires the support of \(L\) to be in \(Z\). The three singleton phases give the latter subgraph. Otherwise take an ordinary subfamily violating the rank test. If \(d\) is the dimension of combinations of the three rows even on each component, the total excess (sum of differences minus one per component) is at most \(d-1\). A component of difference one is a singleton phase. Thus \(d\ge 2\).

If \(d=2\), there is one nonsingleton component, of difference two. The projected rows on the components have rank one. Hence at least two of the phases of \(Z\) lie in that component. If all three do, the claim follows. Otherwise the two rows on \(Z\) project to a subspace of rank one supported on that component and the remaining singleton of \(Z\). The projection of the row on \(L\) must vanish on every other singleton. Thus those two components account for all of \(Z,L\).

If \(d=3\), all three phases of \(Z\) belong to a common component. It has difference at most three. If its difference is three, all other components are singletons avoiding \(L\), as required.

## Using the two alternatives

For four distinct phases of \(F\), apply the count to \(L=F\). Suppose instead a defect part \(P\) contains two defect positions and also one position of \(Z\). Its phase is free, with all three positions accounted for. With one defect pair use the ordinary row on \(I\) of WholeCapacity.md on the exterior and the one row between the other two positions of \(Z\). With two defect pairs keep \(P\) ordinary and use the trial at the other part, with its row on \(D_i\) if needed. The only way the two-row count can fail puts the two remaining positions of \(Z\) and the exterior pair in a subgraph of difference two. This includes coincident supports. Restore \(P\), and in the second case the other paired part with its omitted ordinary triple. Their net contribution to the difference is one. The resulting subgraph contains \(Z,F\) at difference three, excluded by condition 2. After the exterior assignment choose the phase of \(P\) to complete the prescription on \(Z\).

It remains that every paired defect part avoids \(Z\). Use the one- or two-pair contact rules from WholeCapacity.md. If no exterior row is needed, the prescription on \(Z\) alone works. Otherwise there are two alternative exterior pairs \(L_1,L_2\). The three-row count with \(L_i\) can fail only in a subgraph of difference three containing \(Z,L_i\). If both fail, the intersection of the two subgraphs has difference at least three since it contains \(Z\) and condition 1 is excluded. Their union has difference at most three. Restoring each omitted defect part and its ordinary attachment preserves difference and produces condition 2. This proves the proposition.

The first possible obstruction concerns a region containing the two terminals. The second has at most two spare positions after \(Z,F\) are counted. Their occurrence by itself gives no evidence of an infeasible assignment.
