# One exception when the remainder is connected

**Theorem.** Let $G$ be finite, connected, simple and cubic. Give its vertices side bits $p$ such that the uncut edges form an induced matching $M$. Write $D=V(M)$ and $H=G-D$. Suppose $H$ is nonempty, connected and has minimum degree at least two. Then some binary edge weighting gives distinct integer sums at adjacent vertices, with the prescribed sum parities $p$ at every vertex except at most one. Every vertex of degree two in $H$ keeps its parity. There is exactly one exception if $\sum p$ is odd and none otherwise.

The proof does not require maximality of the cut. In these hypotheses every triangle is automatically excluded. Two of its vertices would be the ends of one uncut edge, with their common neighbor either violating inducedness or having degree at most one in $H$.

## Parity and a correction at a terminal

The endpoints of $M$ are called terminals. Each edge of $M$ is a distinct label. Each terminal has two neighbors in $H$, called partners of one another. These vertices, the contacts, have degree two in $H$ and each belongs to exactly one such pair. A label occurs at the four contacts of its two terminals. The two partners are always on the same side. For $S\subset V(H)$ let $r(S)$ be the vector over $\mathbb F_2$ counting contacts in $S$ modulo two by label. In particular $r(H)=0$.

We will repeatedly use that on a connected graph with some prescribed incoming bits, target sum parities can be filled exactly when their sum equals the total incoming sum modulo two. This follows by solving on a spanning tree from the leaves after setting nontree bits to zero.

Ordinarily, for a label $UV$ of side $c$, give $UV$ bit $c$ and the two edges from each of $U,V$ to $H$ a common bit, with opposite choices at $U$ and $V$. Their sums are $c,c+2$ in some order. Ordinary choices are independent across labels. If the total prescribed parity is even, completing $H$ works immediately. Assume henceforth the total is odd.

Consider a terminal $U$ with partners $x,y$ and mate $V$. Give all edges at $U$ bit $1-c$, give the two other edges of $V$ different bits in either order, and give all four edges of $H$ incident with $x,y$ bit $c$. Other labels keep the ordinary rule. The sums at $U,V,x,y$ are respectively
$$
  3(1-c),\quad 2-c,\quad 1+c,\quad 1+c.
$$
The only changed parity is at $U$, and all comparisons at $U$ hold. All further comparisons follow from parity, except on other labels where they follow from the ordinary rule.

It remains to solve the parity equations in the components $K$ of $H-\{x,y\}$. Their total congruence holds automatically. Their coefficient rows, as we flip the ordinary choices and the order at $V$, are exactly $r(K)$, because the only remaining contacts of label $UV$ are the two neighbors of $V$. With $k$ components, rank $k-1$ therefore suffices. In particular a connected remainder always works. With two components a nonzero row suffices. With three components two independent rows suffice.

## The bridge tree

Assume for a contradiction that no allowed weighting exists. Delete all bridges of $H$ and call the resulting components blocks, including singletons. Contraction gives a tree $B$. Nontrivial blocks have minimum degree two and are bridgeless, hence have no cut vertex by the maximum degree three. All contacts in them are called regular. The other contacts are cut vertices, each a singleton of degree two in $B$.

Mark each bridge with the row of either shore, the two being equal since $r(H)=0$. A zero bridge has zero row. At a cut contact of label $f$, the two incident rows sum to the unit vector $e_f$, so at most one is zero. For partners $x,y$ the correction test gives the following restrictions.

1. If both are regular they are in the same block. Otherwise their deletion leaves $H$ connected. In their common block deletion must give exactly two components, each touching both partners, since deletion of either alone preserves connectivity and each has just two neighbors. In $H$ each component with its attached branches has zero row.
2. If $x$ is regular and $y$ is a cut contact, deletion gives two components. The bridge at $y$ pointing away from $x$ has zero row.
3. If both are cut contacts, their deletion gives three components. The middle part is nonempty since they are on the same side, hence nonadjacent. The two outer bridge rows, at each contact pointing away from its partner, are dependent. Thus if both are nonzero they are equal.

Here the row of an outer bridge is the row on its far side, unchanged by deleting the partners.

## Small end blocks

An end block $L$ means a leaf of $B$, or its sole block if $H$ is bridgeless. It is nontrivial by the minimum degree hypothesis. Its positions are the vertices of degree two within $L$. They consist of its contacts and, for a true leaf, its one bridge endpoint $b$. For a bipartite piece of maximum degree three the numbers of missing incidences on its two sides differ by a multiple of three, by summing internal degrees on the two sides. In particular a true leaf has at least one contact.

