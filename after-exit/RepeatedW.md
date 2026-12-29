# Two repeated pairs or a triple on the path side

Use the seven positions in Adjacent.md. Assume that \(x\in A\), \(p,u,v,y\in B\) are distinct in the bipartition of \(H-uv\), that \(H\) is bridgeless and not bipartite, and that \(p,x,u,v\) form a path in that order. Write \(a\) for the third neighbor of \(u\), and \(b,c\) for the other neighbors of \(p\). Assume that \(p,u,a,b,c\) are unmarked and \(a,b,c\) distinct. Use the original \(P,N\) conditions at all other marked vertices. The aim is to saturate both \(x,y\) or to make both mixed with equal exposed bits.

Use \(B\setminus\{p,u\}\) as variables, including \(y\), and ordinary triples at the unmarked vertices of \(A\setminus\{x,a,b,c\}\). Let \(W\) be the four positions at \(b,c\) away from \(p\), and \(D=(V,M,N)\) the positions at \(v\) toward \(u\) and at the two neighbors of \(a\) other than \(u\). These last three positions lie at distinct vertices by simplicity and triangle exclusion. We use the same uppercase letters for their spins and put \(d=VMN\). When all these variables and \(x\) are saturated, set \(x\) at \(T=-d\) to complete the mixed edge \(ua\). Then the mixed path \(b,p,c\) works exactly when
\[
                              \left|\sum W+d\right|=3. \tag{1}
\]
The sum counts multiplicity. This is (A) in Adjacent.md.

**Theorem.** The terminal alternative holds when \(W\) meets just two maximal tight parts. There is no restriction on \(D\), on the placement of \(y\), or on the number or types of marks.

We give also two tools for three parts at \(W\). A pattern in a tight part means any assignment leaving its three boundary vertices saturated and all internal mixed paths of order at most three. A mark at a boundary vertex then takes its saturated spin. Fixing such a pattern instead of an ordinary assignment preserves the availability of a phase by complementation. This is the convention of Section 8 of Fixed.pdf.

## Facts about one part

1. If a designated pair has opposite spins in every pattern, the contact vertices are distinct and the third spin varies independently of the pair. A repeated third vertex allows either product by Section 3 of Fixed.pdf. A fixed ratio for all three spins would allow equality by the rigid triple lemma of Section 12. If instead the pair is equal in every pattern, some pattern makes all three equal. Otherwise the same lemma applied to one of the pair and the third slot would contradict the assumption.
2. A tight part with more than one vertex accepts any three incoming spins with its boundary vertices mixed and all its mixed paths of order at most three, by Section 4 of Fixed.pdf. A singleton accepts every nonconstant triple. We only use this fact where neighbors attached at graph edges are saturated. If a mark occurs on a mixed contact, that contact is isolated or an endpoint of a path of order at most three. This follows because the local change in the proof of Corollary 2 has its centers on the other side.
3. Suppose two contacts are at distinct vertices and have fixed product \(\epsilon\) under ordinary assignments. In reverse there is an assignment with equal constant off-pairs when \(\epsilon=-1\), or opposite constant off-pairs when \(\epsilon=+1\). Indeed by the three-contact identity the reverse input product has expectation \(-\epsilon/3\). Conditional on the internal spins and third input the two input choices are independent. A split off-pair contributes zero, and the assertion follows. In particular one may retain a prescribed input \(A_0\) at one of the two vertices with a constant off-pair \(\epsilon A_0,\epsilon A_0\) at the other. This last application will have three distinct contact vertices.

## A negative pair in three parts

Suppose \(W\) has one repeated pair, in a part \(R\), forced opposite in all patterns. Write \(J,K\) for the two other \(W\) spins.

If \(R\) has its last slot in \(D\), impose \(J=K\) by a single row on their distinct phases. By fact 1 the remaining spin in \(R\) can be set to make \(d=J\). There is no other attachment to this part. Now (1) holds.

Here is also a general reversal when the last slot is off \(D\) and not the free position at \(y\). The same reversal works for two pairs at \(W\), with \(J,K\) then the other pair. Denote the third vertex of \(R\) by \(z\), distinct from the two designated vertices. If both designated contacts face \(b\), reverse \(R\) with equal incoming spins from \(b\), which is now saturated. Such a choice exists by the three-contact identity. If the pair is crossed between \(b,c\), take equal constant off-pairs at the two contacts by fact 3. Keep the off-pair at \(z\), dropping any temporary input there.

