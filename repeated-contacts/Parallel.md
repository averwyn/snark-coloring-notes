# Completing a parallel pair at the terminal

We finish the case of exactly one repeated pair of \(W\) with four distinct parts at \(F\). The preceding reductions leave a parallel pair of opposite signs in \(C\), both facing \(p\), with \(z\) adjacent to \(u\). The subgraph \(J\) of difference two contains \(b,c,Y\), where \(b,c\) face \(q\). Here \(J\) denotes a phase subgraph, as in the preceding section. Call the other contact at \(u\) the vertex \(i\), and those of \(v\) the vertices \(d,l\), with spins \(I,D,L\), respectively. All three are in different parts outside \(C\).

**Theorem.** The terminal alternative holds in this last parallel case.

## Making one bit free

The pair \(D,L\) and the pair \(Y\) can be split simultaneously. In a failure of the two-row test, either the supports coincide, or a subgraph of difference two contains all four positions. In either case there is such a subgraph. Its intersection with \(J\) has difference at least two since it contains both phases at \(Y\). Their union has difference at most two and captures \(b,c,Y,D,L\). Adjoining \(C\) gives difference at most three carrying nine of the ten contacts. Adding the six named vertices leaves only the position toward \(i\) to the nonempty remainder, a bridge. Thus both splits are available.

Reverse \(C\), saturating \(p\) at spin \(P\), so that both incoming spins from \(p\) are \(P\). This is possible by the three-contact identity. If the other pair at \(z\) can be constant, take the two splits above. Complement the reversed piece with \(p\) to set the constant pair to \(-I,-I\). This gives the path \(z,u,v\). The edge \(xq\) uses \(t=-Pbc\), accepted at \(y\). Thus assume the pair at \(z\) is split. Its temporary last spin may now be changed arbitrarily, and \(P\) is free by complementation, independently of that last spin. This remains true if \(z\) also faces \(p\).

Except when noted, keep \(y\) isolated mixed and take the edge \(xq\). Choose \(t\) at \(y\) and then set \(P=-tbc\). If \(D=L=-I\) can be obtained, the path \(z,u,v\) works. Hence in any failure
\[
                      D=L\quad\Longrightarrow\quad I=D.       \tag{P1}
\]
We can instead saturate \(u\) at a spin \(U\), with \(z\) isolated mixed, provided \(i\) is made mixed and \(U,D,L\) are nonconstant at \(v\).

## The other two positions of the vertex at \(i\)

First use simultaneous splits at \(D,L\) and \(Y\), leaving \(U\) free. We give the details of all possible exceptions to two ordinary cubic neighbors of \(i\). Vertex \(i\) cannot be both a \(W\) and a \(Y\) contact since \(b,c\) differ in spin from both \(Y\) contacts whenever \(b=c\) and \(F\) is odd, an assignment already proved to exist.

* If \(i\) is adjacent to \(q\), it must have an ordinary triple neighbor in \(J\). Otherwise its spin there could be flipped alone with \(Y\) split, contrary to \(b=-c\) in all such assignments by the exterior extension lemma. This argument concerns the physical incidence subgraph expanded from \(J\), allowing new internal assignments. In particular \(i\) cannot then be marked, and its neighbor other than \(u,q\) cannot be marked.
* If \(i\) has a mark, use the one-mark edge to its remaining neighbor. When the latter also has a mark, \(U\) can be chosen opposite its remaining contact if both marks are \(P\). For neighbor \(y\) use a one-mark edge with freely chosen \(t\).
* If \(i\) is adjacent to \(y\), its other neighbor \(j\) forms the path \(j,i,y\). Choose the exposed bit at \(y\) so the product of its pair is opposite the product at \(j\). Now choose \(U\) for the resulting odd list. The edge \(xq\) fits by choosing \(P\).
* If \(i\) is adjacent to \(q\), let its other neighbor be \(j\). The path is \(j,i,q,x\). Denote the other contact at \(q\) by \(s\). The choices \(P,t,U\) are free since \(Y\) is split. If the pair at \(j\) is constant at \(k\), use \(P=s,\ t=U=-k\). If it is split, use \(P=-s,\ t=U=-s\).
* For two neighbors outside \(q,y\), if both carry marks the bit \(I\) would be freely adjustable in the ordinary assignment, contradicting (P1) with \(D=L\). If just one carries a mark, choose its bit to make the list of four odd and choose \(U\) on the path of order three centered at \(i\).