We use the following elementary filling cases. In each case fix all the ordinary choices first. For a true leaf, choose the bit of its bridge to settle the parity congruence on the connected $H-L$. Thus $L$ needs one parity change. Write $X,Y$ for the sides of parity zero and one in the piece, interchanging by complementing all bits and parities as needed.

* With no positions ($M$ empty), choose any root $a$ in $X$.
* For a true leaf with one contact, the two positions are on opposite sides. Take its contact on side $Y$, choosing its ordinary incoming bit to be zero, and take $a=b\in X$.
* For a true leaf with just two contacts of different labels, all three positions are on the same side, say $Y$. Choose the ordinary incoming bits at both contacts to be zero. If the bridge bit is zero take any root $a\in X$. If it is one take $a=b$.

In all cases let the candidates be all $X$ vertices except the root and its neighbors. Every candidate has degree three in the piece, and all position neighbors have incoming bit zero. The set is nonempty. For zero or two positions, both sides have size at least three by simplicity and degrees. For three positions $|Y|=|X|+1$, so $|X|\ge2$. If $|X|=2$ and the bridge bit is one the total congruence already holds since $|Y|=3$ and the two other incoming bits are zero. Otherwise the exclusions leave a candidate.

Choose a candidate $z$ maximizing the order of the component $A$ of $a$ in $L-N[z]$ (neighborhoods inside $L$). A shortest path to the root gives a neighbor $w$ of $z$ meeting $A$. This $w$ sees every other candidate outside $A$. Otherwise deleting the closed neighborhood of such a missed candidate preserves $A$ and adds $w$, a contradiction. Since $w$ already sees $z$ and $A$, there is at most one other candidate outside $A$. Every excluded vertex in $X$ survives in $A$, and every surviving vertex of $Y$ keeps all its at least two neighbors. Hence outside $A$ at most an isolated candidate survives. Give the edges of $z$ bit one and all other incidences of its neighbors zero. This gives $z$ sum three and its neighbors sum one. An isolated candidate has three zeros, and the remaining congruence on $A$ holds by summation. This proves all the stated cases.

## Counting partners in an end block

Call a contact of $L$ external if its partner lies outside $L$. Such a partner must be a cut contact by restriction 1. For any internal pair $x,y$ in $L$, consider the component $A$ of $H-\{x,y\}$ avoiding $b$, or either component if there is no bridge. Then $A\subset L$ and $r(A)=0$.

**Claim.** Each such $A$ contains at least two external contacts.

Suppose otherwise and take a smallest offending $A$. It cannot contain a full internal pair $t,t'$. Indeed deleting $t,t'$ leaves $x,y$ connected through the opposite shore of $x,y$ and leaves all vertices outside $A$ together. A strictly smaller offending shore would result.

Thus every nonexternal contact $t$ in $A$ has its partner $t'$ in the opposite shore. It lies on every $x$–$y$ path through $A$. Otherwise $x,y$ would still be connected upon deleting $t,t'$. Every component surviving on either shore would meet $x$ or $y$ by connectivity after deletion of the one contact on that shore, contradicting restriction 1.

Fix a path through $A$ and list on it $x$, these $m$ separating contacts in order, and $y$. They have degree two. Between consecutive listed vertices the path interior, together with all additional components attached there, forms a portion with just two edges to the listed vertices, unless the latter are adjacent. Indeed no component off the path can attach to two different open intervals, since this would bypass a separator. Nor can it attach to a listed vertex, whose two edges are already used, counting for $x,y$ their one edge to the opposite shore. The same exclusion applies to chords.

Let $\epsilon\le1$ count the external contacts in $A$. In each portion with none, the two missing incidences are on opposite sides by degree counting. Hence its two listed endpoints are on opposite sides, also true for a direct edge. A portion containing one external contact has three missing incidences, all on the same side, so its listed endpoints have equal sides. Consequently $m+1-\epsilon$ side changes occur. This is odd since $m+\epsilon$ is even by $r(A)=0$. The partners $x,y$ have equal sides, a contradiction proving the claim.

If $H$ is bridgeless, there are no external contacts, contradicting the claim whenever $M$ is nonempty. The case $M$ empty was covered above. Hence $B$ has at least two leaves.

Each true leaf $L$ now has at least two external contacts, by the claim and the small cases. Moreover if exactly two, they have the **same** label. Indeed if they have distinct labels $f,g$ and there is an internal pair, every shore avoiding $b$ as above contains both. Since its row is zero it must contain a further contact of label $f$. This must belong to a full internal pair of label $f$ in $L$. Delete that pair instead. Its shore avoiding $b$ still contains both external contacts but now has exactly one contact of label $f$, since the fourth contact of label $f$ is outside $L$. This contradicts its zero row. If there was no internal pair the small three-position case applies.

