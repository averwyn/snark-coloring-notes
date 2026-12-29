# Three of the seven positions on one tight part

Use the setting of FiveContacts.md, with \(H\) bridgeless,
\(x\in A\), \(p,u,v,y\in B\) distinct, \(p,x,u,v\) a path in that
order, \(u,v,p\) cubic, and \(uv\) the exceptional edge. In the system
on \(A-\{x\}\) retain the ordinary triples away from \(p,u,v,y\).
Write the seven positions as
\[
                      b,c,\ i,\ j,k,\ Y,Z
\]
at \(p,u,v,y\), respectively. In the tables lowercase \(y,z\) name
the last two positions, not their vertices. A part means a maximal
tight part in this system. The order of a mixed path counts vertices.

**Theorem.** If a part contains three of these seven positions, either
the exit \(r\) can be saturated or its minority type has capacity at
least three. No restriction on the number of other repeated contacts
or on subgraphs of differences two and three is needed.

## A finite reduction

Contract the parts using any saturated boundary patterns as in
RepeatedW.md. Each part has three spare positions. No part contains
\(Y,Z\), since adjoining the terminal \(y\) would leave at most one
edge out to the rest of \(H\). Nor can one contain \(b,c,i\), since
adjoining \(p,x,u\) would leave just \(uv\). Similarly \(i,j,k\)
are impossible on one part, by adjoining \(u,v\). Positions with
different names may lie on the same vertex.

For each part meeting the seven positions choose one of the following
lists of allowed spins.

* For a singleton position use both spins.
* For two positions choose a pattern making them equal if available.
  Otherwise they are forced opposite. By fact 1 of RepeatedW.md their
  two opposite spins can then be set **independently** of the third
  spin of that part. Both orientations remain available while the
  third spin is fixed.
* For three positions choose an all-equal pattern if available.
  Otherwise at least two different minority positions occur in
  patterns. Indeed a unique minority position would make the three
  spins rigid up to complementation even in ordinary assignments,
  so the rigid triple lemma of Fixed gives a pattern equating the
  minority and another spin, a contradiction. Choose two such
  minority positions and require opposite spins there while the
  third is arbitrary. All four resulting lists are available.
  This part has no other attachment in the system.

Call the positions meeting a part a block. A model is a partition into
blocks, with either equality throughout a block or a specified opposite
pair and an unrestricted third spin when present. For triples we retain
only the selected lists. For each singleton and each equal two-position
block record one spin. Each recorded spin represents a separate phase.
The spins in the other blocks can be chosen after all recorded spins
have been fixed by an ordinary solution, by the preceding observations.

For the local test we initially keep all seven contacts saturated.
We accept an assignment in either of two cases.

1. The mixed path \(p,x,u,v\) with lists
   \((b,c),(t),(i),(j,k)\) works with a spin \(t\) accepted by the
   isolated mixed \(y\). This saturates \(r\) at \(t\).
2. \(Y=Z=-X\), the triple \(X,b,c\) is nonconstant, and the mixed
   edge \(uv\) with lists \((X,i),(j,k)\) works. Saturate \(x\)
   at \(X\), giving the minority witness of capacity three as in
   FiveContacts.md.

For each model project the successful spin lists onto the recorded
spins. The complement of this projection consists of the bad lists.
If there are no bad lists, we are done. We are also done if for some
recorded spin no two bad lists differ at just that spin. Indeed we can
leave its phase free. Shorten every ordinary triple meeting it by
removing the occurrence and require a split on the other two positions.
Every nonempty ordinary row set had at least two more phases than rows
before shortening, by maximality of the tight parts. Hence the forest
rule applies, and both settings of the reserved spin are possible with
the other recorded spins unchanged.

TripleContacts.py checks this test on every labeled partition subject
to the three exclusions above and the existence of a block of size
three. It tests mixed paths by enumerating their edge spins and
requiring alternating sums of magnitude one. There are 310 partitions
and 3344 models, of which 3300 pass. The remaining 44 models have
12 forms under independent interchanges of \(b,c\), of \(j,k\),
and of \(Y,Z\). Ten are in the table below, with two additional
rows for alternative constructions. We treat the other two forms
separately.

## Ten forms with blocks of sizes three, two, two

