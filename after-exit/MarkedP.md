# A six-slot region at the defect and the opposite terminal

Use the adjacent configuration in the prescribed-exit problem. The graph
\(H=G-r\) is bridgeless and \(H-uv\) is bipartite with parts \(A,B\).
The terminal \(x\in A\) has neighbors \(p,u\) in \(H\), and \(y\in B\) has
neighbors \(z_1,z_2\). The two cubic defect endpoints \(u,v\in B\)
have neighbors \(x,a\) and \(g,h\), respectively, apart from the edge
\(uv\). Here \(p,u,v,y\) are distinct. Simplicity and triangle exclusion
give distinct \(a,g,h\). A position denotes an incidence, so two positions
need not lie on different vertices.

Use variables \(A\) and ordinary triples at the unmarked vertices in
\(B-\{u,v,y\}\). The difference of a subgraph on variables and some
triples, with all variables of every included triple present, is the
number of variables minus the number of triples. Its variables have
three spare positions per unit of difference. A mark or a free position
counts in this total.

**Proposition.** If a subgraph \(Q\) of difference two contains the
positions
\[
                         z_1,z_2,a,g,h
\]
toward \(y,y,u,v,v\), respectively, and omits \(x\), then \(r\) is
saturable. The vertex \(p\) may be marked or unmarked. All coincidences
of contacts allowed by the assumptions are included.

If \(p\) is marked then \(x\) is an isolated variable with three spare
positions. Thus a subgraph of difference three covering
\(Z=(x,z_1,z_2)\) and \(F=(x,a,g,h)\) as in MinorityCriterion.md gives
the hypothesis by removing \(x\). The only other count obstruction
there would give both positions \(z_1,z_2\) in one tight part, contrary
to its requirement of three distinct phases. In particular, in the
marked-\(p\) configuration that criterion and the proposition together
give saturation of \(r\) or the capacity-three minority witness.

## The exterior

Write \(D=Q+\{y,v\}\), including the four specified edges into these
vertices. The sixth spare position must lead to a vertex \(q\) outside
\(D+\{x,u\}\). Otherwise \(xu\) is the only edge from \(D+\{u\}\)
to the rest of \(H\). The six positions already account for every
possible edge into \(y,v,u\) from \(Q\), and \(p\) cannot be a triple
of \(Q\) since it sees \(x\). Denote by \(s\in A\) the vertex of \(Q\)
at this sixth position. No mark is present in \(D\). The only edges out
of \(D\) are \(au,vu,sq\), so bridgelessness gives connectivity.
The remaining graph \(E=H-(D+\{x,u\})\) has only two attachments
\(px,qs\), so it too is connected and every bridge separates \(p,q\).
This is a bipartite tail with both contacts in \(B\), possibly the
single marked vertex \(p=q\).

We shall saturate \(u\) at \(U\), make \(a,v\) mixed with input \(U\)
and make \(y\) mixed with free spin \(t\). The following two completions
suffice.

1. With \(s\) saturated, any \(t,U\) work. If \(t=U\), the position
   of \(x\) toward \(p\) must be minority with spin \(-U\). If \(t=-U\),
   this position can be majority with either spin. The other two
   neighbors of \(x\) are saturated at \(u,r\), so we can reserve
   three units of capacity toward \(p\). With \(p\) the near end and \(q\) the far end,
   the equal-color estimate for \(Y\) in the bipartite tail supplement of OddEdge accepts
   both minority spins and at least one majority spin at capacity three
   for each prescribed input from \(s\), by complementation.
2. With \(s\) mixed and \(t=-U\), saturate the contact side of \(E\).
   This uses the equal-color estimate \(X\supseteq Q_{\rm mixed}\)
   in the same note, now with \(q\) the near end. It accepts any spin offered by \(s\), and the spin
   of \(p\) is immaterial to the isolated mixed \(x\).

In both cases \(r\) is saturated at \(t\). Where the first completion
is used, the mixed component containing \(y\) remains separate from
the one at \(x\) because \(r,u,s\) are saturated.

