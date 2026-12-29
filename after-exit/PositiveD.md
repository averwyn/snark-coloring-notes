# A pair at the path with its third position at the defect

Use the seven-position setting, sign conventions and notation of RepeatedW.md. Thus \(W\) lists the two positions at each of \(b,c\) away from \(p\), and \(D=(V,M,N)\) lists the position at \(v\) toward \(u\) and the two positions facing \(a\). We write \(d=VMN\). The terminals are \(x,y\). The spin at \(x\) when saturated is \(T\), and their common exposed spin when both mixed is \(t\). A pattern on a tight part has its contact vertices saturated and its mixed paths of order at most three.

**Theorem.** Suppose \(W\) occupies three maximal tight parts and the part \(R\) containing its pair also carries one position of \(D\). Then the terminal alternative holds.

## A balanced piece with equal saturated ends

We first prove a separate statement. It will be used when both positions of the pair are at the same branch.

**Lemma.** Let \(C\) be a simple 3-connected det-extremal cubic bipartite graph. Delete any edge, leaving a free position at each end. The two ends can be saturated at the same prescribed spin. Every mixed component is isolated, a single edge or a three-vertex path with one endpoint off-pair split and the other constant at the sign opposite its center input.

We use the det-extremal structure theorem of Funk et al. in the form used in Section 3 of Fixed.pdf. The graphs in the statement are obtained from Heawood graphs by vertex sums, and the intermediate graphs are again simple, 3-connected and det-extremal. The last assertion about det-extremality also follows by expanding matchings across the three-edge cut. Each perfect matching uses exactly one joining edge by bipartite degree balance. Project two matchings onto the summands by restoring the two deleted vertices. If the joining edges agree, their relative matching signs multiply. If they differ, the two alternating cycles through the restored vertices, of lengths \(2i,2j\), become one of length \(2(i+j-1)\). Its relative sign \((-1)^{i+j-2}\) is the product of the old relative signs, with all other cycles unchanged.

In the Heawood graph let line \(j\) meet the points \(j,j+1,j+3\) modulo seven. By the flag symmetry of the Fano plane take the deleted edge between line zero and point zero. Saturate line zero and points zero and two at \(+1\), and points four, five and six at \(-1\). The mixed paths are
\[
 (\text{line }1,\text{point }1,\text{line }5),\qquad
 (\text{line }2,\text{point }3,\text{line }3)
\]
and the isolated lines four and six. Each displayed path has off-lists \((+,-),(+),(-,-)\), as required. Complementation supplies the other sign.

Here are the replacement rules for a vertex removed in a vertex sum. Its replacement is a tight piece \(L=C'-w\), where \(C'\) is the other summand. All three contacts are distinct. In the ordinary forward orientation all three contact spins are equal. Indeed adding the missing triple \(w\) otherwise gives an ordinary solution of the det-extremal closure, which is impossible by the signed incidence criterion of Section 3 of Fixed.pdf. The forward orientation is feasible by the forest rule. In ordinary reverse assignments every input triple is nonconstant by the same criterion with the classes interchanged. Every nonconstant input triple occurs by the three-contact identity of Section 5 of Fixed.pdf. Equivalently the three pair means are \(-1/3\), and complementation gives the same positive frequency for each of the six nonconstant triples.

