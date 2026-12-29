# Crossing edges among the terminals

This note extends Connected.md. All of its notation for bridges, the two trees $B,T$, islands and supplies is retained.

Let $G$ be a finite connected simple triangle-free cubic graph, with side bits $p$ such that the uncut edges $M$ and the crossing edges on $D=V(M)$ are both matchings. Assume $H=G-D$ is nonempty and connected of minimum degree at least two. These hypotheses allow crossings on $D$.

Use one label per component of $G[D]$. A label is ordinary if it is just an edge of $M$ and special otherwise. Each degree-two contact in $H$ has a unique terminal neighbor. If that terminal has two neighbors in $H$, pair them as before. Otherwise call its contact single. In particular a crossing gives exactly two single contacts. All occurrences of a label have one common role variable, including its single contacts.

**Theorem A.** The conclusion of Connected.md still holds in each of the following cases.

1. $H$ is bridgeless and there are fewer than four single contacts.
2. $H$ has a bridge, $T$ has one vertex and some leaf block of $B$ has fewer than two single contacts.
3. $T$ has an edge and at most one leaf island contains a single contact or a contact of a special label paired outside its island.

**Theorem B.** If there is exactly one crossing in $G[D]$, the conclusion of Connected.md holds.

## Preliminary facts

Each component of $G[D]$ is an alternating path or an alternating cycle. In a cycle the side bits force an even number of crossings, and hence also an even number of uncut edges. Put the common side bit on each uncut edge. At each terminal the two other bits are identical, called its role. Across crossings the roles agree and across uncut edges they differ. This gives two choices per label. All sums on $D$ are its side bits plus twice its roles. Each path with $h$ uncut edges has $2h+2$ contacts and each cycle with $h$ uncut edges has $2h$, so the row of the whole remainder is zero.

Even total target parity still permits completion immediately. In odd total parity the terminal test of Connected.md applies unchanged to **every paired terminal** $U$. If its mate $V$ is incident with a crossing, set the two nonmatching bits at $V$ different, one on its contact and the other on that crossing. Propagate the ordinary roles from this crossing down the rest of the path. Reversing the two bits at $V$ toggles every surviving contact of the path label. Thus the coefficient rows for $H-\{x,y\}$ remain exactly $r(C)$, and restrictions 1 to 3 of Connected.md all hold under failure.

In an end block count an external contact as either a single or a paired contact with partner outside the block. A paired external contact is regular and has a cut partner with an outgoing zero bridge. The proof of the end-block claim in Connected.md is unchanged: a shore avoiding the bridge endpoint has at least two external contacts in this convention. The small end-block fillings also apply when choosing either one input or two inputs of different labels. Consequently each true leaf of $B$ has at least two external contacts.

One refinement will be useful. If a true leaf has exactly two external contacts and one has an ordinary label $f$ different from the other's label, the same argument as in Connected.md works. With an internal pair, the zero-row shore avoiding the bridge contains both externals and therefore an additional occurrence of $f$. Deleting the resulting full internal pair of $f$ gives the contradiction from the unique remaining $f$ there. With no internal pair, the two free inputs of different labels give the three-position filling.

If $H$ is bridgeless and there are fewer than four singles, an internal pair would require at least two singles on each of its two shores. If there is no pair and $M\ne\varnothing$, all labels would be cycles and give at least four singles. The cubic bipartite case is already covered. If $H$ has a bridge but no zero bridge, no paired external contact is possible. This proves parts 1 and 2 of Theorem A.

## Marking a leaf island

Fix a leaf $I$ of a nontrivial $T$ not supplied twice by one other island. We give details of a useful variant of the marked-node argument in Connected.md.

For each true leaf $L$ of $B$ in $I$, consider all its external contacts. Ordinarily an external contact $x$ of label $f$ has a partner $y$ in an island $J\ne I$ and the other two occurrences $x',y'$ form a pair in $I,J$ respectively. This follows for an ordinary label from even counts in every island. A paired external contact whose partner is still in $I$ is discarded instead. Its partner occupies the unique zero bridge endpoint in $I$.

