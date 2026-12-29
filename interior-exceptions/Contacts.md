# Where a remainder deviation is necessary

Let a cut of a cubic graph have an induced matching of uncut edges.
Its endpoints are the terminals. The remaining induced graph is \(H\).
A vertex of \(H\) adjacent to a terminal is a contact. A weighting by
bits is valid if the sums at the ends of every edge are different.
A deviation means that the parity of the sum differs from the side
of the cut. Throughout, both terminals and the vertices of \(H\)
outside the stated restrictions are allowed to deviate freely.

## 1. A twisted piece with opposite transmitted bits

Write \(B\) for the bipartite graph on \(x_0,x_1,x_2\) of color zero
and \(y_0,y_1,y_2\) of color one, with edges
\[
 x_0y_0, x_0y_1, x_0y_2, x_1y_0, x_1y_1, x_2y_0, x_2y_2.
\]
Use two copies, numbered 0 and 1. Add two matching edges
\(L_1L_2\) of color zero and \(R_1R_2\) of color one. Join each \(R_i\)
to \(x_i\) in both copies. Join \(L_i\) to \(y_i\) in copy 0 and
to \(y_{3-i}\) in copy 1. In copy 0 delete the central edge
\(x_0y_0\). Call the resulting two-port graph \(T\), with the two
freed incidences at \(x_0,y_0\). It has 16 vertices and 23 internal
edges.

Its minimum internal cut deficit is two, with a unique optimal cut up
to complementation. Indeed each matching edge lies on two five-cycles,
one via each block. In a block the paths used are
\(y_1x_0y_2\) and \(x_1y_0x_2\). Only the two matching edges occur
twice. Thus attaining cost two requires precisely these two edges to be
uncut. The prescribed partition realizes the minimum, and connectivity
gives uniqueness. In particular equal colors at the two ports cost at
least three. The closed graph obtained by restoring the chord is simple,
cubic, triangle-free and bridgeless. Internal edges of a closed block
lie on squares. The matching and attachment edges lie on the indicated
five-cycles, and the two neighbors of each terminal outside its
matching edge lie in different blocks.

**Transmission lemma.** At the prescribed partition suppose the four
vertices \(x_1,x_2,y_1,y_2\) in each block have their prescribed
parities. In a valid weighting the two exterior bits of \(T\) must
differ. This does not assume a parity at either port or at either
central vertex of the intact block.

At a color-zero matching edge, sum one would send zero to a contact of
odd sum, forcing an equal sum there. Sums zero and three cannot share
an edge. Thus the only pairs are zero and two or two and three. In
the first case the attachment pairs are 00 and 11. In the second, one
end has sum three and the four attachments include three ones. Call
the second case corrected. Complement all bits for the color-one edge.
The two entering bits at \(y_1,y_2\) in each block therefore contain
at least one one. Those at \(x_1,x_2\) contain at least one zero.

The vertex \(x_0\) cannot have sum one, since both neighboring \(y_i\)
for \(i=1,2\) would need sum three, forcing two incident ones. It
cannot have sum three, since both \(y_i\) would then have sum one
and both of their attachment bits would be zero. Thus \(x_0\) is
even, and symmetrically \(y_0\) is odd. This argument uses neither
the central edge nor its replacement bits.

If the port bits were equal, restoring the chord with their common
bit would preserve both endpoint sums, which differ by parity. Each
closed block now requires odd total input since it has three odd
targets. An ordinary matching edge contributes odd input to both
blocks, and a corrected edge contributes odd input to one and even
to the other. Hence both labels must be corrected. The terminal of
sum three at \(L\) forces the other two edges at each of its contacts
to zero. The terminal of sum zero at \(R\) forces those at each of
its contacts to one. The two contacts must have different indices
in each block, to avoid prescribing both bits on \(x_i y_i\).
The transposition at just one of the two blocks makes this impossible.

### Two explicit internal assignments

Let \(t\) be the bit entering \(x_0\) of the open block and use
\(1-t\) at \(y_0\). For the first two columns use the listed order
of the seven block edges, skipping the chord for block 0. Then give
the bits at \(L,R\) and the eight attachments, in terminal order
\(L_1,L_2,R_1,R_2\), block 0 before block 1 for each terminal.

| \(t\) | Block 0 | Block 1 | Matching | Attachments | Sums at \((x_0,y_0)\) of block 0 |
|---|---|---|---|---|---|
| 0 | 000100 | 0001000 | 11 | 01111100 | \((0,1)\) |
| 1 | 011101 | 0111100 | 00 | 00110010 | \((2,1)\) |

Both rows preserve all block parities and satisfy all internal
comparisons. A complete computation allowing arbitrary central sums
and fixing only the eight designated contact parities gives exactly
\[
(0,1,0,1),\ (0,1,0,3),\ (0,1,2,3),\ (1,0,2,1)
\]
in the order (first bit, second bit, first sum, second sum).

