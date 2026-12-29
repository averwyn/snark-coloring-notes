# A small dense subgraph forced by a failed exit

Use the notation of *A prescribed exit can fail in a bridgeless block*.
An exterior offer is measured across the added edge. This result uses
the matching and rank construction of the earlier working note
*Rooted tests from an independent set and a matching*. The density and
girth bounds below do not require connectivity of the graph of triples.

## Statement

Let \(G\) be simple, connected, bridgeless and triangle-free with degrees
two and three and at least two ports. Fix an exit \(r\). Suppose
\(V(G)=A\sqcup B\), where \(A\) is independent, \(G[B]\) is a matching
and isolated vertices, and \(r\) is isolated in \(G[B]\). Impose arbitrary
\(P,N\) inputs at all other ports. If two ports are matched, at least
one of the two must have input \(N\). In particular all mixtures are
permitted if no such pair is present. Write \(m\) for the number of
matched pairs with no port.

Assume no cut of size less than \(\lambda\) has a cycle on each side.
Use either \((\lambda,L)=(13,25)\) or \((16,16)\). If the exit fails
to offer all of \(Y=P\cup N\), there exists a nonempty subgraph \(Z\)
with minimum degree two and
\[
 n=|V(Z)|\le 6(m+1),\qquad
 \beta(Z)=|E(Z)|-n+\#\mathrm{components}(Z)\ge n/L.
\]
Consequently either of the following conditions suffices for the full
offer \(Y\).

* Every nonempty subgraph on at most \(6(m+1)\) vertices with minimum
  degree two has cycle rank strictly less than its order divided by \(L\).
* The girth of \(G\) satisfies
\[
 g\ \ge\ L+3+\tfrac{2(L+1)}{3}\log_2(6(m+1)).
\]

In particular there is no order bound in these tests. The same proof
also gives the simpler sufficient condition
\[
g>\tfrac32(m+2),\qquad \text{all cuts separating cycles have size }> \tfrac32(m+2).
\]
This last test is proved separately below. None of these tests assumes
that the graph on \(A\) and the isolated cubic vertices of \(G[B]\) is
connected.

## Local assignments

Put a bit \(x_a\) on every position at \(a\in A\), making it saturated.
For every isolated cubic vertex in \(G[B]\), require that its three
neighboring bits be nonconstant. Denote the set of these vertices by \(X\).
For every pair with no port require odd parity on its four contacts
to \(A\). Also require either prescribed parity on the two contacts of
\(r\). Write \(F\) for these \(m+1\) mandatory rows, including the root
row \(\rho\).

On a matched pair the four positions off the pair edge must have odd
weight. Exactly one endpoint sees a repeated bit on its two positions.
Use the opposite bit on the pair edge. This gives sums one and two.
At a portless endpoint give capacity four to the pair edge. In the
one-port case choose the free bit to obtain odd parity and give
capacities three and one to the free and pair positions, respectively.
For two ports on a pair, write \(x,y\) for the bits from \(A\), and
put the \(N\) input at the first end. If \(x=y\), use free bits \(x,1-x\)
in order. If \(x\ne y\), use free bits \(x,x\). In either case the
first free bit is a majority bit. Give the two free positions capacities
one and two and give the pair edge capacities three and two. Every
other capacity at these pairs is zero. The free positions of isolated
nonexit ports in \(B\) can take capacity four and any bit making
them mixed.

An isolated exit in \(B\) is itself a port. Prescribing odd parity on
its contacts allows a mixed majority state at its free incidence,
and prescribing even parity allows a mixed minority state. Complement
all bits if necessary. With both choices available we may give this
incidence any of the twenty mixed states, distributing capacities
\(h,4-h,0\) at \(r\). The direct image of these states is \(Y\).
If \(G\) is bipartite, a simpler argument already gives every exterior
state. Saturate either part, require nonconstant triples at the cubic
vertices of the other part and use the preceding isolated-port
construction. Each nonempty subfamily of triples in each incidence
component uses strictly more variables than triples by the degree count,
since equality would close a component missing every port. The rank
argument just below solves these triples. One choice of saturated part
makes \(r\) saturated and the other makes it mixed, giving every
exterior state by bit complementation. Henceforth take \(G\)
nonbipartite.

## A rank witness

Work over the binary field. For \(I\subseteq X\) let \(C\) range over the
components of \(G[A\cup I]\), including isolated variables. Set
\(s_C=|C\cap I|\) and \(k_C=|C\cap A|-s_C\). The unused positions
at \(A\) in \(C\) number \(3k_C\), counting any free incidence as
unused. Thus \(k_C\ge1\), as otherwise a whole component of \(G\)
would miss \(r\). For trees we have \(k_C=s_C+1\) by counting edges.