The columns give the blocks, the specified opposite pairs, the
contacts made mixed, the seven spins in order \(bcijkyz\), and the
four spins in order \(t,px,xu,uv\). All other contacts stay saturated.
Each mixed contact faces a saturated vertex among \(p,u,v\). In
each row \(x,y\) are mixed with exposure \(t\). Thus the table gives
saturation of \(r\). The two rows with lowercase labels are only
used as alternatives to the preceding rows.

    No.   Blocks       Opposite      Mixed   bcijkyz   t,px,xu,uv
    1     bc ijy kz    bc kz         bc      ------+   --++
    2     bc iy jkz    bc jk         bc      --+-++-   --+-
    3     bc iy jkz    bc iy         i       -+-++++   -+--
    4     bcj iy kz    iy            i       --+-+-+   -+++
    5     bcy ij kz    bc kz         i       -+-+--+   -+--
    a     bcy ij kz    bc ij kz      .       -+-++--   +-+-
    6     bcy iz jk    bc jk         jk      -+-----   +-+-
    7     bi cy jkz    bi cy         bc      --+--+-   +--+
    8     biy cz jk    by cz jk      jk      -----++   -++-
    9     bjk cy iz    cy iz         i       --+--+-   -+++
    10    bjy cz ik    by cz         i       --+--++   -+++
    b     bjy cz ik    by cz ik      .       -++--+-   -+-+

The following arguments justify the availability of the listed
boundary conditions. The three-position block is independent, so its
spins can be set as listed. It remains to deal with two parts, each
with two specified positions.

**One or two switches.** In rows 3, 4, 7 and 9, each mixed contact
is one member of a forced opposite pair. Apply the switch lemma of
Section 13 of Fixed to this contact, asking for equality. Its mixed
outcome is forced. The contact receives a spin opposite to the other
member, which stays saturated. The third contact of that part stays
saturated also. In rows 5 and 10 the switch is instead on \(i\)
in an equal pair \(ij\) or \(ik\), asking for opposite spins.
The vertices are distinct by triangle exclusion. If the saturated
outcome is possible use row a or b, respectively. Otherwise use the
mixed outcome of row 5 or 10. For the two parts now in use, with the
switched patterns where relevant, the single-row rule and complementation
set their phases at the two listed orientations. This works also for
the simultaneous switches in row 7.

**One reversed part.** In rows 1 and 2 reverse the part containing
\(b,c\), and in rows 6 and 8 the part containing \(j,k\).
The chosen pair is forced opposite. By fact 3 of RepeatedW.md
take equal constant off-pairs at its two contacts. They are now
mixed and may receive the same spin from a saturated \(p\) or \(v\).
The third contact is distinct by the balanced-piece theorem. If it
carries a mark it remains isolated mixed. If its last edge reaches
a marked vertex, choose that mark to make the edge mixed. Its sole
mark charge fits on the resulting two-vertex path. Otherwise the last
edge goes to an ordinary triple \(d\). Omit this triple and impose on its
other two positions the product opposite to the off-pair product
at the last contact, making the joining edge mixed. These two phases
are distinct by maximality, so the single-row rule applies after
removing the reversed part and \(d\). The remaining two-position
block can take the listed orientation by complementing this exterior.
Separately orient the reversal to supply the common spin of its two
mixed contacts. This preserves the off-pair product.

The switched parts have internal paths of order at most three and
the reversed part only isolated mixed vertices before its attachment.
All mixed paths meet the required bounds. The table entries, including
the two alternatives, are checked by direct sums in TripleContacts.py.

## Form A

The blocks are \(bj,cik,y,z\), with equal spins in each of the first
two blocks in the chosen model. Write \(b=j=D\). The two vertices
at \(i,k\) are different since \(u,v\) are adjacent. Apply the switch
lemma at \(i\) asking for the opposite product with \(k\).

If a saturated pattern with \(i=-k\) is available, impose \(Y=Z\)
by one row. For \(Y=D\) take the original all-equal pattern in
\(cik\) at \(D\). For \(Y=-D\) orient the opposite pattern at
\(c=-D\). Both pass the local test. Otherwise make \(i\) mixed,
receiving \(U\), with \(k\) saturated at \(-U\) and \(c\) saturated.
Split \(Y,Z\) by one row and saturate \(u\) at \(U\). Then \(v\)
is mixed, and the edge \(px\) works with \(t=-Ubc\), accepted
also by \(y\).

## Form B

The blocks are \(b,c,iy,jkz\), with \(i=Y\) and \(j=-k\).
We can suppose \(j,k\) forced opposite in all patterns. Indeed an
all-equal pattern would have been preferred. A third possible
minority position in the triple would allow the choice of a pair
involving \(Z\), giving a model outside the twelve forms.

Reverse the part of \(j,k\) as in the table, with equal constant
off-pairs at these contacts. Saturate \(v\) at \(V\), which can be
chosen by orienting the reversal. The remaining contact at \(Z\)
has an off-pair of product \(\rho\), unchanged by complementation.
Its mixed edge to \(y\) uses \(t=-\rho Y\). Impose \(bc=-\rho\)
by a single row. For \(\rho=-1\) take \(V=b\), and for \(\rho=1\)
take \(V=Y\). The mixed path \(p,x,u\) has lists
\((b,c),(t),(Y,V)\) and works in both cases. This finishes the proof.