## Removing only the zero bridges

At least one zero bridge exists by restriction 2 applied to an external contact of a leaf. Delete only these bridges, call the resulting components islands, and contract them to a nontrivial tree $T$. Equivalently each island is a connected subtree of $B$. Each island has zero row, by subtracting the shores beyond its incident zero bridges. Each label is thus wholly in one island or split two and two between a unique pair of islands. Every bridge internal to an island has a nonzero row supported on labels present in that island, since all other islands on either shore contribute zero.

Say that an incidence of $T$ at island $J$ supplies a distinct island $I$ if the corresponding bridge has endpoint a cut contact $y$ in $J$ whose partner is in $I$, and the bridge points away from $I$ (it is not the first edge of the $J$–$I$ path). Each incidence supplies at most one island. This definition permits the partner in $I$ to be either regular or a cut contact.

**Claim.** Every leaf $I$ of $T$ is supplied by two distinct incidences of some one island $J$.

Suppose not for a fixed $I$. It contains a true leaf of $B$, since only one edge leads out of its subtree. Consider all external contacts $x$ of all true leaves $L\subset I$, with partners $y$. Each $y$ is a cut contact with a zero bridge pointing away from $x$. At most one such $y$ lies in $I$, for it must be the endpoint of the unique zero bridge at $I$. Each $y$ outside $I$ supplies $I$ from its own island $J$, and these $J$ are all distinct by our supposition. If $L$ had only two external contacts, they would have the same label. Both partners would then lie in $I$ or both in the same other island, by even counts per island. Both alternatives are impossible. So each $L$ has at least three external contacts.

For each $x$ with $y$ outside $I$ let $f$ be its label. This label is split between $I,J$. Let $x'$ be its other occurrence in $I$, and $y'$ its other occurrence in $J$. They are partners. If $x'$ is regular, $y'$ must supply $I$ by restriction 2, contradicting the supposition. Thus $x'$ is a cut contact. Its outer bridge pointing away from $J$ is internal to $I$ and nonzero, since $I$ has just one exiting zero bridge. Hence $y'$ cannot be regular by restriction 2. The outer bridge at $y'$ cannot be zero either, since it would supply $I$ a second time from $J$. By restriction 3 the two outer rows coincide. Their common support is confined to labels split between $I,J$. The other row at $x'$ differs by $e_f$ and is supported on that same set of labels.

Retain the contacts $x$ for which $y$ is outside $I$ and both bridges at $x'$ are nonzero. Across all the leaves in $I$ at most one contact is discarded. Indeed a discard uses the unique zero bridge endpoint in $I$, either as $y$ with partner inside $I$, or as $x'$ with partner outside $I$. These are exclusive and the vertices $x'$ are distinct, since the supplying islands $J$ are distinct. Thus each true leaf $L\subset I$ has at least two retained contacts.

In the subtree of $B$ on $I$, mark the degree-two nodes $x'$ associated to retained contacts. At different marked nodes the incident rows have disjoint supports, because the corresponding islands $J$ differ. In particular no two marked nodes are adjacent. On the path from the leaf $L$ of a retained $x$ to its $x'$, every edge has coordinate $f$ equal to one. It separates $x$ and $x'$, while $y,y'$ remain together. Thus this path cannot pass through any other marked node.

Suppress each marked node to a distinguished edge and contract all other edges of this subtree. The resulting tree has an edge, and the image of every true leaf $L\subset I$ has degree at least two. Indeed the distinct distinguished edges for its retained contacts are incident to its image, by the path property. But each leaf of the resulting tree must contain a leaf of the original subtree. This follows by following a path away from its only exiting edge until a leaf is reached, and suppression of degree-two vertices preserves the leaves. At most one original subtree leaf can fail to be a true leaf of $B$, because $I$ has just one exiting bridge. This gives at most one leaf in a tree with an edge, a contradiction proving the claim.

Finally, a pair of supplies to $I$ from one $J$ uses two distinct incidences at $J$ besides the first edge towards $I$. Thus $d_T(J)\ge3$. Since each incidence supplies at most one island, a vertex of degree $d\ge3$ accounts for at most $\lfloor d/2\rfloor\le d-2$ leaves. Summing gives at most
$$
\sum_{d_T(J)\ge3}(d_T(J)-2)=\#\{\text{leaves of }T\}-2,
$$
contrary to the claim. This completes the proof.

## Scope

The argument uses inducedness to obtain independent ordinary choices per label and four occurrences per label. It uses minimum degree two to ensure each contact has one label and that every end block is nontrivial. It uses connectivity of $H$ to make one changed target settle the total congruence. None of these three assumptions has been removed here.

