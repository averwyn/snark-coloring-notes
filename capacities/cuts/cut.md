# A cut criterion for mixed paths of order at most three

A labeling assigns bits to the edges of a finite simple cubic graph, with different incident sums at adjacent vertices. A vertex is mixed when it sees both bits. Write \(P_k\) if such a labeling exists with the mixed vertices inducing a union of paths on at most \(k\) vertices each. The results below require neither a snark assumption nor an upper bound on the order. They strengthen the conclusion of the earlier induced-matching cut construction on a restricted family of cuts.

## A one-sided cut

**Theorem 1.** In a connected simple cubic graph let \(A,B\) be the sides of a cut whose uncut edges are a nonempty matching \(M\) contained in \(B\). Put \(H=G-V(M)\). If \(H\) is bridgeless, connected and has at least two vertices, then \(P_2\) holds. In fact \(A\) is exactly the saturated set.

More generally it suffices that \(H\) have minimum degree at least two, that every component have at least nine edges to \(V(M)\), and that every shore of a bridge within a component have at least six edges to \(V(M)\).

**Proof.** Write \(b=|M|\). The two other edges at each endpoint of \(M\) lead to \(A\), at distinct contacts even across different edges and endpoints, by the minimum degree of \(H\). Assign one bit to each vertex of \(A\), to be used on all three incident edges. For an edge \(e\in M\) impose odd parity on the four contacts of its two ends. These rows are independent because their supports are disjoint. If the sum of the four bits is one, put one on \(e\). If it is three, put zero on \(e\). The two mixed sums are then 1 and 2.

For each \(v\in B\cap V(H)\) the remaining requirement is a nonconstant triple on its neighbors. We seek one pair per triple whose differences, together with all the parity rows, are linearly independent over \(\mathbb F_2\). Requiring each selected difference to be one then gives consistent equations.

Use the independent representative theorem in the quotient by the parity rows. For any subfamily \(I\) of the triples form the bipartite graph on \(A\cup I\) retaining all edges between them, including all isolated vertices of \(A\). In a component \(C\) write \(p_C=|C\cap A|\), \(s_C=|C\cap I|\), \(r_C=p_C-s_C\). Its boundary in \(G\) is \(3r_C\). It is positive by connectedness since the matching endpoints are absent. Write \(y_C\) for the number of exits to matching endpoints and \(h_C=3r_C-y_C\) for the other exits.

All pair differences from \(I\) together span the vectors of even sum on the \(A\) vertices of each component. This follows by connecting the three neighbors of each triple into a clique and using spanning trees. The rank before quotienting is \(\sum_C(p_C-1)\). Let \(D\) consist of linear combinations of parity rows whose sums vanish on each component. Identify \(D\) with its coefficient vectors indexed by \(M\). Choose \(d=\dim D\) coordinates whose coordinate functionals form a basis of \(D^*\). Mark the four contacts of each chosen edge. Loss of rank in the quotient is \(d\).

We show that the number of marks in \(C\) is at most \(4(r_C-1)\). If \(r_C\ge4\), then \(3r_C\le 4(r_C-1)\). For \(r_C=3\), nine marks would mean that all nine exits are marked. Their sum of coordinate functionals would vanish on \(D\), impossible for an odd multiset of basis elements. If \(r_C=1\) or 2 then \(h_C\ge2\). Indeed, \(h_C=0\) would make \(C\) a whole component of \(H\), and \(h_C=1\) would make it a shore of a bridge with \(y_C=2\) or 5. For the first statement of the theorem, a whole connected \(H\) has \(4b\ge12\) exits since \(4b\) is a positive multiple of three. For the general statement the two alternatives violate the given exit bounds. Thus for \(r_C=2\) there are at most four marks, and for \(r_C=1\) there is at most one contact. A lone contact cannot be marked because its coordinate would vanish on \(D\).

Summation gives \(d\le\sum_C(r_C-1)\), precisely the Hall inequality \(\sum_C(p_C-1)-d\ge |I|\). This proves the first assertion and its extension.

## Two-sided cuts