Let \(V\subseteq\mathbb F_2^F\) consist of combinations of the mandatory
rows having even sum on each \(C\), and put \(d=\dim V\). If
\[
 d\le \sum_C(k_C-1) \qquad\text{for every }I,                  \tag{1}
\]
both prescribed root parities are solvable. Indeed \(I=\varnothing\)
gives independence of the mandatory rows. For general \(I\) the
pair differences offered by its triples span all even-sum vectors on
the variables of each \(C\), by spanning trees. Their dimension
modulo the mandatory rows is \(\sum_C(|C\cap A|-1)-d\ge |I|\).
One can select one independent pair difference per triple in this
quotient. To see this, first handle any tight proper nonempty
subfamily by induction and quotient by its span. The rank inequalities
descend by adjoining that subfamily. If no such subfamily exists,
pick any nonzero first representative and quotient by it. All remaining
nonempty subfamilies had a dimension to spare. These steps and the
empty and one-list cases prove the selection claim. Setting the
selected differences to one and prescribing the mandatory parities
now gives a consistent linear system.

Suppose the offer fails to contain \(Y\). Fix a violation of (1), so
\[
 \sum_C(k_C-1)\le d-1.
\]
A row of \(F\) is active if its coordinate is nonzero somewhere on
\(V\). Write \(J\) for the active rows, \(j=|J|\ge d\),
\(a=j-d\), and \(\delta=\mathbf1_{\rho\in J}\). Make an incidence
multigraph between \(J\) and the components with active contacts,
one edge per such contact. The row vertices have degree four except
for \(\rho\) of degree two. Every component vertex has degree at least
two, since one contact would force the corresponding coordinate to
vanish on \(V\). The binary incidence matrix, with component vertices
as rows and \(J\) as columns, has rank \(a\). Its kernel is precisely
the restriction of \(V\) to the active coordinates.

## Extracting a dense subgraph

Remove the \(c\) component vertices corresponding to cyclic components.
Keep every vertex of \(J\), including newly isolated ones. Write \(p\)
for the number of remaining component vertices, \(t\) for their total
\(s_C\), \(e\) for the remaining incidence edges, \(q\) for the number
of connected components of this multigraph and \(\beta=e-j-p+q\).
Since the removed components use at most \(3(d-1-t+c)\) contacts,
\[
 j+3a+3t+3-3c-2\delta\le e\le3p+3t.                          \tag{2}
\]
Also
\[
 \beta\ge p-a\ge j/3+1-c-2\delta/3.                           \tag{3}
\]
For the first inequality, take a spanning forest. In the space of
dependencies among the \(p\) remaining matrix rows, record the
coefficient at the component end of each nonforest edge. This
projection is injective. A nonempty support in its kernel would
have all its incident edges in the forest. Every selected component
vertex has degree at least two, and each incident vertex of \(J\)
would have positive even degree in this edge set. This is impossible.
The second inequality follows from (2).

In fact \(\beta\ge1\). The only case needing care is \(c=1\) with
\(j\le2\), once the cut bound below is used for \(c\ge2\). For
\(c=1,\beta=0\), (3) gives \(p\le a\), and (2) together with
\(e\le j+p-1\) gives \(2a+3t\le 2\delta-1\). Hence
\(\delta=1,\ a=t=p=0\). All active contacts therefore end in one
cyclic component \(C\) with \(k_C\le d=j\). If \(j=1\), adjoining
\(r\) to \(C\) leaves at most one edge to the outside. Bridgelessness
and connectivity imply that this is the whole graph, which would
be bipartite. If \(j=2\), the six contacts fill all positions at
the variables of \(C\). Adjoining \(r\) and the active pair gives
the whole graph without a second port. Both alternatives are
excluded. This argument for \(c=1\) uses no cut bound.

Expand each of the remaining component vertices to its tree, each
pair vertex to its two ends joined by the pair edge, and the root
row to \(r\) if present. Use the original edges for the contacts.
These disjoint tree expansions preserve \(\beta\). Their total
order \(n_0=2j-\delta+2t+p\) is at most \(6j\), since \(t\le d-1\)
and \(2p\le e\le4j\). By (3),
\[
 n_0\le 2j+2t+a+\beta.                                        \tag{4}
\]
For \(c\le1\), (3) gives \(j\le3\beta+2\).
Since \(t+a\le j-1\), (4) gives \(n_0\le13\beta+6\). A slightly
sharper estimate suffices for both values of \(L\). Substituting
\(p\le a+\beta\) and \(e=\beta+j+p-q\) in (2) yields
\(2a+3t\le2\beta+1\), as \(q\ge1\). Thus
\[
 n_0\le2(3\beta+2)+\tfrac23(2\beta+1)+\beta\le13\beta.
\]

