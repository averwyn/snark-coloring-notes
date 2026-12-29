# Adjacent defect after deleting the exit

Let \(G\) be a finite connected simple bridgeless triangle-free graph
of degrees two and three, with a degree-two exit \(r\) and at least
one other degree-two vertex. Let \(x,y\) be the neighbors of \(r\).
Use the local rules of Near.md with no cyclic cut or order assumption.
Assume \(H=G-r\) is nonbipartite and itself bridgeless, and that
\(J=H-uv\) is bipartite. In \(J\)
let \(x\in A\) and \(y,u,v\in B\) with \(y\notin\{u,v\}\) and
\(xu\in E(H)\). Write \(p\) for the other neighbor of \(x\) in \(H\).
The two terminals are cubic in \(G\), by bridgelessness of \(H\).
We seek both saturated, or both mixed with equal exposed bits. A mark
is an ordinary prescribed \(P\) or \(N\) input.

If \(u\) is marked, switching the side of \(u\) moves the exceptional
edge to \(xu\). The first theorem of Near.md applies after
interchanging the two terminals and the names of the sides. Hence let \(u\)
be cubic and write \(a\in A\) for its neighbor other than \(x,v\).
Triangle exclusion gives \(p\ne v\).

We will also use the following elementary reduction. If a two-edge cut
of \(H\) includes \(uv\) and separates \(x,y\), switching one shore
makes the other cut edge the sole exceptional edge and places \(x,y\)
in the same part. Restoring \(r\) in the other part gives a block made
bipartite by one edge deletion. OneEdge.md then proves the terminal
alternative.

**Scope.** The marked-\(p\) and shared-neighbor results below
are unconditional under the preceding assumptions. For disjoint
branches the remaining results concern cubic \(p,a,b,c\) and give
sufficient tests on seven contact positions. They leave open
configurations with repeated parts and configurations with marks
at the distinct second neighbors. Where a statement excludes a
sole mark in \(B\), the exclusion refers to the entire graph.
None of these exclusions asserts a counterexample.

The incidence and path terminology is that of Near.md. In every
orientation impose nonconstant triples at all ordinary isolated
cubic mixed vertices, using the incidence lemma. At an isolated mixed
vertex with a mark one can choose its input bit to make the triple
nonconstant. Every mixed path below has order at most four.
At order four no mark is used except in the explicitly checked
local calculation (B). Bits in equations are taken modulo two.
Vertex names may stand for their bits. The product of a pair
refers to the product of the spins \((-1)^{\rm bit}\).
An incidence subgraph includes all neighbors of its selected
triples. Its difference is its number of variables minus its number
of triples. It has three unused variable slots per unit of difference.
A tight piece is a connected incidence subgraph of difference one.

## A marked neighbor p

**Proposition.** If \(p\) is marked, the terminal alternative always
holds.

Write \(b\) for its other neighbor. First let \(b=a\). This vertex
cannot be marked, since \(x,p,a,u\) would then have only \(uv\) to
the rest. Let \(m\) be its third neighbor. Saturate \(x\) and all
vertices of \(B\setminus\{p,u\}\), and solve all ordinary triples off
the mixed path \(u,a,p\). Put the bit of \(v\) at \(x\). If \(m=v\)
in bits, the mark at \(p\) gives the constant list by using the same
bit. Otherwise use the opposite bit at that mark, obtaining odd
weight with majority the bit of \(v\), as required.

Now suppose \(b\ne a\). Use the same saturated set, leaving two
mixed pairs \(ua,pb\). The first allows the bit \(T\) of \(x\) to be
chosen freely if \(a\) is marked. Otherwise let \(m,n\) be the other
neighbors of \(a\), so the first pair requires
\(T=1+v+m+n\) in binary notation. The second pair causes no restriction
unless \(p,b\) are both marked \(P\). In this case let \(h\) be the
other neighbor of \(b\). The requirement is \(T=1+h\).
The only case still to handle has cubic \(a\) and two \(P\) marks.

