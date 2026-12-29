# Marks at the second neighbors of an adjacent defect

Let \(H=G-r\) be bridgeless and nonbipartite in the prescribed-exit setting, and let \(H-uv\) be bipartite with parts \(A,B\), where \(x\in A\), \(y,u,v\in B\), \(x,y\) were adjacent to \(r\), and \(xu\) is an edge. Assume \(y\notin\{u,v\}\). Let \(p\) be the neighbor of \(x\) besides \(u\) in \(H\), and suppose \(p,u\) are unmarked and cubic. In particular \(p\ne v\) by triangle exclusion. Let \(a\) be the other neighbor of \(u\) besides \(x,v\), and let \(b,c\) be the other neighbors of \(p\) besides \(x\).

**Theorem.** If \(a,b,c\) are distinct and at least one of them is marked, the terminal alternative holds. There is no condition on the remaining marks.

We write spins as signs and occasionally use a vertex name for its saturated spin. Nonconstant rows, tight parts and phase contraction are as in Sections 1–2 of Fixed.pdf. A marked vertex has degree two before adding its free position with input \(P\) or \(N\). The two exposed positions at \(x,y\) do not carry marks. It suffices to make both terminals saturated, or both mixed with the same exposed spin. Whenever using an ordinary orientation we satisfy all isolated unmarked triples not reserved for a local construction. An isolated mixed vertex with a mark or an unrestricted free position can be completed locally.

## Tools for the construction

We record the facts about paths and incidences used below.

* A mixed edge with no marks needs product \(-1\) on its four off-edge spins. With one mark any other three spins work. For two marks any remaining pair works unless both marks are \(P\), in which case that pair must split. One unrestricted free spin can be set for any choices of the other spins, with no second ordinary charge.
* On a three-vertex mixed path the four endpoint inputs must all equal the center input, or have odd weight with majority opposite the center input. Either construction fits a single mark on an endpoint. In particular with one endpoint pair free we can answer any other pair at any center input. If just one position of each endpoint is free, these two positions also suffice for any center input. For the latter claim use a constant list if both fixed spins equal that input, and otherwise use an odd list with the opposite majority.
* Ordinary triples meet the forest rule by the degree count, since a closed cubic component disjoint from the omitted vertices is impossible. In the system contracted by maximal tight parts every ordinary triple involves three different phases. Every prescribed product on a pair of different phases is available, and more generally a single even row can be imposed if its support on the phases is nonzero. A part has three spare positions, counting repetitions. Any pattern within a part keeping the boundary vertices saturated and respecting the path budgets may replace an ordinary solution, by retaining its two complementary phases. If the two designated contact vertices differ but the remaining position repeats one of them, either product is available by the balanced-piece theorem of Section 3 of Fixed.pdf. In particular a designated vertex carrying a mark or the free position at \(y\) has such a repetition.
* The switch lemma of Section 13 of Fixed.pdf applies to two distinct contact vertices \(d,e\) of a tight part with third position \(z\). Either a prescribed product at \(d,e\) is obtained with all contacts saturated, or \(d\) is mixed with input \(S\) from a saturated neighbor, \(e\) is saturated at \(-S\), and \(z\) is saturated. Either \(S\) is possible by complementation. The internal mixed paths have order at most three. In the uses below, a mark or free position at \(z\) is respected by taking the spin of its saturated vertex. When the second conclusion is needed the three vertices can be taken distinct by the preceding observation.

In the initial orientation saturate \(x\) and \(B-\{p,u\}\), in particular \(y\). Write \(T\) for the spin at \(x\). If \(a\) is marked, the mixed edge \(ua\) permits any \(T\). If \(a\) is unmarked and has other neighbors \(m,n\), this edge needs \(T=-vmn\). These rules are used only when the other neighbors at the edge are saturated.

We record a local consequence of reversing one tight part. Suppose an unmarked mixed vertex \(h\) has two inputs from a common maximal tight part \(C\), and a third neighbor outside it. In the situations below that third neighbor is in the central construction and the rest of the graph is nonempty. Thus the remaining position of \(C\) must lead to a vertex \(g\) outside \(C\cup\{h\}\), since otherwise the third edge of \(h\) is a bridge. Reverse \(C\) and saturate \(h\). This can be done with equal input spins from \(h\) in the reversed part, by the three-contact identity of Section 5 of Fixed.pdf, since the absolute reverse mean product is at most \(1/3\). Retain the off-pair at its third contact \(z\). When \(g\) is an ordinary triple, omit it and impose the opposite product on its remaining two inputs for the edge \(zg\). These are in distinct phases by maximality, and deleting \(C,g\) cannot create a new nonsingleton tight phase subgraph. When \(g\) is marked its mark gives the product. Other attachments will be specified separately. The contacts from \(h\) have distinct vertices by simplicity. The reversal allows \(z\) to coincide with one of them.

