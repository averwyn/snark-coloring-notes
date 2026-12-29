# Fixed remainder parity can fail at a maximum cut

Let \(p:V(G)\to\{0,1\}\) be a maximum cut of a connected simple cubic
graph. Let \(M\) be its uncut edges, \(D\) their endpoints and
\(H=G-D\). Throughout this note \(M\) is an induced matching and
\(\delta(H)\ge2\). We seek edge bits with adjacent vertex sums unequal
and with every vertex of \(H\) having sum parity \(p\). Call this last
condition **prescribed remainder parity**.

* A 12-vertex example fails, with two square components of \(H\) and
  zero contact matrix. This is the smallest possible order for nonempty
  \(M\). Switching the maximum cut permits prescribed remainder parity
  in this graph but loses the induced matching condition.
* A 24-vertex graph has a unique maximum cut up to complementation.
  Prescribed remainder parity fails there. The graph has a Tait coloring
  and an unrestricted valid weighting.
* A triangle-free snark of order 120 and bipartite index 13 fails at
  one such maximum cut and succeeds at another. Both cuts have an induced
  matching and remainder minimum degree at least two. Here a snark means
  a connected bridgeless cubic graph without a Tait coloring. The example
  has two-edge cuts.

These examples obstruct a prescribed parity strategy. None refutes
existence of an unrestricted weighting.

## 1. The six terminal patterns

At a matching edge whose two terminals have color zero, each of their
two other neighbors has odd sum. A terminal of sum one has a zero
attachment and would meet sum one there. Sums zero and three cannot
share a common edge. Thus the only possible pairs of terminal sums are

* **ordinary**, zero and two, with uniform attachment bits 00 and 11,
* **corrected**, two and three, with three ones among the four
  attachments and the two bits at the sum-three terminal both one.

The latter terminal is **saturated**. Each of its contacts has sum one
and both other incident edges zero. There are two ordinary and four
corrected patterns. At a matching edge of color one complement every
bit and replace every sum \(s\) by \(3-s\). In particular a saturated
terminal there has sum zero, and the other two edges at each contact
have bit one. Contacts of saturated terminals of opposite colors cannot
be adjacent if their shared edge is one of those prescribed edges.

A component of \(H\) needs the sum of its incoming bits to equal the
number of its color-one vertices modulo two. This follows by summing the
vertex parities within the component. The same calculation applies to
any vertex subset on which parities are prescribed.

## 2. A smallest obstruction with zero contact matrix

Take two copies of \(K_{2,2}\), with parts \(X_1,X_2\) of color zero and
\(Y_1,Y_2\) of color one in each. Add a matching edge \(uv\) of color
zero. Join \(u\) to both copies of \(Y_1\), and \(v\) to both copies of
\(Y_2\). Add a matching edge \(zw\) of color one. Join \(z\) to the two
\(X\)'s of the first square and \(w\) to the two of the second. Each
square receives two contacts of each matching edge, so the matrix
counting contacts modulo two vanishes.

The displayed cut is maximum. There is a five-cycle through \(uv\).
A cubic graph cannot have exactly one uncut edge, as three times the
difference of the class sizes would be \(2\) or \(-2\). Moreover
\(|V(G)|\ge 2|M|+4|M|\) for any graph with the two indicated
structural conditions, since all the contacts are distinct. This gives
the order bound 12 when \(M\ne\varnothing\).

The vector of incoming parities at the two squares from \(uv\) is
\((1,1)\) in the ordinary case and a unit vector in the corrected case.
For \(zw\) it is \((0,0)\) or a unit vector, respectively. The vectors
must agree, forcing both edges to be corrected. One square then has
adjacent contacts from oppositely colored saturated terminals, a
contradiction.

A check of all cuts up to complementation and all \(2^{18}\) edge
assignments gives three maximum cuts with respectively 0, 16 and 16
solutions. Only the first has an induced matching. There are 72 valid
assignments without a parity condition.

## 3. The four-square graph F