Write \(M_A,M_B\) for the uncut edges of a cut \(A,B\), with counts \(a,b\), and \(D=V(M_A\cup M_B)\). Assume their union is an induced matching and \(H=G-D\) is connected and bridgeless on at least two vertices. Put \(X=A\cap V(H)\). Each vertex of \(H\) has at most one neighbor outside \(H\). Call a vertex of \(B\) special if it lies in \(D\) or has a neighbor in \(D\cap A\). We also assume that each \(x\in X\) has at most one special neighbor. Thus the four contacts in \(X\) of a given \(B\)-edge defect and the eight second-neighbor slots in \(X\) of a given \(A\)-edge defect are all distinct across these groups.

**Theorem 2.** Under these assumptions let \(1\le a<b\). Either of the following extra conditions suffices for \(P_3\).

1. Every edge cut with cycles on both sides has size at least \(4a+6\).
2. We have \(a=1\), \(b\ge7\), and every edge cut with cycles on both sides has size at least four.

In particular these are sufficient conditions for the five-vertex bound.

### Local extension through an A-edge defect

Saturate \(X\), assigning one bit to each of its vertices. For each edge \(uv\in M_A\) consider its six-vertex block consisting of \(u,v\) and their four neighbors in \(H\). The latter have two neighbors in \(X\) each. At each end of \(uv\) we obtain a four-bit word in two pairs. Require odd parity on the entire eight-bit word. At each end select any pair of positions from its four-bit word, and require the bits to differ when the positions belong to the same pair and to agree when they belong to distinct pairs.

These three equations suffice. The one-end condition excludes the words \(00|11\) and \(11|00\). Thus at the odd end there is one split pair and one uniform pair with bit \(c\). The even end has either two split pairs or two uniform pairs of the same bit \(d\). The bit on the defect edge will be \(q\). Saturating an end with bit \(q\) requires that none of the uniform pairs on that end have bit \(q\). Making the end mixed gives a path of order three, with five exterior incidences including the link to its saturated mate. If its four-bit word has weight \(k\), the criterion is
\[
                   k+1-q\in\{1,4\}.
\]
Indeed, the majority bit at the center is opposite to that at the two leaves, and just one exterior incidence must be a minority incidence. Equivalently, append \(1-q\) to the word of the two leaves and require a unique exceptional bit up to complementation. The two internal edge bits are obtained by orienting toward that exception and giving each edge its head's majority bit.

At the odd end the mixed and saturated options both require \(q=1-c\). If the even end has two split pairs, saturate it. For two uniform pairs of common bit \(d\), saturate the even end if \(q=1-d\) and make it mixed if \(q=d\). In every case exactly one end is saturated. The two leaves on that end are isolated mixed vertices and the opposite end gives a three-vertex path. Every exterior leaf is mixed, so all comparisons against \(X\) hold.

### Reducing the choices to a rank estimate

The mandatory rows are the eight-position parity for each \(A\)-edge defect and the four-position parity for each \(B\)-edge defect. The latter defects are treated as in Theorem 1. These rows are independent by the slot hypothesis. For each ordinary \(B\) vertex (one that is not special) choose a pair difference on its three neighbors, to be set to one. For each endpoint of an \(A\)-edge defect choose a pair difference among its four slots, with right-hand side as in the preceding paragraph. As before it suffices to select independent representatives modulo the mandatory rows.

Form a bipartite auxiliary graph on \(X\) with two types of vertices on its other side. There is a degree-three vertex for each ordinary triple and a degree-four vertex for each \(A\)-defect endpoint, called a star. Edges join them to the corresponding variables. This amounts to contracting the two \(B\) neighbors in \(H\) of an \(A\)-defect endpoint into their common endpoint and deleting the actual defect edge. Keep the vertices on the variable side even when isolated.

For a subfamily \(I\) of triples and stars take the induced graph on \(X\cup I\). In a component let \(p,s,w\) count variables, triples and stars respectively, and \(r=p-s-w\). Let \(y,e,f\) be the numbers of sockets from its variables leading to \(B\)-edge defects, omitted stars, and omitted triples respectively. Counting incidences gives
\[
                 t=y+e+f=3r-w.
\]
Expand each selected star back to its three vertices. When the component does not include all of \(H\), we have \(e+f\ge2\) by bridgelessness of \(H\). Otherwise \(I\) contains all triples and stars, since omitted triples or the two leaves of an omitted star are absent from the expansion. In particular \(r\) is positive.

