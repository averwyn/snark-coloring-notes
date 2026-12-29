# Four shared parts with a reversible piece

Suppose every contact of \(W\) shares its maximal tight part with a contact of \(F\), one of each per part. By the preceding section, the only case requiring work has fixed ratios \(\lambda_i\) of \(F\) to \(W\) spins in the four parts, with product \(-1\). For each part name its three contact vertices \(w,d,z\) in order, the first facing a branch at \(x\), the second facing the exceptional edge, the third carrying the remaining slot. We count positions even at coincident vertices.

**Theorem.** It suffices that one of the four parts \(T\) has \(w\ne d\) and satisfies any of the following conditions.

1. The third slot is a mark. If \(z=w\), require this mark to be \(N\).
2. The third slot is an edge \(zh\) with \(h\ne y\) and \(z\) different from \(w,d\).
3. The third slot is an edge to \(y\), the three contact vertices are distinct, and the other position at \(y\) is outside the four shared parts.

There are further cases in the proof when \(h=y\). No outside vertex other than \(y\) requires an additional separation condition.

## Choosing assignments outside the piece

Call the three other parts the specified roots. Let \(a,b,c\) be their actual \(W\) spins and let \(\lambda\) be the ratio in \(T\). We may assume that in every ordinary assignment with \(W\) constant both \(Y\) spins equal that constant. Otherwise the defect is odd and we are done. For any phase subgraph containing \(s\) shared parts its difference is at least \(s\), by adding the missing parts as singletons and applying the four-part bound. This holds even for disconnected subgraphs.

Work in the exterior phase system, deleting \(T\) and, if its third slot goes to an ordinary triple \(h\), deleting that triple. Its two exterior contacts are in distinct parts, as otherwise the triple would have involved only two maximal tight parts. In this case reserve one of the two contacts as an additional root as follows. Add a temporary two-position row on those contacts for matching purposes. Match all rows, including this temporary row, to distinct phases avoiding the three specified roots. For a subset not including the temporary row the difference bound gives Hall's condition. For a subset including that row, temporarily remove it, retaining its two phases and all other incident phases. If \(s\) specified roots occur there, adjoining \(T,h\) gives an original subgraph of the same difference containing \(s+1\) shared parts. Its difference is at least \(s+1\), proving Hall's condition also in this case. Drop the temporary row, leaving its matched phase \(f_0\) as an additional root. In other cases match just the ordinary triples avoiding the specified roots.

Direct arcs from each matched phase to the two others of its ordinary triple. When \(f_0\) is present, every phase except \(f_0\) can reach an unmatched phase other than \(f_0\). Indeed the phases unable to do so would form a subgraph of difference one containing \(f_0\), hence just that singleton. In the absence of \(f_0\) every phase reaches an unmatched one, by positivity of the difference. As before, assign opposite spins along arcs decreasing the distances to those roots, one arc per matched phase. Thus every spin is a signed copy of a free root and no other phase copies \(f_0\). If the temporary row was used, its two positions can now be given either product by adjusting \(f_0\) alone.

When \(h\ne y\), or the third slot is a mark, choose a position of \(Y\) off \(f_0\), possible because its two positions are in distinct parts. Its spin is a positive copy of one of \(a,b,c\). Indeed, take \(a=b=c\), give \(T\) this same spin at \(W\), and make the missing pair at \(h\) split using \(f_0\) if necessary. This restores an ordinary assignment. A marked \(h\) simply chooses its input bit. The chosen position must always equal the common spin. This rules out any other free root and fixes the sign. The resulting copy is unchanged by later choices at \(f_0\).

## Reversing the piece