Take two color-zero matching edges \(L_0L_1,R_0R_1\) and two color-one
matching edges \(S_0,S_1\). For each \((i,j)\in\{0,1\}^2\) add a square
\(C_{ij}=K_{2,2}\). Its two color-one vertices \(Y_L,Y_R\) meet
\(L_i,R_j\) respectively. Its two color-zero vertices each meet a
different endpoint of \(S_{i\oplus j}\). The two squares of fixed
\(i\oplus j\) form a diagonal. The contact matrix has rank one, with
the columns of \(L,R\) both all ones and those of the two \(S\)'s zero.

### Uniqueness of the cut

Compare an arbitrary partition with the displayed one. Write \(a_i,b_j\)
for the flip indicators of \(L_i,R_j\), and
\(t=[a_0\ne a_1]+[b_0\ne b_1]\). Call an \(S\) edge split if its two flip
indicators differ, and let \(u\) be their number. The gain on the four
matching edges is \(t+u\).

If \(r\) of a square's four terminal neighbors flip, the loss in the
square and its attachments is at least \(\min(r,4-r)\). A nonconstant
flip pattern inside the square costs at least two internal edges.
With an unsplit \(S\) edge whose ends have common flip indicator \(c\),
this bound is \([a_i\ne c]+[b_j\ne c]\). Summed over its diagonal it
is at least \(t\). With a split \(S\) it is \(1+[a_i\ne b_j]\).

For \(u=1\) the loss is at least \(t+2\). For \(u=2\) the loss is at
least four, and equality against the gain would require both \(t=2\)
and \(a_i=b_j\) for every pair, which is impossible. For \(u=0\) the
loss is at least \(2t\). Equality against the gain requires \(t=0\)
and no loss anywhere. Connectivity of the graph consisting of the
squares and attachments then forces a common flip throughout. This
proves uniqueness up to complementation and index four.

### Failure of prescribed remainder parity

An ordinary \(S\) contributes odd input to both squares on its diagonal.
A corrected \(S\) contributes odd input to one and even to the other,
and a saturated terminal has a contact at each square of that diagonal.
If either \(L\) or \(R\) is corrected, its saturated terminal meets a
square of each diagonal. Both \(S\)'s must then be ordinary to avoid
adjacent conflicting contacts. Each square consequently requires
different input bits from \(L,R\), giving four ones in total. A
correction on \(L\) or \(R\) gives at least five. Thus both are ordinary.
Their bits differ on exactly one diagonal, so the other would require
an \(S\) contributing even input to both squares. This is impossible.

### A two-terminal piece blocking saturation

Delete an edge \(Y_LX\) of one square of \(F\). Call the resulting
piece \(F^-\). Include one external bit in the sum of each exposed
vertex. Every partition of this piece loses at least four internal
edges if the exposed vertices have opposite colors, and at least five
if their colors agree. Indeed, restoring the edge proves the first
bound. In the second case it is useful to check that the deficit
in the closed graph cannot be five with this particular edge uncut.
Here is a direct check.

In fact, consider any cut of the closed graph whose deficit is at
most five. In the notation above, the total loss outside the matching
edges exceeds the gain by at most one. The case \(u=2\) cannot occur.
Its excess is at least \(2-t+\sum_{ij}[a_i\ne b_j]\), which is at
least two. If \(u=1\), the lower bound \(t+2\) must be attained.
On the split diagonal \(a_i=b_j\) in both squares. This gives either
two constant equal sequences or two nonconstant sequences. In the
constant case the unsplit diagonal contributes zero. In the
nonconstant case the two indicators disagree at both squares of
the unsplit diagonal. Thus each square's contribution to the bound
is at most one and equality holds in each. No internal square edge
can be uncut.

When \(u=0\), we have \(t\le1\). For \(t=1\) each diagonal must cost
exactly one, again ruling out even one internal uncut square edge.
For \(t=0\) the total loss is at most one and the same conclusion
holds. Hence the restored edge, which lies in a square, cannot be
uncut in a cut of deficit at most five. The independent cut check
also verifies both conditional minima directly.