If \(h\notin\{u,v\}\) is cubic, change the orientation. Saturate
\(A\setminus\{x,b\}\) and \(p\), leaving the mixed pair \(bh\)
and the mixed path \(x,u,v\). This description includes \(h=y\).
The marked pair allows arbitrary off-edge choices. The other pair of
positions at \(x\), toward \(p\) and at its free contact, can be
chosen freely to complete the three-vertex path for the fixed center
contact \(a\) and the pair at \(v\). A mark at \(v\) costs at most
two units. If \(h=y\), its marked pair permits the exposed bit just
chosen. Otherwise make the two neighbors of \(y\) different by a
single ordinary parity row. They are both saturated variables. Failure
would give a tight subgraph containing both, which together with \(y\)
would have at most one edge toward the nonempty rest containing \(x\).
Thus \(y\) accepts either exposed bit.

The possibility \(h=u\) forces \(b=a\), already handled. If \(h=v\),
try \(m+n=0\) in the first orientation. Failure gives a maximal tight
piece \(C\) containing \(m,n\) in that system. Its third position is an
edge \(zg\), with \(z\in C\), since otherwise \(C\cup\{a\}\) has only
\(au\) to the rest. Here \(g\) is an exterior vertex other than \(x,a,b\).
In fact \(v=h\) uses two positions toward \(b,u\), so it is not in \(C\).
Reverse \(C\) and saturate \(a\). Solve inside the ordinary triples on
the original variables except \(z\). In the exterior choose \(T=1+v\),
so \(u\) is isolated mixed and \(pb\) is feasible. For the crossing
mixed edge \(zg\) prescribe the needed parity on the other two contacts
of \(g\) if cubic. Rank failure would enlarge \(C\) via a tight piece
and \(g\), a contradiction. If \(g\) is marked, its input suffices.
The terminal \(y\) is outside \(C\) since all three spare slots are
edge positions.

It remains that \(h\ne v\) is marked. Use the first orientation,
prescribing \(h+v+m+n=0\). If it fails, two disjoint tight pieces
contain two of the four positions each, counting multiplicity. The
piece containing the position at \(h\) has its last slot occupied by
that mark. The union of both pieces with \(p,b,x,u,a\) thus has at
most one outgoing edge and must exhaust \(H\). The other piece has
its last slot at \(y\). It cannot contain both \(m,n\) since adjoining
\(a\) would leave just one edge out. Hence it has \(v\) and one of
\(m,n\). Its cut consists of \(uv\) and an edge toward \(a\), and
separates \(y\) from \(x\). Apply the two-edge cut reduction. This
proves the proposition.

## The seven exterior positions

In the sections on seven positions suppose \(p\) is cubic, with
neighbors \(b,c\) besides
\(x\), and \(a,b,c\) are distinct cubic vertices. Let \(W\) be the four
other positions at \(b,c\), and let \(D\) be the three positions \(v,m,n\),
where \(m,n\) are the neighbors of \(a\) besides \(u\). These are all
positions on variables in \(B\setminus\{p,u\}\). Use those variables
and all ordinary cubic triples of \(A\setminus\{x,a,b,c\}\).

Take the maximal tight parts as in CoreRows.md. Choose an ordinary
solution inside each part, leaving its simultaneous complement freely
selectable. Remaining triples have three different part variables
with fixed signs. Every nonempty incidence subgraph on the part
variables has positive difference, and the only tight connected
subgraphs are singletons. The difference is preserved on expansion.
We refer to distinct part variables as distinct parts. Write \(w_i\)
for the four actual contact bits on \(W\), and \(d\) for the sum of the
three actual bits on \(D\), always modulo two. The fixed offsets from
the internal choices are retained in these expressions.

In the first construction saturate these variables and \(x\). The
mixed edge \(ua\) determines \(T=1+d\) at \(x\). The path \(b,p,c\)
works exactly when
\[
               \mathrm{wt}((w_i+d)_{i=1}^4)\in\{1,4\}.        \tag{A}
\]
Equivalently four of the five positions \(w_1,w_2,w_3,w_4,d\) are
equal and one differs. We will use two kinds of sufficient tests.

* Reserve a part occurring once in \(D\) and nowhere on \(W\),
  requesting odd weight on \(W\). Choose its phase to put \(d\)
  equal to the majority bit of \(W\).
* Reserve a part occurring once on \(W\), at \(i\), and absent from
  \(D\). Require the single row \(d+\sum_{j\ne i}w_j=1\).
  Then \(T=\sum_{j\ne i}w_j\). Choose \(w_i\) to be the majority
  of those three bits. If the three are constant, all four now equal
  \(T\). Otherwise the four have odd weight with majority opposite
  \(T\).

