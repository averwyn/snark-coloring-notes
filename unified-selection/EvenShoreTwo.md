# The even-defect shore may have two components

Keep the assumptions of OneDefect.md, with $h$ arbitrary. We prove the
one-exception theorem whenever $|J|=2$. The exceptional vertex may be a
terminal or a degree-three vertex of $H$. This includes the only case
needed to extend the singleton-shore theorem to $h=4$.

Let $g$ denote the unique nonzero even vector on $J$. Call a label
*crossing* if both its terminals are split between $B,J$. Call a label
*separated* if one terminal has both contacts in $B$ and the other has
both in $J$. Suppose all terminal corrections in OneDefect.md have failed.

## The projected graph

For a label $l$ let $q_l$ denote the restriction of $m_l$ to $B$,
extended by zero on $J$. It has weight zero or two. Indeed a crossing
label has distinct bad-side contacts by (3) of OneDefect.md. For a
noncrossing label, at most one terminal can be split internally among
components of $B$, by the second sufficient condition there.

Form the multigraph $Q$ on $B$ with one edge per nonzero $q_l$, joining
the indices of its two ones. This graph is connected since the projection
of $S$ onto $B$ is the whole even space on $B$. At least one crossing
label exists. Every crossing label $e$ is indispensable, satisfies
$y_e q_e=1$, and has $m_e=q_e$ or $q_e+g$. If $y_e g=0$, its edge is
a bridge of $Q$. Indeed $y_e q_l=[l=e]$ for all labels $l$, which rules
out any cycle through this edge. In particular a crossing label having
$m_e=q_e+g$ gives a bridge, by (3).

Here is a useful tree observation. It is impossible that all crossing
edges of $Q$ are bridges. Delete those edges and contract the remaining
components. A leaf of the resulting nontrivial tree gives a union of
components of $H$ with just one split terminal, as in OneDefect.md.
The same argument rules out the case that all crossing edges except one
are bridges and there is at least one of these other edges. Delete only
the other crossing edges and contract the remaining components. Choose a
leaf not containing the exceptional edge. It again gives just one split
terminal. In both arguments, a noncrossing label splits a terminal across
the chosen union only if its nonzero $q_l$ crosses the leaf boundary.

## A constraint from maximality

For any union $W$ of components indexed by a subset of $B$, the number
of labels with neither terminal split across $W$ but with the terminals
on opposite sides is at most the number of labels with both terminals
split across $W$. To see this place each unsplit terminal with its
contacts. At labels having a split terminal, place the terminals opposite
each other. Flipping the cut bits on one auxiliary shore gains one edge
per unsplit separated label, breaks even at a label with just one split
terminal, and loses one at a label with two split terminals. Apply
maximality.

For a separated label $f$, take $W$ to consist only of the components
containing the two contacts of its $B$ terminal. The gain from $f$
requires a label with both terminals split across $W$. Such a label
must be crossing, since a label with both terminals split internally
in $B$ has already been excluded. Its two distinct bad-side indices
must both lie in $W$. Hence $q_f\ne0$ and its edge is parallel to a
crossing edge.

## Reduction to two external contacts

Some crossing label has $y_e g=1$ by the tree observation. In particular
there is no column equal to $g$. We claim that some separated label
has column $q_f+g$. If not, the only columns with nonzero $J$ projection
are crossing labels with column $q_l+g$. Each of their projected edges
is a bridge. But $g\in S$ must be a sum of columns whose projections
on $B$ sum to zero. No bridge occurs in an even subgraph, so no such
sum can produce $g$.

Choose this separated label $f$. Its parallel crossing label $e$ has
$m_e=q_e=q_f$ since $m_e=q_e+g$ would make it redundant. Thus
$g=m_e+m_f$. Every other crossing label $l$ has $y_l g=0$, hence
gives a bridge. By the tree observation $e$ is the only crossing label.
The maximality inequality for $W=B$ now says $f$ is the only separated
label.

Every remaining nonzero edge of $Q$ comes from a label entirely in $B$
with just one terminal split between components. Its column is $q_l$.
It must be indispensable, since otherwise (1) of OneDefect.md applied
at that split terminal works, with its mate also in $B$. As
$g=m_e+m_f$, its functional $y_l$ vanishes on $g$, making this edge
a bridge of $Q$. If any such bridges exist, delete all of them and
contract the remaining components. A leaf not containing the parallel
pair $e,f$ has just one split terminal across its boundary, again
impossible. Thus $B$ has just two indices and $h=4$.

We are now precisely in Section 1 of FourComponents.md. There is one
crossing label with $m_e=q$, one separated label with $m_f=q+g$, and all
other columns are zero. The two-external-contact argument of Sections 1–5
there gives a correction and completes the proof.

The argument uses $\dim(\text{even space on }J)=1$ when deducing
$y_l g=0$ for the other crossing labels. No conclusion for larger
even-defect shores follows from that step alone.