Exchange the saturated and mixed classes inside \(T\). The reverse mean product at \(w,d\) is \(-\lambda/3\). Condition on all spins except those two inputs. Because the vertices are distinct, their two choices are conditionally independent. The product contributes zero unless both other pairs are constant. Thus there is a choice of constant off-pairs with common spins \(+1\) at \(w\) and \(-\lambda\) at \(d\), by complementation. Where \(z\) is distinct from both, keep the off-pair there as obtained, discarding its temporary boundary bit if it is an edge. If \(z\) carries a mark it can remain isolated mixed. If \(z=w\) or \(z=d\) with a mark, retain that mark bit in the constant pair.

Label so \(w\) faces \(p\) and \(d\) faces \(u\). Order \(a,b,c\) so that \(a\) is the remaining contact at \(p\). Use exposed spin \(t=+1\). Choose exactly one of \(a,b,c\) positive. The mixed path \(w,p,x,q\) has off-lists
\[
             (+,+),\quad (a),\quad (+),\quad (b,c).
\]
Its successive edge spins are \((-,-,+)\) if \(a=+1\), and \((-,+,-)\) otherwise. A mark at \(w\) is a majority bit and \(N\) costs just one unit. At \(d\) either mark costs at most two units.

Write \(g\) for the remaining spin at \(u\), \(l,m\) for those at \(v\), and \(E=-\lambda\). The product \(glm\) equals \(E\), since the three remaining ratios have product \(-\lambda\) and \(abc=+1\). The path \(d,u,v\) has off-lists
\[
                   (E,E),\quad (g),\quad (l,m).
\]
It works unless \(l=m=-E\). In fact \(l=m=E\) gives a constant list, and a split pair gives \(g=-E\). The exceptional condition fixes two of the three signs \(a,b,c\), so excludes at most one choice of the positive position.

If \(y\) is outside this reversal, avoid also the position copied at \(y\). This leaves a choice. For a third edge \(zh\), the mixed edge there needs a product opposite to that of the retained pair at \(z\). Set it by \(f_0\), or use the mark at \(h\). The path budgets are respected and the terminals are mixed with common exposed spin \(+1\).

## When the third edge meets the other terminal

Suppose \(h=y\) and all three contact vertices of \(T\) are distinct. In this case \(T\) has no ordinary exterior triple. In the exterior forest, the remaining spin at \(y\) must copy one of \(a,b,c\) positively by the constant-list argument. The edge \(zy\) requires this copied spin to be negative if the retained pair at \(z\) is constant, and positive if it is split. The former case works at once. The latter also works unless the copied position is the unique excluded choice in the defect test.

When there is an excluded choice, direct the forest toward all roots except that one. Every other phase reaches one of these roots by the same singleton argument, applied with the excluded root in place of \(f_0\). Thus the only possible obstruction requires the other \(Y\) position to lie in exactly that excluded part. In particular condition 3 suffices.

There is also a direct test for the exceptional coincidence of parts. Suppose in reverse one can obtain a split off-pair at \(w\) and constant off-pairs at \(d,z\). The signs on those constant pairs do not matter, since the pair at \(z\) only needs the opposite product at \(y\) and we can complement the piece. Now the following finite calculation finishes the case. Use the three ratios \(\mu_a,\mu_b,\mu_c\) on the other contacts, and let \(j\) denote the position supplying \(g\). Let \(i\) be the excluded position. Seek \(a,b,c\) and an exposed bit \(t\) with the sign at \(i\) opposite \(t\). Use the paths with off-lists
\[
  ((+,-),(a),(t),(b,c)),\qquad ((+,+),(g),(l,m)).
\]
Here \(g,l,m\) are obtained by multiplying each of \(a,b,c\) by its fixed ratio and taking position \(j\) first. To check the calculation loop over the eight ratio triples and three choices of \(j\), retaining each excluded \(i\) found by the preceding test. Loop over the sixteen choices of \(a,b,c,t\), and over all edge signs of each path. Accept a path if its sums are all of absolute value one and consecutive sums differ. Each of the eighteen retained cases admits a choice. The first path is unmarked, as is the second. This last finite supplement is independent of the proof of conditions 1 to 3.

