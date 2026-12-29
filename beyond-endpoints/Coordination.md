# Coordinating six-contact components by independent representatives

## Scope

Let \(G\) be a finite connected simple cubic graph with a maximum cut whose uncut edges form a nonempty matching \(M\) in one side. Delete the endpoints of these edges to obtain \(H\). Suppose each component of \(H\) is bridgeless, has minimum degree two and has exactly six contacts. The two contacts of each terminal lie in \(Y\), the side without uncut edges. All contacts are distinct. We call the four contacts belonging to one matching edge a label. Let \(k\) be the number of components.

Apply the contact-free reductions and choose at most one forbidden pair in each component by [the local lemma](LocalSix.md). Both component parity and size in the local lemma refer to the reduced component. The contacts and their memberships in components are unchanged. All uses of maximality below refer to switches on the original graph.

At each label choose an end to be the potential saturated terminal, called its pin end. Its other end is the active end. Each forbidden pair forbids choosing the pin ends that contain both of its contacts. This gives a Boolean formula with one variable per label. If the two contacts belong to different ends of the same label the restriction is vacuous and is discarded. If both belong to the same terminal, the restriction is unary. An occurrence below means an individual contact, so that a unary clause counts twice. A variable has at most two occurrences of each sign.

**Theorem.** A valid binary weighting exists under any of the following sufficient conditions.

1. The Boolean formula is satisfiable.
2. Repeatedly mark any variable having four occurrences in the current formula as ordinary only, then erase its incident clauses. The remaining formula can be made satisfiable by marking at most one more variable having three remaining occurrences as ordinary only and erasing its incident clauses.
3. More generally, there exists a set of ordinary-only labels \(B\) whose deletion with their incident clauses leaves a satisfiable formula, and for every set \(S\) of components,
   \[
                 2\,b(S)\le |S|+1.                              \tag{1}
   \]
   Here \(b(S)\) counts labels of \(B\) having either all four contacts in \(S\), or exactly one contact of each terminal in \(S\).

In particular, the parity matrix can have arbitrary rank. These tests do not settle the general unsatisfiable case.

## Linear choices

For a label \(e\), let \(P_e\) be the vector in \(\mathbb F_2^k\) counting its four contacts by component, modulo two. Let \(\delta_i\) be the unit vector for component \(i\). Fix a satisfying orientation of the labels outside \(B\). Offer the following set of vectors at each label.
\[
 \mathcal V_e=
 \begin{cases}
 \{P_e\},&e\in B,\\
 \{P_e,\delta_i,\delta_j\},&e\notin B,\quad
      i,j\text{ the components of the active contacts}.
 \end{cases}
\]
Repetitions are harmless. A basis of \(k\) vectors chosen from distinct labels suffices.

Indeed start with every matching edge zero, both pin-end attachments one and both active-end attachments zero. Give labels in \(B\) an arbitrary orientation for this initial assignment. If a basis vector \(P_e\) is used, the corresponding operation is to reverse the ordinary roles. This adds \(P_e\) to the incoming parity vector. To add \(\delta_i\), set the matching edge and the chosen active attachment in \(i\) to one. The pin end then has sum three and the active end sum two. The states are exactly those of the local lemma. Every label is operated on at most once. All marked contacts belong to the pin ends chosen outside \(B\), so no forbidden pair is marked together.

Solve in the chosen basis for the difference from the desired vector whose coordinates are \(|Y\cap H_i|\) modulo two after reduction. Perform exactly the operations with coefficient one. The local lemma and substitution finish the weighting.

## The rank condition

For any finite family of vector sets in a space of dimension \(k\), a basis chosen from distinct sets exists if deleting any \(f\) sets leaves rank at least \(k-f\). Here is a proof. If the family has \(m\) sets, the criterion with all sets deleted gives \(m\ge k\). Extend the ambient space by \(m-k\) independent extra directions and include those same directions in every set. Every nonempty subfamily now has rank at least its size. Under this latter condition an independent choice from every set exists. Induct on the number of sets. If a nonempty proper subfamily is tight, choose representatives there and take the quotient by their span. Adjoining the tight subfamily verifies the criterion for every remaining subfamily in the quotient. If no such tight subfamily exists, choose any nonzero element of one set and quotient by it. Each remaining nonempty subfamily had at least one spare dimension. The one-set case is immediate. In the extended space at most \(m-k\) representatives are extra directions, leaving a basis of original vectors.

For a set \(S\) of components classify each label according to its four positions, split into terminal pairs.

* Type \(L\) has all four positions in \(S\).
* Type \(D\) has one in \(S\) at each terminal.
* Type \(R\) has both at one terminal in \(S\) and both at the other outside.
* The other possibilities have zero, one or three positions in \(S\).

By maximality, the total number of \(R\) labels is at most the total number of \(D\) labels. Switch the components of \(S\), switching a terminal when both its contacts lie in \(S\) and leaving it when both are outside. When a terminal has just one switched contact, the terminal loses one crossing attachment whichever way it is assigned. In this case choose the terminal switches to gain the matching edge. The net gains are one for \(R\), minus one for \(D\), and zero otherwise.

