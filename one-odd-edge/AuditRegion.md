# Independent audit of the region lemma

I checked the revised file Region.md, SHA-256
B437EBD39E96C89F652CF23D8E7FE5452179B0B9B2C4F1D2D425DFDCC65EA47B,
against the word definitions in Sections 1 and 2 of OddEdge.tex, the incidence
lemma in the incidence section, the two-row argument, and the expansion in
the signed moment section. The first draft's count of the six distinguished
vertices and two endpoint choices have been clarified by its author. I find
the revised claim supported, including the final equal-spin variant. This
is a conditional result requiring the stated assignment on the unmarked
two-edge region \(U\) and bridgelessness of \(H\) itself.

## Checks of the deductions

1. In binary bits the two equations for the mixed edges at \(p,q\) eliminate
   \(x\) to give \(u+v+w+z=a+a'\) modulo two, where \(u,v,w,z\) here
   denote the four other positions at \(b,c\). A marked \(b\) or \(c\)
   removes its own equation. Incidence components of difference \(k\)
   have \(3k\) spare slots. Failure for one row forces a partition of
   these four positions into two pairs in tight components, allowing
   repeated positions on one variable. Failure for two rows without
   either individual obstruction forces a common difference-two union.
   This follows even for identical rows. In the all-tight case the two
   component-parity vectors are nonzero and dependent, so the two pairs
   are spread across the same two components.
2. The maximal difference-two piece has two slots left. Its union with
   \(b,c\) and the part outside \(L\) has no other edge into the rest of
   \(H\). If \(y\) occupies one slot, the other must be a mark. Otherwise
   both slots must be genuine edges. Merging the outside endpoints or
   deleting a common inside endpoint leaves a cut of size at most one.
   The remaining cut assignments follow by enlarging the difference-two
   piece with one tight family and its missing triple, or with a
   difference-two family and both triples. The complementary phase with
   \(a\ne b\) leaves \(x\) free to satisfy the constraint at \(q\).
3. The three-contact rule follows by adjoining one signed triple and
   interchanging the two shores. Counting selected incidences in the
   closed expansion gives equal numbers of selected pairs in the two
   shores. Edge signs contribute the same factors after reversal,
   including for parallel incidences. Thus reverse failure for a prescribed
   triple is equivalent to forward support in precisely its orbit under
   simultaneous negation. In particular every two prescribed spins admit
   some third spin. For distinct first two vertices the reversed mean
   product is \(-\theta/3\) when the forward product is constant
   \(\theta\). Conditioning on everything but those two inputs then
   implies homogeneous off-pairs of relative sign \(-\theta\). The
   independence used here holds for distinct vertices only. The text
   treats the singleton cases separately.
4. If \(b=c=B\) then the path \(p,x,q\) takes exposed spin \(-B\)
   for opposite spins from \(U\), or \(B\) for equal spins chosen at
   \(B\). This accounts for the two different signs in the obstruction
   at \(v,w\). A tight set forcing \(b\ne c\) would leave a cut of size
   at most one after adding the portion outside \(L\). For agreement
   the opposite-spin obstruction is therefore impossible if \(b\) or
   \(c\) is adjacent to \(y\).
5. When \(y\) belongs to a first tight piece, both pieces plus \(b,c\)
   exhaust \(L\) and are crossed. An unequal pair in the first piece
   would permit either third bit when reversing it with equal first
   inputs. The product of the other pair is fixed by independence.
   Reversing the marked piece with distinct contacts works for either
   sign. With a marked singleton, the vertex switched to mixed is
   different from \(y\). Its two internal neighbors cannot both have
   free off-pairs, since its spin could then be flipped alone.
   One homogeneous pair requires center contact \(D\), two require
   \(-D\), where \(D\) is the spin before the switch. This sign agrees
   with both subsequent paths in the construction.
6. With \(y\) outside, the tight-set obstruction to \(v\ne w\) would
   leave a cut of size at most one after adjoining \(y\). Thus the
   exterior can make \(v\ne w\), even if an attachment vertex is
   \(v\) or \(w\). Each tight piece with fixed boundary support
   \((B,B,\lambda B)\) forces exactly \(-\lambda B\) at its reversed
   third input. Every other support accepts either third input when
   the first two agree. At most one such restriction would be met by
   choosing \(B\), contradicting failure of the terminal alternative.
   This rigidity argument is independent of the preceding parallel
   construction and applies to the enlarged and the minimal choices.
7. In the crossed case a reversed tight obstruction \(W\) at \(h_i\)
   needs two spare incidences there. An artificial degree-one leaf used
   internally costs two further slots. If one requested position is
   itself a leaf, that leaf is isolated after omitting \(h_i\) and
   cannot belong to a tight component with the other requested
   position. Thus neither artificial leaf occurs in \(W\). Its third
   spare position leads to the rest of the original piece, so deleting
   \(W\) and \(h_i\) preserves the forward difference and both designated
   contacts, contrary to minimality. Odd parity at \(h_i\) now forces
   opposite inputs by the preceding rigidity.
8. If the exterior parities disagree, the two further tight pieces
   have a choice of opposite products by restricting a single actual
   exterior assignment. This argument requires no extension property
   for arbitrary partial assignments. With \(y\) still outside them,
   \(v,w\) remain in the new exterior. The two prescribed products
   agree in either layout, so at most one restriction on the shared
   phase survives. Thus \(y\) must be inside. The pieces then exhaust
   the exterior and crossedness follows from the bridge prohibition.
   If the marked piece is a singleton the two signs are opposite,
   which permits the switch at \(g_1\ne y\). With center contact
   \(Z=-\lambda_1 B=\lambda_2 B\), the choice of the free mark gives
   either constant spin \(Z\) or an odd list with majority \(Z\).
   The construction also works for \(g_2=y\).
9. In the equal-spin variant the unwanted product is negative, while
   rigidity outside gives positive product. When \(y\) is inside,
   the marked piece necessarily has distinct contact vertices. The two
   homogeneous off-pairs can then both take \(D\), so both paths have
   constant lists even if \(y\) is incident with both \(b,c\).

## Scope of the relative-parity restriction

For opposite saturated spins from \(U\), the argument for a prescribed
terminal XOR also works if exactly one of \(b,c\) is adjacent to \(y\).
Indeed \(y\) then belongs to the first tight piece and is exactly one of
its two distinct contacts. In the singleton switch one can exchange
\(p,q\) and use the other contact. If both \(b,c\) are adjacent to \(y\),
the first piece is the singleton \(y\). A nonsingleton marked second
piece still has distinct contact vertices and the same construction
works.

One cannot drop the relative-parity restriction for *fixed* opposite
saturated inputs using only the exterior. Consider the remaining case
where the two tight pieces are the singletons \(y\) and the mark \(l\).
Its edges are
\[
 xp,\ xq,\ pb,\ qc,\ yb,\ yc,\ bl,\ cl .
\]
The two inputs at \(p,q\) are opposite saturated spins. If \(x,y\) are
saturated, \(p,q,b,c\) must be mixed. Then \(l\) cannot be mixed since
it would be a marked interior vertex. With \(l\) saturated, the mixed
edges \(pb,qc\) require incompatible parities. If \(x,y\) are mixed,
\(p,q\) must again be mixed. Both \(b,c\) mixed would form a mixed
cycle. With just one mixed, the other forces \(l\) mixed, giving mixed
degree three at the first. With both saturated their spins must agree
at \(B\) for \(p,x,q\) to be feasible. The exposed spins at \(x,y\)
are then both \(-B\). Thus agreement is possible but disagreement is
impossible in this fixed-input instance. This gives no counterexample
to the region theorem or to the graph conjecture. An actual \(U\)
might supply other states.

## Reproducible checks

Run `python -B AuditRegion.py` beside OneEdge.py. The script evaluates 124
local tuples with the original word and edge rules, checks all 15
nonempty three-spin orbit supports for the logical rigidity inference,
and enumerates all \(2^{13}\) edge and free-bit patterns for each
mark type on the seven-vertex double coincidence above. Its exact
attainable pairs (input XOR, terminal XOR or both saturated) are
\((0,T),(0,0),(0,1),(1,0)\) for both types. See auditregion.txt.
These checks validate local calculations. The structural and counting
arguments above are mathematical deductions.