To reserve a part \(s\), shorten the remaining triples using it to
two positions, requiring unequal signed values there. The incidence
argument on shortened lists is the one in Near.md. Every nonempty
component has positive difference even after shortening, since a
component using a shortened list recovers difference at least two
on restoring \(s\). If a nonzero even row on the other variables
fails the rank test, all components in a violating subfamily are
tight after shortening. Each touching the row contains a shortened
list and an even number of row variables. There are at most two
such components since \(s\) has an unused contact. Restoring \(s\)
in each separately gives one or two subgraphs of difference two.
In the second case they intersect precisely at \(s\), use one
occurrence each there, and their union has difference three.

We use two counts repeatedly. Distinct maximal difference-two
subgraphs in the contracted system intersect in at most one variable.
Indeed a subgraph containing two distinct variables has difference
at least two. The union and intersection counts then force a common
difference-two enlargement. Also no such subgraph can contain six
of the seven positions, counted with multiplicity. Its six slots
would all be used. Adjoining \(x,p,u,a,b,c\) leaves at most one
edge to the rest, which still contains the seventh contact. This
contradicts bridgelessness of \(H\).

### Seven distinct parts

**Theorem.** If the seven positions belong to seven distinct parts,
the two terminals can be saturated simultaneously.

Try the second reservation test for every \(i\). In each failure
a single restored subgraph cannot accommodate all seven positions,
so the other six split as two and four. The larger restored subgraph
\(C_i\) contains five of the seven positions including the reserved
one. It uses just one occurrence of that reserved variable. Any two
\(C_i\) share at least three of the seven variables and therefore
belong to a common difference-two enlargement. As six positions
are impossible, they must all contain the same five. The intersection
of \(C_i,C_j\), for different reserved variables, has difference two
by the same counting argument. Yet it has five designated slots and
at least two further slots since each of the two reserved variables
has degree at most one there. This contradicts its six slots.

### A single overlap between the two lists

**Theorem.** Suppose the two lists are internally distinct in parts,
and one part \(z\) meets both. If this is the only overlap, the
terminals can be saturated simultaneously.

Write the other three parts of \(W\) as \(i,j,k\) and the other two
of \(D\) as \(s,t\). Put \(L=\{i,j,k,s,t\}\). For each of \(i,j,k\)
the second test uses as its row all four other members of \(L\),
since both occurrences at \(z\) cancel. Assume all tests fail.
No difference-two subgraph contains \(L\). Otherwise the first test
reserving \(s\) would fail only by a split into two pairs. One
restored piece containing \(s\) and two of the three parts \(i,j,k\)
could merge with the subgraph on \(L\), and the other one containing
\(s,z\) and a remaining part could also merge with it. The resulting
union contains all seven positions, impossible. A single restored
piece in that first test already has six positions and is impossible.

Consequently for each of \(i,j,k\) the two restored pieces split
the remaining members of \(L\) into two pairs. Their maximal
difference-two enlargements remain distinct and each contains
exactly three members of \(L\), since sharing any further member
would merge them. The resulting triples of \(L\) cover every pair
except possibly \(s,t\), with no pair covered twice by different
triples. Exactly three triples are needed, as there are ten pairs
and at least nine are covered. The one missed pair leaves its two
members each incident with three covered pairs. This is impossible,
since each triple covers an even number of pairs at each member.

## Reversing a subgraph of difference three

**Lemma.** Suppose an incidence subgraph of difference three contains
all seven positions. Then both terminals can be saturated simultaneously, except
possibly when the only mark of \(G\) belongs to \(B\).

Take such a subgraph \(K\) maximal by inclusion in the original
incidence system. If \(y\) is among its variables, eight of its nine
slots have been used. Adjoining \(x,p,u,a,b,c\) leaves at most one
outgoing edge in \(H\). Thus the whole graph is covered, with the last
slot a mark on a variable of \(B\), giving the stated exception.

Otherwise the remaining two slots must lead to the exterior, since
the latter contains \(y\) and a single edge would be a bridge. Write
these edges \(z_i h_i\) with \(z_i\in K\cap B\). Both the inside and
the outside endpoints are distinct. A common inside endpoint would
have only one edge to the rest of the enlarged inside. Adding a
common outside endpoint to the inside would leave at most one edge
to the remaining exterior containing \(y\).