## Just \(a\) marked

Assume \(a\) is marked and \(b,c\) are unmarked. Use the initial orientation, leaving \(b,p,c\) as a mixed path. Since \(T\) is free, ask for odd weight on the four other positions at \(b,c\). Failure puts these positions in two maximal tight parts with two positions each. If their designated products can differ, use those patterns. If both can be positive, set the common spins equal by one row on the two phases and take \(T\) equal to the resulting constant spin. Thus we can assume both products forced negative even allowing the saturated boundary changes above.

If the two parts each meet both \(b,c\), apply the switch lemma in each at the contact facing \(b\), asking for positive product. Thus \(b\) can be saturated at a common spin \(S\). The contacts at \(b\) are now mixed and those at \(c\) remain saturated at \(-S\). The relative phase requirement in the two parts is one row on different phases, imposed using their remaining positions. Choose \(T\) to complete the mixed edge \(pc\). The changed vertices are unmarked and different from \(y\).

Otherwise one part meets \(b\) twice and the other meets \(c\) twice. Use the reversal on a part whose third edge avoids \(u,a\). Such a part exists. Each has a third edge by bridgelessness. The only possible third edges into \(u,a\) are the edge from \(v\) to \(u\) and the remaining edge toward \(a\). If both are used, the two parts together with \(x,p,u,a,b,c\) form a closed component missing \(y\), since neither part has a free slot for \(y\). After the reversal at \(b\), say, choose \(T\) for \(pc\) as before.

If \(a\) and exactly one of \(b,c\) are marked, choose the mark as needed for odd weight on the path and take the resulting \(T\).

## One marked endpoint at the path, with \(a\) cubic

Suppose \(b\) is marked, \(a,c\) unmarked. Let \(i\) be the other neighbor of \(b\) and \(j,k\) the other neighbors of \(c\). Use the initial orientation and ask for
\[
                        ijkvmn=-1 .
\]
Then \(T=ijk\), so the mark at \(b\) can be set to the majority of \(i,j,k\). This gives a constant list at \(T\) or an odd list with majority \(-T\).

If the row fails, the six positions lie in three maximal tight parts with two designated positions each. Choose ordinary patterns in them. If the displayed row holds we are done, so assume the product is \(+1\).

If \(i,j,k\) lie in three distinct parts their three spins can be made equal. Indeed one can match each ordinary triple of the contracted system to a different phase avoiding all three specified phases. For a nonempty set of triples its incident phases outnumber it by at least two. If all three specified phases are used the difference is at least three, since a difference-two subgraph containing them would have all its slots occupied by the six positions. Adding \(x,p,u,a,b,c\) would close a component missing \(y\). This proves Hall's count. Each matched phase has two outgoing arcs to the other phases of its triple. Each can reach an unmatched phase, since otherwise a closed nonempty set of matched phases gives difference zero. Following arcs toward unmatched phases, prescribe opposite spins on the corresponding two signed occurrences in each triple. This leaves the unmatched phases free. If a pair among \(i,j,k\) instead shares a part with positive designated product, a single equation on two phases again makes \(i,j,k\) equal. With three equal spins either value of \(T\) is available using the mark.

It remains that two of \(i,j,k\) share a part \(C\) with negative product. When these are \(j,k\), use the reversal at \(c\). The third edge cannot lead to a named vertex, since the other positions of the six already belong to the other two parts. The marked edge \(pb\) accepts the chosen \(T\) and the saturated spin at \(c\).

When these are \(i,j\), apply the switch at \(i\) asking for positive product. The first outcome gives three equal spins as above, with \(T\) chosen afterwards from the actual inputs at \(ua\). In the second, saturate \(b\) at \(S\), leaving \(j=-S\) saturated. Retain the other two parts in their original patterns. Since \(ij=-1\) originally and the original product of all six was \(+1\), the other four retain \(kvmn=-1\), independently of their phases. Hence \(T=k\). The edge \(pc\) now has off-product \(TS(-S)k=-1\). This proves the claim.