## A necessary negative sign at each contact of \(v\)

We may now assume \(i\) has two ordinary neighbors \(r_1,r_2\) away from \(u\). In any ordinary assignment consider the two pairs at \(r_1,r_2\) away from \(i\). Each constant pair is at \(-I\).

* When \(D=L\), at least one pair is constant by (P1), since otherwise \(i\) could flip alone. If both are constant, make \(i\) mixed with \(U=-I\) using the constant-list path \(r_1,i,r_2\). This keeps \(v\) mixed by (P1).
* When \(D\ne L\), any constant pair suffices for the switch to mixed at \(i\), since \(U\) is free. Therefore both pairs must be split in every such assignment.

Fix arbitrary internal assignments at the maximal tight parts. There is an ordinary phase assignment in which the phase at \(d\) can be flipped alone. Indeed match the ordinary triples avoiding that phase. Direct arcs as in the two-root lemma. The phases unable to reach another unmatched phase form a subgraph of difference one containing the avoided phase, hence just its singleton. Choosing decreasing arcs outside it satisfies all triples independently of the avoided phase. This argument is in the ordinary system outside \(C\), which has no ordinary edge into \(C\).

Start with \(D=L\) and flip just the part of \(d\). Exactly one of the four positions at \(r_1,r_2\) must belong to that part. Indeed exactly one of the two pair products changes, and the part has only two slots besides the contact to \(v\). If a triple is internal to the part, all its neighbors would belong to it, including \(i\), impossible. The changed contact started at \(-D\). Thus the unique occurrence is opposite the spin at \(d\) in every internal assignment. The argument for \(l\) is identical. Call these maximal parts \(T_d,T_l\), and their other designated contacts \(d',l'\).

## A third negative pair

Delete \(i,r_1,r_2\) from the ordinary system, calling the result \(K\). The two parts \(T_d,T_l\) are intact and still maximal. Denote the two other positions at \(r_1,r_2\) by \(R,S\). They are outside both parts by the preceding argument. Try \(D\ne L\) and \(R=S\) in \(K\). The pair products at \(r_1,r_2\) would be opposite, allowing a mixed path centered at \(i\) with \(u\) saturated. If the parts at \(R,S\) are distinct, failure of the two-row test requires a subgraph of difference two containing all four parts, as their supports are disjoint. Restoring \(i,r_1,r_2\) would give a tight subgraph carrying three positions of \(F\), impossible. Hence \(R,S\) belong to a third maximal tight part \(T_0\) of \(K\). Their spins are always opposite since otherwise \(D\ne L\) can still be imposed by one row after choosing that internal assignment.

The two possible layouts of these three negative pairs have quite different completions.

### Both positions at the same neighbor of \(i\)

Suppose \(d',l'\) face \(r_1\) and the two contacts of \(T_0\) face \(r_2\). Reverse \(T_0\) and saturate \(r_2\) at a spin \(V\). Equal inputs \(V,V\) are possible by the three-contact identity. Keep the off-pair at its last slot. Saturate \(u\) at \(U\). The vertices \(i,r_1\) form a mixed edge with off-pairs \((U,V)\) and \((-D,-L)\), which fits on taking \(U=V\) when \(D\ne L\) and \(U=-V\) otherwise. For \(D=L\), choose \(V=D\) so \(v\) is mixed.

If the last slot of \(T_0\) is an edge to an ordinary triple \(h\), make it a mixed edge by omitting that triple in the exterior and imposing the required product at \(h\). The row is available by maximality of \(T_0\) in \(K\), since a tight subgraph containing the two remaining contacts at \(h\) would enlarge it. The ordinary assignments of \(T_d,T_l\) retain their negative signs, since no triple in these disjoint tight parts can use the edge from \(T_0\). A marked \(h\) suffices without the row. Complementing \(T_0\) with \(r_2\) preserves the required product. A free mark on the last slot itself is also allowed at the isolated mixed vertex.