In the ordinary situation $J$ supplies $I$ via $y$. The vertex $x'$ must be a cut contact since otherwise $y'$ would supply $I$ a second time from $J$. Its bridge away from $J$ is nonzero. Thus $y'$ is also a cut contact, whose outer bridge is nonzero or again $J$ supplies twice. Their outer rows agree, with support confined to labels occurring both in $I,J$. The other row at $x'$ differs by $e_f$. Discard $x$ if that row is zero, and otherwise mark $x'$ for $x$. This possible discard also uses the unique zero bridge endpoint in $I$, as $x'$ paired to the outside, exclusive of its previous use.

The same marking argument works if the following properties hold.

* Each true leaf in $I$ has at least three external contacts.
* Apart from at most one discard in all of $I$, each external contact $x$ of label $f$ can be given a distinct marked cut contact $x'$ of the same label in $I$ with both incident bridges nonzero. These are the only two occurrences of $f$ in $I$.
* Each mark is assigned an island $J\ne I$, different for different marks. Both incident rows at the mark are supported on labels common to $I,J$. For every ordinary marked label $f$, its two occurrences outside $I$ are in the assigned $J$.

Indeed the path from $L$ to its mark uses only edges with coordinate $f$ nonzero. If $f$ is ordinary it cannot pass another mark since no other assigned island contains $f$. When there is only one special label and it is marked, the path to the special mark could in principle pass an ordinary mark. To rule this out we will require, when marking the special label, that no other assigned island contain it. This extra requirement is checked below. Once the paths avoid all other marks, subdivide any edge joining two marked nodes before suppressing the marks, so each mark gives a distinct distinguished edge. Contracting all other edges gives the same leaf-count contradiction as in Connected.md.

In the situation of part 3 of Theorem A, consider a leaf island with neither singles nor any external special contact paired outside $I$. Every external contact of a special label must use the unique possible inside discard. With exactly two external contacts in some true leaf $L$, two such discards are impossible. If one ordinary label differs from the other label, use the refinement above. If two ordinary contacts have the same label, both their partners are within $I$ or both in the same other island, impossible in either case. Hence each $L$ has at least three external contacts and the ordinary marking argument applies. Although several labels may be special, none is marked, so the paths use distinct ordinary coordinates. Thus every such leaf island must be supplied twice by some one island. If $T$ has $\ell$ leaves, at most $\ell-2$ can be supplied twice from a common island, by the degree count in Connected.md. This proves part 3.

## A single crossing

Assume there is exactly one crossing, and suppose the one-exception conclusion fails. Parts 1 and 2 of Theorem A show $T$ has an edge, since there are only two singles. Call a leaf island deficient if no other island supplies it twice. There are at least two deficient leaves. Every such leaf contains the special label $e$ by part 3's argument, so at most three islands contain $e$.

First suppose there are exactly two islands with $e$. They must both be leaves, so neither supplies the other. They contain respectively two and four occurrences. Let $I$ have two. If it has no single then a paired external special regular contact could not have its partner in the other island, so the ordinary marking argument applies. If both singles are in $I$, the four-occurrence island has no single and the same observation applies there instead. Suppose therefore that $I$ contains one single $x$ and one paired contact $x'$. Its partner $y'$ must be in the other leaf $J$. Both $x',y'$ are cut contacts, since a regular contact would require a supply from the opposite leaf. Both outer rows are nonzero as the islands are leaves, hence equal. Their common support is confined to labels present in both islands. If $x$ occurs in a true leaf of $B$, use $x'$ as its mark with assigned island $J$, or as the possible discard if its other row is zero. If it does not, no extra mark is needed. No ordinary mark can have assigned island $J$, because $J$ is a leaf and cannot supply $I$. In each true leaf there is at most one special external contact, so the two-external exclusion works exactly as above. The marked-node argument proves $I$ cannot be deficient.

Now $e$ is split two each among three islands. We record two facts.

**Fact 1.** A deficient leaf $I$ with no single must have a paired external special contact $x$ in a true leaf with partner $y$ in another island $J$. This follows from the argument of part 3. The partner $y$ supplies $I$, so $J$ is not a leaf. The other special contact $x'$ of $I$ is paired to a contact $y'$ outside $I$. If $y'$ is in $J$, there is no second supply to $I$ from $J$, so the standard marking applies to $x,x'$ with assigned island $J$. The third island contains both singles, so it cannot be another assigned island when it is a leaf.