Reverse \(K\), making its triple vertices and \(a,b,c,x\) saturated.
The former variables are mixed. Take as ordinary triples all these
former variables except \(v,z_1,z_2\), retaining \(a,b,c\) as
variables but choosing \(x\) later. Prescribe \(b\ne c\). If the
row fails, a maximal inner tight piece \(L\) contains \(b,c\). Two of its
three spare slots occur toward \(p\). If \(a\in L\), the third is
toward \(u\). Adjoining \(x,p,u\) would then leave just the edge
\(uv\) toward the rest, a contradiction. Thus \(a\notin L\).
The third spare position of \(L\) lies on an edge \(tz\), with
\(t\in L\cap A\) and \(z\) a former variable of \(K\) outside \(L\).
Take an ordinary solution on \(L\), leaving its phase free.

If \(z\) is an ordinary inner triple, prescribe opposite bits on
its other two neighbors in the remaining inner system with \(L,z\)
deleted. The single-row test must pass, since a tight obstruction
could be adjoined to \(L\) with \(z\) as a new triple to contradict
maximality. Thus every phase of \(L\) remains possible. If \(z\)
is a crossing endpoint other than \(v\), its two inner bits need no
initial restriction. In both situations \(x\) is freely selectable.
After setting it, complement \(L\) if necessary to make \(p\)
isolated mixed. The same freedom holds if the original row \(b\ne c\)
succeeded.

If \(z=v\) and \(v\) is not a crossing endpoint, let \(j\) be
the other neighbor of \(v\) besides \(t,u\). It differs from \(a\)
by triangle exclusion. Choose a phase of \(L\) and a bit \(X\)
at \(x\) that make \(p\) mixed. To complete the mixed edge \(uv\)
require \(a+j=1+X+t\). Failure in the remaining inner system would
give a tight piece containing \(a,j\). It has two slots toward
\(u,v\). Its union with \(L,p,x,u,v\) then has at most one edge
to the rest of \(H\) containing \(y\), impossible. This solves
the inner edge. Whenever \(v\) is not a crossing endpoint and
\(x\) was free, simply choose \(X\) by odd parity on \(uv\).

If \(v=z_i\), use the path \(u,v,h_i\). In all cases take \(X=a\).
When \(z=v\), choose the phase of \(L\) after this to make \(p\)
mixed. The center contact of the path is now fixed. If it equals
\(X\), request a constant exterior pair at \(h_i\) and use exterior
complementation to set it to \(X,X\). Otherwise request opposite
bits in that pair. This gives odd weight with majority \(X\).
A mark at \(h_i\) can realize either parity and has enough slack.
When \(z\ne v\), or when there is no \(L\), the same choice of
\(X\) works.

The other crossing edges are mixed pairs. For each unmarked
exterior endpoint impose parity on its other two positions to meet
the path or edge rule. The exterior has \(B\) saturated, including
\(y\), and all ordinary triples except those at the crossing
endpoints. A single-row failure would adjoin a tight piece and
the corresponding exterior triple to \(K\) at unchanged difference.
A joint failure with neither individual obstruction would yield
a difference-two incidence subgraph containing all four contacts
of the rows. Indeed a violating all-tight subfamily then splits
both rows between the same two components. If one component has
difference two, the two rows must be even on every component and
thus both lie in that component. No higher excess permits a
violation. Adjoining this subgraph and both exterior triples would
again enlarge \(K\). These contradictions give the exterior
assignment. Its possible complementation preserves all parities
and finishes the proof.

## Six or more distinct parts, subject to one exception

**Theorem.** If at least six parts meet the seven positions, then
both terminals can be saturated simultaneously, except possibly
when the sole mark lies in \(B\) and the unique repeated pair lies
within one of the lists. For an internal repetition assume below
that there is no difference-three subgraph containing the seven
positions, by the preceding lemma.

If the repeat lies in \(W\), denote the remaining two positions by
\(i,j\). For equal values \(R,R\) on the repeat, require
\(R=d,\ i\ne j\). For opposite values on the repeat, require
\(i=j=d\). The two rows in each case are independent on part
variables and ensure (A). Joint failure would yield a
difference-two subgraph containing their supports. In the first
case this includes all positions. In the second case adjoining the
one missing part gives a difference-three subgraph containing
all seven. Both conclusions are impossible.