When \(c\ge2\), each removed component has a cyclic complement
and at most \(3k_C\) boundary edges. The cut hypothesis gives
\(k_C\ge5\) for \(\lambda=13\) and \(k_C\ge6\) for \(\lambda=16\).
Therefore \(bc\le j-a-1-t\), with \(b=4,5\), respectively. Inserting
this in (3) gives
\[
 \begin{array}{ll}
 j\le12\beta-3(a+t)-7 & (b=4),\\
 j\le(15\beta-3(a+t)-8)/2 & (b=5).
 \end{array}
\]
These imply \(\beta\ge1\) and by (4), \(n_0\le L\beta\). Remove
isolated vertices and successively prune leaves. This leaves a nonempty
subgraph \(Z\) of minimum degree two with the asserted bounds.

## Girth estimate

Write \(g\) for the girth of \(G\). The assertion is immediate if
\(g\le L+3\), so assume \(g>L+3\). Every component of \(Z\) has at
least \(g\) vertices. Its average degree is bounded below in aggregate
by \(2+2(1/L-1/g)\) since the number of components is at most \(n/g\).
A uniform directed edge of \(Z\) ends at a degree-three vertex with
probability
\[
 \theta\ge \frac{3(g-L)}{(L+1)g-L}.
\]
Indeed all degrees are two or three. A walk starting on a uniform
directed edge and choosing uniformly among the nonbacktracking
continuations stays uniform on directed edges. Put
\(h=\lfloor(g-1)/2\rfloor\). For fixed initial edge the \(h\)-step
continuations all have different endpoints, since two different
walks ending together would yield a cycle of length at most \(2h\).
They are simple for the same reason. Their number is the expectation
of \(2^D\), where \(D\) is the number of degree-three branching steps,
because each particular walk has probability \(2^{-D}\). Averaging
over the first edge and using convexity gives \(n\ge2^{h\theta}\).
Consequently
\[
 \log_2 n\ge \tfrac{g-3}{2}\frac{3(g-L)}{(L+1)g-L}
 >\frac{3(g-L-3)}{2(L+1)}.
\]
This contradicts the stated sufficient girth bound.

## A separate bound for small \(m\)

Suppose \(g>3(m+2)/2\) and every cut separating cycles has size
greater than \(3(m+2)/2\). Two active cyclic components are
impossible since their \(k_C\)'s sum to at most \(d+1\le m+2\).
With exactly one, say \(C\), the preceding forest argument gives
\(\beta>0\). Take a shortest cycle of the incidence multigraph after
removing \(C\), with \(u\) row vertices. It is chordless and its
\(u\)-by-\(u\) parity submatrix has rank \(u-1\), hence \(u\le a+1\).
For \(u=1\) the inequality is automatic and no submatrix claim is
needed. Otherwise parallel edges would give a shorter cycle. Lift
the cycle to \(G\) along the unique paths in its tree components.
The length is at most
\[
 3u+2t\le3(j-d+1)+2(d-k_C)\le3m+6-3k_C .
\]
The lifted cycle and \(C\) are disjoint. Removing the boundary of
either separates cycles, and the boundary of a cycle in a subcubic
graph is at most its length. The smaller bound is at most
\(3(m+2)/2\), a contradiction.

Finally suppose \(c=0\). Choose a nonzero vector of \(V\) by setting
\(d-1\) active coordinates to zero, including \(\rho\) whenever
\(d\ge2\) and \(\delta=1\). For each selected pair take its four
contacts but omit its pair edge. For a selected root take its two
contacts. The contact counts in each active tree are even, so extend
inside that tree to give every vertex even degree. This follows by
solving leaf parities inward. The result is a nonempty disjoint
union of cycles in the bipartite graph of contact and ordinary edges.
Write \(k\) for the number of selected pair rows. We have \(k\ge1\),
since selecting only the root would force \(d=1,\ t=0\), making
even contact counts impossible. Add the omitted edges of all selected
pairs. This gives a subgraph on \(N\le2(m+k+1)\le4m+2\) vertices,
exactly \(2k\) of degree three and the others of degree two.
Indeed for \(d=1\), \(t=0\), and there are \(2k\) pair ends and
at most one root in \(B\). For \(d\ge2\), there are at most
\(m+2-d\) selected pairs, no root and at most \(d-1\) ordinary
vertices on the \(B\) side. The two sides have equal size before
adding the pair edges.