## Both \(b,c\) marked

Let \(i,j\) be their other neighbors, respectively. They are different from \(p,u\). When \(i=j\) this vertex has a remaining neighbor \(h\), since otherwise \(p,b,c,i\) would leave only the edge to \(x\). In particular it is neither marked nor \(y\). It cannot be \(v\), since adding \(x,u\) would then leave only \(ua\). If \(h=a\), the set \(\{x,p,u,a,b,c,i\}\) has at most two edges out, one being \(uv\), and excludes \(y\). Therefore there are exactly two. Switching the side of this set in the bipartition moves the unique monochromatic edge to the other cut edge and gives \(x,y\) the same class. The earlier whole-block one-edge theorem applies. Otherwise use the initial orientation with \(b,c\) saturated and \(i\) mixed. Choose \(T\) as before. For the edge \(ih\), prescribe the product of the spins at \(b,c\) and then their common phase so that \(p\) is isolated mixed. A mark at \(h\) is allowed.

Assume \(i\ne j\). Prefer a marked neighbor other than \(v\) in choosing the name \(i\). If \(i\) is marked, keep the initial orientation except for \(b\) saturated at \(S\) and \(i\) mixed. The edge \(pc\) has one mark and permits any \(S,T\). Let \(h\) be the neighbor of \(i\) besides \(b\).

* For \(i=v\), use the path \(v,u,a\) with the pair at \(v\) consisting of \(S\) and its mark. When \(a\) is unmarked, these two free spins suffice for any other pair and center input. When \(a\) too is marked use the modification below.
* For \(i\ne v\) and \(h=a\), saturate \(a\) if it is marked. Then \(u,i\) are isolated mixed and \(T,S\) may be chosen accordingly. For unmarked \(a\) use the path \(i,a,u\), with the pair at \(i\) free and just one mark.
* Otherwise \(h\ne a\), and \(ih\) is a mixed edge. Even with two marks it can be completed by choosing \(S\) after all other inputs. Choose \(T\) at \(ua\) as usual.

In the first case with \(a\) also marked, the choice of \(i\) leaves \(j\) unmarked. Write \(m\) for the remaining neighbor of \(a\). If \(m\ne j\), saturate \(p,u\) and \(A-\{a,b,c,x\}\). Choose the spin \(U\) at \(u\) to fit the marked edge \(am\), and saturate \(p\) at \(-U\). The mixed edges \(bv,cj\) now work even with two \(P\) marks at \(b,v\). The isolated mixed \(x\) accepts either exposed spin, hence can match \(y\), also when \(y=m\) or \(y=j\). If \(m=j\), that common vertex must be \(y\), since the named subgraph has at most one outgoing edge and thus exhausts \(H\). Saturate \(p,a\) at \(+1\) and \(v\) at \(-1\), and set both exposed spins to \(+1\). Use \(-1\) for the mark at \(c\). The edges \(xu,yc\) have the required negative products, and \(b\) is isolated mixed.

Now assume both \(i,j\) are unmarked, allowing \(y\). If neither is \(v\), saturate \(A-\{x,b,c\}\) and \(p\). The two marked edges \(bi,cj\) permit any other inputs. If \(y\notin\{i,j\}\) split its two contacts by a single row. Failure would put both in one tight part, which together with \(y\) would leave at most one edge toward \(x\). Thus either exposed spin is available at \(y\), also when it occurs on one of the two marked edges. On the path \(x,u,v\), the input from \(p\) and the exposed spin are free at \(x\). They suffice at any center and any pair at \(v\), with at most one mark. Restore the same exposed spin at \(y\).

## The five-cycle with two marked branches

It remains to treat \(i=v\) where \(v,j\) are unmarked. Write \(f\) for the neighbor of \(v\) other than \(u,b\). We have \(f\ne a\) by triangle exclusion, and \(f\ne c\) since \(j\ne v\). The following two constructions handle several cases.

