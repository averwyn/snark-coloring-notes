# Large cyclic cuts

**Theorem.** Suppose \(G\) has at least twelve cubic vertices and every cut separating two cycles has at least six edges. If \(H\) is nonbipartite but \(H-f\) is bipartite, the terminal alternative holds. No upper bound is imposed on any parameter.

Every cycle uses at least six cubic vertices. Otherwise its boundary is at most five, whereas its complement contains at least six cubic vertices and cannot be a forest by the degree count in the adjacent-case lemma. We may choose \(f\) to have a cubic endpoint. Switching the part of a marked endpoint moves the exceptional edge to its other edge. Follow an odd cycle through degree-two vertices until reaching a cubic vertex. For same-color terminals use the whole-block theorem. Otherwise take \(x\in A,\ y,u,v\in B\) in \(J=H-uv\), where \(uv=f\). The preceding results settle \(y\in\{u,v\}\) and adjacency of \(x\) to either end. Exclude these cases.

## Three parity rows

Use variables on the saturated subset of \(A\) and ordinary nonconstant triples on the other side. Recall the reservation lemma. With two excluded cubic vertices every tight component is a singleton. 

Suppose \(x\), its neighbors \(p,q\) in \(H\), and \(y,u,v\) are cubic. Omit \(x\) from the variables and \(p,q,y,u,v\) from the triples. Write \(W\) for the four contacts at \(p,q\), \(Y\) for the two at \(y\), and \(F\) for the four at \(u,v\). Letters for lists are local. Each list uses distinct variables. The lists \(W,Y\) are disjoint since a coincidence gives a five-cycle through \(r\). At most two variables lie in \(W\cap F\). Two coincidences through the same one of \(p,q\) give a cycle of length at most five through the corresponding ends of \(f\). Likewise \(|Y\cap F|\le1\).

One may impose odd parity on all three lists. Label each variable by its membership vector. Each list has a private variable, so the rows are independent. In a violating subfamily write \(d\) for the dimension of row combinations even on every component. We first exclude a component \(C\) of difference two containing six of the ten positions including both at \(y\), or all four at \(u,v\), or all four at \(p,q\). In the first case add \(y\) to \(C\). Its two contacts create a cycle and the boundary is at most five, whereas \(x,p,q,u,v\) are outside. In the second case add \(u,v\), leaving boundary at most two, and in the third add \(p,q,x\), leaving boundary at most three. In both cases the enlarged side has a cycle, and the other side has at least three cubic vertices. These cuts are impossible.

* If \(d=1\), all components would be singletons, contradicting independence.
* If \(d=2\), there must be one component of difference two. Every nonzero membership vector outside it is the same, by orthogonality to the two-dimensional space. A common vector of weight one accounts for at most four positions. One of weight two also accounts for at most four by the intersection bounds, and weight three is impossible. Hence exactly four positions are outside, with even counts in each list. The inside six must then contain both positions of \(Y\) or a full four-position list.
* If \(d=3\), no contact can be on a singleton. A component of difference at most three has at most nine unused positions. Two components of difference two must split the ten evenly within each list, hence six and four, already excluded.

Now \(p,x,q\) determines the bit \(t\) at a saturated \(r\), the odd pair \(Y\) makes \(y\) isolated mixed for either \(t\), and the odd list \(F\) completes the mixed edge \(uv\).

## Fewer rows

If one end of \(f\) is marked, omit \(F\) since the mixed edge has a single mark. If \(y\) is marked omit \(Y\). If \(x\) is cubic with just one marked neighbor among \(p,q\), omit \(W\) and make it odd using that input. If \(x\) is marked, let \(p\) be its sole neighbor in \(H\), omit \(W\), and use the mixed edge \(xp\). Choose \(t\) after solving the rows. Even with two marked ends we can take \(t\) opposite the other ordinary contact. Keep \(Y\) when \(y\) is cubic.