When \(z\) carries a mark it stays isolated mixed. When its third edge goes to \(g\), complete \(zg\) as a mixed edge by using the product opposite to the retained off-pair at \(z\) on the other two positions at \(g\). A mark can achieve this, or use one row after omitting \(R,g\). The other two positions of the ordinary triple at \(g\) belong to distinct phases by maximality of the original tight parts. The ordinary system remaining after this deletion has no new nonsingleton tight phase subgraph. These steps allow either phase of the reversal.

Now \(d,J,K\) are specified. If \(J=K=d\), simply restore \(R\) forward and use (1). If necessary choose its phase to complete \(g\), which has no other incidence with \(R\). Otherwise take \(T=-d\) at \(x\). In the first layout set \(b\) at \(-TJK\) for the mixed edge \(pc\). In the crossed layout use the five-vertex path from the reversed contact through \(b,p,c\) to the other contact. For \(J=-K\), use common off-pair spin \(T\) at its ends and edge spins \(-T,-J,J,-T\) in order. For \(J=K=T\), use common spin \(-T\) and edge spins \(T,-T,-T,T\). All these paths are unmarked.

## A region with two remaining slots

We use this observation repeatedly. In the applications a subgraph in the original incidence system of difference three covers all seven positions, leaving two other slots. Include the six vertices \(p,x,u,a,b,c\) and call this enlarged region \(U\). Expand any chosen phases into their original parts. Slots count both edges and free positions. There are two possibilities, since one outgoing edge would be a bridge.

* Both slots are free. Then \(U\) exhausts \(H\). One slot is at \(y\) and the other is the only ordinary mark.
* Both are edges, to two distinct vertices \(h_1,h_2\in A\) outside \(U\). Indeed adjoining a common neighbor would leave at most one edge to the exterior containing \(y\). The exterior is bipartite and connected. Disconnection would give a component incident with just one edge of the cut.

Here are two ways of filling such an exterior. When the two cut vertices in \(U\) are saturated we may use \(B\) saturated outside, including \(y\), with either prescribed pair of incoming bits. Represent these inputs by distinct artificial leaves, imposing their relative sign by one row and complementing the solution. A tight part cannot contain both leaves since that would cost four slots. Any position at a marked mixed vertex can instead be filled directly.

When the exterior uses \(A\) saturated, any two of the spins of \(h_1,h_2\) and the exposed bit at the isolated mixed \(y\) can be prescribed. A tight part containing \(h_1,h_2\) would have only one slot left toward the nonempty remainder containing \(y\), a bridge. For \(y\) and one specified \(h_i\), prescribe a spin opposite the requested bit of \(y\) at one of its two neighbors. At least one is outside the part of \(h_i\), since otherwise adjoining \(y\) to this part leaves just the edge toward \(U\). The single-row test and complementation suffice.

When a pair of positions from \(D\) occupies a tight part \(P_0\), that part cannot carry the third, since adjoining \(a,u\) would leave just the edge to \(x\). In the two-free-slot case, if \(P_0\) uses a free slot then it carries \(V\) and, say, \(M\), since otherwise adjoining \(a\) alone gives a bridge. If its last slot is at \(y\), the cut of the part includes \(uv\) and separates \(x,y\), so the movable-defect reduction of Adjacent.md applies. We may therefore take its last slot to be the mark.

## Three positions of \(W\) together

Let \(R\) contain three positions and \(J\) be the other spin. The phase of \(R\) is independent. If its three spins can be equal, (1) requires \(d=-J\). If they form a nonconstant triple, set its majority to \(J\), so \(d=J\) suffices. Either prescribed product is a single row unless the support of \(d\) consists only of the phase of \(J\). Thus there is a part \(P_0\) with two positions of \(D\) and a part \(S\) with \(J\) and the remaining position. We can assume the designated products in \(P_0,S\) fixed in all patterns, since otherwise changing just one gives the required relation. The parts \(R,S,P_0\) give the two-slot region. The part \(R\) is not a singleton by simplicity.

We now make \(a,b,c\) saturated at \(A_0,B_0,C_0\) respectively, with \(J\) at \(c\). Use the path \(p,x,u,v\) with off-lists
\[
                  (B_0,C_0),(t),(A_0),(E,E).
\]
Two choices that work are
\[
\begin{array}{c|ccc}
E & B_0 & C_0 & t\\ \hline
 A_0 & -A_0 & -A_0 & A_0\\
 -A_0 & A_0 & -A_0 & -A_0.
\end{array}
\tag{2}
\]
In the second row \(B_0,C_0\) can be interchanged. Fact 2 fills \(R\) for arbitrary inputs.

