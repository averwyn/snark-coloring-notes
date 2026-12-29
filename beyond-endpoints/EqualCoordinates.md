# An equal-coordinate count for any number of conflict pairs

Use the hypotheses and notation of [Coordination.md](Coordination.md). Choose a set \(B\) of ordinary-only labels. Orient all remaining labels so that their violated clauses are binary and form a matching. Each violated pair becomes one double group of offers, and each other label outside \(B\) is a singleton group. Each label in \(B\) has its own singleton offer \(\{P_e\}\). A basis chosen from distinct groups again suffices.

For counting only, designate at most two of the six contact positions in each component. For instance, one can designate the two positions in its forbidden pair. One may also choose other positions for the count without changing any Boolean clause, orientation or vector offer. Let \(u_B\) count undesignated positions of the labels in \(B\). For each group \(j\) outside \(B\), let \(u_j\) be its number of undesignated positions and \(\rho_j\) the rank of its offered vectors in the full component space.

**Theorem.** A valid weighting exists if
\[
       u_B+\sum_{j:\,\rho_j\ge2}\max(0,u_j-2)\le1.                 \tag{1}
\]
There is no restriction on the number of violated pairs or the rank of the parity matrix.

In particular, when designating the original forbidden positions, the following conditions suffice together.

* Every label of \(B\) has four designated positions.
* Both variables of every violated pair have at least three designated positions each.
* Every remaining singleton group either has rank at most one or has at least two designated positions.

Condition (1) allows one additional undesignated position beyond these allowances.

## Proof

Suppose the independent representatives rank condition fails. Choose an inclusion-minimal deletion family \(F\) of \(f\) groups for which the orthogonal complement \(W\) of the span of the surviving vectors has dimension \(d>f\). Restoring any group of \(F\) must bring the dimension down to at most \(f-1\), so each deleted group has rank at least \(d-f+1\ge2\). In particular no group of \(B\) is deleted. The case \(F=\varnothing\) requires no rank restriction on any group.

Select \(d\) pivot coordinates for \(W\), and let \(S\) be the support of the vector of \(W\) taking value one at all pivots. Put \(s=|S|\). Regard each component coordinate as a linear form on \(W\). The coordinates in \(S\) are nonzero forms and include at least \(d\) distinct forms, because the pivot forms are independent.

For each surviving label outside \(B\), its two active coordinates vanish identically on \(W\), and its two pin coordinates agree identically since \(P_e\) annihilates \(W\). Such a label meeting \(S\) thus contributes exactly two positions. Both belong to a single class of components having the same coordinate form on \(W\).

Fix one of these classes inside \(S\), of size \(h\), and let \(r\) count the surviving labels outside \(B\) contributing their two positions there. On switching this class alone they are of type \(R\). The maximum-cut inequality from Coordination.md supplies at least \(r\) labels of type \(D\) for that switch. These two disjoint collections use at least \(4r\) positions in the class. It has \(6h\) positions, so
\[
                  r\le\lfloor 3h/2\rfloor\le 2h-1
                  \quad(h\ge1).
\]
Summing over at least \(d\) classes, the surviving labels outside \(B\) contribute at most \(2(2s-d)\) positions in \(S\).

The labels in \(B\) and in the deleted groups must therefore account for at least
\[
                         6s-2(2s-d)=2s+2d
\]
positions in \(S\). At most \(2s\) are designated, leaving at least \(2d\) undesignated positions. But (1) and the rank restriction on every deleted group give
\[
                   2d\le u_B+\sum_{j\in F}u_j\le 1+2f,
\]
contrary to \(d>f\). This proves the theorem.

## A count that avoids choosing designated positions

For each candidate deletion family \(F\) of groups of rank at least two, let \(m_i(F)\) count the contact positions of labels in \(B\) or in groups of \(F\) in component \(i\). The same proof gives a second sufficient test,
\[
             \sum_i\max(0,m_i(F)-2)\le 2|F|+1
             \qquad\text{for every such }F .
\]
Indeed, for a minimal failure the sum over \(i\in S\) of \(m_i(F)-2\) is at least \(2d\). This version permits choosing the designated positions separately for each candidate family. It suffices to test families smaller than the number of components, since \(f<d\).

## Arbitrary group sizes and mixed contact counts

For the following version, use the local safety and group hypotheses
of [Conflicts.md](Conflicts.md). The rank calculation also works
if every component has \(q_i\ge2\) contacts with arbitrary counts
and the first local safety condition there holds. Use the pin
construction and congruence argument of [Representatives.md](Representatives.md)
in that case. Its numerical bound (1) and its lower bound of four
on contact counts are replaced by the test below. The maximum cut
switch inequality remains a hypothesis. In this section a group
may contain any number of labels, with at most one operation allowed.

Define
\[
                   c_i=q_i-2\lfloor q_i/4\rfloor-2 .
\]
These are nonnegative and equal two for six contacts. Designate
at most \(c_i\) positions in row \(i\), with no restrictions on
which positions are chosen. Then (1) above still suffices.
Indeed, for a class of equal nonzero coordinate forms in \(S\),
write \(Q\) for the sum of its contact counts. As before at most
\(\lfloor Q/4\rfloor\) surviving nonbarred labels contribute
there. For a class of size \(h\),
\[
 \lfloor Q/4\rfloor \le \sum_{i\text{ in class}}\lfloor q_i/4\rfloor+h-1 .
\]
Thus the ordinary-only labels and deleted groups occupy at least
\(\sum_{i\text{ in class}} c_i+2\) positions in that class.
Summing gives at least \(2d\) undesignated positions as before.

## One maximum flow computes the best count

The two tests above are equivalent when designations may be freely
chosen. Here is an explicit way to check them, including the mixed
version with \(c_i\) replacing two in the component counts.

* Create one node for the collection \(B\) with demand \(4|B|\).
  For each other group \(j\) of rank at least two, create a node
  with demand \(4|j|-2\), where \(|j|\) counts its labels.
* Join a source to each node with capacity its demand. Join that
  node to row \(i\) with capacity its number of positions in the
  row. Join each row to the sink with capacity \(c_i\).
* Let \(D_0\) be the sum of demands. The sufficient test is
  \(D_0-\operatorname{maxflow}\le1\).

Each unit of integral flow designates one position. Designating more
than the demand at any node gives no further savings. Hence the
minimum left side of (1) is precisely the unfilled demand. Integer
capacities allow integer augmentations. When no path remains the
vertices reachable from the source in the residual network form
a cut of capacity the flow, proving optimality.

For completeness, fixing the source-side group nodes and minimizing
over row nodes gives a deficiency of
\[
       \sum_i\max(0,m_i(F)-c_i)-2|F|
\]
where \(F\) contains the selected groups outside \(B\). Including
the \(B\) node never decreases the deficiency, since its demand is
its full position count. Maximizing over \(F\) is therefore exactly
the test by deletion families. A different choice of designations
for each family gives no improvement.

[CheckGroupFlow.py](CheckGroupFlow.py) implements the optimization
and checks it against explicit subset enumeration on finite inputs.
Both are tests of this counting condition. The orientation, grouping,
the maximum cut inequality and local safety have to be justified
separately. Failure of the flow test does not rule out a weighting.
