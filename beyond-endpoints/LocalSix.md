# Only one forbidden pair for a six-contact component

Let \(C\) be any connected bipartite bridgeless component with six degree-two contacts, all in one class \(Y\), and all other vertices of degree three. No even-incidence condition is used. Apply only the contact-free reductions in the preparation section of [SixContacts.md](SixContacts.md). The reduced graph is still simple and bridgeless. All contacts remain distinct, in \(Y\), of degree two. All other vertices have degree three. Every connected contact-free set with three edges out is now a singleton.

A contact has an incoming bit and the sum at the exterior terminal, called its forbidden sum. Use the four states
\[
 S=(0,0),\quad A=(1,2),\quad C_0=(0,2),\quad D=(1,3).
\]
Call a contact marked if its state is \(D\). In an ordinary label the four states are \(S,S,A,A\). In a changed label they are \(C_0,A,D,D\), with both \(D\) states at the saturated terminal. The order in either pair may be chosen as in SixContacts.md.

**Lemma.** There exists a pair of contacts, chosen before the states are specified, with the following property. If the two contacts of that pair are not both marked, then all contacts can be filled consistently with all comparisons whenever the total incoming bit sum is congruent to \(|Y\cap C|\) modulo two. The order and parity here are those after reduction. The number of other marked contacts is unrestricted.

## The contracted multigraph

Delete the six contacts. Contract each remaining connected component to a vertex and put back each contact as an edge joining its two former neighbors' components. This gives a connected bridgeless multigraph \(B\) with six edges. Loops are allowed. The degree of each vertex is positive and divisible by three, since all attachments of a deleted contact are in \(X\) and the represented piece is bipartite and cubic apart from the attachments. A vertex of degree three represents a single vertex of \(X\), by reduction. In particular no loop occurs there, by simplicity of the original graph.

We first try odd parities on \(Y\) and even parities on \(X\). Marked contacts receive zero on both internal edges and realize sum one. Delete them, keeping the bits at their neighbors. Each remaining component corresponds to a component of \(B\) minus the marked edges, and every isolated vertex of degree three in the original \(B\) now corresponds to a single \(X\) vertex receiving zeros. Those singletons satisfy their own equations. If at most one other component remains, the total congruence settles it, by solving parity on a spanning tree. All internal comparisons hold by opposite parity, and the prescribed contacts respect their forbidden sums.

## The possible degree lists

For lists \((12)\) and \((9,3)\) there is never a problem. Choose any pair. More generally a case where no constraint is needed can always use an arbitrary pair.

For \((6,6)\), choose any two edges between the two vertices. There are at least two by bridgelessness. At least one such edge remains.

For \((6,3,3)\), let the two small vertices be \(u,v\) and the large one \(w\). If \(u,v\) have \(j\) common edges, each has \(3-j\) edges to \(w\), with \(j\le2\). Choose any two of the \(2(3-j)\) edges to \(w\). At least one of the two small vertices stays connected to \(w\). If the other fails to stay connected to them, it is an isolated singleton with its parity already correct.

For \((3,3,3,3)\) we have a connected cubic multigraph with no loops. It is either \(K_4\), or has a double edge \(uv\). In the latter case the other neighbors of \(u,v\) must differ, since otherwise the fourth vertex could not reach degree three. The other two vertices are joined twice. Choose the two single edges as the forbidden pair in that case. In \(K_4\) any pair will do.

In both cases the only failure of the first connectivity argument occurs when the remaining edges form two disjoint single edges. Indeed two components containing an edge must each have two vertices. A surviving double edge in the nonsimple case would force deletion of both single edges, excluded by the choice of the pair. The four deleted contacts have incoming bit one. Here the reduced graph has four \(X\) vertices and six \(Y\) contacts, so the two surviving contacts have identical incoming bits.

If the two bits are one, both surviving contacts have state \(A\). Set all internal bits to zero. If the two bits are zero and \(B=K_4\), use even parities at \(Y\) and odd ones at \(X\) instead. At each of the two surviving contacts put \(11\) internally for \(S\) and \(00\) for \(C_0\). Their sums are then two and zero respectively. Deleting these contacts leaves the subdivision of a four-cycle, which is connected. The reversed targets have even total, so parity completion works and the \(D\) contacts have even sum two.

Finally, if the two bits are zero and \(B\) has double edges, \(B\) is bipartite. Give every edge incident to an \(X\) vertex its side bit in the bipartition of \(B\). All \(X\) sums are zero or three. Each contact has one internal bit of each kind. Thus the \(D\) contacts have sum two and the two zero contacts sum one. Every comparison holds.

All cases satisfy the lemma. Reversing the reductions using the substitution proposition preserves the comparisons, even in the cases using different local parity targets.

## Why the restriction cannot simply be dropped

Use the multigraph with ends \(01,01,23,23,02,13\) in that order,
subdividing each edge once to make the six contacts. All vertices
of the resulting graph are distinct, even those subdividing parallel
edges. In the displayed order use the states \(A,C_0,A,C_0,D,D\).
The incoming bit sum is four, and the class \(Y\) has six vertices.
Nevertheless no filling exists. The pair to be avoided consists of
the last two contacts.

To see the contradiction, consider the two old vertices 0 and 1.
Each meets the common contacts \(A,C_0\) and a separate contact
of type \(D\). A bit one towards its \(D\) forces that contact
to have sum two. At \(A\) the two internal bits agree since sum
two is forbidden. At \(C_0\) at most one internal bit is one.

If \(A\) has sum one, the old vertex receiving zero from \(C_0\)
must have sum zero to avoid one. Hence \(C_0\) must have sum
one, and the other old vertex must use a one towards \(D\) to
avoid one. Its sum two then conflicts with \(D\). If \(A\) has
sum three, each old vertex receives a one from it. A one towards
\(D\) would make the sum two or three, both forbidden. Thus
both old vertices give zero to their \(D\)'s. The same reasoning
applies to 2 and 3, so both \(D\)'s have sum one. At least one
old vertex receives zero from \(C_0\) and has sum one, a final
conflict.

For an independent count, at each contact an assignment
of its two inner bits contributes their sum plus the incoming bit.
Independently enumerate the \(2^{12}\) assignments of the inner
edges and test the sums at both ends of every edge and the forbidden
sum at every contact. The included [patterns.py](patterns.py)
computes all accepted lists at once. In its alphabet `C`
denotes \(C_0\). Among 2,048 lists over the four states with even
total, exactly 48 have no filling. All end in \(D,D\).
This is an obstruction with fixed local data. It does not constrain
other choices of those data made elsewhere in the graph.