If the repeat lies in \(D\), the sum \(d\) is the bit of the
remaining part plus a fixed offset. We thus have five distinct
signed variables in (A). For any one of the five, reserve it and
require odd parity on the other four. Then set the reserved one
to the majority of those four. If a failure is witnessed by one
restored subgraph it has difference two and contains all five,
so adjoining the repeated part gives difference three on all
seven positions. In a split failure we have two difference-two
pieces through the reserved variable, each containing two of the
other four. Their maximal enlargements remain distinct and each
contains exactly three of the five specified variables. If all
five tests fail these triples would cover all ten pairs exactly
once. The number ten is not divisible by three, a contradiction.

The same five-variable argument applies whenever \(W\) has four
distinct parts and \(d\) is the signed phase of a fifth, and either
all seven positions occur in these five parts or just one further
part carries both canceled positions. In particular it includes
a triple of \(D\) in a single part.

## Further overlaps and triple occurrences

**Theorem.** If the four \(W\) parts are distinct and the three
\(D\) parts are distinct, then both terminals can be saturated
simultaneously, with the possible exception of a sole mark on
\(B\) and at least two overlaps. The same conclusion subject to
the sole-mark exception holds whenever exactly five parts meet
the lists, one of them three times.

Again exclude a difference-three subgraph containing all seven
positions. Suppose first that the two lists have two parts in
common. Reserving the private \(D\) part gives the row on \(W\).
In a failure it must split between two restored pieces of difference
two, since one piece could not contain all seven positions. Their
union has difference three and contains all seven positions,
already excluded.

For three overlaps, label the common parts \(1,2,3\), so that
\(d=w_1+w_2+w_3+\delta\) for a fixed bit \(\delta\).
When \(\delta=1\), reserve the fourth part without a row and choose
its bit by the majority rule, since
\(T=w_1+w_2+w_3\). Otherwise prescribe \(w_1=w_2=w_3\)
while reserving the fourth part. In a rank failure with a nonzero
combination on an all-tight shortened partition, two of \(1,2,3\)
lie together. Restoring the reserved phase produces a difference-two
subgraph. Adjoin the remaining one of \(1,2,3\) if absent. The
result would cover all seven positions with difference at most
three. In the only other possible failure, both rows are even on
all components and just one component has difference two after
shortening. All three common parts must be together, and restoring
the reserved phase or adding it as a singleton again gives a
subgraph of difference at most three. Thus we may set the fourth
bit opposite the first three, obtaining (A).

Finally suppose a part \(R\) contains three of the seven positions
and all remaining parts occur once each. For three or two positions
from \(D\), the five-variable reduction applies. For three from
\(W\), write \(q\) for the majority of the three bits, itself a
signed phase of \(R\), and \(j\) for the last bit. Require \(d=q\).
Require also \(j\ne q\) if the three are equal and \(j=q\) otherwise.
These two independent rows together touch all five parts, so the
two-row test succeeds. If just two positions of \(W\) are in \(R\),
their bits are equal or opposite. In the equal case call their
value \(q\), require \(d=q\) and make the other two \(W\) bits
different. This uses four singleton parts, since \(R\) cancels
in the first row. A difference-two obstruction together with \(R\)
would have difference three. In the opposite case equate the other
two \(W\) bits to \(d\), using independent rows meeting all five
parts. The two-row test again passes. Each assignment gives (A).

## A shared neighbor of the two branches

**Theorem.** Suppose \(p\) is cubic and \(a=b\). The terminal
alternative holds for every placement of marks. This result also
covers \(a=c\) after interchanging \(b,c\).

If \(a\) is marked, the shore \(x,p,a,u\) has cut \(pc,uv\).
Apply the cut reduction. The case where only \(c\) among \(a,c\)
is marked is treated in the last subsection. For now suppose
\(a,c\) are cubic. Write
\(m\) for the third neighbor of \(a\), and \(j,k\) for the other
neighbors of \(c\). In the orientation saturating \(x\) and
\(B\setminus\{u,p\}\), the path \(u,a,p,c\) has contacts
\[
                      (T,v),(m),(T),(j,k),
\]
where \(T\) is the bit at \(x\). This works if \(v+m+j+k=0\).
For \(v=m\) and \(j=k\), take \(T=1+j\). For \(v\ne m\) and
\(j\ne k\), take \(T=v\). Thus try this row with the ordinary
triples at the cubic vertices of \(A\setminus\{x,a,c\}\).
Suppose no ordinary assignment has the requested parity.