If $y'$ is in the third island $J'$ and that island is a leaf, then $x',y'$ must both be cut contacts. Otherwise either $J'$ or $I$ supplies the other. Their outer rows are nonzero and equal. Mark $x'$ for $x$ with assigned island $J'$ (or discard using its zero incidence). Neither $J'$ nor $J$ is assigned to any ordinary mark: $J'$ is a leaf and $J$ already supplies $I$ via $y$. Thus the path condition holds.

In both cases the third island besides $I,J$ **must** be a leaf, since at least two deficient leaves contain $e$ and $J$ is internal. In the first case $x'$ is cut by the standard argument. Thus in either case there is at most one special external contact in any true leaf of $I$ and the two-external exclusion applies. The marked-node contradiction proves that no deficient leaf lacks a single.

**Fact 2.** Hence two deficient leaves $I,J$ each contain a single and a paired contact of $e$. If those paired contacts are partners of one another, their outer rows are equal and nonzero as before. The third island $K$ then contains a complete pair of $e$. It could supply an ordinary mark for $I$, so we justify the path condition separately below. If the paired contacts in $I,J$ have partners in $K$ instead, we show each of $I,J$ must receive a supply from $K$. For example assume $I$ receives none from $K$. Its paired contact $x'$ and its partner $y'$ in $K$ must both be cut contacts. The outer bridge of $x'$ is nonzero and that of $y'$ cannot be zero since this would supply $I$. Their rows agree. Mark $x'$ for the single of $I$ when needed, assigning $K$, or use the unique possible discard. Neither $K$ nor $J$ can be assigned to an ordinary mark, since $K$ supplies none and $J$ is a leaf. The marking argument contradicts deficiency, as each true leaf contains at most one special external contact.

**When the paired contacts of $I,J$ are partners.** The two occurrences of $e$ in $K$ are themselves partners. Neither need be cut. If $K$ supplies no ordinary mark for $I$, the marking argument at $I$ immediately applies, assigning $J$ for the special mark. The same holds at $J$. Therefore this configuration can only survive if $K$ supplies **both** $I,J$ by ordinary labels. In that event the degree argument below still applies to $K$, but this reasoning alone does not show that the paired contacts have partners in $K$.

## The middle island

In either surviving pattern $K$ supplies $I,J$ by different incidences. For degree $d\ge3$, these two incidences reduce its capacity to account for twice-supplied leaves to $\lfloor(d-2)/2\rfloor\le d-3$. The total capacity then falls below $\ell-2$, impossible since all leaves except $I,J$ must be twice supplied. Thus $K$ has degree two. Its two incidences point away from $I$ and $J$ respectively, and it separates them.

In addition **no island can supply $K$ twice**. A degree-two island cannot do so since one of its two incidences points towards $K$. At degree $d\ge3$ two supplies to the nonleaf $K$ would again reduce the capacity for twice-supplied leaves below the required total.

We first clarify the use of an ordinary supply to $I$ from $K$. Write $P$ for the paired occurrence of $e$ in $I$. If the supply is ordinary, $P$ and its partner are both cut contacts with nonzero outer rows. In fact a regular contact at either end or an outer zero row would require a supply from a leaf or a second supply from $K$. Thus $P$ can be used as the mark of the single of $I$ if it is in a true leaf of $B$, with the usual possible discard. The only obstruction to this marking argument is interaction with an ordinary mark $F_I$ assigned to $K$. In particular **both marks actually exist**, since with either absent we obtain the marked-node contradiction. There is at most one mark $F_I$ assigned to $K$. Let its label be $f$, let $F$ be its partner in $K$ and let $Y_f$ be the supplying contact in $K$. The two contacts of $f$ in $K$ are $F,Y_f$. Both bridges at $F$ have the same rows as the corresponding outer and inner bridges at $F_I$, and both are nonzero. The same conclusions hold at $J$ for an ordinary supply of label $g$, using the marks $G_J,G$ and the supplying contact $Y_g$.