If that last edge goes to \(y\), adjust \(t\) for the resulting mixed edge and choose \(P\) as usual. If it goes to \(q\), retain the earlier assignment with \(D,L\) and \(Y\) split outside \(T_0\), by restriction. Here \(t\) is free. Write \(s\) for the other contact at \(q\). The new path has the last contact vertex of \(T_0\), then \(q,x\). For a split first pair set \(P=t=-s\). For a constant first pair choose its sign \(-s\) by complementation and make \(P,t\) different. We may choose either \(V\), since \(D,L\) are split. This exhausts the last slot, including a repeated vertex.

### One position at each neighbor of \(i\)

The three negative parts now link the pairs in
\[
               \{v,r_1\},\qquad \{v,r_2\},\qquad \{r_1,r_2\}
\]
respectively. For each part, at least one of the two ends admits the prescribed switch proved in the previous section. At such an end, for any given spin \(V\) of the outside saturated neighbor, we may make the contact mixed, keeping the contact at the other end saturated at \(-V\) and the third vertex saturated.

The remaining slots of all three parts can supply arbitrary inputs to the ordinary exterior triples. Indeed, represent each part by a phase with at most one incidence in that exterior, disregarding the two contacts at the displayed pairs. To prescribe the three phases up to complementation, a rank failure would require a phase subgraph of difference at most two carrying the three parts. Expanding and adding \(i,r_1,r_2\) then gives difference at most one and captures three defect positions. This is impossible. Thus all three spins are available independently, including temporary ones. The actual spin sent by a switched part need not equal its old spin. This argument prescribes only the third inputs and never imposes the old internal constraints on a switched part.

If neither incident part has an available prescribed switch at \(v\), both have one at their other end. The part between \(r_1,r_2\) has one at, say, \(r_1\). Saturate \(r_1\) at \(V\) and use both switches there. Retain \(T_l\) with any spin \(L\) at \(v\). Saturate \(u\) at \(U=-L\). Now \(z,v\) are isolated mixed, since \(z\) has a split pair and \(v\) sees both \(U,L\). Leave \(i,r_2\) mixed. Their edge sees pairs \((U,V)\) and \((-L,-V)\), of total product \(UL=-1\). Complete \(xq\) as usual.

Otherwise suppose \(T_l\) admits the prescribed switch at \(v\). Saturate \(v\) and \(i\) at the same spin \(V\), so \(z,u\) form a mixed edge with split pair at \(z\). Switch \(T_l\) at \(v\), giving \(-V\) at \(r_2\). Choose \(T_0\) in its original orientation with \(-V\) at \(r_1\). Thus both \(r_1,r_2\) are mixed regardless of the input at \(d'\). Only the contact \(d\) at \(v\) needs to be made mixed in \(T_d\).

If \(d\) is different from the third vertex of \(T_d\), change \(d\) alone to mixed. At least one pair away from \(d\) at its internal neighbors is constant by the forced opposition to \(d'\). The path centered at \(d\) therefore works for one sign of its center input, and complementation fits \(V\). The three exterior inputs can be fitted as above.

If the last slot repeats \(d\), its unique neighbor \(g\) in \(T_d\) has a constant off-pair of spin \(E\) equal to the spin at \(d'\), freely chosen by phase. A mark at \(d\) gives a one-mark edge \(gd\). For a last edge to an ordinary or marked \(h\), use temporary spin \(-V\) in the exterior. Its off-pair at \(h\) is either constant \(V,V\) or split. In the first case take \(E=V\), in the second \(E=-V\), giving the path \(g,d,h\). A possible mark at \(h\) fits its two units of slack.

For a last edge to \(y\), choose \(t\) to give a split pair there, then use \(E=-V\). For a last edge to \(q\), write \(s\) for the other contact, choose \(t\) first to fit \(y\), and use the path \(g,d,q,x\) with off-lists
\[
                   (E,E),\quad(V),\quad(s),\quad(P,t).
\]
Take \(E=-V,\ P=-t\) if \(s=-V\), and \(P=t,\ E=-t\) if \(s=V\). In every case the choices of \(E\) leave all the other exterior inputs unchanged. This completes the proof.