* Saturate \(A-\{x\}\), including \(b,c\). If \(f=-a\) in spin, set \(c=a\) and set the common exposed spin \(t=-a\). Take \(b=a\). The path \(p,x,u,v\) has off-lists \((a,a),(-a),(a),(a,-a)\) and successive spins \(-a,a,-a\). We must make \(j\) and \(y\) nonconstant with these choices. If \(j=y\), they form one triple already receiving both signs.
* If the two positions at \(a,f\) enter the same maximal tight part in that orientation, apply the switch lemma asking for opposite product. When the second outcome is used, \(a\) is mixed with input \(U\) and \(f\) saturated at \(-U\). Saturate \(u,p\) at \(U,-U\), respectively, and make \(b,c\) mixed. The marked edges \(vb,cj\) work independently and the isolated mixed \(x\) accepts either exposed spin. This works even at \(j=y\). In the use below the tight part is formed on the ordinary triples after omitting \(j,y\) and any additional triples indicated. Therefore neither \(b\) nor \(c\), having no incidence at those ordinary triples, is needed inside the part. If \(a\) or \(f\) also meets \(j\) or \(y\), a repeated third contact already permits the requested product, so no switch is needed.

Here and below the exterior triples are solved with the single phase of any changed part retained. These options solve \(j=y\), since the row \(af=-1\) works on two different phases after omitting \(y\). Assume \(j\ne y\).

### A path through marked vertices

Form an auxiliary multigraph on \(B-\{p,u,v,y\}\). A marked vertex of \(A-\{a,b,c\}\) supplies an edge if both of its neighbors are in this set. Starting at \(j\), take a shortest path to a vertex \(s\) which is marked, is adjacent to \(a\), or has an unmarked neighbor besides \(x,a\). The path may have length zero. The case when no such path exists is considered below.

Use the initial orientation except that \(c\) is saturated and all selected vertices (those on the auxiliary path, including \(j,s\)) are mixed. Saturate all marked vertices between consecutive selected vertices, including both in a parallel pair. No marked vertex joins nonconsecutive selected vertices by shortest length. At each selected vertex the entering positions are these edges from the preceding vertex, or just the edge from \(c\) at \(j\). The entering spins at the last selected vertex can be prescribed. Earlier entering spins will be chosen in reverse order.

To see this freedom, work backwards after handling \(s\). An earlier selected vertex is cubic and all its neighbors are marked. The spins on one or two edges continuing to the next selected vertex have been set. If all its neighbors are saturated, choose its entering spin or spins to make the triple nonconstant. A remaining marked neighbor not yet decided and with a saturated vertex on its far side can form a mixed edge here, accepting either entering spin. If its far side has changed to mixed instead, use that marked neighbor saturated, with the spin required by the far side. At the beginning the spin of \(c\) can be used freely in the marked edge \(pb\), independently of \(T\), since \(b\) has the other neighbor \(v\) saturated. In this orientation \(y\) remains saturated.

In the ordinary system keep all nonspecified \(B\)-vertices saturated and all ordinary cubic \(A\)-vertices mixed, omitting the triples at \(x,a\) and at the unmarked neighbors of \(s\). No earlier selected vertex has incidences in the remaining triples. The spin \(T\) is free for the side at \(u\). If \(a\) is away from \(s\), the edge \(ua\) therefore works as long as the neighbors of \(a\) other than \(u\) remain saturated, or are marks. Write \(V\) for the spin at \(v\).

If \(s\) is marked or has two entering positions, it has at most one remaining neighbor \(g\).

* With no remaining neighbor, complete \(s\) directly using its mark.
* If \(g\ne a\), use the mixed edge \(sg\). The entering spin is free even if both ends are marked and demand opposite ordinary inputs.
* If \(g=a\) and \(a\) is marked, saturate \(a\), leaving \(s,u\) isolated mixed. If \(a\) is unmarked, use the path \(s,a,u\). The pair at \(s\) can be chosen freely, with at most one mark. The center input and the other endpoint pair can therefore be accommodated.

Assume that \(s\) is unmarked with one entering spin \(L\) and two more neighbors.

### Neither neighbor is \(a\)

Let the two neighbors be \(h,k\). At least one is unmarked by the stopping rule. Use the path \(h,s,k\). With one mark choose it for odd weight and then choose \(L\). With no marks try odd weight by one row on the four off-positions. As in the case of \(b,p,c\), the only remaining possibility is two tight parts, each with a forced negative pair, even allowing changes with saturated boundary vertices. The vertex \(v\) is in neither part, since it has positions toward \(u,b\) in addition to any of the four counted positions. A designated vertex cannot be \(y\), since Section 3 would allow either product.