If \(P_0\) contains \(V,M\), its last contact differs from these vertices by fixed product and the balanced-piece theorem. With \(M\) receiving \(A_0\) from \(a\), reverse \(P_0\) to obtain a constant pair at \(v\) by fact 3. The last input of \(P_0\) is a mark on an isolated mixed vertex or specifies one exterior spin. With \(E\) as obtained use (2). The two inputs at \(S\) from \(c,a\) are opposite, so fact 2 accepts any remaining input, including \(t\) at \(y\). In the exterior case use the second exterior construction for the one specified spin and the bit \(t\) at \(y\).

If \(P_0\) contains \(M,N\), we are in the exterior case. In \(S\) the positions \(V,J\) can occur at distinct vertices, when fact 3 again yields a constant pair at \(v\) for some prescribed input at \(J\). If they coincide, take any ordinary reverse assignment, choosing the temporary input at \(J\) equal to the remaining off-spin at \(v\). More explicitly, for a singleton take the two off-inputs equal, with opposite temporary input at \(V\). Otherwise after omitting \(v\) the remaining reverse triples are solvable by the forest rule with any outside input represented by an artificial leaf. Set the input at \(J\) to the internal spin at \(v\). Either way, let \(E\) be the common off-spin obtained, choose \(A_0=-E\), and use the second row of (2), fitting \(C_0\) to the input at \(J\). The prescribed exterior input of \(S\) and \(t\) can be met together. Both positions \(M,N\) of \(P_0\) receive \(A_0\), and fact 2 permits the arbitrary remaining exterior spin at \(P_0\) since its two designated contacts are distinct by simplicity.

## Two pairs of \(W\) with no third contact in \(D\)

Write \(R_1,R_2\) for the two parts. If their products can differ, the majority of the odd list \(W\) is the common spin in the positive pair. Equate \(d\) to it by one row, which has nonzero support since neither part meets \(D\). If both pairs are forced negative, at least one has its last position away from \(y\). Use the reversal proved above.

Thus the designated products are forced positive. Call their common spins \(Q_1,Q_2\). Impose
\[
                             Q_1=Q_2=-d.
\]
The two rows are independent. Their count can fail only in a subgraph of difference two carrying the supports of both. If all three phases of \(D\) are distinct this requires seven slots. Otherwise \(P_0\) contains two of \(D\), and the obstructing subgraph \(L\) carries \(W\) and the remaining position of \(D\). It does not contain \(P_0\), since that would again cost seven slots. The union of \(L\) with \(P_0\) gives the two-slot region. When both slots are free the one in \(L\) is at \(y\) by the cut reduction above.

The expanded \(L\) is connected. Indeed its contracted system contains at least three different phases, so difference two cannot split into components of difference one. Each \(R_i\) has a remaining edge to an ordinary triple \(s_i\) in \(L\). Use patterns on \(R_i\) with all spins equal by fact 1.

### When \(P_0\) contains \(V,M\)

The remaining contact in \(L\) is \(N\). First suppose \(s_1\ne s_2\). Fold \(R_1,R_2\) into one saturated variable \(z\) adjacent to \(s_1,s_2\). This gives a simple connected tight piece with slots \(z,N\) and the remaining position of \(L\). Indeed each deleted piece had difference one and the new variable restores one. The contact at \(N\) differs from \(z\). Any pattern with these contacts saturated lifts to \(L\) using equal spins on both \(R_i\) at the spin of \(z\). Removing the saturated \(z\) does not change any mixed path.

If \(s_1=s_2=s\), delete \(R_1,R_2,s\). The remaining connected tight piece has slots at the other neighbor \(k\) of \(s\), at \(N\), and at the remaining position of \(L\). To lift a pattern with \(k\) saturated take \(Q_1=Q_2=-k\), so \(s\) is isolated mixed.

In either construction a variable product between the folded contact (\(z\) or \(k\)) and \(N\), or between \(V,M\) in \(P_0\), proves (1) immediately. Suppose these products fixed. If \(N\) differs from the folded contact, apply the switch of Section 13 of Fixed.pdf at \(N\) with that contact kept saturated, requesting the product opposite the fixed one. Do the same at \(M\) keeping \(v\) saturated in \(P_0\). In the switch outcomes \(M,N\) are mixed and can both receive the same arbitrary spin \(A_0\) by independent complementation. Both remaining slots stay saturated. Saturate \(a\) at \(A_0\) and \(x\) at \(Q_1=Q_2\). The path \(b,p,c\) has a constant list. The vertex \(u\) is isolated mixed, seeing \(A_0\) from \(a\) and \(-A_0\) from \(v\). At two outgoing edges use the exterior with \(B\) saturated.