Each remaining row excludes at least two cubic vertices, counting \(u,v\) for \(F\), the center and ends for \(W\), or \(y\) and a cubic end of \(f\) for \(Y\). Two rows are independent by size or the intersection bound. Failure would put both supports in one component of difference two. Two four-position rows use eight slots. A component holding \(F,Y\) uses all six slots, and adjoining \(u,v,y\) leaves only the edge to \(r\), impossible. A component holding \(W,Y\) would close off the graph upon adding \(p,q,x,y,r\), missing \(f\). The remaining case has \(x\) cubic with both neighbors in \(H\) marked.

## A path through marked vertices

Call a vertex of \(B\) ordinary here if it is outside \(\{u,v,y\}\). Let \(R\) consist of the cubic vertices in \(A\) reachable from \(x\) by successive two-edge steps through marked ordinary vertices of \(B\), staying at cubic vertices of \(A\) all of whose neighbors in \(H\) are marked and none of whose neighbors belongs to \(\{u,v\}\). This permits adjacency to a marked \(y\), but never a step through it. The starting vertex \(x\) qualifies. A stop is any vertex of \(A\setminus R\) reached from \(R\) by one further step through a marked ordinary vertex. There is at least one stop since in the connected graph \(J\) one can walk towards an end of \(f\). A marked \(y\) is a leaf in \(J\).

Use a shortest sequence to a chosen stop \(z\), with all intermediate vertices in \(R\), written
\[
       x=x_0,p_1,x_1,\ldots,p_l,x_l=z .
\]
At each \(x_i\), \(i<l\), the third neighbor \(q_i\), besides predecessor and successor (with predecessor \(r\) at \(x\)), is marked. A \(q_i\ne y\) has its other neighbor outside the sequence. Otherwise we could shorten it or obtain a four-cycle. The same argument makes the \(q_i\) distinct.

Saturate the \(p_i\) independently, and use mixed edges \(x_iq_i\). Each has just one mark, so its other three contacts are unrestricted, including \(t\) if \(q_i=y\). In particular the bit \(e\) at \(p_l\) and \(t\) can be chosen independently. Make \(z\) mixed. Use as variables the vertices of \(A\) off the sequence. At every remaining isolated mixed vertex use a nonconstant triple or the isolated mark rule. A separate isolated \(y\) can always be completed by choosing \(t\) last.

**Stops away from \(f\).** If \(z\) is marked, its remaining neighbor \(b\) makes a mixed edge with it. Use \(e\) to meet any two-mark restriction. If \(b=y\) the bit \(t\) is also available. If \(z\) is cubic, at least one of its two remaining neighbors \(b,c\) is cubic by the definition of \(R\). Make \(b,z,c\) a mixed path. Its four outer contacts can be made odd using a mark, using \(t\) if one neighbor is \(y\), or with a four-position parity row. The three-vertex rule determines \(e\). If needed the separate row \(F\) is available simultaneously. The two four-position rows are independent by the same short-cycle argument as for \(W,F\), with \(z\) in place of \(x\). They use eight slots and each excludes at least two cubic vertices.

**A stop adjacent to a marked end of \(f\).** Say it meets the marked end \(u\). Saturate \(u\) separately and make \(v\) isolated mixed, choosing the bit of \(u\) to accomplish this. There is no other adjacency between \(z\) and the ends of \(f\), by triangle exclusion. If \(z\) is marked it is isolated mixed. Otherwise make a mixed edge with its remaining neighbor, using \(e\) to set the parity if needed. This includes the possibility that the neighbor is \(y\).

**A stop adjacent to \(u\) with \(u,v\) cubic.** Denote the other neighbor of \(u\) by \(a\), and the two other neighbors of \(v\) by \(c,d\). These are three distinct variables. If \(z\) is marked, use the path \(z,u,v\). For a given center contact and any pair at one end, the other pair can be chosen to fit by the two-position rule. The input at \(z\) and \(e\) provide this pair.