There are then two disjoint tight pieces \(C,D\) each containing
two positions of the list, counting repetitions. Label them so
that \(v\) is in \(C\). Choose each piece inclusion-minimal for
its designated pair inside the two disjoint pieces supplied by
the rank test. Thus if both designated positions are at one vertex
the piece is that singleton. Either the two
remaining slots are both free or both are edges to the exterior,
by bridgelessness after adjoining \(x,p,a,u,c\). In the latter case
the exterior contains \(y\) and at least one mark. Its two
attachment vertices \(h_C,h_D\in A\) are distinct since adjoining a
common endpoint would leave at most one edge to the part containing
\(y\). The exterior is connected since a separate component could
have only one attachment.

The two original assignments of \(C,D\) can be chosen independently.
In the exterior represent their outgoing bits by degree-one variables
when the corresponding triples are present. Two such variables admit
any relative parity, since a tight piece containing both would
need four spare slots. Complementation fits their absolute bits.
It follows that the two designated pair products are constant
and opposite in the pieces.

Here are two facts used in the reversed construction.

* If the two remaining slots are edges, the exterior with \(A\)
  saturated and \(y\) mixed admits at least three of the four
  complementary orbits on the bits at \(h_C,h_D\) and the free
  position of \(y\). Indeed each pair admits either parity. In
  the ordinary incidence system treat the position at \(y\) as
  a degree-one variable incident with the triple \(y\). A tight
  obstruction for \(h_C,h_D\) uses two positions at the attachments.
  It cannot include the artificial variable, which costs two
  additional slots. Thus it excludes the triple \(y\), and its
  last slot would give at most one edge to the nonempty rest
  containing \(y\). For a pair containing this
  artificial variable and one attachment, all three slots would
  already be used, leaving no room for the other attachment.
  Two complementary orbits cannot give both parities on every
  pair, because for their two representatives at least two
  coordinates change in the same way.
* In a reversed tight piece with the contacts \(v\) and one other
  prescribed contact at distinct vertices, fix the second input
  to a bit \(L\). When the third input may vary, the other pair
  at \(v\) admits at least two of the types
  \(AA=(L,L), OO=(1-L,1-L), H=\text{different}\).
  This follows from the three-contact identity. The conditional
  product mean between the two specified inputs, given the second,
  is \(-\sigma/3\) for the original fixed product \(\sigma\).
  Conditional on the off-pair the contribution is \(-1,1,0\)
  respectively, so at least two types occur. For \(\sigma=+1\)
  the type \(AA\) occurs, and for \(\sigma=-1\) the type \(OO\)
  occurs. Drop the temporary input at \(v\). Also recall that a
  reversed piece rejects a prescribed boundary triple only if
  all its original boundary triples have exactly that orbit.
  Indeed the probability of a prescribed spin triple \(s\) in
  reverse is
  \[
  \frac18\left(1-\frac13\sum_{i<j}s_i s_j
           \mathbb E_{\rm original}[z_i z_j]\right)
  \]
  by the pair identity and complementation symmetry. This vanishes
  only if all three signed products are always one. In particular
  any two input bits admit a choice of third input.

First suppose both remaining slots are actual edges. Reverse both
pieces and saturate the exterior \(A\) vertices as well as \(a,c\).
Use the mixed path \(p,x,u,v\) with contacts
\[
                      (a,c),(t),(a),\text{pair at }v .
\]
The exposed bit of \(y\) should be \(t\). For a heterogeneous
pair at \(v\), take \(c=a,t=1-a\). For a constant pair
\((1-a,1-a)\), take either \(c=a,t=a\) or \(c=1-a,t=c\).
These follow from the four-position path rule directly.

