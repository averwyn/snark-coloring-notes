# A single correction for a disconnected remainder

## Theorem

Let \(G\) be a finite connected simple cubic graph. Suppose that \(Y\) is independent and that the edges in \(G[A]\), where \(A=V(G)\setminus Y\), form a nonempty matching \(M\). Delete its endpoints \(D\) and let \(H=G-D\), with components \(H_1,\ldots,H_k\). Assume that \(H\) has minimum degree at least two. The vertices of \(D\) are the terminals. A contact is a vertex of \(H\) incident with an edge from a terminal. Contacts are in \(Y\), have degree two in \(H\), and each meets just one terminal. Each terminal has two contacts.

For \(e\in M\) let \(Q_e\) be the four contacts of its two ends. Define the binary matrix
\[
                 P_{ie}= |V(H_i)\cap Q_e|\pmod2 .
\]
Its columns have even sum. Call a terminal **usable** if deleting its two contacts from \(H\) leaves a nonempty connected remainder in each of the original components.

**Theorem.** If \(P\) has rank \(k-1\) and at least \(k\) terminals are usable, then \(G\) has a binary edge weighting in which adjacent sums differ. In particular, the rank condition suffices if every component of \(H\) is bridgeless.

The cut may be arbitrary. The order, number and contact counts of the components are unrestricted. The theorem also allows bridges when the usability test holds. For example, the rank condition holds whenever the graph on the components whose edges correspond to columns of weight two is connected. More generally it means that no nonempty proper union of components meets every \(Q_e\) evenly. Indeed, the left kernel always contains the all-ones vector, and any further nonzero vector other than this one specifies exactly such a union.

## Parity assignment

Write \(X=A-D\). In \(H\) prescribe even sums on \(X\) and odd sums on \(Y\). At an ordinary matching edge give the edge bit zero, both attachments of one terminal zero and both attachments of the other one. The terminal sums are zero and two. Reversing their roles adds column \(P_e\) to the vector of incoming bit sums, reduced modulo two on each component. The required vector is
\[
                           t_i=|Y\cap V(H_i)|\pmod2 .
\]
Let \(B\) be a column basis. It spans the even-weight vectors of length \(k\). If \(t\) has even weight, ordinary choices alone attain it.

Suppose \(t\) has odd weight. We will change just one matching edge \(uv\). Choose a usable terminal \(v\) on it. Put bit one on \(uv\) and on both attachments of \(v\), then give one attachment of \(u\) bit one and the other zero. This makes the contribution of this edge odd. The terminal sums are two at \(u\) and three at \(v\). We distinguish two cases.

* If an edge outside \(B\) has a usable terminal, use it for the change. Either order at \(u\) works. The remaining difference from \(t\) has even weight, so ordinary reversals on \(B\) suffice.
* Otherwise all usable terminals lie on the \(k-1\) basis edges. At least one basis edge \(e\) has both ends usable. Let \(L\) be the span of the other basis columns. For an end \(w\) of \(e\) let \(a_w\) be the sum of the two component unit vectors at its contacts, counting multiplicity. Since \(a_u+a_v=P_e\notin L\) and \(L\) has codimension one in the even-weight space, precisely one of \(a_u,a_v\) lies outside \(L\). Name its terminal \(u\). Use \(v\) as the terminal of sum three. Interchanging the two bits at \(u\) adds \(a_u\) to the contribution. Thus the remaining basis reversals together with this interchange still span the entire even-weight space. This attains \(t\).

For the changed edge, set the two internal edges at each of the two contacts of \(v\) to zero. These contacts have sum one. Erase them temporarily, retaining their prescribed bits at neighboring vertices. Each original component retains its total parity congruence, because each erased vertex has realized its target parity. Usability guarantees connectedness. With no change the original components themselves have the congruence.

In each connected remainder set all non-tree edges to zero, and work from the leaves of a spanning tree towards its root, choosing the edge to the parent to meet the parity requirement. The total congruence gives the equation at the root. Every internal edge of \(H\) has ends of opposite parity. Every terminal of even sum meets odd sums, and the only terminal of sum three meets contacts of sum one. The two sums on each matching edge differ. This proves the first assertion.

## The contact count in a bridgeless component

Let \(C\) be a bridgeless component. It has a positive number \(q\) of contacts by connectedness of \(G\). Comparing the degree sums on its two sides gives
\[
                     3|X\cap C|=3|Y\cap C|-q .
\]
Thus \(q\ge3\). No one contact disconnects \(C\), by its degree two and bridgelessness. Call two contacts a separating pair if deleting both disconnects \(C\). The deletion then leaves exactly two connected components, called shores, each joined to each of the two contacts once. This follows by restoring either deleted contact and using connectedness. The two contacts are nonadjacent.

If there is any separating pair, take a shore \(U\) minimal by inclusion among the shores of **all** separating pairs. Let \(x,y\) be its boundary contacts. The complement of \(U\) in \(C\) is connected. No contact \(a\in U\) belongs to a separating pair. Indeed, if its partner \(z\) is also in \(U\), a component after deleting them lies strictly inside \(U\), contradicting minimality. Suppose \(z\notin U\). If \(U-a\) were connected, each component of \((C-U)-z\) would still attach to \(U-a\). It attaches to \(U\) because \(C-z\) is connected, and the attachment ends in \(U\) lie in \(X\), so deleting \(a\in Y\) loses none. This contradicts separation. Hence \(U-a\) is disconnected. As \(C-a\) is connected, its two portions must each contain one of the two attachment ends of \(U\). Delete \(x,a\) in \(C\). The portion formerly attached to \(x\) is now a shore strictly inside \(U\), another contradiction.

