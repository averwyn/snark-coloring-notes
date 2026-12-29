# Saturated boundary vertices for a crossed defect

Use the crossed layout of Cross.md. The tight pieces \(T_i\)
have positions \(d_i,e_i,z_i\) facing \(u,v,h_i\), respectively.
The designated vertices \(d_i,e_i\) are distinct by triangle
exclusion. The region \(U=T_1\cup T_2\cup\{u,v\}\) is unmarked.

**Theorem.** There is an assignment of \(U\) in which both
\(z_1,z_2\) are saturated and all mixed paths have order at
most three. In particular when \(h_1=p,h_2=q\), the region
theorem of the preceding one-edge paper, including its equal-spin
case, proves the terminal alternative. The internal theorem
places no condition on \(h_1,h_2\) beyond the crossed layout.

We use Theorem 1 of Wire.md and the rigid boundary triple lemma
of Four.md. The latter depends only on Wire.md and the signed
incidence results there.

## A switch with the second contact prescribed

Let \(T\) be an unmarked tight piece with positions \(d,e,z\)
in its variable class, with \(d,e\) distinct as vertices. Fix
any \(\epsilon\in\{+1,-1\}\). There is an assignment with
\(e,z\) saturated and one of the following properties.

1. The vertex \(d\) is saturated and \(de=-\epsilon\) in spins.
2. The vertex \(d\) is mixed with boundary input \(V\), and the
   spin at \(e\) is \(-V\).

All mixed paths have order at most three. In the second conclusion
the exterior neighbor of \(d\) is to be saturated, and either
\(V\) can be used by complementation.

We prove the assertion by induction. If \(z\) repeats either
designated vertex, delete the doubled vertex, apply Theorem 1
of Wire.md to the remaining balanced piece, and restore the
deleted vertex saturated. Either product is possible, as in
Four.md.

