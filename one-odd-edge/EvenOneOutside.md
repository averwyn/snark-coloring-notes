# A nonsingleton even tail with exactly one mark

**Theorem.** In a bipartite even tail \(L\) having exactly one mark, if \(p\ne u\) then \(p\) can be mixed and \(u\) saturated. Hence \(X\) is the entire state set.

Take \(p,u\in A\). The difference between total unfilled positions on the two sides is divisible by three. Since the terminal positions belong to \(A\), the mark also belongs to \(A\). For marked \(p\) the single-edge construction of *When the even tail can take either terminal status* works. Otherwise \(p\) has two cubic neighbors \(v,w\). Use variables \(A\setminus\{p\}\) and ordinary triples at all \(B\setminus\{v,w\}\). A successful one-row test for odd weight on the four positions at \(v,w\) other than \(p\) makes \(v,p,w\) a mixed path and finishes the proof.

On failure there are disjoint tight subgraphs \(T_1,T_2\) containing two of these positions apiece. Take each maximal. This is possible because intersecting tight pieces have tight union and no tight piece can accommodate four positions. When \(u\) lies inside one of them, the proof in *The even tail with one mark and the terminal inside a tight piece* applies. Assume \(u\) lies outside both.

Each \(T_i\) has a third slot at a vertex \(z_i\), either the mark or an edge \(z_i h_i\) with \(h_i\in B\) in the exterior
\[
                   E=L-(T_1\cup T_2\cup\{p,v,w\}).
\]
At least one such edge exists. All exterior vertices of \(A\), including \(u\), remain saturated below.

## Exterior assignments

With both pieces in the original orientation their ordinary assignments extend independently to the exterior. Represent each incoming spin by a separate variable of degree one. When there are two such variables their relative parity can be prescribed, since a tight subgraph containing both would require four spare positions. Complementation fixes the absolute values. A single incoming spin can also be met by complementation.

We sometimes reverse \(T_1\) and need the mixed edge \(z_1h_1\), with the other two contacts at \(z_1\) fixed and \(T_2\) in its original orientation with fixed phase. If \(h_1=h_2\), choose the third bit at that vertex by complementing the ordinary exterior solution, omitting the triple at \(h_1\). This gives the required odd parity. If \(h_1\ne h_2\), or there is no second crossing, use ordinary triples except at \(h_1\), retaining an artificial variable for the contact from \(T_2\) if present. The parity at the two exterior neighbors of \(h_1\) can be prescribed. Otherwise a tight exterior subgraph contains both neighbors. It cannot contain the artificial variable since its two extra spare slots would bring the total to at least four. Adding the subgraph with the original triple \(h_1\) to \(T_1\) would strictly enlarge \(T_1\) at unchanged difference one. Complementing matches the bit from \(T_2\) when present. This proves the observation for either ordering of the pieces.

## Layouts of the four contacts

If the designated pairs can have different products in their original assignments, their list is odd. If both products can be positive, complement to make the list constant. Either case permits the path \(v,p,w\). Assume both designated pairs always have negative product in the separate original systems. In particular each pair consists of two different vertices.

If both contacts of \(T_1\) go to \(v\), both of \(T_2\) go to \(w\). Neither third position can be a mark, since then the corresponding piece and neighbor of \(p\) would be attached by a bridge separating neither terminal. Reverse \(T_1\) and saturate \(v\), solving ordinary reversed triples except at \(z_1\). The only new mixed edge there is \(z_1h_1\), completed by the exterior observation. The edge \(pw\) is mixed, and the free bit at \(p\) supplies its last parity correction.

Hence each piece meets both \(v\) and \(w\). Use spins \(\pm1\). The three-contact identity gives in the reversed piece constant off-pairs of the same spin at its two designated contacts. Indeed the original product is negative, so the reversed expected product of the first two boundary spins is \(+1/3\). Conditional on all other positions the two spins vary independently. To give positive expectation, some choice must force both to the same spin. Also any two boundary spins can be prescribed in reverse, since their product has expectation of absolute value at most \(1/3\) and complementation fixes the phase.