There remains \(k=N\) as vertices. We must have the product at \(V,M\) fixed negative. Indeed \(N=-Q_1\), and positive product already works. Reverse \(P_0\) with \(M\) receiving \(A_0\) and the off-pair at \(v\) equal to \(-A_0,-A_0\). Take the second row of (2). The tight piece carrying \(k=N\) is to receive \(A_0\) at \(N\), a spin at \(k\) from the now saturated \(s\), and the free bit \(t\) or the other incoming exterior spin. This is possible by fact 2, even for a singleton by choosing \(s=-A_0\). The two \(R_i\) accept these inputs. In the parallel layout each has two distinct vertices facing the same branch, hence is nontrivial. In the crossed layout each receives opposite spins from \(b,c\). At two outgoing edges prescribe the one required input to \(P_0\) and the bit \(t\) of \(y\) as before.

### When \(P_0\) contains \(M,N\)

Both remaining slots go to the exterior. Remove \(R_1,R_2\) from \(L\). Use the reverse orientation, with the original triple vertices saturated and the original variables mixed, making the two contacts away from \(u\) at \(v\) equal. If one input comes from outside, set it after solving the remaining triples. Otherwise represent any exterior input by a fresh leaf and ask for equality by one row after omitting the triple at \(v\). If the equality is feasible, denote the common spin by \(E\). As before use \(A_0=-E\) in the second row of (2). The two \(R_i\) accept these inputs, and \(P_0\) accepts any three since \(M,N\) are distinct. Prescribe just the required incoming spin at \(L\) and \(t\) in the exterior.

If the equality row fails, a tight piece of this reverse system contains both contacts at \(v\). Its last position must be an actual edge, possibly to a deleted part, since all slots of \(L\) away from the designated positions are edge slots. The piece cannot contain the fresh leaf since that costs two slots by itself. Adjoining \(v\) gives a balanced piece whose ends are \(v\) and the vertex carrying the last position. Return to the initial forward orientation and first align \(Q_1=Q_2\) by one row. The balanced-piece theorem now permits either saturated spin at \(v\) while preserving the incoming spin at the other end, which remains mixed. It changes no position of \(W\). With this freedom (1) follows.

## Two pairs with a third position of \(R_1\) in \(D\)

At most one of \(R_1,R_2\) meets \(D\), since their six slots cannot all be in the lists. If \(R_2\) is forced negative and its third slot is not at \(y\), use the earlier reversal. If \(R_2\) can be positive and \(R_1\) negative, choose those patterns and equate \(d\) with the common spin at \(R_2\) by one row. Its support contains the phase of \(R_2\) just once.

Suppose first that the other two positions of \(D\) lie in different phases. For different pair products the single majority row passes whichever product is positive. For two positive pairs the rows \(Q_1=Q_2=-d\) pass as well. Indeed \(Q_1=-d\) uses the two other phases and the other row is on \(R_1,R_2\). A subgraph covering these supports requires all seven positions at difference two.

This leaves two forced negative pairs with the last slot of \(R_2\) at \(y\). Reverse \(R_1\), using the equal constant off-pairs at its contacts toward \(b,c\). The two contacts of \(R_2\) are crossed between \(b,c\), since two toward one branch together with the free slot would give a bridge. Take the five-vertex path as before, with either spin \(T\) at \(x\) and with any pair \(J=-K\) in \(R_2\). Denote by \(F\) the retained off-pair at the remaining vertex of \(R_1\). If that vertex is \(v\), the path \(v,u,a\) has off-lists \(F,(T),(M,N)\). If instead it faces \(a\), the corresponding path ending at \(u\) has off-lists \(F,(M),(V,T)\). For the first list, if \(F\) is constant \(T\) take a constant list, if constant \(-T\) take a split last pair, and if split take the last pair constant \(-T\). For the second list take \(M=V=T\) for constant \(T\), \(M=T,V=-T\) for constant \(-T\), and \(M=-T,V=T\) for split \(F\). The two required spins occupy distinct phases and a single row followed by complementation suffices.