If there are several cycles before the addition, the shortest has
length at most \(N/2\). Otherwise an added chord gives a cycle of
length at most \(N/2+1\). Therefore \(k>m/2+1\), so \(m\ge3\).
A uniform directed edge in the subgraph ends at a cubic vertex
with probability \(\theta=3k/(N+k)>3/7\), using \(N\le2(m+k+1)\).
Write \(b=\lfloor 3(m+2)/2\rfloor+1\) and \(u=\lfloor b/2\rfloor\).
Counting continuations from both orientations of a uniformly selected
edge to depth \(u-1\) yields
\[
 N\ge 2u+\theta u(u-1).
\]
In fact all endpoints including depth zero are distinct since
\(g\ge 2u\). The expected number at depth \(i\) in each direction
is at least \(1+i\theta\) by \(2^D\ge1+D\). When \(b\) is odd we
can instead count from a uniform vertex to depth \(u\). Averaging
over the first directed edge gives
\[
 N\ge1+(2+2k/N)\bigl(u+\theta u(u-1)/2\bigr).
\]
For \(m\ge9\), \(u\ge(3m+5)/4\), so the first bound exceeds \(4m+2\)
by at least \((27m^2-226m+71)/112>0\). For \(m=3,\ldots,8\)
substitute \(k\ge \lfloor m/2\rfloor+2\) and \(N\le4m+2\) on the
right, using the second bound when \(b\) is odd. The resulting
lower bounds are \(244/17,\ 230/11,\ 261/11,\ 424/13,\ 32,\ 206/5\),
respectively. Each exceeds \(4m+2\), finishing the proof.

If at least eight vertices of \(G\) are cubic, the cyclic cut
condition alone implies this girth bound. Suppress every degree-two
vertex. In the resulting cubic multigraph on \(v\ge8\) vertices a
shortest cycle of length \(z\) has a cyclic complement. Otherwise
the complement would be a forest, giving \(v\le2z-2\) by the boundary
degree sum. This forces \(z\ge5\), so the multigraph is simple.
Counting trees to depth \(i-1\) from both ends of an edge for
\(z=2i\), or to depth \(i\) from a vertex for \(z=2i+1\), gives
\(v\ge2(2^i-1)\) or \(v\ge1+3(2^i-1)\), respectively, each greater
than \(2z-2\). The cyclic cut at this shortest cycle lifts through
subdivisions with unchanged size at most \(z\). Hence \(g\ge z\)
exceeds the desired threshold.

## Matched ports with two P inputs

Here is an extension when some matched pairs consist of two ports
both receiving \(P\). For each such pair orient its endpoints as
\(u,v\), with \(a\in A\) the other neighbor of \(u\). Require that
the two other neighbors of \(a\), say \(p,q\), lie in \(X\), and
that the chosen sets \(\{p,q\}\) are pairwise disjoint. No chosen
\(a\) can equal the other neighbor \(b\) of any \(v\), since its
three neighbors are already specified. These hypotheses can be
imposed on every matched pair of ports to obtain the conclusion
for all mixtures of \(P,N\).