As in Theorem 1 the unquotiented rank is the sum of \(p-1\). Define \(D\) by the mandatory rows having even sum in each component and mark all positions of independent basis coordinates of \(D^*\). Count each marked \(B\)-defect socket with weight two and each marked \(A\)-defect slot with weight one. Each chosen coordinate has total weight eight. A component gets weight at most
\[
                       2y+e+4w.
\]
To prove the required Hall inequality it suffices to bound the weight by \(8(r-1)\) in each component. In terms of unmarked boundary counts, the sufficient condition is
\[
                        2y+5e+8f\ge 4w+24.                    \tag{1}
\]
When \(I\) is the whole family this follows since \(y=4b,w=2a,e=f=0\), and \(b-a\) is a positive multiple of three by subtraction of the side degree sums.


### Excluding failure by a small cyclic cut

If the component is a tree then \(p=2s+3w+1\), \(r=s+2w+1\). The slot hypothesis gives \(y+e\le p\), so the marked weight is at most \(2p+4w=4s+10w+2\). This is at most \(8(r-1)\) unless \(s=w=0\). In that case the single variable carries at most one mandatory incidence and it cannot be marked by its parity equation on \(D\).

Consider a component having a cycle. Expanding its stars preserves that cycle, and reintroducing the \(A\)-defect edges within the expansion cannot remove it. Let \(U\) be the expanded vertex set. Write \(z\) for the number of defect edges in \(M_A\) with just one endpoint in \(U\). Then
\[
            |\delta_G(U)|=t+z,\qquad z\le\min(w,2a-w).
\]
Suppose (1) fails. Since \(e+f\ge 2\), we have \(2t+6\le 2t+3e+6f<4w+24\). The congruence \(t+w=3r\) gives \(t\le 2w+6\). If \(w\le 2a-1\), it follows that \(t+z\le 4a+5\). For \(w=2a\), we have \(z=e=0,\ f\ge2\). Then \(2t+12<4w+24\) yields \(t\le 2w+3\), also sufficient.

The complement of \(U\) also contains a cycle. To see this, suppose otherwise and form the complementary auxiliary graph using all omitted stars, all omitted triples, and all variables outside the component. Write \(p',w',s'\) for their counts, and \(y'=4b-y\). This auxiliary graph would be a forest, being obtained from an induced subgraph of the complement by deleting defect edges and the \(B\)-defect endpoints and contracting the omitted stars' two leaf edges. Its variable vertices have degree at least two, since their only missing incidences go to \(B\)-defect endpoints. The triples and stars have total degrees \(3s'+4w'-e-f\). Summing degree minus two in this forest gives \(e+f\ge s'+2w'\), and counting edges from the variables gives
\[
            2y'\le2p'\le3s'+4w'-e-f\le 2(e+f).
\]
But failure of (1) would imply
\[
           2y'>8(b-a-3)+4w'+5e+8f,
\]
a contradiction. Hence such a failing component is excluded by cyclic cut size at least \(4a+6\). This proves the first case of Theorem 2.

### An improvement for one A-edge defect

Let \(a=1,b\ge7\) and assume cyclic cut size at least four. Take \(D_B\subseteq D\) consisting of the linear combinations with zero \(A\)-defect coefficient. Thus \(\dim D\le\dim D_B+1\). Choose basis coordinates for \(D_B^*\) among the \(B\)-defect coefficients. Denote by \(m\) the count of their marked positions in each component. As before \(m\le y\le 3r-w-2\) for a proper component. For \(r\ge2\) this gives
\[
                    4(r-1)-m\ge r+w-2\ge0.
\]
For \(r=1\) the bound \(m\le1\) improves to \(m=0\) by parity, since \(y\le1\). Also \(r=1\) forces the component to have \(w\le1\) and \(t+z\le3\). The complement has a cycle since it contains all \(2b\) defect endpoints on the \(B\) side and a nonempty induced forest of order \(n\) has boundary at least \(n+2\). Thus the component is acyclic, hence is a singleton variable by the tree count.