Also in reverse any one selected contact can have a split off-pair. Omit its triple and represent the other two inputs by fresh leaves. The two remaining neighbors at the omitted triple admit the split by one row. Otherwise a tight subgraph would contain them, and could contain neither leaf, since a leaf costs two further spare positions. Adjoining the omitted vertex gives a cut in \(C'\) of size at most two, with \(w\) outside. This is impossible. With this split, the temporary inputs at the other two contacts must be opposite, since a constant reverse triple is forbidden and either bit can be put at the split contact. In fact each of those two other contacts then has a constant off-pair forcing its input, since the three inputs vary independently once the internal spins are fixed.

Replace a saturated vertex by the forward pattern with its spin. Replace an isolated mixed vertex by a reverse assignment taking its three inputs. For a mixed endpoint of a path, keep the two inputs from its saturated neighbors. If they agree, the off-pair at the contact toward the path is forced constant at that common spin, since a constant triple is forbidden. If they differ, use the split just proved at that contact and complement to order the two inputs correctly. Its old off-pair has thus been reproduced.

If the removed vertex is the center of a three-vertex path, let its input be \(D_0\). In the replacement make the contact toward the old constant endpoint split and prescribe \(D_0\) at the contact toward the saturated neighbor. The contact toward the old split endpoint then has constant off-pair \(D_0,D_0\), forcing input \(-D_0\). The old mixed endpoints now lie on separate mixed edges, each with one constant and one split pair. All new paths have the required form.

If the target edge lies inside one summand, apply induction there and replace its deleted vertex by these rules. If it is a joining edge, apply induction in the first summand with the deleted edge between its surviving target endpoint and its vertex removed in the sum. Both are saturated at the desired spin. Replace the latter by the forward pattern in the other summand, keeping the position toward the deleted joining edge free. This proves the lemma.

## The single-row reduction

Denote the other two positions of \(W\) by \(J,K\) and the remaining two positions of \(D\) by \(D_1,D_2\). In the initial orientation with \(x\) saturated at \(-d\), the test is
\[
                        \left|\sum W+d\right|=3. \tag{D1}
\]
If a pattern on \(R\) has opposite spins at its two \(W\) positions, impose \(J=K\) by a single row. Complement \(R\) alone, if necessary, to make \(d=J\). All its positions are already accounted for. This proves (D1).

Thus the pair in \(R\) always has the same spin \(E\). Write its third spin as \(\rho E\). For any such pattern the single equation
\[
                        JKD_1D_2=-\rho \tag{D2}
\]
suffices. For \(J=K\) set \(E=J\). Then \(d=-E\). For \(J=-K\) we have \(d=E\). If both signs of \(\rho\) are available, one always works. Otherwise all three signs of \(R\) are fixed up to complementation and they must all agree by the rigid boundary lemma of Section 12 of Fixed.pdf, applied to an opposite pair if necessary.

We record a consequence of the same small-cut arguments. A nonsingleton \(R\) now has a simple 3-connected det-extremal closure. A repeated contact would permit changing one of the relative signs by the balanced-piece theorem of Section 3 of Fixed.pdf. In the simple closure, a two-edge cut separating the added vertex from a contact allows changing that contact by the same theorem on its balanced shore. If there is a two-edge cut but none separates the added vertex from any contact, the binary-row construction in the small-cut proof of Theorem 3 of Section 4 of Fixed.pdf gives either product on a selected pair by using the appropriate signs. All cases contradict rigidity. The closure is therefore 3-connected. Since every ordinary forward triple is constant on the contacts, adding its last triple gives an unsatisfiable unsigned cubic incidence system, hence det-extremality by Section 3.

The single-row test for (D2) now fails only when the four positions there have even multiplicity in every maximal tight part. Since \(J,K\) are in different parts, these must be two parts \(P_1,P_2\) with pairs \(J,D_1\) and \(K,D_2\) after relabeling. If any two patterns there give different products, (D2) holds. Thus there is one \(s\in\{-1,+1\}\) such that
\[
                  D_1=sJ,\qquad D_2=sK \tag{D3}
\]
in all patterns on the respective parts.

When the pair in \(R\) faces \(b\) twice, \(R\) cannot be a singleton by simplicity. Adjoining \(b\) to \(R\) without the edge to \(p\) is exactly the closure with one edge deleted. Use the lemma to saturate \(b\) and the vertex at the third position of \(R\) at the same spin \(E\). Take \(P_1,P_2\) forward and \(x\) saturated at \(-EJK\). The off-products at both mixed edges \(pc,ua\) are \(-1\), by (D3). Any exterior is filled with the original variable class saturated as in the two-slot observation of RepeatedW.md. This completes the parallel case.

## Tools for the crossed case

Let \(R\) now face \(b,c\) once each, and let \(J\) face \(b\) and \(K\) face \(c\). The three parts account for the seven positions, with two remaining slots \(z_1,z_2\), one on each \(P_i\). As in RepeatedW.md, these slots are both free (the exposure of \(y\) and the only ordinary mark), or are two edges to distinct exterior vertices \(h_1,h_2\) in the class of \(a,b,c\). In the latter case, using that class saturated outside, any two of the three spins \(h_1,h_2,t\) can be prescribed, with \(y\) isolated mixed. Here \(t\) is its exposed spin. When \(y\) is to be saturated we instead saturate its class in the exterior. A part containing \(V\) and one \(W\) position cannot have free slot \(y\), since its two-edge cut includes \(uv\) and separates \(x,y\), covered by the movable-defect reduction of Adjacent.md.

We use three observations about \(P_i\). Write \(w,f,z\) for its \(W,D\) and remaining positions.

1. When \(w,f\) are distinct vertices, \(z\) differs from both by (D3) and the balanced-piece theorem. In reverse we can make the off-pair at \(w\) constant at \(sA_0\) with input \(A_0\) at \(f\), or exchange \(w,f\). This is fact 3 of RepeatedW.md. When \(w=f\) as vertices we have \(s=+1\). The same constant pair is obtained by giving the remaining incidence at this vertex spin \(A_0\). For a singleton this specifies \(z\). Otherwise its one internal neighbor can be saturated at \(A_0\) by complementation of an ordinary reverse assignment, retaining the resulting input at \(z\).
2. When all three vertices differ, either specified product on the off-pair at \(w\) can be obtained in reverse with the other inputs temporarily free. Omit its triple and use the leaf and single-row argument of the lemma. Failure produces a two-edge cut separating \(w\) from the added vertex of the closure, hence a balanced shore at \(w\). Section 3 of Fixed.pdf would allow either product at \(w,f\) in forward patterns, contradicting (D3). The same holds at \(f\). At \(z\) the same argument gives either off-product unless a balanced shore at \(z\) exists.
3. A balanced shore at \(z\) separates \(z\) from the added vertex in the closure by two edges. It contains neither other contact. Deleting it leaves a smaller tight part with the same designated contacts and a new remaining position. Any forward pattern there lifts with all boundary vertices saturated by the balanced-piece theorem, so (D3) is inherited. In a reverse construction in the smaller part receiving a specified input at the new position, the balanced shore can provide this spin at its saturated end and take any prescribed input at its mixed end \(z\). We use this only when \(z\) has a saturated exterior neighbor or is the unmarked free exposure. When \(w=f\) but \(z\) differs from that vertex, deleting their common vertex directly gives such a balanced shore.

## Crossed pair with \(M\) in \(R\)

Relabel \(M,N\) and exchange \(b,c\) if necessary so that \(P_1\) has \(J,V\) and \(P_2\) has \(K,N\). In reverse on \(P_1\) take a constant off-pair \(F,F\) at \(v\) with input \(sF\) at \(J\). We first suppose \(v\) has no mark. Saturate \(a,b,c\) at
\[
                    A_0=-F,\qquad B_0=sF,\qquad C_0=-sF
\]
and put \(t=F\). Use the mixed path \(p,x,u,v\) with lists
\[
                  (B_0,C_0),(F),(-F),(F,F).
\]
Its edge spins are \(-F,F,-F\) in order. The part \(R\) takes the nonconstant inputs \(B_0,C_0,A_0\) in reverse, even for a singleton. When both remaining slots are free, \(P_2\) takes \(C_0,A_0,t\), again nonconstant. The marked vertex in \(P_1\) is isolated mixed. With two exterior edges prescribe \(h_1\) for the retained input of \(P_1\) and \(t\) for \(y\). A nonsingleton \(P_2\) accepts any three incoming spins by Corollary 2 of Section 4 of Fixed.pdf.

If \(P_2\) is a singleton in the exterior-edge case, it carries both \(K,N\), so \(s=+1\). Saturate \(u,p\) at \(U,-U\), and take \(R\) forward at \(U\). In \(P_1\) reverse with input \(U\) at \(v\) and off-pair \(U,U\) at \(J\). The mixed edge to \(b\) has a split pair at \(b\). Prescribe \(h_1\) for this reversal and \(h_2=-U\). The three-vertex path from \(a\) through the singleton to \(c\) has lists \((U,U),(-U),(-U,U)\). The isolated mixed \(x\) copies the bit of \(y\).

It remains that \(v\) is marked. Then \(P_1\) is the singleton \(v\). Indeed otherwise \(J,V\) would occupy distinct vertices with \(z_1\) repeating \(V\), impossible by (D3), or the vertex carrying all three positions would have no internal edge. The other slot \(z_2\) is the exposure of \(y\). Saturate \(u\) at \(U\) and use \(R\) forward at \(U\). The vertex \(b\) will be mixed on the marked edge \(bv\), which accepts any other three spins.

If \(K,N\) occur at one vertex \(w\), saturate \(p\) at \(-U\). Use \(a,w,c\) with the same lists as in the previous paragraph. If \(w=y\), its center input is the free spin \(-U\). Otherwise deleting \(w\) leaves a balanced piece with ends at its neighbor and at \(y\). Saturate the former at \(-U\) and leave \(y\) mixed by the balanced-piece theorem. The exposed bit at \(x\) is free in either case.

If \(K,N\) differ, choose a reverse assignment of \(P_2\) with a split off-pair at \(N\) by observation 2, retaining the free input \(t\) at \(y\). If the off-pair at \(K\) is also split, set \(U=-t\) and saturate \(p\) at \(U\). Otherwise use any \(U\) and saturate \(p\) at \(-U\). Now \(x\) can always expose \(t\). The edges to \(a,c\) from the contacts at \(N,K\) each have one constant and one split pair. This proves the claim including both mark types at \(v\).

## Crossed pair with \(V\) in \(R\)

Here \(P_1,P_2\) carry \(J,M\) and \(K,N\). First take \(R\) forward at \(E\), and saturate \(a\) at \(A_0\) and \(p\) at \(-sE\). Then \(xu\) is a mixed edge with \(t=sA_0\). The mixed edges from \(b,c\) to their contacts at \(J,K\) work if the off-pairs there are both constant for \(s=+1\), or both split for \(s=-1\). At each of \(M,N\) the input is \(A_0\).

For \(s=-1\) use Theorem 3 of Section 4 of Fixed.pdf in each part to obtain split off-pairs at both designated vertices. Their two contacts can receive \(A_0\) from \(a\) for either choice of \(A_0\). In the exterior-edge case prescribe \(h_1,h_2\) for the remaining inputs, retaining any bit \(t\) at \(y\). In the free case simply retain the chosen reverse inputs, including \(t\) at \(y\). Put \(A_0=-t\).

Suppose \(s=+1\) and both slots are free. For the part with the mark, observation 1 gives the desired constant pair and the mark stays on an isolated mixed vertex or on a mixed edge. For the part with the exposure we need a constant off-pair at \(w\) with equal inputs \(A_0\) at \(f,z\). This holds for a singleton and follows from observations 1 and 3 for a balanced shore at \(z\). Otherwise all contacts are distinct. For a uniformly chosen ordinary reverse assignment let \(I_w,I_f,I_z\) denote the three input spins, and let \(\mu\) be the forward ordinary mean of the product at \(w,z\). By the three-contact identity
\[
        \mathbb E[I_w(I_f+I_z)]=-(1+\mu)/3.
\]
If this is nonzero, some reverse assignment with equal inputs at \(f,z\) has a constant off-pair at \(w\), since split off-pairs cancel in the expectation. Complement to fit the prescribed inputs.

The exception \(\mu=-1\) would force \(w=f=-z\) in all ordinary forward assignments. A two-edge cut separating the added vertex from \(z\) was excluded, and the small-cut argument of Theorem 3 of Section 4 of Fixed.pdf for any remaining two-edge cut would give a forward pattern with \(w=-f\), against (D3). Thus the closure is simple and 3-connected. The forced mixed-sign triple is impossible there by the one-negative-edge argument in the rigid boundary lemma of Section 12 of Fixed.pdf. This completes the two-free-slot case.

Suppose instead \(s=+1\) and both slots go to the exterior. If a balanced shore at \(z\) is available in either part, use observation 1 on the other part, prescribe its exterior spin and \(t=A_0\), and use observations 1 and 3 on the part with the shore to take the remaining exterior input. Thus assume neither shore exists.

We change to \(x,y\) saturated. Work in reverse on \(P_1,P_2\) with temporary inputs at their three positions. Each part can realize both signs of the off-product at its exterior position by observation 2, also immediate for a singleton. Independently, each part permits either ratio of its \(W\) input to its \(D\) input, since the reverse mean of this product is \(-1/3\). Simultaneous complementation does not change either quantity.

Saturate \(a,b,c\) at \(A_0,B_0,C_0\), with \(M,N\) both receiving \(A_0\), and denote the ratios by \(B_0/A_0,C_0/A_0\). We show that the central construction admits \((+,+)\) and at least one of \((+,-),(-,+)\), independently of all other features of the two reversals.

* For \((+,+)\) take \(T=-A_0\). In \(R\) use ordinary reverse inputs \(A_0,A_0\) from \(b,c\). These are possible by the three-contact identity. The off-pair at \(v\) is constant at \(A_0\), since a constant reverse triple is forbidden. Thus \(p\) is isolated mixed and \(uv\) is a legal mixed edge.
* Take \(B_0=-C_0\) and choose any ordinary reversal of \(R\) with these inputs. For the resulting off-product \(L\) at \(v\), take \(T=+1,\ A_0=-L\). Again \(p\) is isolated mixed and \(uv\) works. The ratios are opposite.

Consequently one of \(P_1,P_2\) can use either ratio while the other uses positive ratio. First choose a reversal for the latter, fixing its off-product at \(z\). Use the exterior with the class of \(y\) saturated, omitting the triples at \(h_1,h_2\). At the neighbor of the fixed part prescribe the opposite off-product by a single row if it is unmarked. Indeed its two contacts cannot belong to a common tight subgraph of the exterior, since adjoining this subgraph and the omitted triple to the fixed part would enlarge the original maximal tight part. A mark can give the product directly. At the other neighbor retain the resulting off-product, with any choice of a mark there. Now choose the remaining reversal to give its opposite at the corresponding \(z\). Either ratio works there. Complement each reversal to give the required inputs from \(a,b,c\), without changing either off-product. Both crossing edges are legal mixed edges. This completes the theorem.

## Finite checks

PositiveD.py checks the Heawood base, the replacement rules on the allowed mixed components, the seven-position equation, and the local paths in all cases. The incidence and cut arguments are in the text.
