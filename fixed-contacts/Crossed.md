# One crossed pair at a defect

Use the incidence convention of [PairAlternative.md](PairAlternative.md). Let \(T\) be an unmarked tight piece with positions \(d,e,z\). Attach \(d\) to \(u\), \(e\) to \(v\), and join \(u,v\) by an edge. The vertices \(u,v\) are distinct and unmarked, and \(d\ne e\) as vertices. Let \(I,J\) be the two other inputs at \(u,v\), respectively, from saturated vertices. The remaining position at \(z\) goes to a mixed vertex \(h\) different from \(u,v\) with two exterior inputs \(R,S\). These inputs represent saturated neighbors or free positions. We assume that there are no other mixed edges at \(h\). The third position may repeat \(d\) or \(e\).

**Theorem 4.** Fix an ordinary assignment on \(T\), and let \(\epsilon\) be its product at \(d,e\). If the product is fixed over all ordinary assignments, there is a sign \(\delta\), depending only on \(T\), such that
\[
                  IJ=-\epsilon \qquad\text{or}\qquad RS=\delta
\]
suffices to complete the piece and the three mixed vertices \(u,v,h\). The longest mixed path has order at most four, and \(h\) is isolated mixed or an endpoint of a single mixed edge. If both products occur in ordinary assignments then no condition is needed. There is likewise no condition when \(z\) repeats \(d\) or \(e\).

The theorem also applies when \(h\) has a free mark used as one of \(R,S\). Its spin can then meet the second condition, and an edge with this sole mark fits either charge. If instead the last position itself is a mark at \(z\), omit \(h\). The constructions below use \(z\) saturated or isolated mixed in this version. Thus the mark fits for any \(I,J\).

## The forward choice

When \(IJ=-\epsilon\), the four off-spins at \(uv\) have product \(-1\). This is exactly the criterion for a mixed edge. Complement the whole piece if needed so \(h\) is nonconstant. This also proves the assertion when both products occur. More generally any construction keeping \(d,e,z\) saturated with product \(-IJ\) works, since its phase can be chosen in the same way. If \(d=z\) or \(e=z\), either product is available by the small-cut argument of Theorem 3. Assume henceforth that the contacts are distinct and \(J=\epsilon I\).

## The reversed piece

With \(B\) saturated in \(T\), first allow all three input spins at \(d,e,z\) to vary. Keep any constructed pair of off-spins at \(z\), and choose \(\delta\) to be the negative of their product. Dropping the temporary input at \(z\) then makes \(zh\) a feasible mixed edge whenever \(RS=\delta\). This remains true under simultaneous complementation of the reversed piece. Such a choice will be independent of \(I\).

For \(\epsilon=+1\) the reversed mean product of the incoming spins at \(d,e\) is \(-1/3\) by the three-contact identity of the bipartite deletion theorem. Equivalently, if \(n(\tau)\) counts forward assignments at a boundary triple \(\tau\) and \(N=\sum_\tau n(\tau)\), the reverse count with incoming \(\tau\) is \((N-n(\tau)-n(-\tau))/2\). Conditional on all internal spins and the third input, the inputs at the distinct vertices \(d,e\) are independently free or forced. A negative mean therefore supplies two constant off-pairs of opposite sign, say \((D,D),(-D,-D)\). The path \(d,u,v,e\) works using successive edge spins
\[
                         -D,-I,D .
\]

For \(\epsilon=-1\), suppose one of the off-pairs at \(d,e\) can be constant while the other is split. If the first is constant, complement the piece to make that pair \((-I,-I)\) and use edge spins \(I,-I,I\). If the second is constant, make it \((I,I)\) and use \(-I,I,-I\). In each case use the separate edge \(zh\) as above.

## When the two pair products always agree

It remains to consider \(\epsilon=-1\) with no such reverse assignment. Drop the reversed triples \(d,e\), and represent the input at \(z\) by a degree-one variable. Every solution extends to those dropped triples by choosing their two incoming spins independently. Thus the four off-positions at \(d,e\) always have total product \(+1\).

