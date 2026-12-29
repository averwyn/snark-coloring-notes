# Extending the odd, one-missing-rank case to four components

Use the hypotheses and notation of OneDefect.md. In particular $H_i$ are
bridgeless and have minimum degree two, $G$ is connected, simple, bridgeless
and cubic, the given cut is maximum with an induced matching of uncut edges,
the total target parity is odd, and the rank is $h-2$.

**Theorem.** If $h\le4$ there is a distinguishing binary weighting with
only one exception to the target parities. The exception is either a
terminal or a vertex of degree three in $H$.

## 1. The last possible incidence pattern

Only $|B|=|J|=2$ remains. Denote the two nonzero even vectors supported
on the individual shores by $q$ on $B$ and $g$ on $J$. Assume no terminal
correction from OneDefect.md has worked. A crossing label $e$ exists.
Its column is indispensable. By (3) its $B$ projection equals $q$ and
$y_e q=1$. A label with both terminals split internally between the two
$B$ components would already work by the second sufficient condition.

If $m_e=q+g$, then $y_e g=0$, so all other columns lie in $\{0,g\}$.
There can be no other crossing label. A terminal split internally between
the two $B$ components would either give a column with nonzero $B$
projection or have a mate also split internally in $B$, already excluded.
Hence one $B$ component has only one terminal split off from it, against
the maximality argument of OneDefect.md.

Thus $m_e=q$. There is no second crossing label, since another occurrence
of $q$ would be redundant and a crossing occurrence of $q+g$ was just
excluded. Some other column must have nonzero $B$ projection, by applying
the same single-component maximality argument. Such a column is $q+g$.
It comes from a label $f$ with one terminal split internally in $B$ and
the other split internally in $J$. No further label has its two terminals
entirely on opposite shores. Indeed in the auxiliary partition $B,J$,
place the two terminals of $e$ on opposite shores and place every other
terminal with its contacts. Flipping one shore loses two contact edges
and gains $e,f$, so any additional such label contradicts maximality.
A column equal to $g$ would make $m_e$ redundant. In summary the only
nonzero columns are
$$
 m_e=q,\qquad m_f=q+g.
$$

Fix either component $K=H_i$ on $B$. It has exactly two contacts $a,b$
whose partners are outside it, one from $e$ and one from $f$. Every
other contact is paired within $K$. Its label has zero column and its
mate terminal has both contacts together in one of the $B$ components.
Indeed the mate cannot be entirely in $J$ by the preceding maximality
argument.

Choose ordinary assignments with the defect confined to a unit at $i$,
possible since $d+\mathbf e_i\in S$. At each of $a,b$ the incoming bit
equals its own prescribed parity. Otherwise its terminal, of side $c$,
has exterior bits $c$. Make the *mate* the exception, with the two exterior
bits at the original terminal changed only at the chosen contact. This
cancels the unit defect, and the mate has contacts in distinct components,
so the terminal correction works. All ordinary choices on zero columns
remain free.

The defect in $K$ now equals the number of degree-three vertices of
parity one in $K$, modulo two. Indeed the prescribed parities and
incoming bits cancel at $a,b$, and each other pair contributes zero of
each kind. Thus this number is **odd**.

## 2. Where the paired contacts can lie

For an internal pair $x,y$ of terminal $U$ and label $l=UV$, try making
$U$ the exceptional terminal. Start with a unit defect at the component
containing the contacts of $V$, and choose the ordinary bit at $U$ as
$1-c_l$. This is possible since $m_l=0$. The change at one contact of
$V$ corrects the defect. Fix the incidences at $x,y$ as in OneDefect.md.
They preserve parity, so only a disconnection of $K-\{x,y\}$ could
obstruct completion. Here and below a bridgeless subcubic component of
minimum degree two has no cut vertex. Thus disconnection means exactly
two pieces, each meeting both deleted vertices. If the contacts of $V$
lie one in each piece, their two possible orders solve the two congruences.
For any other internal label, an odd number of its contacts in one piece
also permits correction, by flipping its ordinary choice, which changes
no other component defect. Hence in any failure each piece has an even
number of contacts of every internal label, including $l$.

We claim each pair separates $a$ from $b$. Otherwise choose a smallest
piece $A$ of a pair deletion containing neither. If $A$ contains another
complete pair, deleting that pair keeps the outside of $A$ connected
via the opposite piece and produces a smaller counterexample. Thus each
contact of $A$ is paired across the two pieces. It must lie on every
$x$–$y$ path through $A$. Otherwise, deleting it and its partner would
keep $x,y$ connected. Every surviving fragment on either side attaches
to one of $x,y$ by connectivity after deleting just the contact of that
side. This contradicts the required disconnection.