For the displayed partition of \(F^-\), prescribe the original parities
on all square vertices. It is impossible that the external bit at
\(Y_L\) is one and its total is one. For otherwise its other bits are
both zero. The external bit at \(X\) must be zero, since a one would
restore an assignment of \(F\). Neither color-zero vertex of this
opened square can be a contact of a saturated \(S\) terminal, because
each has a zero on one of its other edges. Thus this diagonal's \(S\)
is ordinary. If \(L\) or \(R\) is corrected, the other diagonal's
\(S\) must also be ordinary by the old conflict argument there. In that
case the three intact squares need different \(L,R\) bits, and the
opened square receives at most one more one from those edges, since its
\(L\) bit is zero. This contradicts the lower bound of five. If \(L,R\)
are ordinary, the intact square of the opened diagonal forces their
bits to differ there, leaving an impossible pair of even contributions
on the other diagonal.

For use next to an external terminal, also replace the attachment from
\(L_i\) to this \(Y_L\) by a cube with an edge removed, joining its two
degree-two vertices to the old ends. Call the resulting 32-vertex
piece \(B\). The added cube is bipartite with the two exposed vertices
in opposite classes, so it preserves the partition bounds by the
existence of an odd path between the old ends. Orient the cube so all
its edges and attachments cross. It has four color-one vertices, so
its two boundary bits must agree under prescribed remainder parity.

The impossibility just proved for \(Y_L\) persists in \(B\). Indeed an
exterior bit one and total one would give bit zero on the attachment
into the cube and hence also at \(L_i\). By Section 1, this terminal
has even sum. Contracting the replacement to a single zero edge then
preserves all required comparisons, giving the forbidden case for
\(F^-\). This extra cube keeps the degree in the remainder at least
two when \(Y_L\) itself is attached to a new matching terminal.

## 4. A snark example

### A Petersen piece

View the Petersen graph as the disjointness graph on the two-subsets
of \(\{0,1,2,3,4\}\). Replace each of the four vertices containing
4 by a bipartite piece. Use \(K_{2,3}\) for three of them and the
three-dimensional cube minus vertex 0 for the fourth, numbering cube
vertices by binary strings. Use the three degree-two vertices of each
piece for the old external edges. In the cube delete the additional
edge \(f=3\text{--}7\), leaving two ports. This graph \(Q^-\) has
order 28. Place the six surviving Petersen vertices in color zero
and the three original contacts of each expansion in color one. The
three original edges between disjoint pairs of surviving vertices are
the only uncut edges.

The Petersen graph has bipartite index three. It has twelve five-cycles
with each edge on four, so three edges are needed, and the independent
star gives equality. Each of our expansions is connected even after
the deletion of \(f\). For any cut, each expansion with a positive
internal deficit can be replaced by a single vertex losing at most
one external edge. Each with zero deficit has all three contacts of
one color and can be contracted preserving all external losses.
The four operations are independent. Hence \(Q^-\) has deficit at
least three. In case of equality, the two ports must have opposite
colors. Indeed the remaining cube piece consists of a six-cycle
and a two-edge path via vertex 7 connecting two vertices of that
cycle. Every internal edge lies on an even cycle, so a positive
internal deficit would be at least two, making contraction strictly
improve the cut. Thus the piece is properly bipartitioned.

### The graph and its maximum cut

Start from a \(K_4\) with opposite uncut edges \(A_0A_1\) of color
zero and \(B_0B_1\) of color one. In the three positions
\(A_iB_j\) other than \((0,0)\), replace the edge by a cube minus
an edge with its attachments. Choose the orientations making all
these edges cross. In position \((0,0)\) insert, in series,

\[
                  B,\qquad Q^-,\qquad \overline B.
\]

Here \(\overline B\) is a second copy with the colors complemented
and the order of its ports reversed. The two distinguished
\(Y_L\) vertices meet \(A_0,B_0\), respectively. The four connecting
edges all cross. The order is \(4+3\cdot8+2\cdot32+28=120\).

Every substituted piece of baseline deficit \(d\) has deficit at
least \(d+1\) if its two ports have the same color. With all joining
edges crossing and every piece at baseline, the old ends of a series
replacement must have opposite colors. Thus the total deficit is
at least the sum of the baselines plus that of the induced cut on
\(K_4\), which is at least two. The displayed partition attains
\(4+3+4+2=13\). The uncut edges form an induced matching. Each
remaining vertex has at most one neighboring terminal.