With three distinct vertices, form the cubic bipartite closure
\(C\) by adding a triple vertex \(m\) at \(d,e,z\).
If a two-edge cut separates \(m,z\), use the smaller tight
piece on the side of \(m\), removing \(m\). Its positions are
\(d,e,z'\), with the other cut edge at \(z'\). The other shore
is a balanced piece from \(z\) to a vertex \(g\) adjacent to
\(z'\). As in Four.md the smaller piece is connected. Induct
there and fill the balanced piece by Theorem 1 of Wire.md with
\(z\) saturated and \(g\) mixed with input from the saturated
\(z'\). No mixed paths are joined.

If some two-edge cut exists but none separates \(m,z\), the
exterior forest argument of Four.md works with either sign on
the binary row at \(m\). Use the signs requiring
\(de=-\epsilon\). This gives conclusion 1. Thus we may assume
that \(C\) is 3-edge-connected.

### Removing two triples

Let \(r,s\) be the two internal triple neighbors of \(d\).
Remove \(d,r,s\), leaving an incidence system \(L\) of
difference two. Its six spare positions are \(e,z\) and
the four other positions at \(r,s\), in pairs \(a_1,a_2\)
and \(b_1,b_2\). Vertices carrying different positions may
coincide. At this stage an assignment of \(L\) may also use
patterns obtained by the rigid boundary lemma on tight parts.
These patterns keep their boundary vertices saturated and
all their mixed paths have order at most three. All other
variables stay saturated, so restoring \(r,s\) as mixed
vertices never joins an existing mixed path.

Every nonempty subgraph of \(L\) has positive difference by
the degree count and connectivity of \(C\). Contract maximal
tight parts. The resulting signed phase graph has no tight
subgraphs except singleton phases. Neither of the pairs
\(a_1,a_2\) and \(b_1,b_2\) can belong to a single phase.
For instance a tight part carrying both \(a_1,a_2\), together
with \(r\), has just two outgoing edges in \(C\), one at \(d\)
and one from its last slot. This contradicts 3-edge-connectivity.

Suppose \(\epsilon=-1\). Impose \(a_1=-a_2\) by one row
on distinct phases. If \(b_1=-b_2\), set \(d=e\) in spin.
Otherwise write \(b_1=b_2=B\). When \(e=-B\), take \(d=e\)
again. When \(e=B\), use the mixed path \(r,d,s\) with
input \(V=-B\) at the center. The off-pairs are split and
constant at \(B\), and the edge spins in order are \(B,-B\).
This gives conclusion 2.

Now suppose \(\epsilon=+1\). It suffices to obtain
\[
                       a_1+a_2-b_1-b_2=0 .                 \tag{*}
\]
Indeed either both pairs are split or both are constant at
the same spin \(B\). In the split case set \(d=-e\). In
the constant case, if \(e=B\), set \(d=-B\). Otherwise use
the path \(r,d,s\) with center input \(V=B\) and both edges
of spin \(-B\). In each case the conclusions hold. We will
also allow one direct construction of conclusion 1 below.

### Four distinct phases

Use the following real matrix argument for four distinct
phases at \(a_1,a_2,b_1,b_2\). For each ordinary signed
triple take a real row with three entries of the prescribed
signs and independent positive magnitudes. There are two
more columns than rows. For any two deleted columns the
remaining square matrix has a matching covering its rows.
Indeed the incident phases of any nonempty row set outnumber
it by at least two. Its determinant is a nonzero polynomial
since different matchings give different monomials. Choose
positive magnitudes so all these finitely many determinants
are nonzero. The kernel has dimension two, and projection
to every two coordinates is invertible.

Move a nonzero kernel vector along a half-circle in that
plane, choosing endpoints with no zero coordinate. Between
zeros its signs solve every signed triple. Only one coordinate
changes sign at a time. Thus the left side of (*) passes from
a value to its negative by steps of size at most two. It is
always even, so is zero on some open interval.

### Shared phases

A phase shared by the two pairs meets one position from each.
Call the associated tight part \(R\). It has either of the
following resources, and may have both.

* It can supply equal actual spins at its two designated
  positions in a pattern with all boundary vertices saturated.
* It can supply opposite actual spins there, and the spin at
  its third position can be prescribed independently of them.

Indeed if no ordinary assignment makes them equal, they are
opposite in all ordinary assignments. The second resource
then holds by complementation unless the third spin has a
fixed ratio to the first. In this last case apply the rigid
boundary lemma of Four.md to get the first resource. For any
chosen pattern the simultaneous complement is available,
so the signed phase system still applies. When using the
second resource, the two designated positions can be flipped
together while keeping the third spin fixed. This changes
nothing in \(L\) outside \(R\), including any position at
\(e\) or \(z\) carried in \(R\).

If just one phase is shared, relabel to put \(a_1,b_1\)
there. With the first resource impose \(a_2=b_2\) by one row
on their distinct phases, giving (*). With the second impose
\(a_2=-b_2\) and then choose \(a_1=-a_2,b_1=-b_2\), again
giving (*).

If two phases are shared, align indices so \(R_i\) carries
\(a_i,b_i\). When both parts have the first resource we obtain
(*) at once. When both can supply opposite spins and one has
the second resource, choose the two pairs \(a_1,a_2\) and
\(b_1,b_2\) split.

In the only remaining case let \(R_2\) have the second
resource and let \(R_1\) have an equal pattern. If \(e\)
is outside \(R_1\), impose \(a_1=e\) by a single row between
distinct phases. Then exactly one pair at \(r,s\) is constant,
at \(e\), and the other is split. Take \(d=-e\).

If \(e\) is in \(R_1\), it occupies the third slot. An equal
pattern with \(a_1=b_1=e\) works as just described. If some
ordinary assignment has \(a_1=-b_1\), use the independent
choice in \(R_2\) to make both pairs split. Otherwise all
ordinary assignments of \(R_1\) have \(a_1=b_1=-e\).
Apply the rigid boundary lemma to the designated positions
\(a_1,e\) there, with \(b_1\) as third position. Now \(a_1=e\).
If \(b_1=e\) this is the desired equal pattern. Otherwise
\(a_1=-b_1\) and we again make both pairs split. This
completes the induction.

## Joining two crossed pieces

If the two pieces admit different designated products in
ordinary assignments, choose them. The edge \(uv\) is mixed
with negative off-pair product, and both \(z_i\) are saturated.
Otherwise both designated products are fixed at a common
\(\epsilon\). A doubled vertex at \(z_i\) immediately permits
the other product by Theorem 1 of Wire.md, so take all three
contact vertices in each piece distinct.

Apply the switch lemma to \(T_1\). Its first conclusion again
permits the mixed edge \(uv\) by using \(T_2\) in its ordinary
orientation. For the second conclusion saturate \(u\) at \(V\).
In \(T_2\) take an ordinary assignment. The two internal
neighbors of \(d_2\) cannot both have split off-pairs since
then \(d_2\) could flip alone. Every constant pair has the
same spin \(B=-d_2\). Switch \(d_2\) to mixed and use the
three-vertex path centered there. Its center input is \(B\)
if both pairs are constant and \(-B\) if exactly one is
constant. Complement this piece as needed to get input \(V\).
Now \(v\) is isolated mixed, since it sees \(V\) from \(u\)
and \(-V\) from \(e_1\). Both \(z_i\) remain saturated.
This proves the theorem.