**The subtree of $B$ on $K$ is a path.** Both its exits are cut contacts paired to one of $I,J$. If the two special contacts in $K$ are paired outside, they must be cut contacts as their partners in leaf islands cannot supply $K$. If they are paired together, they are both cut contacts or both regular in the same block: in the mixed case the cut contact would occupy an exit already supplying one of $I,J$. Thus any external contact of a true leaf of $B$ inside $K$ has ordinary label. It must have partner outside $K$, since neither exit of $K$ is available to be its partner. Each true leaf then has at least three external contacts by the refinement and the exclusion of a double supply to $K$.

All these contacts admit the usual marks with no discards. Indeed the other occurrence in $K$ of any such label is paired outside $K$ to an island supplying $K$, distinct from the leaves $I,J$. It cannot be one of the two exits already paired to $I,J$, so both of its bridges are nonzero once it is known to be a cut contact. Regularity would require a second supply from the same island, as would an outer zero bridge at its partner. The ordinary marking proof therefore applies. If there were a true leaf, its image in the reduced tree would have degree at least three, forcing at least three leaves of the reduced tree. Yet at most two leaves of the subtree are not true leaves, since only two bridges exit $K$. This proves the assertion.

Order this path from the exit towards $I$ on the left to the exit towards $J$ on the right. The right endpoint supplies $I$ and the left endpoint supplies $J$. On any internal edge of this path a label occurring twice in $K$ is nonzero exactly when the edge separates its two occurrences in $K$. Other islands contribute zero.

**The paired occurrences in $I,J$ cannot be partners of one another.** In this case both supplies are ordinary. In the marking argument at $I$, the two rows at $P$ are supported on labels shared by $I,J$, so they exclude $f$. All potential conflicts therefore require that the path to $P$ pass $F_I$. In particular both rows at $F_I$ and hence both at $F$ contain $e$. Similarly both rows at $G$ contain $e$. The two special contacts in $K$ must thus be separated by both $F$ and $G$. They must be cut contacts, as the regular alternative puts both in one block. Their outer rows are nonzero as neither is an exit and must coincide by restriction 3. But $F$ is strictly between them, whereas $Y_f$ is the right endpoint. Exactly one of these outer rows contains $f$, a contradiction.

**Both supplies have label $e$.** Write $P^*,Q^*$ for the two contacts of $e$ in $K$, paired to the contacts $P,Q$ in $I,J$ respectively. Suppose $I$ receives an ordinary supply of label $f$. Recall that its endpoint $Y_f$ is on the right, and $F$ is interior. We show $Q^*$ is strictly left of $F$. If $J$ receives a special supply, then $Q^*$ is the left endpoint. Otherwise both rows at $Q^*$ agree with the corresponding rows at $Q$ and hence exclude $f$, which occurs only in $I,K$. Consequently $Q^*$ is not on the segment from $F$ to $Y_f$, proving the assertion.

The position of $P^*$ now has just two possibilities.

* If $P^*$ is left of $F$, neither row at $F$ contains $e$, and neither row at $P^*$ contains $f$. Hence in $I$ the two paths to $P,F_I$ cannot pass through the other mark.
* If $P^*$ is right of $F$, both rows at $F$ contain $e$, and both rows at $P^*$ contain $f$. Thus both rows at $F_I$ contain $e$ and both at $P$ contain $f$. The only occurrences of $e$ in $I$ are the single and $P$. The only occurrences of $f$ in $I$ are its external regular contact and $F_I$. Therefore the path from the single's leaf to $P$ passes through $F_I$, and the path from the regular contact's leaf to $F_I$ passes through $P$. Assign these two leaves the first mark on their respective paths instead. This exchanges their two marks and shortens both paths.

In both cases there are now distinct marks for all retained requests with no path passing through another mark. Indeed every other mark has ordinary label split with an island different from $K$, which cannot be $J$ since $J$ is a leaf. Such marks cannot conflict with either $P$ or $F_I$. If two marked nodes are adjacent, subdivide the edge between them before suppressing them so that their two distinguished edges remain distinct. The same leaf-count contradiction follows. This excludes an ordinary supply to $I$, and symmetrically to $J$.

## Closing the middle path