The graph is simple, cubic, triangle-free and bridgeless, as also
verified by direct deletion of every edge in the script. It cannot
have a proper three-edge-coloring. On the two-edge boundary of
\(Q^-\) the colors would agree by parity, so restoring \(f\) would
give a proper three-edge-coloring of the expanded Petersen graph.
Each three-edge boundary of a substituted vertex would have three
different colors, again by parity, giving a Tait coloring of the
Petersen graph. The script also checks this last impossibility
directly.

### Failure and a successful switch

Write two binary \(2\times2\) arrays with entries the bits sent from
\(A_i\) and from \(B_j\) into the replacement of position \((i,j)\).
The three simple cube replacements force equality of these entries
outside \((0,0)\). If both matching edges are ordinary, one array is
constant by rows and the other by columns, with different values on
their two lines. They differ in two positions. If both are corrected,
one array contains three ones and the other just one. Thus exactly
one label must be corrected. If it is the \(A\) label, its saturated
row consists of two ones. In that row one entry of the ordinary
\(B\) array is zero. That discrepancy can only occur at \((0,0)\).
So \(A_0\) is saturated. If the corrected label is \(B\), the same
argument forces \(B_0\) saturated. Both cases contradict the blocking
property of the corresponding 32-vertex piece.

A different maximum cut succeeds. Flip \(A_1,B_1\) and the entire cube
in position \((1,1)\), leaving everything else unchanged. The two
uncut root edges are replaced by the attachment at \(A_1\) in
position \((1,0)\) and the attachment at \(B_1\) in position \((0,1)\).
Both structural hypotheses remain true. The script contains a full
180-bit weighting for this switched cut, verified directly on its
edges. Its only parity changes occur at three matching terminals.

## Reproduction

Run `python -B ObstructionCheck.py` in this directory, using Python
3.10 or later with assertions enabled. The script uses the standard
library only. Vertex indices start at zero. Witness bits use increasing
lexicographic order of pairs \((u,v)\) with \(u<v\). The checker
enumerates maximum cuts for the 12- and 24-vertex examples and
tests the four-square boundary patterns. Its 120-vertex checks are
local cut and parity certificates, graph structure checks and a
direct test of the switched witness. The argument above composes
the local statements. There is no exhaustive search of all cuts
or weightings on 120 vertices.

### Two-port tables of the 32-vertex piece

Run `python -B R32.py` with [ObstructionCheck.py](ObstructionCheck.py)
alongside it. Let \((a,b,x,y)\) give the two exterior bits followed
by the resulting two port sums in order \(Y_L,X\), vertices 8 and 10.
The exterior bits count toward the sums. Comparisons on the two
external edges are left to the caller.

The checker first verifies that the optimal partition of this piece
is unique up to complementation. Its conditional deficits are four
for opposite port colors and five for equal ones. Under the prescribed
parities on vertices 8 through 31, its exact table consists of
\[
             (0,1,1,2),\ (1,0,3,0),\ (1,0,3,2),\ (1,1,3,2).
\]
Without prescriptions it realizes all 36 theoretically possible
states except \((0,0,2,2)\) and \((1,1,1,1)\). Thus for fixed external
bits and one forbidden sum at each end there is always a choice.
At least two sums remain at each end before the two exceptional
rows are considered.

For completeness, at each of the four terminal labels the checker
tests all 32 assignments on the matching edge and four attachments.
Exactly 20 survive the matching-edge comparison. For each combination
of these four local choices, the three intact squares can be checked
separately by their 16 internal assignments. The cube is summarized
over its 11 internal and two attachment bits, keeping one assignment
for each pair of attachment bits and pair of contact sums. Those
four numbers determine all comparisons with the rest. Finally the
three edges of the opened square and the two exterior bits have
32 assignments. The program independently sums the 47 internal bits
of a witness for every reported row, checks all internal comparisons
and prints the four parity-preserving witnesses in lexicographic edge
order.