If \(z\) is cubic let \(b\) be its neighbor other than \(p_l,u\). First let \(b\) be cubic. Use the path \(b,z,u,v\). Denote the other positions at \(b\) by \(i,h\), taking \(h=t\) if \(b=y\). These and \(a,c,d\) are distinct by the cycle bound. Require \(i+a+c+d=1\) modulo two and reserve \(h\). If \(b=y\), this is a single nonzero row with \(t\) free. Otherwise at least \(x,z,b,u,v\) are excluded cubic vertices. In obstruction 1 of the reservation lemma, add \(b,z,u,v\) to the restored subgraph. The five contacts create cycles and the boundary is at most two, while the exterior contains the cubic vertex \(x\). In obstruction 2 the reserved variable \(h\) shares a triple with \(i\), giving a four-cycle at \(b\). Both are impossible. The table below now supplies \(h,e\).

## When none of these stops is available

Write \(Z\) for all stops. Each is adjacent to a cubic end of \(f\). If both ends are cubic, each stop is cubic with its third neighbor \(b\) marked. If just \(u\) is cubic, every stop meets \(u\) and may have degree two or three. Take \(U\) to consist of \(R,Z\), the ordinary marked neighbors of \(R\), and all cubic ends of \(f\).

Its boundary contains one edge at \(r\) and at most one from \(R\) to a marked \(y\). Every position at a cubic end of \(f\) other than \(f\) itself sends out at most one edge, directly or via a stop. Each stop has one edge to that end and at least one edge back to the ordinary marked neighbors of \(R\). If the other end of \(f\) is marked add the edge \(f\). The bounds are six for two cubic ends and five for one.

The induced subgraph on \(U\) is connected and has a cycle. Every vertex has internal degree at least two except possibly one cubic end of \(f\), since at least one stop exists. In particular \(x\) does not meet \(y\), and a vertex of \(R\) other than \(x\) does not meet \(r\). If the boundary reaches six then both ends of \(f\) are cubic and a marked \(y\) is adjacent to \(R\). Add \(r,y\) in that case, lowering the boundary by two. The opposite shore is a forest in all cases, allowing it to be empty.

With one cubic end, take the odd cycle through \(uv\) in \(H\). Follow it from the marked end back to the cubic end \(u\), stopping on first entry to \(U\). This entry is at \(u\) or a stop. The cycle avoids \(r\) and cannot use a marked \(y\), a leaf of \(H\). Close via the edge to \(u\) if needed. The resulting cycle uses at most two cubic vertices of \(U\) and at most three elsewhere, impossible.

With both cubic ends, all ordinary triple vertices lie outside \(U\). The incidence graph on the ordinary triples is a forest, since any variable of \(U\) still present has no ordinary cubic neighbor. This uses the marked third neighbor at every stop.

Use any stop and the path \(b,z,u,v\). Write \(i\) for the ordinary contact at the marked end \(b\), taking \(i=t\) if \(b=y\). Prescribe \(a=i\) and \(c=d=1-i\). These choices work for either input at \(b\), by the local table below. The variables \(a,c,d,i\) are distinct by the cycle bound. A common ordinary triple for two would close a path through the displayed configuration. The resulting cycle uses at most five cubic vertices except possibly for the pairs \(i,c\) and \(i,d\). These pairs have opposite prescribed bits, so discard any triple containing such a pair as already satisfied. In the incidence forest any prescription on such vertices extends. Indeed on any connected subfamily of \(h\) triples there are \(2h+1\) variables, at most \(h\) of them prescribed, since no triple uses two. Shortening these lists leaves the rank bound exactly as in the reservation lemma. This proves the theorem.

## The four-vertex table

In path order write the off-path contacts as
\((i,h),(e),(a),(c,d)\). For the unmarked path the following table gives \(h,e\). Complement for \(i=1\).
\[
\begin{array}{c|cccc}
(i,a,c,d)&0001&0010&0100&0111\\ \hline
(h,e)&01&01&10&01
\end{array}
\]
In the marked case take the pairs and single contacts
\((i,s),(s),(i),(1-i,1-i)\), where \(s=1-i\) for \(P\) and \(s=i\) for \(N\). The second position of the first pair is the input. These choices use only one unit at that mark. The local checker enumerates actual words including all internal edge states.