Now delete \(f\) vector sets. Let \(W\) be the orthogonal complement of the span of those remaining. Put \(d=\dim W\). Choose a vector in \(W\) with support \(S\) of size \(s\ge d\). Such a vector exists by row reduction, setting all pivot coordinates to one.

For a remaining label outside \(B\), both active positions are outside \(S\) and the total count in \(S\) is even. It is therefore empty on \(S\) or of type \(R\). A remaining label in \(B\) still has even count in \(S\).

Give each label the numerical contribution
\[
    \#\{\text{positions in } S\}+2[ D ]-2[ R ] .
\]
The sum of contributions is at least \(6s\) by maximality. Each contribution is at most four. Those of the remaining labels outside \(B\) are zero. The only remaining labels in \(B\) making a positive contribution have type \(L\) or \(D\). Therefore
\[
                         6s\le4f+4b(S).                          \tag{2}
\]
Under (1) this gives \(4s\le4f+2\), hence \(d\le s\le f\). This is the rank condition. It proves case 3 and in particular case 1.

## Paying for ordinary-only labels

When marking a variable ordinary only, reserve for it all clauses incident to it that remain at that step. Distinct marked variables reserve disjoint sets of clauses. A variable with four remaining occurrences contributes at least two distinct reserved clauses in \(S\) if it has type \(L\) or \(D\). For \(L\) this follows because a clause has at most two occurrences. For \(D\) the two occurrences in \(S\) lie at opposite terminals, and a clause involving both would have been vacuous. Each component has at most one clause. This proves \(2b(S)\le s\) if only variables of remaining degree four are marked.

A variable with three remaining occurrences still reserves at least two distinct clauses in \(S\) for type \(L\). For type \(D\) it reserves at least one. Hence one additional such variable preserves (1). This proves case 2.

One can continue erasing variables of remaining degree three until the formula is satisfiable. Indeed, once all degrees are at most two the clauses can be assigned distinct variables by the independent representatives condition for sets of symbols, or directly by counting. Every collection of \(t\) clauses has \(2t\) occurrences and each variable occurs at most twice, so the union contains at least \(t\) variables. Apply the preceding vector representative proof to their distinct coordinate vectors. Set each assigned variable to satisfy its assigned clause.

With multiple degree-three erasures the same proof works provided no support \(S\) has more than one ordinary-only \(D\) label with just one reserved occurrence in \(S\). This is a sufficient test. In particular it holds when at most one of the degree-three erasures has its two occurrences of the more frequent sign in different components. For a degree-three erasure with the two more frequent occurrences in a single component, neither of them can occur in a type \(D\) pattern, since they belong to one terminal.

## A second test with disjoint conflicts

After the four-occurrence erasures, take an assignment minimizing the number of violated clauses, then the number of violated unary clauses and finally the number of occurrences on chosen pin ends. Every unary clause is satisfied. Otherwise switching its variable can introduce at most one new violation, which must be binary. No variable occurs in two violated binary clauses, since switching it then introduces at most one violation. Thus the violated clauses are a matching on labels. Moreover each endpoint of such a violation has exactly one remaining occurrence on its pin end. If it had two, switching to the other end would introduce at most one binary violation and strictly decrease the last tie-breaker.

For each violated clause group its two labels together, replacing their two vector sets by their union. Retain the other vector sets separately. A basis from distinct groups suffices, because at most one label of a violated pair can be changed. An unused label retains its ordinary orientation.

For this grouped criterion alone let \(B\) denote only the four-occurrence erasures. If \(f\) groups are deleted, \(g\) of which are double groups, the counting argument gives
\[
                  6s\le4f+4g+4b(S).
\]
If \(h\) components of \(S\) carry clauses that survived the erasures, then \(2b(S)\le s-h\), so \(4s\le 4f+4g-2h\). In particular when \(B\) is empty and there is at most one double group, \(6s\le4(f+1)\) ensures \(s\le f\) whenever \(f\ge1\). The case \(f=0\) is immediate.

## Unresolved point

There is a further necessary condition for failure of either rank test. Take a deletion family minimal by inclusion among the failures, with \(f>0\) sets or groups deleted. Write \(W\) for the resulting orthogonal space and \(d=\dim W>f\). For each deleted set or group, the restrictions of its vectors as linear forms on \(W\) must have rank at least \(d-f+1\), hence at least two. Indeed restoring it must reduce the orthogonal dimension to at most \(f-1\). A deleted group whose vectors offer only one direction on \(W\) is therefore impossible in a minimal failure.

Neither estimate excludes a deficient family of vector sets in general. In (2) several erased degree-three labels may each have exactly one reserved contact in \(S\) and a second, unreserved contact of the opposite terminal there. The grouped estimate also leaves a gap when many deleted groups are double groups. These are limitations of the sufficient conditions above. They do not produce a graph without a valid weighting.