Summing shows \(\dim D_B\le\sum_C(r_C-1)\). Any violation of Hall requires equality in every component and \(\dim D=\dim D_B+1\). Thus, besides singleton variables, all components have \(r=2,w=0,e+f=2,y=m=4\). There are no selected stars. The four \(B\)-defect contacts per nonsingleton component must come from even multiplicities of each basis coordinate, so their coordinate sum vanishes identically even on \(D\). Every such component must therefore receive an even number of the eight slots from the single \(A\)-defect. No singleton can receive such a slot, by the slot hypothesis and the existence of a vector of \(D\) with \(A\)-defect coefficient one.

Consequently exactly four components receive two slots each. They use both available connections in \(H\) for those slots. These components and the four \(B\) neighbors of the \(A\)-defect form a nonempty union of components of \(H\). By connectedness this exhausts \(H\), giving just \(4\cdot4=16\) contacts of \(B\)-defects. That would imply \(b=4\), a contradiction. This proves the second case.

## Removing the slot hypothesis

**Theorem 3.** The first case of Theorem 2 holds without the hypothesis limiting the number of special neighbors at a variable. Specifically, take a cut in a connected simple cubic graph whose uncut edges form an induced matching with \(1\le a<b\) edges on its two sides. If deleting their endpoints gives a connected bridgeless graph on at least two vertices and each cut with cycles on both sides has size at least \(4a+6\), then the graph admits \(P_3\).

**Proof.** The minimum degree of \(H\) is two or more, so the four contact vertices in \(H\) of each defect are distinct across all defects. Thus \(n\ge 6(a+b)\ge12a+18\). The girth is at least \(4a+6\). Otherwise a shortest cycle of length \(g\le4a+5\) is chordless and its complement contains a cycle since \(n-g+2>g\), contradicting the cut hypothesis. In particular no two of the eight slots of a single \(A\)-defect can be the same variable, as their two links together with the path in its six-vertex block would give a cycle of length at most five. Distinct defects may still have a common variable. Each variable has at most one neighbor among the \(B\)-defect endpoints, by minimum degree in \(H\).

Use the same local equations, auxiliary graph and selection as in Theorem 2. We must now prove independence of the mandatory rows as well. Fix any \(I\) as there, including the empty family. Let \(D\) consist of all coefficient vectors of formal combinations of mandatory rows whose sums on the variables of each component vanish. Let \(J\) be the set of active coordinates, meaning those that take the value one on some member of \(D\). Charge **all** slots of the active defects, two units per \(B\)-defect contact and one per \(A\)-defect slot. The total charge is \(8|J|\).

Each component has allowance \(8(r-1)\). For components containing a cycle, the proof of (1) in the first case of Theorem 2 uses only the minimum degree of \(H\) and the cut hypothesis. In particular the inequality \(y'\le p'\) there still holds. The charge is at most the allowance. When the component is a tree, the equations \(p=2s+3w+1,\ r=s+2w+1\) imply \(t=3s+5w+3\). The charge is bounded by
\[
                  2y+e+4w\le p+t+4w=5s+12w+4.
\]
The excess over the allowance is at most \(4-3s-4w\). Only two kinds of components can have positive excess.

* A singleton variable has excess at most four, since at most one contact leads to a \(B\)-defect.
* A component consisting of a triple and its three variables has excess at most one. To have positive excess, it must reach equality in the bound. Thus \(y=3,e=3,f=0\) and every external slot of its variables is active. Each variable has one \(B\)-defect contact and one \(A\)-defect slot.

For each component \(C\) of positive excess \(\epsilon_C\), form the row \(l_C\) giving the sum of its active slots modulo two, **without** the charge weights. An active defect cannot occur twice among these slots. Indeed, two occurrences at a singleton would give a cycle of length at most five. Occurrences at two variables of a triple add at most two to this length. Thus the row records every active occurrence. In particular at a singleton the number of active slots is at least two, since a single active coordinate would vanish on all of \(D\). At a deficient triple every variable has two active slots.