Both outgoing edges of \(U\) have their inner ends in \(X\). If \(q_U\) counts the contacts inside \(U\), then
\[
              3|X\cap U|-2=3|Y\cap U|-q_U .
\]
In particular \(q_U\equiv2\pmod3\), so \(U\) contains at least two contacts that belong to no separating pair. If there was no separating pair all \(q\ge3\) contacts have this property. A terminal containing such a contact is usable, since deleting one contact in each of two different components is also harmless. Counting at least two of these contacts per component and at most two per terminal gives at least \(k\) usable terminals. This proves the second assertion.

## What remains when the rank drops

If \(\operatorname{rank}P<k-1\), ordinary reversals need not span all even discrepancies. A single changed edge need not restore all missing directions. The argument above gives a sufficient test and does not assert that the test is necessary. The even-incidence result in [SixContacts.md](SixContacts.md) treats one class in which the whole matrix vanishes.

## Allowing uncut edges on both sides and crossings among their ends

Here is a version of the algebraic argument that does not require a common side for the uncut edges. The contact-count argument above is used only in the one-sided theorem.

**Extension.** Let \(p\colon V(G)\to\{0,1\}\) be a cut of a finite connected simple cubic graph. Assume that the nonempty set \(M\) of uncut edges and the set \(E\) of crossing edges among their endpoints \(D\) are both matchings. Let \(H=G-D\) be nonempty of minimum degree at least two, with \(k\) components. A label is a component of \(G[D]\). A terminal is an end of a path label. Such a vertex has two contacts in \(H\), and usability has the same meaning as above. Other vertices of \(D\) have one contact. Form \(P\) using the counts of **all** contacts of each label in each component, modulo two. Suppose \(P\) has rank \(k-1\) and fix a column basis \(B\). A valid weighting exists under any of these conditions.

1. The number of vertices of side one in \(G\) is even.
2. Some path label outside \(B\) has a usable terminal.
3. A label in \(B\) consisting of just one matching edge has two usable terminals.

In particular it suffices that at least \(k\) usable terminals are on labels consisting of a single edge. This follows by the same counting argument as before.

**Proof.** The labels are paths and even cycles with alternating edge types. In each label independently choose a bit \(h\) alternating along its edges. At \(w\in D\) give the uncut edge bit \(p(w)\) and the other two incidences bit \(p(w)+h(w)\) modulo two. These prescriptions agree on \(E\), since both summands alternate there. At an uncut edge the two sums differ by two. Every vertex in \(D\) has sum of parity \(p(w)\). Each label has even order and an even number of contacts. Reversing its alternating bits changes the incoming parity vector by its column of \(P\). The total initial discrepancy of the parity requirements \(p\) on \(H\) is the number of vertices of side one in the whole graph modulo two, by summing the parities on \(D\). An even discrepancy is settled using the basis.

For an odd discrepancy and condition 2, let \(v\) be the usable terminal and \(u\) its mate on the uncut edge. Orient \(h\) so that \(h(v)=1\). If \(p(v)=0\), the two attachments at \(v\) are both one and both nonmatching incidences at \(u\) are zero. Flip \(uv\) to one and flip one attachment of \(u\) in \(H\) to one. Such an attachment exists because \(E\) is a matching. The new sums are three at \(v\) and two at \(u\). If \(p(v)=1\), complement the local bit pattern, obtaining sums zero and one. All crossing edges within \(D\) retain their bits and their endpoint parities, as \(v\) is a terminal. One boundary bit has changed, so the basis supplies the remaining even discrepancy.

Under condition 3 use the two vectors \(a_u,a_v\) for this label exactly as in the first proof. The complement of the local assignment has the same change vectors. The basis with this column removed, together with the interchange at the nonsaturated end, therefore supplies all even changes.

The two contacts of the saturated terminal \(v\) must have internal bits \(p(v)\) on both edges at each of them. They obtain sum one when \(p(v)=0\), and sum two otherwise. Their parities and comparisons are correct. The terminal is usable, so the spanning-tree completion above applies with prescribed parities \(p\) on the remaining vertices. This proves the extension.

## Several corrections without a rank assumption

This last criterion uses the cut and labels of the extension, including the minimum degree assumption on \(H\). It also applies when \(P\) vanishes.

Let \(Z\) be an independent set of contacts such that \(H_i-Z\) is nonempty and connected for every \(i\). Form a bipartite graph on the \(k\) components and the labels. Join \(H_i\) to label \(L\) if \(L\) has a terminal \(v\) with both contacts in \(Z\) whose mate \(u\) has a contact \(z\) in \(H_i\). A matching covering the components suffices for a valid weighting.

Indeed orient each matched label so that \(h(v)=1\) for its witnessing terminal. All labels are distinct, so these orientations are compatible. Orient all other labels arbitrarily. For each component with a parity discrepancy, use the local change at its chosen \(v\), flipping the attachment at \(uz\). Only the discrepancy at this one component changes. The prescribed contacts at the chosen terminals are distinct and independent, and their prescribed bits are compatible. Removing any subset of \(Z\) leaves each component connected, since every retained vertex of \(Z\) has neighbors in \(H-Z\). Spanning-tree completion therefore works as before.

To see a simple numerical condition, call a contact \(z\) eligible if it can play the role of \(z\) just described. Each label accounts for at most four eligible contacts. A single matching edge has four contacts, a longer path has at most two contacts at the mates of its two terminals, and a cycle has none eligible. Thus four eligible contacts per component imply Hall's condition by counting. In particular, for an induced matching of uncut edges on either or both sides, it suffices that all contacts are independent, each component has at least four of them and deleting all contacts leaves each component nonempty and connected. Neither maximality nor a rank condition is used here.