Let \(m'\) count the original portless pairs and these additional
selected pairs together. The density and girth criteria above still
hold after replacing \(6(m+1)\) by \(7(m'+1)\) and using
\((\lambda,L)=(13,37)\) or \((16,24)\). The separate linear
criterion holds with threshold \(2m'+3\) for both girth and cuts.

To prove this, omit each \(a\) from the variables and omit \(p,q\)
from the triples. Make the vertices \(p,a,q\) a mixed path. Use
the four exterior positions of \(p,q\) as one new mandatory row
of odd parity. If their ordinary bit sums are \(x,y\), set
\(s=(1+x+y)/2\). The bits on \(pa,qa,au\) are
\(s-x,s-y,2-s\), respectively. They belong to \(\{0,1\}\) and
give the three sums \(s,3-s,s\). Assign capacity two on each path
edge at \(a\) and four at the other endpoint, all other capacities
on the path being zero. Saturate \(u\) with its determined bit.
Vertex \(v\) now has two saturated neighbors and can choose a
mixed word with capacity four on its free position. This reasoning
does not require the bit at \(b\) to have any prescribed value.

The rank argument uses these new rows as four-contact objects.
Their expansions are three-vertex paths. Each component of triples
still has \(3k_C\) available positions since the omitted vertices
of \(A\) have no remaining neighbors among those triples. The
forest contradiction for \(c=1,j=2\) also works when the sole
active object besides the root is a new path. With all six contacts
inside \(C\), the set consisting of \(C,r\) and this path would
have just one boundary edge, \(au\), a bridge.

Only the expansion size changes in the density bound, by at most
\(j\). For \(c\le1\) we have \(j\le3\beta+2\), so the new order
is at most \(18\beta\). For \(c\ge2\) the previous bounds on
\(j\) give \(j\le12\beta\) or \(j\le15\beta/2\), as required.
For the separate criterion, two cyclic components are excluded as
before. With just one, the lifted cycle length is now at most
\(4(j-d+1)+2(d-k_C)\le4(m'+2-k_C)\). The smaller of this and
\(3k_C\) is at most \(12(m'+2)/7<2m'+4\). With none, omit the
internal edges of the new paths and keep only their contacts in
the even subgraph. The same count gives at most \(2m'+1\) vertices
of \(B\) on its cycles. In the one-cycle case a selected pair now
gives a chord of length one or a two-edge path through an unused
center. In either case the girth is at most \(2m'+3\), completing
the extension.

## Closed cubic graphs

Let a connected simple bridgeless triangle-free cubic graph admit
the same partition into an independent set \(A\) and a set \(B\)
inducing \(m\ge1\) disjoint edges and isolated vertices. Each of
the preceding sufficient conditions, with \(m+1\) replaced by \(m\)
and \(3(m+2)/2\) by \(3(m+1)/2\), guarantees a locally irregular
two-edge-coloring with saturated set \(A\) and mixed paths of order
at most two. The girth omission for at least eight cubic vertices
holds here too.

Indeed there is no root row, so \(\delta=0\) and \(j\le m\).
The proof may skip the preliminary bipartite case. Every component
of triples still has \(k_C\ge1\), since the paired vertices are
absent. The density calculation applies verbatim. In the separate
bound, \(d+1\le m+1\), and the lifted cycle in the case \(c=1\)
has length at most \(3m+3-3k_C\). For \(c=0\) a nonzero vector
using \(k\le m-d+1\) mandatory pairs produces
\(N\le 2(2k+d-1)\le2(m+k)\le4m\).

If the girth exceeds \(3(m+1)/2\), the chord argument gives
\(k>(m+1)/2\). Thus \(\theta=3k/(N+k)>3/7\). For \(m\ge12\),
putting \(u\ge(3m+2)/4\) in the two-sided continuation bound gives
\(N>4m\). The degree sum \(3|B|-3|A|=2m\) makes \(m\) divisible
by three. For \(m=3,6,9\) use the exact bounds
\(k\ge\lfloor(m+1)/2\rfloor+1\) and
\(\theta\ge3k/(2m+3k)\) in the same counting argument, starting
from a vertex in the first two cases and an edge in the last.
This gives lower bounds \(13,73/3,44\) on \(N\), respectively,
all greater than \(4m\). This proves the corollary.

## A nonbipartite example with a disconnected graph of triples

Run `python -B DensityCheck.py` with assertions enabled. The script
specifies a graph on vertices 0 through 61. Take \(A=\{0,\ldots,29\}\),
the matched pairs \(30,31\) and \(32,33\), the ordinary cubic vertices
34 through 59 and ports 60 and 61. The graph of triples on
\(A\cup X\) has two components, one consisting of vertex 0 alone.
An even path there between 1 and 2, together with the path
\(1,30,31,2\), certifies nonbipartiteness. The vertex 0 has
neighbors 30, 32 and 60, so for exit 60 all three positions of this
one variable are involved in mandatory rows.

The girth is seven, including after suppressing the two ports.
To test the cut condition work in the cubic suppression. A minimum
cut separating cycles would give each vertex at least two neighbors
on its own side. Indeed, moving a vertex with fewer such neighbors
decreases the cut without removing any cycle on its original side.
Conversely any nonconstant partition with this property has cycles
on both sides. The checker fixes vertex 0 on the first side and
enumerates these partitions up to cut size six. A vertex with two
known neighbors on one side must take that side. A fixed vertex
with a known opposite neighbor must have both remaining neighbors
on its own side. Branching at a vertex next to an assigned one
and discarding a branch once seven cut edges are known gives
48,623 recursive calls and no qualifying partition. Any cut
separating cycles before suppression induces one of no larger size
after suppression. Thus the block is bridgeless and the small-\(m\)
criterion applies at either exit with \(m=2\).

For a direct check, four binary strings on \(A\) are supplied in
the script. The two choices at each exit prescribe the two parities.
The program reconstructs and checks all 80 assignments for the two
exits, the two allowed inputs on the other port and all twenty mixed
states at the exit. This is a test of the example and the local
assignment rules. The general proof is independent of computation.
