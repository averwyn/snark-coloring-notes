# One missing rank and an odd target

Let $G$ be connected, simple, bridgeless and cubic. Let $p$ be a maximum
cut, represented by its side bits. Assume its uncut edges form an induced
matching. Their endpoints are terminals. Each terminal has two contacts,
its neighbors outside this matching. After deleting the terminals, suppose
the remainder $H$ has $h\ge2$ components $H_i$, each bridgeless and of
minimum degree at least two. Assume that $\sum_{v\in V(G)}p(v)$ is odd.

Work over $\mathbb F_2$. For each terminal $U$ let $a_U$ be the sum of
the two component units of its contacts, with multiplicities. For a label
$e=UV$ (an uncut edge) write $c_e=p(U)=p(V)$ and $m_e=a_U+a_V$.
Set $M=(m_e)$ and suppose $\operatorname{rank} M=h-2$.

**Theorem.** Suppose the unique nontrivial partition of the components
annihilating every $m_e$ has a singleton part. Then $G$ has a binary
edge weighting distinguishing adjacent sums and realizing all the
prescribed vertex parities except at exactly one terminal. In particular
the result applies whenever $h\le3$ under the preceding hypotheses.

The proof also gives sufficient criteria without the singleton hypothesis.

## Ordinary assignments and the exceptional terminal

Choose an order $U,V$ of each label. Ordinarily give $UV$ weight $c_e$,
the two exterior edges of $U$ weight $t_e$, and those of $V$ weight
$1-t_e$. The sums on the terminals are $c_e,c_e+2$ in some order.
Put
$$
 b_i=\sum_{v\in H_i}p(v),\qquad
 d=b+\sum_{e=UV}a_V,\qquad S=\operatorname{im}M.
$$
The remaining parity defect is $d+\sum t_e m_e$. The defect on a
component is zero exactly when its parities can be completed, by solving
along a spanning tree. Every internal edge of $H$ and every contact
edge compares vertices of opposite prescribed parity.

The annihilator of $S$ has dimension two and contains the all-ones vector.
Thus the only other two nonzero rows are complements of each other and
specify the asserted partition. Since the sum of the coordinates of $d$
is odd, exactly one part $B$ has odd defect. Call the other part $J$.
The space $S$ consists of all vectors even separately on $B,J$, by
dimension. These definitions do not depend on which terminal is listed
first in each label.

Suppose that the contacts of $U$ lie in distinct components. Make $U$
the exception by giving all its incident edges weight $1-c_e$, and the
two exterior edges of $V$ different weights. At both contacts of $U$,
give both internal incident edges weight $c_e$. The sums at $U,V$ and
the two contacts of $U$ are respectively $3(1-c_e),2-c_e,1+c_e,1+c_e$.
All comparisons hold once the remaining parities are completed. The
two fixed contacts can be removed without splitting either component.
Indeed neither can be a cut vertex in a bridgeless graph of maximum
degree three. Since their parities already hold, counting the defects
on the full components or on the surviving components gives identical
congruences.

Write $S_{-e}$ for the span with column $e$ deleted. Compared with an
ordinary assignment with $t_e=1-c_e$, the changed exterior bits differ
at just one of the two contacts of $V$. Either one can be selected.
Consequently the correction at $U$ works precisely when, for some
component $i$ containing a contact of $V$,
$$
 d+(1-c_e)m_e+\mathbf e_i\in S_{-e}.                         \tag{1}
$$
Similarly, if the contacts of $V$ lie in distinct components, correction
at $V$ works precisely when for a contact of $U$ in component $i$,
$$
 d+c_e m_e+\mathbf e_i\in S_{-e}.                            \tag{2}
$$
Each test here concerns the displayed correction with the other labels
ordinary. Each candidate vector belongs to $S$ exactly when $i\in B$.

## A consequence of maximality

For any proper nonempty union $W$ of components of $H$, at least two
terminals have a contact on each side of $W$. Indeed place every
terminal having both contacts on one side on that side. If no terminal
is split then some label must join the sides by connectedness. Flipping
the cut bits on one side gains a cut edge at no cost. If there is a
unique split terminal, place it opposite its mate. Flipping one side
loses just one contact edge and gains at least their common label.
By maximality no other label can join the sides. Now move that terminal
to its mate's side in the auxiliary partition. Just one contact edge
joins the sides, contradicting bridgelessness of $G$.

## Crossing labels and two additional sufficient conditions

A label with a terminal split between $B$ and $J$ has both terminals
split, by annihilation. Call such labels crossing. At least one exists
by the preceding paragraph. For such a label use subscripts $U_B,U_J,
V_B,V_J$ for the component indices of the four contacts.

If $m_e$ is redundant, then (1) succeeds at $i=V_B$. Otherwise choose
a row $y_e$ with $y_e m_f=[e=f]$. On $S$ this is the coordinate
functional with kernel $S_{-e}$. The two vectors tested in (1) and (2)
using the respective $B$ indices both belong to $S$. Their difference is
$$
 m_e+\mathbf e_{V_B}+\mathbf e_{U_B}=
 \mathbf e_{V_J}+\mathbf e_{U_J}.
$$
Thus if $y_e(V_J)\ne y_e(U_J)$ one of the two tests succeeds.
In particular if $B$ is a singleton, this inequality holds because
$y_e m_e=1$. In any failure every crossing label is indispensable and
$$
 y_e(V_B)\ne y_e(U_B),\qquad y_e(V_J)=y_e(U_J).               \tag{3}
$$

A second sufficient condition is a label with all four contacts in
$B$ and each terminal split between distinct components. If $m_e$ is
redundant use (1). Otherwise at least one of $y_e a_U,y_e a_V$ equals
one since they sum to one. When $y_e a_V=1$ the two choices of the
contact index in (1) have different $y_e$ values and hence one works.
When $y_e a_U=1$ apply (2) in the same way.

## A singleton on the even side

Suppose now $|J|=1$ and no correction above succeeds. Form a multigraph
$Q$ on the indices in $B$. Each crossing label contributes the edge
$U_B V_B$, which has distinct endpoints by (3). Every other label
has at most one terminal split between components in $B$, by the
second sufficient condition. Whenever there is such a terminal, add an
edge joining its two component indices.

Since $J$ consists of one component, these edges have incidence columns
exactly the nonzero columns $m_e$, with multiplicity. Thus $Q$ is
connected since their span is the even space on $B$. Each crossing
label gives a bridge of $Q$, since a cycle containing its edge would
make its column redundant. Delete all these crossing-label edges, then
contract each remaining component. The result is a tree with an edge.
Choose a leaf, and let $W$ be the union of the $H_i$ indexed by this
leaf before contraction.

Exactly one terminal has contacts on opposite sides of $W$. Indeed just
one crossing-label edge touches that leaf and exactly one of its bad-side
contacts lies there, while its other contact at the same terminal lies
in $J$. Other crossing-label edges have neither endpoint there. A
noncrossing label could split a terminal across this partition only
through a $Q$ edge not deleted, which cannot leave the contracted
component. This contradicts maximality and bridgelessness as proved
above, and finishes the theorem.

## Boundaries

When both parts have size at least two, a label can have one terminal
entirely in each part, with both terminals split between components in
their respective parts. Its column then has two nonzero coordinates in
each part. Such a column need not be a graph edge of $Q$. The last
argument does not cover this situation. No even-total case or further
rank loss is claimed.