In the parallel layout \(C\) meets \(v,m\) and \(D\) meets \(j,k\).
The positions at \(v,m\) are on distinct vertices by triangle exclusion. In the second
fact above use \(L=a\). If type \(OO\) occurs, keep one such
assignment in \(C\). Both choices of \(c\) are accepted in the
reversed \(D\) at its first two inputs by some third input.
The resulting two exterior triples are in distinct orbits since
the bit at \(h_C\) is fixed but \(t\) differs. If \(OO\) does not
occur, the type \(H\) occurs and the product in \(C\) is positive.
The negative product in \(D\) means equal inputs \(c,c\) are
accepted for either third input. Again there are at least two
orbits, so one is accepted by the exterior.

In the crossed layout let \(C\) meet \(v,j\) and \(D\) meet
\(m,k\). First suppose \(v\ne j\). Use \(L=c\) in the second
fact and fix \(c\). The types \(OO,H,AA\) give respectively
\[
                 (a,t)=(c,c),(c,1-c),(1-c,c).
\]
If the product in \(C\) is positive then either \(OO\) or \(H\)
exists and gives equal inputs at \(D\), whose product is negative.
Both third inputs of \(D\) are possible. If the product in \(C\)
is negative and \(AA\) occurs, use the unequal inputs at \(D\)
with the same freedom. Otherwise \(OO,H\) occur. Use a common
accepted third input at \(D\) with the two equal inputs \(a=c\).
The two resulting orbits differ at \(t\) while this third input
is fixed. This always gives at least two orbits. If \(v=j\), the
third slot of \(C\) is an edge incident with that common vertex
and \(C\) is a singleton. Choose \(a=c\) and \(h_C=1-c\) to
obtain a heterogeneous pair at \(v\). The product in \(D\)
is negative and the same freedom at its third position applies.

It remains that the last two slots are free. The layout must be
crossed, since \(D\) with both \(j,k\) would have a single edge
out after adjoining \(c\). If \(y\) lies in \(C\), the cut at
\(C\) includes \(uv\) and separates \(x,y\), so the earlier
reduction applies. Thus \(D\) has its last position at \(y\)
and the last position in \(C\) is a mark.

If \(v\) is unmarked then \(v\ne j\), since a singleton
at \(v=j\) would have the third slot at the mark. Fix \(c\) and use the
crossed construction again. Each of two different types at \(v\)
gives a different \((a,t)\), and the mark at the remaining
position of \(C\) need only be met at an isolated mixed vertex.
The reversed \(D\) accepts at least one of the two different
orbits \((a,c,t)\).

Finally suppose \(v\) is marked. Instead saturate \(u,p\) and use
\(x\) isolated mixed. Reverse \(D\). If \(v\ne j\), keep the
original orientation of \(C\) except that \(v\) is made mixed.
Its unique internal neighbor is a mixed vertex with its two
other contacts saturated. The one-mark edge there permits
arbitrary choices of the bit at \(u\) and the phase of \(C\).
If \(m\ne k\), use the two mixed edges \(am,ck\), choosing an
ordinary solution in the reversed \(D\) with the free bit at
\(y\) denoted by \(t\), and keeping the off-pairs at \(m,k\).
One can set the bit at \(p\) opposite \(t\), then choose \(u\)
to complete \(am\) and the phase of \(C\) to complete \(ck\)
via \(j\). If \(m=k\) this vertex is the singleton \(y\).
Use \(u\ne p\), \(j=p\), and \(t=1-p\) for the path \(a,y,c\).

If \(v=j\), then \(C\) is a marked singleton and \(D\) has
negative product, so \(m\ne k\). Its reversed system has a choice
of constant off-pairs at \(m,k\) of the same bit \(L\) by the
three-contact identity. Set \(u=L,\ p=1-L\), using \(am\) as a
mixed edge and \(v,c,k\) as a mixed path, with the free mark at
\(v\) set to \(1-L\). Its list has majority \(L\) and odd weight.
Either exposed bit at \(x\) is possible, so it can match \(y\).
All paths in these constructions respect their input charges.

### The marked fourth neighbor

We finish the shared-neighbor theorem when \(c\) is marked.
Assume \(a=b\) is cubic, let \(m\) be the third neighbor of \(a\),
and let \(j\) be the neighbor of \(c\) other than \(p\). We have
\(j\ne u\) and \(m\ne v\). Work initially with \(p,u\) and
\(A\setminus\{a,c,x\}\) saturated. In any construction leaving
\(y\) separate from the named mixed paths, make its neighbors
different when needed. This single row is available because a
tight piece containing both would leave at most one edge out after
adjoining \(y\), as in the marked-\(p\) proof.