## Coincident attachments at \(a\)

Suppose \(a=s\), so \(a\) has just one neighbor \(m\) in \(D\).
It cannot be \(v\). Take \(t=-U\). If \(m=y\), saturate the other
variables of \(Q\) and meet their ordinary triples. Choose \(U\) so
\(v\) is mixed. Put on \(aq\) the spin of the other neighbor of \(y\).
The mixed edge \(ay\) then has opposite off-pair products. Use
completion 2.

For \(m\ne y\), omit \(a,m\), saturate the remaining variables, and
split \(z_1,z_2\) by one row. These positions belong to distinct tight
parts, since otherwise adding \(y\) to the common part would leave at
most one edge to the rest of \(H\), which contains \(x\). Choose \(U\)
to make \(v\) mixed. The spin at \(aq\) can be set to make the two
off-pair products on \(am\) opposite. This again uses completion 2.

## The ordinary system for distinct \(a,s\)

Henceforth \(a\ne s\). Denote by \(m,n\) the two neighbors of \(a\)
in \(D\), neither equal to \(v\). Use variables \(A(D)-\{a\}\),
omitting \(m,n,y,v\) from the triple system. Put \(V=(g,h)\), and
let \(W\) be the four off-positions at \(m,n\) away from \(a\).
If one of \(m,n\) is \(y\), one entry of \(W\) is the free spin
\(t\). We seek split \(V\), so that \(v\) accepts either \(U\), and
an odd list \(W\) with \(U\) opposite its majority, or a constant
list \(W\) with \(U\) its common spin. Either gives the mixed path
\(m,a,n\).

Use the incidence count and maximal tight parts as in Fixed and
RepeatedW.md. A tight part is a subgraph of difference one, including
possibly a single variable. The parts can be fixed in saturated
boundary patterns, independently up to complementary phases. Ordinary
solutions are among the allowed patterns. After contraction all
nontrivial subgraphs have difference at least two. A single product
condition on a nonempty even set of phases passes the row test.
For two such conditions the only independent-row failure requires a
subgraph of difference two containing both supports. In fact the
deficit in the row-rank test forces both rows even on every ordinary
component with at most one unit of excess beyond difference one per
component. Only a single nonsingleton component of difference two
can then meet the supports. When two supports coincide and consist
of two phases, those two phases alone give the same obstruction.
All differences here and below are unchanged upon expansion.

If both positions of \(V\) lie in one tight part \(T\), omit the
split condition throughout. Indeed \(T\) has one remaining contact,
which goes to another vertex of \(D\) since \(a\notin T\) and \(D\)
is connected. The graph \(T+v\) is an unmarked connected balanced
bipartite piece. By the balanced-piece theorem of Fixed it permits
any spin at that last contact, saturated, together with \(v\) mixed
at either prescribed \(U\). Thus we can retain the ordinary phase of
\(T\) for its one other contact and replace \(T+v\) at the end. It
cannot be a part containing a pair of \(W\). We call this the
unrestricted case for \(V\).

If \(y\) is \(m\) or \(n\), split \(V\) when required, choose \(t\)
to make \(W\) odd, then choose \(U\) as above. Use completion 1.

Now \(m,n\) are both different from \(y\). No subgraph of difference
two covers \(W,V\). Its six positions would be exhausted, and adding
\(m,n,a,v\) would give a component of \(D\) avoiding \(y\). The intersection of any two count obstructions containing
the two distinct phases of \(V\) has difference at least two, so
their union has difference at most two. We use this latter observation
only when \(V\) needs a split. In the unrestricted case each test with
one additional nonzero row succeeds.

With all four \(W\) phases distinct or three entries in one phase, use
odd \(W\) and split \(V\) when required. The odd row has support of
size four in the former case. In the latter case the phase holding
three positions has no place for \(V\), so the two rows are again
independent. Both counts pass by the six-position exclusion.

## Repeated positions