## Switching both contacts at one defect endpoint

Here is a different sufficient condition, including cases where the third positions in both pieces repeat the contacts at the branches.

**Theorem.** Assume the four shared parts of this section. At one defect endpoint, say \(u\), suppose both of its contacts \(d_1,d_2\) differ as physical vertices from their respective partners \(w_1,w_2\). For each \(j=1,2\), assume \(z_j\ne d_j\) or that the third position at \(d_j\) is a mark. Then the exit can be saturated.

In the consistent-ratio case this was shown in Section 3. In the remaining case use the fixed ratios of negative total product. Set \(u\) saturated at \(U\). Within each of these two parts start with an ordinary assignment. When \(z_j\ne d_j\), the two internal neighbors of \(d_j\) cannot both have split off-pairs, since that would allow changing \(d_j\) alone in the ordinary assignment, contradicting the fixed ratio. All constant pairs have spin opposite the old spin at \(d_j\). Change \(d_j\) to mixed. The path of order three centered there can therefore be completed for one of the two input spins from \(u\). Complementing the initial assignment allows us to use the desired \(U\). When \(d_j\) itself carries the third position as a mark, use instead the one-mark mixed edge to its sole internal neighbor. In all cases the \(W\) spin and any third spin entering the exterior are unchanged from the chosen phase.

Call the resulting first two \(W\) spins \(a,b\). Choose the other two \(W\) spins \(c,d\) with \(cd=-ab\). Of the two choices at most one makes both spins at \(v\) equal to \(U\). Fix the other choice so \(v\) is isolated mixed. Now \(W\) is odd. It remains to make at least one \(Y\) position equal the majority of \(W\).

Match the ordinary phase triples avoiding all four shared phases, using the difference bound at the start of the section. Direct the forest toward the unmatched phases **other than** the unique minority phase of \(W\), leaving that phase free. All other phases can reach those roots, by the same difference-one argument used earlier. Choose a \(Y\) position outside the minority phase. It must copy positively one of the other three \(W\) spins. Indeed, before making either switch, use this same forest with all four \(W\) spins equal. The assumption at the start of the section excludes both an independent root and a negative copy. Returning to the chosen phases and making the switches preserves that \(Y\) contact. Hence the exposed spin opposite the majority works. The mixed paths in this construction have order at most three.

## Switching both contacts at a branch

**Proposition.** At one branch, say \(p\), assume for both contacts that \(w_j\ne d_j\) and either \(w_j\ne z_j\) or \(w_j\) carries a mark. Let the two associated parts be \(A_1,A_2\). The exit can be saturated unless some subgraph of difference two contains \(A_1,A_2\) and both \(Y\) positions.

Use the same fixed-ratio reduction. Saturate \(p\) at \(P\) and switch the two vertices facing \(p\) as above. Write \(a,b\) for their old spins, and \(c,d\) for the spins at \(q\). Select \(cd=ab\), so \(F\) is odd, and set \(t=-Pab\) for the mixed edge \(xq\). We can still interchange \((c,d)\) and \((-c,-d)\). Match the ordinary triples avoiding the four shared phases and use the sign-copy conclusion for \(Y\) from the all-equal trial.

If at most one of \(a,b\) equals \(t\), avoid directing any other phase to that one root. At least one \(Y\) phase then copies either the opposite spin or one of \(c,d\). In the latter case take the sign of \(c,d\) accordingly. If \(a=b=t\), consider the phases unable to reach any unmatched phase outside \(A_1,A_2\). Together with their matched triples they have difference two and include \(A_1,A_2\). Unless the stated subgraph exists, one \(Y\) phase can reach another root. Choose a path to such a root and complete a forest by directing other vertices along shortest paths toward the selected path or any unmatched phase. An independent root or a negative copy again contradicts the all-equal trial. Thus this position copies \(c\) or \(d\), and we finish by choosing \(c=d=-t\).
