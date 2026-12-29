# Three unresolved pairs for six-contact components

Use the one-sided maximum cut hypotheses of [Coordination.md](Coordination.md), with minimum degree two and six contacts in each bridgeless remainder component. Apply the reductions and the local lemma of [LocalSix.md](LocalSix.md). Keep at most one forbidden contact pair per component. Discard a pair on opposite ends of a single label as vacuous. A pair at one terminal is a unary clause and counts as two occurrences. The Boolean variable of a label chooses the pin end. A clause is violated when both its contacts are on chosen pin ends.

**Theorem.** Suppose every variable has at most three occurrences, and the minimum possible number of violated clauses is at most three. Then there exists a valid binary weighting. There is no restriction on the rank of the contact matrix. This proof uses **no ordinary-only labels** (\(B=\varnothing\)). The occurrence hypothesis is imposed on the formula itself, before any ordinary-only erasures.

## Choosing the pin ends

Minimize in the following order the number of violations, the number of violated unary clauses, the number of occurrences on pin ends, and the number of violated clauses with both endpoint variables of degree two. Degree always counts occurrences.

No unary clause is violated. Otherwise flipping its variable removes that violation and introduces at most one new violation, necessarily binary. No variable belongs to two violations, since flipping it would remove two and introduce at most one. Thus the violated clauses form a matching. At each endpoint of a violated clause there is exactly one occurrence on its pin end. Indeed, with two, flipping that variable introduces at most one binary violation and reduces the number of occurrences on pin ends. Its active end must have at least one occurrence, since otherwise flipping removes a violation at no cost. In particular each endpoint variable has degree two or three.

Each violated clause has a degree-three endpoint. Suppose instead that both endpoints have degree two. Start at one of them. Flipping this variable moves the violation to the unique clause at its active end. That clause is binary, and the opposite occurrence is on a pin end, since otherwise the number of violations would decrease. The first three minimized quantities are unchanged by this step. All properties just established therefore hold again, and the new violation cannot meet another violation. If its new endpoint has degree three, the fourth quantity has decreased, a contradiction. Otherwise continue through the degree-two endpoint, without going back over the previous clause.

A walk that never reaches degree three must close up into a component consisting only of degree-two variables and binary clauses. Indeed, the two incident clauses at a visited degree-two variable are the entering and leaving clauses, so a closed cycle has no incident clause to the outside. This includes a cycle formed by two parallel clauses. Such a component can be satisfied by assigning each clause to the next variable in cyclic order and setting that variable to satisfy the assigned clause. This contradicts minimality. Hence every violation has the asserted degree-three endpoint.

## The rank test

At label \(e\) with active contacts in components \(i,j\) offer the vectors \(P_e,\delta_i,\delta_j\) of [Coordination.md](Coordination.md). For each violated clause take the union of the two endpoint labels' offers as a single group. Other labels are singleton groups. A basis from distinct groups suffices, since at most one label of any violated pair can then be corrected. All unused labels retain their ordinary roles.

Suppose the independent representatives criterion fails. Delete \(f\) groups, \(g\) of them double groups, so that the orthogonal complement \(W\) of the remaining vectors has dimension \(d>f\). Let a maximum-weight vector of \(W\) have support \(S\) of size \(s\). Row reduction gives \(s\ge d\). Count as \(L\) the labels with all four contacts in \(S\), as \(D\) those with one at each end in \(S\), and as \(R\) those with the two contacts of just one end in \(S\).