On a path through $A$, mark $x,y$ and the intervening contacts. Between
successive marked vertices the portion of unmarked vertices has just two
outgoing incidences, unless the marked vertices are adjacent. No off-path
connection can bypass an intervening contact, and each marked vertex
has degree two. All vertices in a portion are cubic in $K$. The missing
incidence counts in a bipartite graph of maximum degree three differ on
the two sides by a multiple of three, by summing degrees. Hence the two
incidences are on opposite sides. Successive marked vertices are therefore
on opposite sides, also for a direct edge. The number of intervening
contacts is even by the label counts above. This makes $x,y$ opposite,
which is impossible for partners.

Take two internally disjoint $a$–$b$ paths $P,Q$, which exist since $K$
has no cut vertex. Each internal pair has one member on each path. Thus
every contact lies on these paths and all its edges are path edges.
Two pairs from the same label cannot occur in reversed orders on the two
paths. If they did, deletion of one would leave the other with one contact
on each side, a case already solved by choosing the order at the mate.

## 3. An interior correction and an extremal choice

Return to the ordinary unit defect at $K$. For a degree-three vertex $z$
of parity $c$ assign its three edges bit $1-c$ and the other edges of its
neighbors bit $c$. This is consistent provided any neighboring contact
has incoming bit $c$. The neighbors are independent, their sums are
$1+c$, and $z$ alone changes parity. If $K-N[z]$ is connected, completion
follows by summation. The same holds if all but one component consist of
isolated vertices of parity $c$ whose incoming bits, if any, equal $c$.
At such an isolate all its bits equal $c$ and its parity is correct.

We will use this elementary observation. Take a set of candidates $Z$
of parity $c$ and a root surviving in $K-N[z]$ for all $z\in Z$. Choose
$z$ maximizing the order of the root component $A$. A shortest path from
$z$ to the root gives a neighbor $w$ meeting $A$. Every other candidate
outside $A$ must be adjacent to $w$, since otherwise deleting its closed
neighborhood would preserve $A$ and add $w$. Thus at most one candidate
besides $z$ is outside $A$. In applying this argument the possible
incoming bits may be selected after the vertex is chosen, since the
components depend only on the graph.

If there are no internal pairs, $a,b$ are the only two contacts and have
opposite parities by the missing-incidence count. Take $c=p(a)$ and root
$b$. Each side has the same order and the same odd number of cubic
vertices. Its order is therefore even and at least four by simplicity
and the presence of cubic vertices. Use all vertices of parity $c$
except $a$ and the neighbors of $b$ as candidates. This set is nonempty.
The excluded neighbors of $b$ survive attached to the root. Apart from
$a$ and at most one candidate, all surviving vertices of parity $c$
belong to $A$. Every surviving vertex of the opposite parity except $b$
has all three neighbors remaining. Thus only isolated vertices of parity
$c$ can be left outside $A$, and the bit at $a$ is already $c$. This
gives the required correction. Assume henceforth there is an internal pair.

## 4. Components after removing the contacts

Delete all contacts of $K$. Each remaining component $C$ is composed of
cubic vertices of $K$. It occupies at most one interval of each path
$P,Q$. Indeed a connection within $C$ bypassing a contact along one
path would avoid its partner on the other path as well, contradicting
separation of $a,b$. Since every edge incident with a contact is a path
edge, there are exactly two outward edges per occupied path, and $C$
occupies at least one path by connectivity.

If it occupies one path only, the two boundary incidences inside $C$
have opposite parities by degree counting. Choose as left boundary a
contact $l$ other than $a,b$, which exists since each path has an internal
contact. The other boundary is $r$. Let $c$ be the parity of the neighbor
of $l$ in $C$. Give $l$ incoming bit $c$, possible by its free ordinary
choice. Use all vertices of $C$ of parity $c$ as candidates. The exterior
$K-C$ is connected through the other path and stays connected on removing
$l$, which has degree one there. Root at $r$, which has parity $c$.
The only possible deleted exterior vertex is $l$. By Section 3 at most
one surviving candidate lies outside the root component. All surviving
vertices of opposite parity inside $C$ retain their three neighbors,
so none can be outside that component. This gives an interior correction.