If \(j=m\), that vertex is unmarked. A mark would leave only
\(uv\) out of \(x,p,u,a,c,m\). Choose \(u\) so \(v\) is isolated
mixed, always possible after fixing its other positions. Use the
path \(a,m,c\), with center bit \(L\) denoting the contact at
\(m\) other than \(a,c\). If \(m=y\), set \(L=u\).
For \(L=u\) choose \(p=1-u\) and the mark at \(c\) equal to
\(p\). For \(L\ne u\) choose \(p=u\) and the mark equal to \(L\).
Both give odd weight with majority \(1-L\). With \(m=y\) the
two bits at \(x\) already differ, so take the common exposed bit
\(L\). Otherwise make \(x\) mixed and use the same exposed bit
at \(y\).

Now \(j\ne m\). If \(j=v\), it cannot be marked because
\(x,p,c,v,u,a\) would have just the edge \(am\) to the rest.
Use the mixed pairs \(am,cj\). These also work if \(j\) is
unmarked and different from \(v\), or if \(j\) is marked and
\(c,j\) are not both \(P\). The second pair accepts arbitrary
off-pair choices. If \(j\ne v\), choose \(u\) to leave \(v\)
isolated mixed. If \(j=v\), the bit at \(u\) is arbitrary. Choose \(p\) for \(am\), then the exposed bit
to make \(x\) mixed. A separate \(y\) accepts it by the row
above and \(y=j\) accepts it by the one-mark rule. For \(y=m\)
instead take \(p=1-u\) and set the common exposed bit equal
to the other saturated contact at \(m\). This gives odd
off-edge parity on \(am\).

It remains that \(j\ne m,v\) and both \(j,c\) are marked \(P\).
Write \(\ell\) for the other neighbor of \(j\). Here we use a
small local calculation, checked directly by Adjacent.py. Keep
\(A\setminus\{a,c,x\}\) saturated, including \(\ell\), and keep
the vertices of \(B\setminus\{p,u\}\) mixed. The vertices \(m,v\)
have two off-positions each, including a possible mark or the
exposed bit if \(m=y\). Given arbitrary ordinary off-bits, the
bit at \(\ell\), and a common exposed bit, the local vertices
\(x,p,u,a,c,j,m,v\) can be completed except possibly when
\[
 m,v\text{ are both unmarked},\qquad
 \text{the off-pairs at }m,v\text{ equal }
 (1-\ell,1-\ell),(\ell,\ell)\text{ respectively}.       \tag{B}
\]
Only three saturated sets on \(p,u,a,c,j\) are needed, namely
\(\{p,u\},\{a,c\},\{c,u\}\). The check uses path enumeration
from the 74 words with all mark charges, and allows either common
exposed bit. At \(m=y\) the specified bit is used both there
and at \(x\).

To avoid (B), take the ordinary triples off this configuration,
omitting \(y\). If \(m,v\) are unmarked, the ordinary variable
positions toward \(m,v\), together with \(\ell\) toward \(j\),
number at least four, even when \(m=y\). If every ordinary
assignment had all these bits fixed relative to \(\ell\) as in
(B), each of the corresponding single-row tests for the contrary
parity would fail. All the variables in these positions would
therefore belong to the same maximal tight piece as \(\ell\).
This contradicts the three available slots, counting positions
with multiplicity. Choose an assignment violating one prescribed
relation in (B). A separate \(y\) may now choose its exposed bit
to remain mixed, without any additional row. The local calculation
finishes the construction.

## Verification

Run `python -B Adjacent.py` with assertions enabled. The program is
standalone. It enumerates all allowed capacity words at mixed vertices,
checks all shared edge labels on the short paths and enforces the
input charges at marked positions. In the last calculation each of
\(m,v\) has four unmarked ordered pairs, two choices with a \(P\)
mark, and two with an \(N\) mark. Together with \(\ell,t\) this
gives \(8\cdot 8\cdot 2\cdot 2=256\) inputs. Exactly the four in
(B) fail all three displayed saturated sets. The proof excludes
those inputs by a choice in the exterior. The other checks cover the
local bit choices for the marked-\(p\) proof, the crossing and shared
paths, and rule (A). The incidence, cut and counting arguments are
proved in the text and are outside the scope of the finite tests.