Thus $K$ has exactly the two cut contacts of $e$ at its path endpoints. Write the special terminal path as $U,A,B,V$ with $p(U)=p(A)=0$ and $p(B)=p(V)=1$. Interchange the names of $I,J$ if necessary so the two contacts of $U$ are $x_U$ in $I$ and $y_U$ in $K$. Similarly the contacts of $V$ are $x_V$ in $J$ and $y_V$ in $K$. Write $a,b$ for the singles of $A,B$. They occur one in $I$ and one in $J$, in either order. Write $R_I,R_J$ for the two shores exterior to $K$ on the sides of $I,J$. The zero bridge to $R_J$ has its $K$ endpoint at $y_U$, and the one to $R_I$ at $y_V$.

Every bridge inside $K$ has coordinate $e$ equal to one. We claim all contacts of $K$ other than $y_U,y_V$ are paired **within** $K$. Indeed if an ordinary label $h$ with a pair across islands occurs in $K$, its two occurrences here must both be paired to another common island $L$. Neither partner in $L$ can be regular since the exits of $K$ are already occupied. A regular occurrence in $K$ requires a supply from $L$ to $K$. For a cut occurrence in $K$ the outer row has coordinate $e$ equal to one. Unless its partner supplies $K$, both outer rows must agree, so $L$ also contains $e$ and is $I$ or $J$. Since $L$ cannot supply $K$ twice, we have $L=I$ or $J$.

Assume by symmetry $L=I$. Neither of the two contacts in $I$ can supply $K$ since $I$ is a leaf, and neither contact in $K$ can supply $I$ since its exits are occupied. Hence all four contacts of $h$ are cut with nonzero outer rows equal pairwise. Both incident rows at each of the two $h$ contacts in $I$ agree with the corresponding rows in $K$, and so have coordinate $e$ equal to one. In the subtree on $I$ these two contacts thus lie between the only two occurrences of $e$, namely $x_U$ and the single in $I$.

Either occurrence of $e$ that is external in a true leaf of $B$ can now be given the closer of these two $h$ contacts as its mark. These two possible marks are distinct. No true leaf contains both occurrences of $e$, so the two-external exclusion still applies. No ordinary mark supplied to $I$ has assigned island $K$ since $K$ already supplies $I$ via $y_U$, and none has assigned island $J$. Thus no usual mark can be on the two shortened paths, which have coordinate $e$ equal to one. Conversely neither new mark is on an ordinary marked path, since its rows are supported on labels common to $I,K$ and all the ordinary marked labels are split with other islands. The same marked-node contradiction follows, proving the claim.

## Ending the proof

Let $C=K-\{y_U,y_V\}$. If nonempty it is connected. First suppose $C$ contains contacts. The neighbors of $y_U,y_V$ towards $C$ lie on opposite sides. Join them by a virtual edge in $C$, permitting a parallel edge, and denote the resulting graph by $C^+$. This restores all degrees within the original $H$. It is bridgeless, since the bridges inside $C$ were on the path between these two positions. Every contact of $C^+$ belongs to a complete pair in $C^+$, though its label's other pair need not be in $K$. In particular $r(C)=0$.

Deleting any contact pair in $C^+$ must disconnect it. Otherwise deleting that pair in $H$ leaves either a connected graph or two components containing $y_U,y_V$ separately, respectively. In the latter case both have coordinate $e$ equal to one. Either case permits the terminal correction.

Since $C^+$ has no cut vertex and the two contacts have degree two, deletion gives exactly two shores. Each has zero row. Indeed, in $H$ if only two components remain then both must have zero rows, and the exterior $V(H)-V(C)$ has zero row in total. If three components remain, two contain $y_U,y_V$ separately and have coordinate $e$ equal to one. Failure forces these rows to agree, so the third component has zero row. This third component is one shore of $C^+$ after deleting the pair, and the other has zero row by $r(C)=0$. For clarity, each outside piece consists of $y_U$ and $R_J$ or of $y_V$ and $R_I$, attached to $C$ by just one edge. Joining the two pieces by an extra edge and then suppressing them has exactly the connectivity effect of the virtual edge, including when a position is deleted.

The end-block argument of Connected.md now gives a contradiction: in this bridgeless graph with at least one pair, every shore of a pair would require two external contacts, and none exist. Its degree and path argument works with the possible parallel edge as well. A contact cannot have two parallel edges to one neighbor in this connected bridgeless subcubic graph unless the graph consists of two vertices, impossible with a same-side pair.