For two crossed pairs use the switch lemma in both parts, saturating \(h\) at a common spin and leaving the contacts at \(k\) saturated. The relative phase is one row. Complete \(sk\) with \(L\). In particular if the last position of either part goes to \(a\), the spin supplied there remains saturated.

For two parallel pairs use the small reversal at \(h\) or \(k\), choosing a part whose last slot avoids \(a\) if possible. Such a third slot is an edge as in the reversal rule and cannot lead to \(u\). With \(h\) saturated, complete \(sk\) by \(L\). When the reversed third contact faces a marked vertex on an earlier selected vertex, saturate that mark at the retained temporary spin and use the backward choices.

If both third edges lead to \(a\), reverse the first part at \(h\) and keep the second ordinary at \(k\). Their phases are independent of the exterior since all their positions lead to \(a,h,k\). Give \(a\) the center input \(-V\) from the second part. Its path is \(z,a,u\), where \(z\) is the reversed third contact. If the off-pair at \(z\) is split take \(T=V\). Otherwise complement the reversal to give it common spin \(V\) and take \(T=-V\). In either case the off-list is odd with majority \(V\). Use \(L\) last for the edge \(sk\).

### One neighbor is \(a\)

Call the other neighbor \(k\). For marked \(a\), saturate \(a\), set \(T\) so \(u\) is isolated mixed, and complete \(sk\) by \(L\). Thus let \(a\) be cubic. Denote its remaining neighbor by \(m\), of spin \(M\). In particular \(m\ne v\). The vertex \(m\) was not selected earlier, since it meets \(a\).

For unmarked \(k\) denote its off-pair by \(R,Z\). Consider the path \(u,a,s,k\) with off-lists
\[
                     (T,V),\quad(M),\quad(L),\quad(R,Z).
\]
With both \(T,L\) free it suffices that \(MVRZ=+1\). For \(M=V\) the last pair is constant, say at \(D\), and taking \(T=L=-D\) works. For \(M=-V\) the last pair is split and \(T=L=V\) works.

When \(k\ne f\), neither of its two other neighbors is \(v\). A failed row requires two tight parts with two of the positions each. The part containing \(v\) uses two spare positions at \(v\) toward \(u,b\), hence the repeated-vertex case of Section 3 permits either product with its other designated vertex. This gives the required row. When \(k=f\), put \(R=V\), so the desired row is \(M=Z\). It works at identical vertices or two different phases. In a common part with distinct contact vertices use the switch at \(m\), giving the desired equality or making \(m\) mixed with input from a saturated \(a\), while the contact of spin \(Z\) stays saturated. Here \(m=y\) would already give the desired product by the repeated-vertex case. Complete \(sk\) by \(L\) and \(u\) by \(T\).

For marked \(k\), write \(R\) for the spin of its remaining neighbor \(d\). It was not previously selected, since that would give a second entering position or a shorter path. The same path rule takes \(Z\) at the mark. For an \(N\) mark take \(Z=R,\ T=L=-R\) if \(M=V\). If \(M=-V\) and \(R=M\), take \(Z=R,\ T=-V,\ L=V\). If \(M=-V\) and \(R=V\), take \(Z=-R,\ T=L=V\). These marks are majority positions of charge one. For a \(P\) mark it suffices to have
\[
                              M=R=-V .
\]
Then \(T=L=Z=V\) gives a minority mark of charge one.

First suppose \(k\ne f\), so \(d\ne v\). If either of \(m,d\) shares a phase with \(v\), use Section 3 to prescribe its spin opposite \(V\), since \(v\) itself has two boundary positions. All three slots in that part are occupied. Its phase can be chosen freely to fit the other of \(m,d\) when distinct, since the other vertex is outside that part. If \(m=d\) outside this part just impose \(M=-V\) by one row.

Assume therefore that \(v\) is in neither of the two parts at \(m,d\) and that \(m,d\) are different vertices. When \(m\ne y\), use one row to get \(R=-V\), working with ordinary solutions only. If \(M=-V\) is impossible under this equation, changing \(M\) alone in a solution must spoil some ordinary triple. Hence at least one of the two positions at \(m\) away from \(a\) leads to such a triple whose other two spins both equal \(-M\). Switch \(m\) to mixed and \(a\) to saturated as follows.