## 2. A snark family forcing linearly many contact deviations

Use the 24-vertex four-square graph \(F\) and the opened square
described in Section 3 of [FixedParity.md](FixedParity.md). Its
ports are \(A=Y_L\) and \(B=X\), colors one and zero. Let \(U\) be
the terminal originally attached to \(A\). In the 32-vertex piece
of that note the attachment \(UA\) has a cube with an edge removed
inserted into it. Instead put **two copies of \(T\) in series**,
with the order
\[
  U,\ y_0^{(1)},\ x_0^{(1)},\ y_0^{(2)},\ x_0^{(2)},\ A .
\]
The three joining edges are \(U y_0^{(1)}\),
\(x_0^{(1)} y_0^{(2)}\), and \(x_0^{(2)} A\). All three cross.
Call the new 56-vertex piece \(W'\).

Every copy of \(T\) has conditional deficit at least two plus
one if its port colors agree. Thus its insertion in an edge adds at
least two to the deficit projected onto the graph before insertion.
Indeed, if the old ends have equal colors, at least one new joining
edge is uncut or the ports agree. The same argument composes in series.
By the four-square conditional bound, \(W'\) has cost at least eight
plus one if \(A,B\) have the same color. Cost eight is attained only
in the indicated partition up to reversal. The projected four-square
partition must be optimal, its former edge \(UA\) must cross, and
each copy must be optimal with all joins crossing.

**Blocking at the exposed contact.** In the intended use, the external
neighbor of \(A\) is a terminal. Thus every square vertex of \(F\)
is still a contact, including \(A\). The eight designated contacts
of each inserted \(T\) also remain contacts. If all contacts have
their prescribed parities, the two copies transmit opposite bits
in turn. The three joins therefore have bits \(c,1-c,c\) for
some \(c\). Suppose the exterior bit at \(A\) and its sum were
both one. Then \(c=0\). The terminal \(U\) sees two odd sums,
including the first \(y_0\) port by the transmission lemma's central
parity argument. Its incident zero excludes sum three, and sum one
is impossible. Consequently replacing the two copies by the original
edge of bit zero keeps the comparison at that edge. This gives the
forbidden open four-square assignment proved in Section 3 of
[FixedParity.md](FixedParity.md). In particular a color-zero external
terminal cannot be saturated at \(A\). Complementation gives the
color-reversed statement. The argument does not require connectedness
of the remainder inside either inserted piece.

**Theorem.** For each \(m\ge1\) there is a triangle-free snark on
\(240m+50\) vertices, with bipartite index \(34m+3\), such that
at every maximum cut every valid binary edge weighting has at
least \(m\) deviations at contacts. The other vertices are completely
unrestricted. Equality holds at each maximum cut, with no noncontact
deviations in \(H\), and with the exceptional contacts in distinct
components of \(H\).

Take the graph of *Parity changes away from uncut edges in
triangle-free snarks* ([construction](BeyondEndpoints.tex)), replacing
its \(4m\) copies of the 32-vertex piece by \(W'\). Equivalently
start from \(2m\) copies of the six-vertex block in a ring. A matching
edge \(e_i\) on side \(i\bmod2\) connects blocks \(i,i+1\) cyclically.
Its terminals attach to corresponding \(y_1,y_2\) in both blocks
when \(i\) is even and to corresponding \(x_1,x_2\) when it is odd.
Insert \(W'\) in every attachment entering an odd-indexed block, with
\(A\) facing the terminal. Complement the piece at a color-one
terminal. Delete the central chord in block 1 and splice the graph
there to the 50-vertex Petersen expansion obtained by replacing every
vertex by \(K_{2,3}\), deleting one internal edge of an expansion
and joining the old ends in pairs.

The usual two-edge splice preserves simplicity, triangle-freeness and
bridgelessness here. A cycle through a deleted edge can be rerouted
through the other side, and a triangle cannot cross a pair of joining
edges with four distinct ends. The Petersen part excludes a Tait
coloring, since the two joins must have the same color and every
three-edge boundary of an expanded vertex must have three different
colors. The cut argument of the cited construction applies verbatim
with a cost of eight in place of four. The ring without its chord
has unique optimum up to reversal, of cost \(2m\), by the same
five-cycle count used above. The expanded Petersen part costs at
least three even after deleting its chosen edge, by contracting
each expansion to a single vertex. Its optimum cuts before deletion
are precisely the lifts of the five unoriented optimal Petersen cuts.
An optimal combined cut must make both joins cross, so the deleted
Petersen edge can be restored crossing as well. The resulting order
is \(16m+4m\cdot56+50\) and the cost is \(2m+4m\cdot8+3\), with
ten oriented maximizing cuts.

Every inserted copy of \(T\) adds two uncut edges whose four terminal
ends are independent of all other matching endpoints except their
mates. The two central vertices used for joining the copies had no
neighboring terminals inside the copies. The first \(y_0\) gains
exactly one, namely \(U\), and \(A\) has only its external terminal.
All previous contact and matching conditions therefore persist. The
uncut edges form an induced matching and \(H\) has minimum degree
two. After the terminals are removed, both opened blocks in the
series remain attached to the component of the opened square.
Each intact block of a copy of \(T\) is its own additional component,
and the new two matching columns in that copy are zero modulo two.
The original column incidences retain their parities, since \(U\)'s
new neighbor is in the old component of the cube. Relative to the
original \(14m\) components and rank \(4m\), this gives \(22m\)
components and the same rank.

Group each even block with the four pieces reached along its two
incident labels. These groups are disjoint. If all contacts in one
group retain their parities, both labels must be ordinary. For example,
at a color-zero label both neighbors of each terminal off its label
have odd sums, so sum one is impossible. Sum three is excluded by the
blocking property at \(A\). The only remaining pair is zero and
two. The color-one case follows by complementing. Both labels send
opposite bits to the even block, one at each pair of contacts. The
same two-neighbor argument as in the transmission lemma forces the
two central vertices to keep their parities, even though no condition
was imposed there. The total entering bit sum is then even, against
three odd targets. This gives the required lower bound.

To attain it, use the explicit assignments from the cited construction.
In each old cube the two joining bits were equal by parity. Call
their common bit \(c\). In the normalized orientation use the two
rows above with \(t=1-c,c\), respectively. The joins have bits
\(c,1-c,c\). The vertex \(U\) cannot have sum one, so its new
neighbor of sum one is compatible. The other two joins have
opposite parities across them. In a complemented piece apply this
construction after complementing the local bits, then complement back.
All previous sums outside the cube survive. Only the old \(m\) contacts
\(y_1\) of the even blocks deviate in the remainder, as claimed.

## 3. A graph that forces a noncontact deviation

Begin with \(K_4\) on \(A_0,A_1\) of color zero and \(B_0,B_1\)
of color one. Replace each of its four crossing edges by a cube with
an edge removed, joining the two exposed vertices to the old ends.
Choose the orientation so that the two new joining edges cross.
The order is 36. The cut is maximum of deficit two by projection onto
\(K_4\), since each replacement contains an odd path between its
old ends. The two uncut edges form an induced matching. Each of the
four components of \(H\) has two contacts.

**Claim.** For this cut it is impossible to confine all remainder
deviations to contacts, even with no bound on their number.

Let \(a_{ij},b_{ij}\) be the bits sent from \(A_i,B_j\) into the
cube replacing \(A_i B_j\). The two contacts are nonadjacent. If all
noncontacts keep their parities, a deviating color-one contact must
have sum zero. Sum two would force both its internal neighbors to have
sum zero, forcing its own sum to be at most one. Symmetrically a
deviating color-zero contact must have sum three. Thus the first
kind of deviation requires \(a_{ij}=0\) and the second requires
\(b_{ij}=1\). The sum of the incoming bits modulo two equals the
number of deviations modulo two because the cube has four vertices
in each color. Consequently two deviations are impossible. For every
cell \(a_{ij}\le b_{ij}\), and inequality requires exactly one
deviating contact.

The row sums of \(a\) differ, since the two terminals \(A_i\) have
different sums and share a matching edge. Likewise the column sums of
\(b\) differ. If some \(A_i\) has sum one, every zero it sends must
enter a deviating contact, since an odd contact receiving zero has
sum one. Thus row \(i\) of \(b\) consists entirely of ones. The
two column sums of \(b\) must then be one and two. One of the \(B_j\)
therefore has sum two. Every one sent by this \(B_j\) must enter a
deviating contact, for an even contact receiving one has sum two.
At the intersection of this row and column both contacts would have
to deviate. This is impossible. By symmetry, exchanging the two
labels and complementing bits, no \(B_j\) can have sum two either.

Now at least two entries of \(a\) are one, since zero or one would
give equal row sums or an \(A_i\) of sum one. Symmetrically at most
two entries of \(b\) are one. Thus \(a=b\) with exactly two ones.
Different row sums force equal column sums, the desired contradiction.

A checked valid assignment with just one noncontact deviation is
included in [Cube36.txt](Cube36.txt). This finite example concerns
the displayed maximum cut only.

## 4. Reproduction

Use Python 3.10 or later with assertions enabled. Run
`python -B Twisted.py` and `python -B Cube36.py`. The former uses
the three earlier construction files named in its header and checks
all ten orientations for each listed parameter. The latter uses
the standard library alone. For both tools the optional `--write`
flag saves witnesses in their directory. Use
`python -B Twisted.py --m 1 --write` for [Twisted290.txt](Twisted290.txt).
The scripts examine all 20 states per matching edge and all local
internal edge choices for their small boundary tables. The symbolic
proof applies to every positive parameter. The examples preserve the
possibility of one deviation per component and do not resolve that
general question.