**One third position does not repeat a designated vertex.** Suppose this holds in \(T_1\). Write \(d,d'\) for its contacts at \(v,w\). Reverse \(T_1\) with constant off-pairs of spin \(D\) at \(d,d'\). Keep the other piece in its original orientation with spins \(S,-S\) at \(v,w\). Use the unmarked path \(d,v,p,w,d'\) with successive edge spins \(-D,-S,S,-D\) and free spin \(D\) at \(p\). The majority spins alternate between \(D,-D\). The position at \(z_1\) is off this path. If marked it is completed as an isolated mixed vertex. Otherwise discard its temporary incoming spin and use the mixed edge \(z_1h_1\) by the exterior observation.

**Both third positions repeat, at opposite neighbors.** Let \(d,d'\) be the contacts of \(T_1\) at \(v,w\), respectively, and \(\alpha,\alpha'\) those of \(T_2\). Name them so that \(z_1=d'\), \(z_2=\alpha\). Keep \(T_1\) in its original orientation with \(d=D,\ d'=-D\), then change \(d\) alone to mixed. Both its internal neighbors are triple vertices. At least one of their pairs away from \(d\) is constant, since otherwise flipping \(d\) alone would preserve the triples and contradict its forced relation to \(d'\). Every constant pair has spin \(-D\). Thus the three-vertex path with center \(d\) works when the saturated vertex \(v\) takes spin \(V=-D\) for two constant pairs and \(V=D\) for one.

Reverse \(T_2\). We use the path \(p,w,\alpha'\), with center contact \(-D\). If \(V=-D\), take constant off-pairs \(-V,-V\) at each of \(\alpha,\alpha'\), and the free spin \(-V\) at \(p\). If \(V=D\), prescribe incoming spins \(V,-V\) at \(\alpha,\alpha'\), then discard the second incoming spin. The off-pair at \(\alpha'\) is constant \(V\) or nonconstant. Use the free spin \(-V\) at \(p\) in the first case and \(V\) in the second. In every case the path-end list has odd weight with majority \(D\). The spin from \(v\) is admissible at \(\alpha\). If \(\alpha\) is marked, this is an isolated mixed mark. Otherwise replace the temporary third input there by the mixed edge \(\alpha h_2\), using the exterior observation. The bit at \(d'\) is unchanged and fits the other attachment or the mark.

**Both third positions repeat, at the same neighbor.** Suppose they are both at \(v\). Each \(z_i\) has just one internal neighbor \(g_i\), a triple vertex. In the original assignment the pair at \(g_i\) away from \(z_i\) must be constant. Otherwise flipping just \(z_i\) would preserve all triples while destroying its forced relation to the contact at \(w\). Its constant spin can be chosen by the independent phase of the piece.

Keep the original orientations except that both \(z_i\) become mixed. Saturate \(v\) at spin \(V\). The mixed edge \(pw\) can always be completed with the free bit of \(p\) after all phases are chosen. If \(z_i\) is marked then \(g_i z_i\) is a mixed edge with just one mark. Each outgoing edge \(z_i h_i\) gives the prospective path \(g_i,z_i,h_i\) with center contact \(V\).

When there is one exterior endpoint or two distinct exterior endpoints, omit their triples. If there are two, prescribe a nonconstant pair at one of them by the same one-row maximality argument as in the exterior observation, now with no artificial variable. There is thus at most one constant exterior pair. Set \(V\) to its spin if one exists, and arbitrarily otherwise. For a constant pair put the same constant pair at \(g_i\). For a nonconstant pair put a constant pair of spin \(-V\) at \(g_i\). All paths work by the three-vertex rule.

When \(h_1=h_2=h\), omit the triple at \(h\) and let \(V\) be the spin of its remaining neighbor. Take the two off-pairs at \(g_i\) constant at \(-V\). The unmarked mixed path \(g_1,z_1,h,z_2,g_2\) has edge spins \(V,-V,-V,V\), in this order. Its majority spins alternate between \(-V,V\). This completes the proof.

## An unmarked odd tail

**Corollary.** Every nonempty unmarked odd tail has an assignment making both boundary vertices mixed. Thus \(Y\) includes at least one saturated state.

Append one new vertex \(u'\) to \(u\) by a single edge and give \(u'\) a mark and a new free position. The new tail is even, its boundaries \(p,u'\) are distinct and it has exactly one mark. Every bridge still separates its boundaries. Apply the theorem. A saturated \(u'\) forces \(u\) mixed. Delete \(u'\), retaining the state of the position at \(u\). Complement to give its free bit zero as needed.

For two tails of different parities this settles every case in which the odd tail is nonempty. Indeed, the only remaining orientation witness in the central piece has two saturated terminals. The even tail accepts both of them in \(Y\) one at a time, and the odd tail accepts at least one by this corollary or the independent-terminal lemma. Global complementation finishes the construction.