It remains that $C$ has no contacts, possibly because $C$ is empty. Use ordinary roles and let $t$ denote the bit at $AB$. Then $A,B$ give their singles bit $t$ and $U,V$ give their contacts bit $1-t$. Let $d_I,d_J$ be the sums modulo two of the side bits and incoming terminal bits on $R_I,R_J$, respectively. These are independent of roles by the zero bridges. Write
$$
 h=[a\in R_J]=[b\in R_I].
$$
Changing $U$ by the terminal correction works if $d_J=h$. Indeed take $t=0$ initially. At $U$ all bits become one, so the other bits at $y_U$ are zero, including its bridge towards $R_J$. The one changed incoming bit in $R_J$, if any, is at $a$ since the two nonmatching bits of $A$ now differ. Thus this shore is settled. If $x_U$ is regular, the other component settles by total parity. If it is a cut contact, its bridge away from $K$ is internal to the leaf island $I$, with nonzero row, so the other two component equations can be settled by the role choices. These include toggling the order at $A$, which changes every surviving input of label $e$ but preserves the settled zero-row equation.

Likewise changing $V$ works if $d_I=1+h$. Here start from $t=1$. The bridge from $y_V$ to $R_I$ is prescribed one, and the changed input on $R_I$, if any, is at $b$. Failure of both tests implies $d_I\ne d_J$.

Under ordinary roles, prescribe the bridge bits towards $R_I,R_J$ to be $d_I,d_J$. The bits required at $y_U,y_V$ towards the middle are respectively $t+d_J$ and $1+t+d_I$ modulo two. They agree and can both be made zero by choosing $t$. If $C$ is empty these are the two ends of the same edge and we are done. Otherwise $C$ is a simple connected bipartite piece with two positions on opposite sides and no further contacts. The two incoming zeros admit a filling with at most one exception away from the positions, by the two-position case of Connected.md. Complete the exterior shores by tree parity. All comparisons hold and the conclusion follows.

## Scope

Theorem B imposes no bound on the number of uncut edges or on bridges of $H$. It covers exactly one crossing in $G[D]$ in addition to the induced case of Connected.md. Theorem A allows arbitrarily many such crossings under its stated conditions. Removing these conditions, allowing leaves in $H$, or allowing disconnected $H$ are separate issues not settled by this proof.

## Why a second crossing matters

The unrestricted conclusion for cubic graphs already fails at two crossings, even with a maximum cut and a bridgeless connected remainder of minimum degree two. Consider the pentagonal prism $C_5\square K_2$. Give the two pentagons the opposite cyclic side strings $00101$ and $11010$. Each must have an uncut edge, so this cut is maximum. Its two uncut edges form one square with two crossing rungs on $D$. The remainder is the three-rung ladder. The prism has a Hamilton cycle, giving a proper three-edge-coloring by alternating two colors on that cycle and using a third on its complement. Thus this obstruction is outside the snark conjecture.

Here is a direct verification that no binary weighting of the prism works. Number positions modulo five. Write $x_i,y_i$ for the two horizontal bits from $i$ to $i+1$, and $z_i$ for the rung bit at $i$. Put $d_i=x_i-y_i$. The rung comparison gives $d_{i-1}+d_i\ne0$. Thus zeros are nonconsecutive, and consecutive nonzeros have the same sign. The two horizontal comparisons at $i$ say
$$
 x_{i-1}+z_i\ne x_{i+1}+z_{i+1},\qquad
 y_{i-1}+z_i\ne y_{i+1}+z_{i+1}.
$$
If at most one $d_i$ vanishes, all nonzeros have the same sign. At each $i$ at least one of the two comparisons has equal horizontal bits, forcing $z_i\ne z_{i+1}$ all around an odd cycle.

Otherwise take $d_0=d_2=0$ and write $x_i=y_i=t_i$ at these two positions. At $i=3$, the two right sides of the comparisons are $z_4,1+z_4$ in some order. Avoiding both forces $t_2=z_3=1-z_4$. Similarly $i=4$ gives $t_0=z_0=1-z_4$. Since $d_3=d_4$, the two comparisons at $i=0$ force the same relation between $z_0,z_1$ as those at $i=2$ force between $z_3,z_2$. The relation is inequality if $d_1=d_3$ and equality otherwise. Hence $z_1=z_2$, violating the comparisons at $i=1$ since $t_0=t_2$.