* If the two positions are ordinary, each constant off-pair there has spin \(-M\), and at least one is constant. Use the path through \(m\), with input from \(a\) equal to \(-M\) for two constant pairs and \(M\) for just one.
* An ordinary neighbor and a marked neighbor allow the same path by making the pair at the marked neighbor split. If this marked neighbor also meets an earlier selected vertex, saturate it instead and complete the edge to the ordinary neighbor by the two saturated inputs at \(m\). The backward choices still apply.
* If \(m\) itself is marked, use the one-mark edge to its ordinary neighbor.

Now use \(L\) on the marked edge \(sk\) and \(T\) at the isolated mixed \(u\). None of the ordinary neighbors changed here meets an earlier selected vertex, since all neighbors there are marked.

If \(m=y\), prescribe \(M=-V\) first. Failure to attain \(R=M\) now permits exactly the same change at \(d\), with \(k\) saturated supplying its input. With \(k\) saturated at spin \(K\), use the path \(u,a,s\). Take \(T=V\) and \(L=-K\), giving an odd list with majority \(V=-M\).

It remains that \(k=f\) is marked. Change orientation to the first construction of this five-cycle case. The marked \(f\) has only the two neighbors \(v,s\), so its spin may be set opposite \(a\), making \(s\) nonconstant. In this orientation \(s\) is an isolated mixed vertex. All earlier selected vertices are likewise to be isolated mixed, and their intervening marked vertices are saturated. Omit all selected triples and \(y\). Prescribe a split pair at \(y\) by the one-row test, as before. Its two contacts are unaffected by the choice of \(f\), the spin \(c=a\) or the spins between consecutive selected vertices. Starting at \(j\), use a marked vertex between each selected vertex and the next to make the current triple nonconstant, possible since the spin reaching \(s\) is unrestricted. This proves the assertion when the auxiliary path exists.

### No stopping vertex

Let \(X\) be the component containing \(j\) in the auxiliary multigraph. Each of its vertices is cubic with only marked neighbors, none being \(a\). In addition to the internal edges represented by marked vertices we have boundary positions, one toward \(c\), the others through marked vertices leading to \(y\) or \(v\). Indeed the only remaining possible excluded vertex \(p\) has no neighbor among these intervening vertices, and neither does \(u\). At most one such position leads to \(v\), through \(f\).

At least one boundary position leads to \(y\). Otherwise a sole position toward \(c\) gives a bridge. If there is a position toward \(v\) but none toward \(y\), adjoin to \(X\) and all its marked neighbors the vertices \(p,x,u,v,b\). The only outgoing edge is \(ua\), again impossible. There are at most three boundary positions in total. Two toward \(y\) and one toward \(v\) would give the same bridge after also adjoining \(y\).

Use the first construction for the five-cycle. Omit the triples of \(X\) and at \(y\), and solve the ordinary triples elsewhere, requesting \(f=-a\). When the mark at \(f\) leads from \(v\) into \(X\) this is free. Otherwise use the single-row test or the switch at \(a\) in the second construction. In the switch outcome with \(a\) mixed, simply include all the triples of \(X\) other than \(j\) in the ordinary rule. Their variable neighbors have no incidence in the previously retained ordinary triples, since they are marked with both neighbors in \(X\cup\{y,v\}\). Then complete \(cj,vb,y,x\) as in that construction.

In the first construction give one marked contact toward \(y\) spin \(a\). Thus \(y\) accepts exposure \(-a\). It remains to make all the triples of \(X\) nonconstant by spins on its edges and any unset boundary positions. If \(X\) has a cycle, retain a spanning unicyclic subgraph and give arbitrary spins to the discarded edges and unset boundary positions. Work in each attached tree toward the cycle, choosing the edge toward the cycle to satisfy the current vertex. Orient the cycle and give each outgoing edge the spin opposite the third incident spin at its tail. This includes a cycle of two parallel edges. If \(X\) is a tree then cubic incidence counting gives \(|X|+2\) boundary positions, so \(X\) is a singleton. It has inputs \(a\) from \(c\) and \(a\) from the chosen position toward \(y\). Its remaining position is either free or has spin \(f=-a\). This also works and proves the theorem.

## Finite checks

MarkedAdjacent.py verifies the local sign choices, the costs of the marks, the short paths at the switches and the one-row prescriptions. The graph and rank reductions are arguments in the text.