Thus assume every $C$ occupies both paths. The two paths encounter the
components in the same order. Otherwise a contact between two components
on $P$ would have a partner separating those same components in reverse
order on $Q$, impossible since both components are connected and
contain no contact. More explicitly, deletion of that pair separates
the path prefixes from the path suffixes, and each whole component lies
on just one side. This also shows that between two successive components,
or between a tip and the first component, the paths contain the same
set of terminal pairs, one contact of each per path.

The two entrance contacts of each component have equal parity, as do
its two exit contacts. Starting at $a$, the two runs of contacts have
the same length on the two paths. At a component the four missing
incidences have to split two and two by bipartite degree counting.
Consequently if the two entrances inside the component have equal
parity then both exits have the other parity. This gives the assertion
inductively along the two paths, allowing a tip to serve as both
entrance contacts. For each component choose the direction in which
its entrances are internal contacts. This is possible since there is
at least one internal pair and the contact runs agree on both paths.
The two entrance contacts can be given a common chosen incoming bit.
If they belong to different terminals of the same label, the two pairs
would occur in reversed orders, as each would be last on just one path
before entry. This possibility was excluded in Section 2. Otherwise
ordinary choices are consistent and free.

## 5. A four-boundary component

We prove that unless an interior correction succeeds, each such $C$ has
an even number of vertices on each side. Write $L,R$ for the connected
parts of $K-C$ on the entrance and exit sides. They are connected via
$a,b$ respectively, with no edges between them. The two edges from $L$
enter distinct vertices $x_1,x_2$ on the same side $X$ in $C$. If they
entered the same vertex, its third edge would be a bridge separating
that vertex and $L$ from $R$. The two edges to $R$ leave the opposite
side $Y$. Write $c$ for the parity of $X$. Initially the two ends
$l_1,l_2$ of the entrance edges in $L$ are contacts of degree one in
$L$, given incoming bit $c$ as in Section 4.

Use all $X$ vertices in $C$ as candidates, rooted at any vertex of $R$.
No vertex of $R$ is deleted. At most one $l_j$ is deleted and $L$ stays
connected after this deletion. By Section 3 at most one surviving
candidate lies outside the root component $A$. Every surviving $Y$ vertex
in $C$ keeps its three neighbors in $X$ or in $R$, so it lies in $A$.
If the surviving part of $L$ meets $A$, only an isolated candidate can
remain elsewhere, and the correction succeeds.

Otherwise $z$ must be one of the entrances, say $x_1$, and the other
entrance $x_2$ is the sole surviving candidate outside $A$. All its
neighbors within $C$ must have been deleted. Consequently $x_1,x_2$
have the same two neighbors $y_1,y_2$ in $Y$, forming a $K_{2,2}$.
Remove these four vertices from $C$ and append them to $L$. Each $y_j$
has one further edge, going into the residual component set or directly
to $R$. The enlarged $L$ remains connected after deletion of either
$y_j$.

If the residual set is empty we are done. If connected and both further
edges enter it, we have the same situation with two fewer vertices on
each side. Its new entrance vertices are distinct by the same bridge
argument. The two new exterior ends $y_1,y_2$ are cubic vertices of $K$,
so a correction adjacent to one of them needs no prescribed incoming
bit there. Repeat.

In every other nonempty case there is a component $D$ of the residual set
with one edge from an enlarged left end $y_j$ and one edge to $R$.
Indeed every residual component meets a $y_j$ by the original connectivity
of $C$ and needs at least two outgoing edges by bridgelessness. If one
further edge of the $y_j$ goes directly to $R$, only one residual
component is possible and just one exit to $R$ remains for it. If both
enter different components, each component needs one of the two exits
to $R$. In both cases $K-D$ is connected through the other route between
the enlarged $L$ and $R$, even on deleting that $y_j$. Use all $X$
vertices in $D$ as candidates with root in $R$. The only exterior vertex
that could be deleted is $y_j$, which is cubic. The same extremal argument
as for a component occupying a single path gives an interior correction.

Thus if no correction works, every component is exhausted by removing
sets of two vertices on each side. In particular the total number of
parity-one cubic vertices in $K$ is even. This contradicts Section 1 and
proves the theorem.

## Scope

The result concerns odd total target parity, rank $h-2$, and at most
four bridgeless components of minimum degree two under the stated cut
hypotheses. The singleton-shore result in OneDefect.md allows arbitrary
$h$. The argument here does not address an even total, further missing
rank, or general snarks without these cut hypotheses.