As proved in Coordination.md, maximality gives \(\#D\ge\#R\) by switching \(S\). Each remaining label has its active contacts outside \(S\) and even total count in \(S\), hence is empty there or is of type \(R\). Adding \(2[D]-2[R]\) to a label's count in \(S\) gives at most four, with equality only for \(L,D\), and zero for remaining labels. Consequently
\[
                6(f+1)\le 6d\le 6s\le4(f+g).
\]
Since \(g\le f\) and \(g\le3\), equality is necessary throughout, with
\[
                       f=g=3,\qquad d=s=4.
\]
The six deleted labels are precisely the endpoints of all three violated clauses. Each is of type \(L\) or \(D\). Write \(l\) for the number of type \(L\). The remaining labels meeting \(S\) are exactly \(6-l\) labels of type \(R\), by equality in the switch count.

## Where a remaining label can meet the support

When maximum weight equals dimension, the nonzero coordinate forms on \(W\) are pairwise distinct. To verify this, take \(d\) pivot coordinates, using them as independent parameters. Setting them all to one already gives weight \(d\), so every other coordinate is an even-weight form in those parameters. Setting just one pivot back to zero leaves \(d-1\) ones among the pivots, hence turns on at most one other coordinate. Thus nonpivot nonzero forms have disjoint supports, and none equals a pivot form.

For every remaining label the two active coordinates vanish identically on \(W\). The two pin coordinates agree identically because its column \(P_e\) annihilates \(W\). If a remaining label meets \(S\), these coordinates are nonzero, so both pin positions are in the same actual component of \(S\). This argument uses no orthogonality claim about deleted labels.

For \(i\in S\), let \(r_i\) count such remaining labels having both pin positions in \(i\). In the switch of component \(i\) alone they are of type \(R\). Hence at least \(r_i\) labels meet \(i\) once at each terminal. These labels and the \(r_i\) labels already counted require at least \(4r_i\) of the six positions. Thus \(r_i\le1\), and
\[
                          6-l=\sum_{i\in S}r_i\le4.
\]
In particular \(l\ge2\).

## Counting the surviving clauses

Each of the \(l\) labels of type \(L\) needs a clause at its active end that would become violated if the variable were flipped. Otherwise the present violation could be removed. Such a clause lies in \(S\) and is either unary or paired with an occurrence on a pin end. The latter pin end cannot be an endpoint of any violation, since each such pin end has exactly one occurrence, already used in its violated clause. The \(l\) clauses obtained in this way are distinct, and each contains active occurrences from only its own type \(L\) label.

In addition, every violated clause incident to a type \(L\) label lies in \(S\). At least \(\lceil l/2\rceil\) such clauses are needed. There is at most one clause per component, so \(l+\lceil l/2\rceil\le4\). Hence \(l=2\), and \(r_i=1\) at each of the four components of \(S\).

At each such component the six positions consist of the two positions of one remaining label and four positions of deleted labels. At least one deleted label must meet this component once at each terminal by the singleton switch. No deleted terminal can meet it twice. Indeed, if its mate has no position there, this would give a second local \(R\), which the singleton switch cannot allow with just six positions. If its mate has a position there, the label uses three or four of the four available positions, leaving no room for the required local \(D\). This rules out unary clauses at active ends of type \(L\) labels. Each of the two clauses obtained by flipping those labels therefore contains exactly one active occurrence of a deleted label.

Every one of the three violated pairs has a degree-three endpoint. Such an endpoint has two active occurrences. If its label has type \(L\), both are in \(S\), so at least one is additional to the occurrence already counted for that label. If it has type \(D\), one is in \(S\), and it was not counted in either of the two clauses for type \(L\). Thus we need at least three further active occurrences of deleted labels in \(S\). Neither of the two clauses for type \(L\) can hold any of them. At least one other clause in \(S\) is itself violated, and so contains only pin occurrences. This leaves at most one clause, which can hold at most two further occurrences. The contradiction proves the theorem.

## A bound in terms of the number of clauses

**Corollary.** Under the same incidence and graph assumptions,
if every variable occurs at most three times, at most twelve
nonvacuous clauses suffice to guarantee a valid weighting.
The number of components with no clause is unrestricted.

Indeed, take the minimizing assignment above. Each violation uses
its own clause and requires a different further clause at each of
its endpoints that would become violated on flipping the variable.
These further clauses are all distinct. A binary one uses an
active occurrence and a pin occurrence, with the latter outside
the violation matching. A unary one concerns only one variable.
They are also distinct from the violated clauses. Hence twelve
clauses permit at most four violations.

Only the case of exactly four needs a further argument. All twelve
clauses are then accounted for. Choose a degree-three endpoint of
each violation. Its two active occurrences form a unary clause.
Otherwise its second active occurrence would require an additional
clause, since it cannot occur in a violation or be the pin
occurrence in someone else's further clause.

Make these four chosen labels ordinary only. The original choice
of pin ends now satisfies every surviving clause. In the notation
of condition (1) of [Coordination.md](Coordination.md), a chosen
label cannot have just one contact of each terminal in any set of
components, since its two active contacts are together in one
component. If it has all four contacts in the set, both its unary
clause and its violated clause lie there. These two clauses per
counted label are distinct across choices, so \(2b(S)\le |S|\).
The ordinary-only test in that note completes the proof. This
last case uses ordinary-only labels, unlike the preceding theorem.