We claim that the matrix \(L\) of these rows on \(J\) has
\[
                         8\,\operatorname{rank} L
                              \ \ge\ \sum_C\epsilon_C.                 \tag{2}
\]
It suffices that every nonempty subfamily of the rows have a column present in those rows with total incident excess at most eight. One can pivot on such a column, remove all rows containing it, and repeat. The chosen pivot rows are independent, since later rows omit each earlier pivot column.

Suppose a subfamily has no such column. Every column occurring in it is present in at least three rows, since individual excesses are at most four. Make an incidence graph with those columns (defects) on one side. On the other side put all individual variables in the selected deficient components, including all three variables for each triple component. Join each active slot to its defect. There are no parallel edges. Each defect has degree at least three and each variable has degree at least two. A variable has at most one \(B\)-defect neighbor. There are at most \(a\) vertices of type \(A\) on the defect side. If no \(B\)-defect occurs, temporarily designate one \(A\)-defect as type \(B\). This preserves the properties just listed.

Set \(k=\lfloor(4a+5)/8\rfloor\), which is \(\lceil a/2\rceil\). There is a cycle in the incidence graph with at most \(k\) type \(A\) vertices. Here are details. A step from a type \(A\) vertex starts via an unused outgoing variable (different from the variable just used on arrival). It reaches the next type \(A\) vertex directly through this variable or via a type \(B\) vertex and another variable. For each outgoing variable at least one such step exists, and going through type \(B\) permits two different continuations. At a nonroot type \(A\) vertex always use at least two distinct outgoing variables. The following trees are grown as nonbacktracking walks. A repetition on one walk or arrival at the same type \(A\) vertex on two different walks would yield a cycle in their union. The count of type \(A\) vertices on that cycle is bounded by the number on their two walks, counting shared vertices once.

* If \(k=2j\), root the tree at a type \(A\) vertex having a type \(B\) vertex at distance two. Such a vertex exists because each variable at a type \(B\) vertex has a second neighbor of type \(A\). Use three outgoing variables at the root, with two continuations on the branch via type \(B\). Extend to \(j\) steps from the root. A collision would give a cycle with at most \(2j\) type \(A\) vertices. In the absence of such a cycle there are at least \(1+4(2^j-1)>a\) distinct type \(A\) vertices, since \(a\le4j\) and \(j\ge1\).
* If \(k=2j+1\), start from a type \(B\) vertex and use three distinct variables to reach three type \(A\) vertices. Extend for \(j\) further steps. A collision gives a cycle with at most \(2j+1\) type \(A\) vertices, since the root is of type \(B\) and the colliding vertex is counted just once. Otherwise there are at least \(3(2^{j+1}-1)>a\) such vertices, since \(a\le4j+2\).

On the resulting cycle there are at most as many type \(B\) defects as type \(A\) defects, because consecutive type \(B\) defects cannot share a variable. Lift the cycle to \(G\) by using the unique path in each defect block between its indicated sockets. An \(A\)-defect costs at most five edges including its two socket edges, and a \(B\)-defect costs at most three. Blocks are disjoint since \(H\) has minimum degree at least two and the matching is induced. The lifted cycle is simple and has length at most \(8k\le4a+5\). In the case of one temporarily redesignated defect the bound is \(5(k+1)\le4a+5\) for \(a\ge2\). For \(a=1\) a nonempty incidence graph with only one defect and variables of degree at least two is impossible. This contradicts the girth. The pivot claim and (2) follow.

Since \(L\) annihilates \(D\) on its support, \(\dim D\le |J|-\operatorname{rank}L\). Totaling the charges gives
\[
               8|J|\le8\sum_C(r_C-1)+\sum_C\epsilon_C.
\]
Together these inequalities give \(\dim D\le\sum_C(r_C-1)\). For \(I=\varnothing\) the right side is zero, proving mandatory independence. For general \(I\) this is exactly the representative rank inequality. The three-vertex bound follows from the local construction in Theorem 2.
