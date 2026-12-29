# Intersecting the two subgraphs of difference two

Use the hypotheses of TightPairs.md. The graph \(H=G-r\) is connected, bridgeless and bipartite. The vertices \(x\in A,y\in B\) are the two neighbors of \(r\) and
\[
 N_H(x)=\{p,q\},\quad N_H(y)=\{v,w\},\quad
 N_H(p)=\{x,a,b\},\quad N_H(q)=\{x,a',c\},
 \quad N_H(v)=\{y,d',d\},\quad N_H(w)=\{y,e',e\}.
\]
Assume the six contacts \(a,b,a',c,v,w\) are distinct, and likewise \(d',d,e',e,p,q\), with no double as in TwoDoubles.md. Let \(C\) be tight on the \(A\)-variable side at \(a,a'\), with third contact at \(s\), and let \(C'\) be tight on the \(B\)-variable side at \(d',e'\), with third contact at \(s'\). Their distinguished contact pairs in each case have opposite spins in every forward assignment of the respective tight piece. Assume \(b,c,v,w\) lie outside \(C\), and \(d,e,p,q\) outside \(C'\). Count contact positions with multiplicity. We use spins \(\pm1\).

In the original \(A\)-variable system remove \(C\) and the possible ordinary triple at its third contact \(h\), and in the reversed system remove \(C'\) and its corresponding possible ordinary triple. Any assignment of a reduced system extends by complementing its omitted tight piece to meet the third contact. This step requires that the omitted ordinary triple has just one contact toward the omitted tight piece, as holds by the single spare position. The two other removed vertices \(p,q\) were already excluded from the original triples.

With \(r\) assumed unsaturable we have the implications
\[
 b=c\ \Longrightarrow\ v=w=-b,\qquad
 d=e\ \Longrightarrow\ p=q=-d                                      \tag{1}
\]
in the corresponding reduced systems, by the three-vertex path rule. Indeed \(b=c\) gives odd weight with majority \(b\) on the list at \(p,q\) since \(a'=-a\). The saturated bit \(-b\) at \(r\) would make \(y\) mixed unless \(v=w=-b\).

Choose \(K\) inclusion-minimal of difference two in the reduced forward system containing \(b,c,v,w\). Choose \(K'\) similarly in the reversed system containing \(d,e,p,q\). To justify existence, note that neither \(b,c\) nor \(d,e\) can belong to a common tight piece in its reduced system by TwoDoubles.md. Failure of the two independent rows requiring \(b=c=v\) implies an incidence subgraph of difference two containing these three variables. Indeed a violating family with only tight components puts two of them in one tight component by the incidence lemma of Bipartite.md. Add the singleton third variable. If the sum of component excesses \(k_i-1\) is one, each row has even support in every component, so the three variables must lie in the unique component of difference two. No higher excess permits failure. Apply this also to the equations \(b=c=w\). The intersection contains \(b,c\), hence has difference at least two. Therefore the union has difference at most two and equality holds. The same proof applies in the reverse orientation. The closure argument below also applies when \(K,K'\) have been obtained directly in the unreduced incidence systems but are disjoint from \(C,C'\), respectively.

The following extension observation is needed when using (1) inside a minimal subgraph. Each \(K\) has six spare positions, four specified and two others. No assignment of \(K\) alone is assumed to extend automatically. The exterior completions below justify each use, alternatively one may work with (1) for the subgraph itself if available.

## Crossing counts

A component of the intersection of a forward and a reversed incidence subgraph is all cubic. Crossing counts at the two sides of such an intersection are equal modulo three. In \(C\cap K'\) let \(i_0\) count the contacts \(a,a'\) inside \(K'\), and \(j_0\) indicate whether \(s\in K'\). The number of \(A\)-out edges is \(i_0+j_0\), and the number of \(B\)-out edges is at most \(i_0\), since \(2-i_0\) of the two spare positions of \(K'\) are already used toward \(C\) outside \(K'\). In this count the prescribed contacts of \(K'\) cannot give a crossing because \(x,v,w\notin C\). Thus either

* both counts equal \(i_0\), \(j_0=0\), and both spare positions of \(K'\) are used toward \(C\), or
* the counts are three and zero. In this case \(C\subseteq K'\) by connectedness, and the third position of \(C\) goes to a variable \(h\in K'\setminus C\).

The same alternatives hold with the two orientations exchanged. The notation **inclusion** below means the second alternative.

Exactly one inclusion is impossible. Suppose for example \(C\subseteq K'\) and \(C'\not\subseteq K\). In the union of all four pieces and \(x,y\), all \(A\) positions are accounted for, and the only possible unused \(B\) positions are the third position of \(C'\) and the two extra positions of \(K'\). Count marks as well as outgoing edges. As \(x,y\) have opposite sides the counts agree modulo three. The mark hypothesis and connectedness force all three to be unused. Consequently \(b,c\) occur inside \(K'\), and \(d,e\) inside \(K\). The intersection \(Z=K\cap K'\) has only four crossing edges, two toward \(p,q\) and two toward \(v,w\). Thus \(Z\cup\{p,q\}\) is a smaller reversed incidence subgraph of difference two containing \(p,q,d,e\), a contradiction to minimality.

## Double inclusion

Now \(C\subseteq K'\), \(C'\subseteq K\). In the union of \(K,K'\) and \(x,y\), at most two positions on each side are unused. The two counts are equal and positive as before. If both are two, the same minimality argument with \(Z\cup\{p,q\}\) applies. Hence each is one. One extra slot per side has been consumed inside the union. An edge between \(K\setminus K'\) and \(K'\setminus K\) consuming both extra slots also gives the same minimality contradiction. In the remaining case put
\[
 i=|\{d,e\}\setminus K|,\qquad j=|\{b,c\}\setminus K'|.
\]
Both are zero or one. The \(A\)-out count of \(Z\) is \(2-j\) toward \(p,q\), plus \(1-i\) extra. The \(B\)-out count is \(2-i\) toward \(v,w\), plus \(1-j\) extra. Thus both equal \(3-i-j\).

Let \(F=K\setminus(Z\cup C'\cup\{v,w\})\), and let \(F'=K'\setminus(Z\cup C\cup\{p,q\})\). Then \(F\) is \(A\)-tight. All its \(B\) vertices have their neighbors inside, by the crossing counts and the definitions of \(d,e,d',e'\). Its difference is \(2-0+1-2=1\). Its three spare positions go to \(C'\) at \(s'\), to the exterior or a free mark, and either to \(Z\) if \(j=0\) or to the one of \(p,q\) whose residual contact lies outside \(Z\) if \(j=1\). The symmetric description holds for \(F'\), replacing \(j\) by \(i\).

**Exterior completion.** The unused positions of \(F,F'\) are either both marks or both edges to the remaining graph, by bridgelessness. In the latter case the remaining graph contains a mark. For either ordinary saturation orientation it permits any desired relation of the two attachment bits. If the mixed exterior endpoint is marked its free bit absorbs the requirement, so the outgoing contact is unconstrained by that edge and the two bits are arbitrary. Otherwise represent the incoming position by a degree-one saturated leaf. Failure of a single prescribed parity would put this leaf (two spare positions) and the outgoing contact (one spare position) in a tight piece. All positions would then be used, making the exterior component closed and unmarked after accounting for the two attachments. The exterior is connected, as otherwise one attachment would be a bridge. Hence this is impossible. Complementing fixes the absolute bit as well.

For a tight three-contact piece used in its reversed orientation, model its three contacts as distinct degree-one variables. Any two of them can be prescribed, since no tight subset contains two such leaves. In particular \(F\) or \(F'\) used in reverse can accommodate two prescribed incoming bits by choosing the exterior position appropriately. This justifies extending all subsequent partial ordinary assignments.

**Prescribing three spins.** A triple \(\sigma=(\sigma_1,\sigma_2,\sigma_3)\) fails in the reversed piece exactly when every forward boundary triple lies in \(\{\sigma,-\sigma\}\). For the proof add one vertex on the triple side, joining the three positions with edge signs \(\sigma_i\), so the spins at the two ends of edge \(i\) differ by the factor \(\sigma_i\). Parallel incidences cause no problem in this counting calculation. In the forward orientation the new vertex is nonconstant and accepts precisely the triples outside \(\{\sigma,-\sigma\}\). In reverse it is constant, imposing one of \(\sigma,-\sigma\), which are equivalent by global complementation. The counting expansion of ThreeContacts.md with no boundary positions has identical value in both orientations. Each selected signed edge contributes the same sign on both sides, and the number of selected pairs is equal on the two sides. Positivity is equivalent to existence. This proves the assertion. In particular a reversed \(C\) accepts equal incoming values on the first two contacts for any third spin because its forward first two contacts are opposite.

## The case \(i=j=1\)

Permute labels so that \(Z\) has one contact \(b\) toward \(p\) and one \(d\) toward \(v\). The other contacts \(c,e\) are at \(F,F'\), respectively. In the forward ordinary system, \(Z\) with a leaf \(v\) attached to the \(d\)-end forces \(v=-b\). Indeed choose \(c=b\) in \(F\) and \(w=v\). The reversed \(C'\) accepts equal inputs at \(v,w\), and the exterior completes as described above. Implication (1) fixes \(v=-b\). Dually \(Z\) with a leaf \(p\) in the reverse ordinary system forces \(p=-d\). In particular all off-contacts of \(b\) within \(Z\) must then be \(d\), since a nonconstant pair would let the leaf change freely.

In \(C'\) the third bit must be \(s'=\theta d'\) in all its ordinary \(B\)-saturated assignments, for some fixed \(\theta\in\{1,-1\}\). Otherwise the reversed \(C'\) accepts every triple, and we can set \(c=b\), \(v=-b,\ w=b\), violating (1). Moreover, in the ordinary \(A\)-saturated \(F\), the contact to \(C'\) must always have spin \(-\theta c\), since this is exactly the third incoming bit which forbids \(v=-c,\ w=c\) at the reversed \(C'\). Again use \(b=c\) and complete the exterior. The contact toward \(C'\) and the contact at \(c\) in \(F\) are allowed to be at the same vertex.

In the reverse orientation of \(F\), the expectation of the product of those two boundary spins is therefore \(\theta/3\) by ThreeContacts.md. Conditioning only on the boundary slot at \(c\) after all other bits are fixed, it is free if the other pair at \(c\) is nonconstant, and forced otherwise. Hence some assignment forces this boundary spin with product \(\theta\) with the bit toward \(C'\). Complement to make the other pair at \(c\) both \(L\), and the bit to \(C'\) equal to \(-\theta L\), for either desired \(L\).

Use ThreeContacts.md on \(C\) to obtain both off-pairs at \(a,a'\) constant \(L\). Choose the \(B\)-saturated \(F'\) to give its prescribed spin toward \(C\), and set \(d=L\) in the reversed \(Z\), so the pair at \(b\) is also constant \(L\). The reversed \(F\) just obtained makes \(d'=-L,e'=L\) in \(C'\). The exterior completes independently. Set \(x=L,\ y=-L\). Then \(v,w\) are isolated mixed, and the two paths \(a,p,b\) and \(a',q,c\) have constant off-path lists \(L\). This gives simultaneous saturation.

## The case \(i=1,j=0\) and its reverse

Both \(b,c\) lie in \(Z\), with the single contact \(d\) toward \(v\), and one more contact from \(Z\) to \(F\). Use \(Z\) with \(B\) saturated and leaves \(p,q\), and choose \(e=d\) in \(F'\). The contact to \(C\) from \(F'\) can be fixed at a constant sign times \(d\) by taking one assignment and its complement. Every such assignment on \(Z\) extends except possibly at \(C\), since the reversed \(F\) can accommodate its two incoming bits. If \(p=q\) they must equal \(-d\) by (1). If \(p\ne q\), one of the two possible opposite orientations must be forbidden at \(C\), with the fixed contact sign. At most one opposite orientation can be forbidden. Consequently one of the leaves \(p,q\) always equals \(-d\), say \(p\).

The one-row rank lemma puts \(p,d\) in a tight subgraph. Their positions account for all three spare slots, two at the leaf \(p\) and one at \(d\). Thus removing the leaf gives a balanced isolated part of \(Z\) between \(b\) and \(d\). Absorb the rest of \(Z\) into \(F\). The rest is balanced, with contacts toward \(q\) and \(F\), so the enlarged \(F\) is tight with the same interface as for \(i=j=1\). Apply that case. Exchanging orientations proves the case \(i=0,j=1\).

## The six positions when \(i=j=0\)

Use the names \(P,Q,L\) for the three boundary spins on the \(A\) side of \(Z\). The first two are the actual spins on \(bp,cq\) and the third is a signed spin on the edge to \(F'\), at a vertex \(u\) of \(Z\). Similarly \(D,E,J\) are on the \(B\) side, the first two on \(dv,ew\), the third a signed spin on the edge to \(F\), at a vertex \(z\) in \(Z\). Thus \(P,Q\) are the spins at \(b,c\) when \(A\) is saturated and are external leaf spins when \(B\) is saturated. The analogous statement holds for \(D,E\). The spin \(J\) is named z in K.py. The incidences, and not necessarily their vertices, are distinct. In particular we allow \(u=b\) or \(u=c\), and \(z=d\) or \(z=e\).

Choose an ordinary \(B\)-saturated assignment on \(F'\), with its complement. It determines the bit toward \(C\) as a fixed sign times the actual bit on the edge to \(u\). Choose the sign defining \(L\) such that when \(C\) is reversed and the triples at \(a,a'\) omitted, both remaining pairs there can be made constant \(L\). This is possible by ThreeContacts.md followed by complementation. The two contact spins \(P,Q\) extending through \(C\) in its ordinary reversed orientation may be equal with either value. Among opposite orientations at most one is forbidden for fixed \(L\). Interchange the labels of \(p,q\) and their associated contacts as needed so this possible forbidden orientation is \(P=L,Q=-L\). Apply the same convention on the other side, choosing \(J\) to be the common off-contact spin obtainable in \(C'\) and labeling \(v,w\) so the possible forbidden orientation there is \(D=J,E=-J\).

These conventions give necessary conditions on the ordinary boundary signatures by (1). In the forward orientation, \(A\) saturated in \(Z\), we have
\[
  P=Q\quad\Longrightarrow\quad
  (D=E=-P)\ \text{or}\ (D=-E,\ J=D).                       \tag{2}
\]
The ordinary reverse orientation has the same condition with the two triples exchanged. For example, to justify (2), choose the specified \(F\) orientation or its complement to give the physical spin corresponding to \(J\), and extend through \(C'\) if possible. The third spin from \(Z\) toward \(F'\) is arbitrarily prescribed, but in this orientation \(F'\) is reversed. It may take that input and any required input from \(C\) together by the two-leaf argument. The exterior then completes. The only exceptional event in (2) is therefore precisely the forbidden triple at \(C'\).

There are further exclusions if simultaneous saturation has not already been obtained. Fix the internal forward spins and the physical third position corresponding to \(J\). Leave only the free bits \(D,E\) to vary, independently. This works also when \(z=d\) or \(z=e\), since the third position has already been fixed. The two remaining triples occur at distinct vertices \(d,e\). Record each free bit as zero if unconstrained, otherwise by the sign it is forced to have. These two values cannot both be zero. Nor can they both equal \(-J\).

Indeed use the ordinary \(A\)-saturation of \(Z\) except that \(d,e\) are now endpoints of mixed paths. At both contacts of \(C'\) the other two positions are constant \(J\) by our normalization. When both recorded entries are zero, the pairs at \(d,e\) are both nonconstant. Choosing \(y=-J\) makes both three-vertex paths feasible by odd weight. When both entries equal \(-J\), the two pairs are both constant \(J\), so use \(y=J\). In both cases the paths are formed by \(d,v,d'\) and \(e,w,e'\). The two other vertices \(p,q\) are made isolated mixed. If \(P=Q\), use \(x=-P\), and if \(P\ne Q\) choose the phase of \(C\) with \(a=-P,a'=-Q\). The freedom to orient \(C\) follows from the two-leaf extension at \(F'\) together with the exterior completion. Thus no condition that \(P=Q\) is required for this construction. Interchanging orientations gives the other exclusions. No exclusion of two constant opposite off-pairs is made.

### A finite identity

Let \(\mathcal S\) consist of the possible six-tuples \((a,b)\) under these elementary restrictions, where \(a=(P,Q,L)\) has entries in \(\{\pm1\}\) and \(b=(D,E,J)\) has the recorded leaf values. By complementation use \(P=1\). For every substitution of signs for zeros, require (2) and both of the exclusions just proved. The direct enumeration in K.py also permits a zero in the third position provided both signs separately pass the tests. This enlargement does not require any assumption that a free third position is independent of the first two.

For each even mask \(m\in\{0,1\}^6\) let \(M_m(a,b)\) be the product of the selected coordinates with zero allowed. If \(\mu,\nu\) are the probability distributions on \(\mathcal S\) of the ordinary and reversed systems, respectively, with the saturated side always recorded first, then
\[
 \sum_{a,b}\mu(a,b)(-1/3)^{(|m_{1:3}|-|m_{4:6}|)/2} M_m(a,b)
 -\sum_{a,b}\nu(a,b) M_m(b,a)=0.                          \tag{3}
\]
The proof is the expansion in ThreeContacts.md. For a surviving term the number of selected pairs at the \(A\) vertices minus the number at \(B\) is half the difference in the selected boundary counts. The signed third coordinates introduce the same factors on both sides. The zero mask shows the two normalizations agree. Given the internal spins and the third external position, the first two external bits are uniform and independent on their respective allowed sets, so using zero in the recorded moments gives precisely the averages required. All masks are even, permitting simultaneous complementation.

In lexicographic order of the 32 even masks, multiply (3) by the following integers and sum.

~~~text
  0   0   11  -11   -4    8    5   -1
 -4   8    5   -1    0    0   11  -11
 -4   8    5   -1   30  -10    1   19
-30  10  -23    3   12  -24  -15    3
~~~

All coefficients of the resulting combination are nonpositive. For \(P=Q\), the only forward columns which can have coefficient zero satisfy
\[
      (L,D,E,J)=(-P,-P,-P,-P)\quad\text{or}\quad(-P,0,-P,P).
\]
All eight other such columns have coefficients at most \(-48\). K.py verifies these bounds with exact rational arithmetic on 50 columns per orientation. The sum is zero, hence
\[
 \text{forward }P=Q\ \Longrightarrow\ L=E=-P,\qquad
 \text{reverse }D=E\ \Longrightarrow\ J=Q=-D.             \tag{4}
\]
For the second statement exchange the two orientations and repeat the same identity. The restrictions used in defining \(\mathcal S\) are the same after exchanging them.

### Consequence of the identity

Take \(Z\) with forward orientation and its three additional degree-one variables at the \(B\) ends, carrying \(D,E,J\) with the prescribed sign convention. In this incidence system neither \(b,c\) nor any tight subgraph containing both can have been newly created by the leaves. In fact their two reserved positions together with the two spare positions of any leaf would exceed three. Thus a tight subgraph containing both would be one of the original system, excluded by TwoDoubles.md.

By (4), the two equations \(P=Q,\ L=P\) cannot hold together, and neither can \(P=Q,\ E=P\). The same two-row argument used for obtaining \(K\) gives a subgraph \(U_1\) of difference two containing \(b,c,u\) and the leaf at \(E\). If \(u=b\) or \(u=c\), only the row pair at \(E\) is needed. Otherwise one takes the union of the two resulting subgraphs, whose intersection contains \(b,c\) and has difference at least two. The three positions at \(b,c,u\) and the two unused positions of the \(E\)-leaf require five slots. Neither other leaf can occur. The \(E\)-leaf cannot be an isolated component since that would force a tight component containing \(b,c\). Thus \(U_1\) includes the triple at \(e\).

Remove from \(Z\) the vertices of \(U_1\) other than the artificial leaf. The remainder \(Y\) is \(B\)-tight, with contacts at \(d,z\) and one edge toward the removed part. Indeed its \(A\)-vertices have all neighbors inside, the only \(B\)-side positions lost by \(U_1\) were the artificial ones, and its difference in the \(B\) orientation is \(2-1=1\). Concretely the remaining \(B\) contacts are the two positions toward \(v,F\) and one crossing because the sixth slot of \(U_1\) goes to an omitted triple. The dual argument yields an \(A\)-tight piece \(X\) of \(Z\), with contacts at \(b,u\) and one edge to its complement. All these statements permit two named positions to occur at one vertex.

Only the existence of \(X\) will be needed. Its contacts are at \(b,u\) and toward \(Z\setminus X\), and it avoids \(c,d,e,z\). The assertion about \(c\) follows because the opposite artificial leaf adjoining \(c\) belongs to the subgraph deleted in the reversed argument. In particular \(u\ne c\).

## Closing the six-position case

Choose the six-position decomposition extremally **before** the calculation above. Keep \(C,C'\), their contacts and \(x,y,p,q,v,w\) fixed. Among decompositions into \(Z,F,F'\) and exterior with precisely the stated six-position interfaces, \(F,F'\) tight, all marks on the two unused positions or in the exterior and the same ordinary incidences, minimize \(|F'|\), and then maximize \(|F|\) with \(Z,F'\) fixed. The crossing counts were needed only for obtaining an initial decomposition. The argument from (2) onward uses only these interfaces, the original exclusion of doubles, the three-contact conclusions for \(C,C'\), the mark hypothesis and (1) in the original reduced systems. In particular it still applies after this extremal choice. The interchanges of names used to normalize signs do not affect it.

Let \(\ell\) be the \(B\)-vertex in \(F'\) incident with \(u\). Let \(t\in F\) and \(t'\in F'\) have the remaining exterior positions. We first record two consequences of the choice.

1. Reverse \(F'\) so its \(A\) vertices are saturated. Represent the incoming positions from \(C\) and the exterior by degree-one variables, including a free input bit if the last position is a mark. Impose ordinary triples at its \(B\) vertices except \(\ell\). Any parity on the two other contacts at \(\ell\), excluding \(u\), can be prescribed. Indeed rank failure would give an \(A\)-tight piece \(W\) containing both contacts. It cannot contain an artificial leaf since that would require at least four spare positions. Its third contact therefore stays in \(F'\), at a \(B\) vertex different from \(\ell\). Move \(W\) and \(\ell\) from \(F'\) to \(Z\). This adds equally many vertices from each side to \(Z\), and the third contact of \(W\) gives the new edge between \(Z\) and the remaining \(F'\). That remainder is still \(B\)-tight, since all its \(A\) triples remain intact and its other two positions still go to \(C\) and the exterior. This contradicts minimality.
2. If there is a nonempty exterior denote the two crossing edges by \(tn,t'm\), \(n\in B,m\in A\). Use \(A\) saturated in the exterior, with ordinary triples at all cubic \(B\) vertices except \(n\). If \(n\) is cubic, any parity at its two remaining contacts is possible. Otherwise there would be an exterior tight \(A\)-piece containing them. It cannot contain \(m\), for its third slot would then meet \(t'\) and the piece with \(n\) would exhaust the unmarked exterior, impossible. Nor can its last slot be free, since only a single edge to \(t\) would then connect the piece with \(n\) to the rest of \(H\). Absorbing the piece and \(n\) enlarges \(F\) at unchanged difference one, contradicting maximality. If \(n\) is marked its mixed edge can instead be completed by the one-mark rule. In either case the spin at \(m\) may be chosen freely by complementation.

Now use \(B\) saturated in \(Z\). The equality \(D=E\) is attainable by the one-row test. A tight piece containing \(d,e\) could include no artificial leaf, so would give a forbidden double with \(C'\). Fix such a solution, writing its common spin as \(D\). Keeping the part outside \(X\) unchanged, choose the \(P\)-leaf value \(D\) by the two-leaf argument in \(X\), fixing its third contact toward \(Z\setminus X\). In this application \(X\) is reversed relative to its \(A\)-tight definition. This changes neither \(D\) nor \(E\). The stronger zero-coefficient statement applied in the reversed orientation says
\[
  (J,P,Q,L)=(-D,-D,-D,-D)\quad\text{or}\quad(-D,0,-D,D)
\]
where zero denotes a freely assignable leaf. Hence the second alternative holds. The pair of off-contacts at \(b\) is nonconstant, and the pair at \(c\) is \(D,D\).

We will use \(x=a\), \(y=-D\), keeping \(C\) in its original \(A\)-saturated orientation with \(a'=-a\). Keep \(C'\) in its \(B\)-saturated orientation with free phase. Use \(B\) saturated in \(F\), imposing ordinary triples at its \(A\) vertices except \(t\). The incoming bits from \(C'\) and \(Z\) are modeled by two degree-one leaves. The ordinary system is solvable, and complementing matches the fixed spin from \(Z\), after which \(C'\) is oriented to match its leaf. If one of those positions is at \(t\), assign its bit separately. The vertex \(t\) is either an isolated mixed mark or on the mixed edge \(tn\), which can be completed by item 2 using its two now fixed off-edge bits. This leaves the exterior bit at \(m\) arbitrary. In the mark case the third position of \(F'\) is simply a freely selectable input. The vertices \(v,w\) are isolated mixed.

**If \(u\ne b\)**, retain the chosen assignment inside \(Z\) but drop the external bits at \(b,c,u\). The first two off-pairs are unchanged because \(u\ne b,c\). Reverse \(F'\) as in item 1. Use the available parity at \(\ell\) to make the mixed edge \(u\ell\) have odd off-edge parity. The bit toward \(C\) determines the phase of \(C\), and the other incoming position can be met using item 2 or the free mark. The edge \(pb\) has off-pairs \(a,a\) and a nonconstant pair. The edge \(qc\) has off-pairs \(a,-a\) and \(D,D\). Both are therefore feasible mixed edges. The only possible other mixed edge is \(tn\). A mark at \(\ell\) causes no difficulty since a pair has three units of slack.

**If \(u=b\)**, denote by \(\beta\) the internal neighbor of \(b\) other than the two external incidences at \(p,\ell\). Its spin is \(D\). Indeed keep the outside of \(X\) fixed and instead prescribe the \(L\)-leaf to have normalized value \(-D\) in \(X\). The strong column statement then forces both other positions at \(b\) to be \(D\), so normalized \(L=-D\) has physical value \(D\). In the first assignment \(L=D\) therefore had physical value \(-D\), while the pair at \(b\) was nonconstant. This proves the assertion about \(\beta\) in the first assignment as well.

Keep the internal assignment in \(Z\), dropping its external bits at \(b,c\). Set \(a=-D\), choosing the corresponding spin at \(s\) in \(C\). Reverse \(F'\) as in item 1. Prescribe **odd** parity on the pair at \(\ell\). In this case it is also necessary to meet the absolute bit at the artificial leaf from \(C\). Complementing the entire reversed system of \(F'\) does this while preserving the parity. Its other incoming bit is free by item 2. This works even when the incoming contact from \(C\) is at \(\ell\) itself, when \(t'=\ell\), or when all three positions are incident with one vertex. The mixed path \(p,b,\ell\) now has center contact \(\beta=D\), with a repeated pair \(-D,-D\) at \(p\) and a nonconstant pair at \(\ell\). Thus the three-vertex rule applies. Its possible marked endpoint has two units of slack. The mixed edge \(qc\) works as before.

Every construction in this section saturates \(x,y\) together. Thus the exit can be restored as an isolated mixed vertex with capacity four. This finishes the six-position case under the stated hypotheses.