We can now take the two remaining positions of \(D\) to be in one part \(P_0\). The parts \(R_1,R_2,P_0\) give the two-slot region.

### Both slots free

As proved above \(P_0\) carries \(V,M\) and the mark. The free slot at \(y\) lies in \(R_2\), so both parts at \(W\) are crossed. If the product of \(V,M\) varies in patterns, choose it freely. With one or both positive pairs this fits (1), aligning the two phases first when both are positive. With two forced negative pairs use the preceding reversal of \(R_1\) and the available two spins at \(V,M\).

For fixed product at \(V,M\) use fact 3 to obtain a constant off-pair \(E,E\) at \(v\) with input \(A_0\) at \(M\). The remaining mark is isolated mixed. Use (2), filling \(R_1,R_2\) by fact 2. Indeed the two triples of incoming spins are \((B_0,C_0,A_0)\) and \((B_0,C_0,t)\), both nonconstant, even for singleton parts.

### Two outgoing edges

By the first paragraph we may assume \(R_1\) has always positive product and choose all three spins there equal to \(Q\). If both products occur at \(R_2\), use opposite spins there for \(d=Q\) and equal spins \(Q,Q\) there for \(d=-Q\). The two outgoing spins are unrestricted since we can use \(B\) saturated in the exterior. Thus we may assume the pair product at \(R_2\) also forced positive. If \(P_0\) admits negative product, align the two positive pairs to get (1). Hence suppose its product fixed positive.

If \(P_0\) carries \(V,M\), the remaining position at \(R_1\) is \(N\). For \(R_2\) nontrivial reverse \(P_0\) to give the constant off-pair \(A_0,A_0\) at \(v\) with input \(A_0\) at \(M\), and take the first row of (2). The incoming triple at \(R_1\) is nonconstant and \(R_2\) accepts any triple. Prescribe the input of \(P_0\) and \(t\) at \(y\) in the exterior.

If \(R_2\) is a singleton it faces both \(b,c\), and we denote it by \(w\). Reverse \(P_0\) with input \(U\) at \(v\) and constant off-pair \(U,U\) at \(M\). Keep \(R_1\) at spin \(-U\) and saturate \(u,p\) at \(U,-U\) respectively. The mixed edge from \(a\) to the position at \(M\) has one constant and one split off-pair. Set the incoming exterior spin at \(w\) equal to \(-U\). Then \(b,w,c\) have a constant list and center contact \(-U\). Fit the two incoming spins in the exterior. The isolated mixed \(x\) has opposite internal bits and can copy the free bit of \(y\).

Finally let \(P_0\) carry \(M,N\), so \(R_1\) supplies \(V\). Take \(a\) saturated at \(A_0\). The nontrivial \(P_0\) accepts both inputs \(A_0\) and any exterior input by fact 2.

In the parallel layout assume \(R_1\) faces \(c\) twice. Reverse \(R_1\) with two equal inputs \(C_0\) from the saturated \(c\), possible by the three-contact identity, and retain the off-pair at \(v\). If it is constant at \(E\), use (2), taking \(A_0=E\) for \(C_0=-E\) and \(A_0=-E\) for \(C_0=E\), interchanging the branches in the latter row as needed. For a split pair take \(A_0=B_0=C_0,\ t=-C_0\) on the same path \(p,x,u,v\). Since \(R_2\) faces \(b\) twice it is nontrivial and accepts \(B_0,B_0\) and any exterior input. Prescribe only \(t\) in the exterior.

In the crossed layout keep \(R_1\) saturated at \(V\). If the designated contacts of \(R_2\) are distinct, reverse it with opposite constant off-pairs there by fact 3. Its third vertex differs from both by fixed product. Set \(p=-V\) saturated. The mixed edges from \(b,c\) to the two reversed contacts work since each sees a split pair at its branch. The edge \(xu\) works with \(t=A_0\). Choose the exterior with \(A\) saturated and this exposed bit, and complement the reversal to fit the incoming exterior spin.

If the two designated contacts of \(R_2\) occur at the same vertex \(w\), saturate \(p\) at \(V\) and set \(t=-A_0\) for the edge \(xu\). Use \(b,w,c\) with constant list and center input \(V\). For a singleton specify that incoming spin from outside. Otherwise deleting \(w\) leaves a balanced piece. Give its end toward \(w\) saturated spin \(V\) and its other end mixed with the exterior input by Section 3 of Fixed.pdf. The exterior can supply the requested input and bit \(t\), finishing the theorem.