Suppose a part \(C\) has one pair of \(W\) with the other entries
\(J,K\) in two different parts. First try odd \(W\) and split \(V\)
when required. Failure puts \(J,K,V\) in a subgraph of difference two,
which cannot contain \(C\). In particular \(C\) avoids \(V\).
If \(C\) has a positive pair pattern with common spin \(D_0\), try
\(D_0=J\) and split \(V\). Failure now gives a second subgraph covering
\(C,J,V\). Their union contradicts the six-position exclusion. Thus
\(W\) can be made constant or odd.

With two paired parts, patterns of different pair products give odd
\(W\) directly. With two positive pairs equate their common spins and
split \(V\) when required. A failure would cover all of \(W,V\) at
difference two. In every successful forward case take \(y\) isolated
mixed at an accepted \(t\) and use completion 1.

The only remaining cases have one or two pairs forced negative in
every saturated pattern. With two pairs both forced negative, at least
one has its last contact outside \(V\), by the six-position exclusion.
Choose such a part \(C\). With one pair we already know \(C\) avoids
\(V\) and we have the obstruction on \(J,K,V\) above. In both cases
write \(J,K\) for the other two positions of \(W\).

## Reversing a forced pair

The three contact vertices of \(C\) are distinct by the balanced-piece
theorem. Reverse \(C\) with equal constant off-pairs \((D_0,D_0)\)
at both designated vertices, using fact 3 of RepeatedW.md. At the
last vertex \(w\), keep its off-pair of product \(\rho\) and record
its temporary third input. The reversal may be complemented as a
whole. We solve the exterior first, splitting \(V\) when required.

* If the last contact is at \(s\), keep the temporary third input at
  \(sq\). The reversed vertex \(s\) is isolated mixed inside \(D\).
  Choose a spin \(t\) accepted by \(y\).
* If the last edge goes to \(y\), write \(l\) for the other neighbor's
  spin there. Set \(t=-\rho l\) for the mixed edge \(wy\).
* Otherwise the last edge goes to an ordinary triple \(d\). Omit \(d\)
  and require the product \(-\rho\) on the two other positions at
  \(d\), for the mixed edge \(wd\). The other two positions belong
  to distinct phases by maximality, since their common part together
  with \(C,d\) would be tight. Removing \(C,d\) cannot produce a new
  nonsingleton tight subgraph in the contracted system. Choose a spin
  \(t\) accepted by \(y\).

In the last case, failure of the two-row count puts the pair at \(d\)
and \(V\) in a subgraph of difference two. Restoring \(C,d\) preserves
difference and covers the pair of \(W\) in \(C\). With a single
repeated pair take the union with the obstruction on \(J,K,V\), a
contradiction. With two repeated pairs the failure is impossible if
the other part meets \(V\), since the expanded subgraph already covers
both pairs. Otherwise both parts can be tried, and failures for both
give the same contradiction by union. Thus a successful trial exists,
including when the two attachments use the same ordinary triple.

If \(J=K\) after these choices, restore \(C\) forward with opposite
pair, obtaining odd \(W\). Its phase can complete the single omitted
ordinary triple if present. The restored \(y\) is isolated mixed,
so choose its free spin afresh. Use completion 1.

Otherwise \(J=-K\). For both designated vertices facing \(m\), saturate
\(m\) at \(-D_0\) and take \(U=-D_0\). The mixed edge \(an\) sees
one constant and one split pair. In the crossed layout take \(U=D_0\)
and use the five-vertex path through \(m,a,n\) with lists
\[
                   (D_0,D_0),(J),(D_0),(-J),(D_0,D_0).
\]
Its successive edge spins are \(-D_0,-J,J,-D_0\).
In either layout \(U\) changes sign when the reversal is complemented,
independently of the chosen exterior and \(t\). In particular when
\(w=s\) choose \(U=-t\) and use completion 2. In all other cases use
completion 1. This complementation preserves \(\rho\) wherever the last
contact made a mixed edge.

The reversed contacts have saturated neighbors inside their part.
All newly created mixed paths in \(D\) are unmarked and have at most
five vertices, and no mixed path crosses a saturated attachment.
This proves the proposition.