Use the one-row incidence test on this system. For clarity, maximal tight subgraphs partition the variables since the difference (number of variables minus number of rows) is at least one on any nonempty incidence subgraph, and tight subgraphs that intersect have tight union. Any row is included with all its neighboring variables. The one-row test says that if a list of even size meets a maximal tight subgraph an odd number of times, either product can be imposed. To see this directly, allow one extra vector over \(\mathbb F_2\) equal to the sum of the coordinate vectors of the listed positions. Use the pair-difference vectors for each ordinary row as in the forest rule. For any subfamily of rows the latter vectors span the even subspace on each of its components. Failure of Rado's count with the extra vector requires every such component tight and the list even on each, with no odd occurrence outside the subfamily. This contradicts the stated odd intersection. Independent representatives permit the extra equation by linear algebra.

Consequently each maximal tight piece meets these four positions evenly. Each has only three free slots. There are exactly two such pieces \(K_1,K_2\) meeting the list, each using two slots. Neither contains the degree-one variable since that would cost two more slots. Their third positions are edges \(s_i t_i\) from \(s_i\in B\) in \(K_i\) to \(t_i\in A\) in the remainder. The two \(t_i\) may coincide, including with \(z\). Indeed neither of the two new pieces can use a triple of the other as it retains all its neighbors. The four slots to \(d,e\) have already been counted, and \(z\) cannot occur as a triple in these pieces.

After removing \(K_1,K_2,d,e\), the remainder \(Q\) is tight in the forward orientation, with positions \(t_1,t_2,z\). All remaining \(B\)-triples are complete and the difference is one. Each component has positive difference, as a closed cubic component would disconnect \(T\). This proves connectivity.

If a piece \(K_i\) has more than one vertex, it accepts any triple of inputs from \(d,e,t_i\) by Corollary 2, keeping its contacts mixed. A singleton must face \(d,e\) once each by simplicity. Thus if at most one piece is a singleton, give \(d,e\) a common saturated spin \(D\) and take an ordinary assignment on \(Q\), with phase chosen so \(t_i=-D\) for the singleton if present. This gives the desired product \(+1\), and the third position is saturated.

Finally suppose both are singletons \(g_1,g_2\). Use Theorem 3 on \(Q\). If the two positions \(t_1,t_2\) can be saturated at a common spin with \(z\) saturated, take \(d,e\) saturated at the opposite spin. The vertices \(g_i\) are isolated mixed. Otherwise the contacts \(t_1,t_2,z\) are distinct and a reverse assignment on \(Q\) makes both pairs at \(t_i\) split. Give \(d,e\) a common saturated spin. Both \(g_i t_i\) are then feasible mixed edges, each with one constant and one split off-pair. The separate edge \(zh\) uses \(\delta\) from the off-pair in this assignment. In all cases \(uv\) works by the forward mixed-edge criterion. This proves the theorem.

## Parallel layout

The same disjunction holds if both \(d,e\) face \(u\) and both \(I,J\) face \(v\), allowing \(u\) to be saturated in the second branch. In fact the forward branch and repeated-contact argument apply verbatim. For distinct \(d,e,z\), use the ordinary reverse assignment with common incoming spin \(U\) at \(d,e\), first unspecified up to phase. This exists by the three-contact identity, since at most one complementary pair of full input triples is forbidden. Saturate \(u\) at \(U\) and choose the phase to make \(U,I,J\) nonconstant at \(v\). Use \(\delta\) equal to the negative of the off-pair product at \(z\) as before. If the final position itself carries a mark, keep \(z\) isolated mixed.

## Three-contact calculation

For the identity used above, complete \(T\) to a cubic bipartite graph with one added row \(m\) and signs \(\tau\) on its three edges. The number of satisfying spin assignments on the original variables is \(N-n(\tau)-n(-\tau)\), since the new row excludes exactly those two patterns. With roles interchanged, \(m\) is a variable. The count is twice the number of reverse assignments receiving the prescribed list \(\tau\), by complementation.

These counts agree. In either orientation expand each nonconstant-row indicator as
\[
              (3-X_1X_2-X_1X_3-X_2X_3)/4
\]
for the three signed inputs. Summing over all spins leaves only edge selections of degrees zero or two at every vertex. Such a selection has the same number of degree-two vertices in both parts, and the two parts have equal order. Its coefficient, including the product of selected edge signs, is therefore the same in either expansion. This proof counts incidences separately even for parallel edges. Summing the resulting identity over input triples gives \(3N\) reverse assignments in all, and weighting it by the product of the first two entries gives the stated mean \(-\epsilon/3\).
