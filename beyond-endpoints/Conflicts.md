# Several conflicts can be allowed at once

In [Coordination.md](Coordination.md) a chosen end of a label can
saturate both of its contacts. A forbidden pair in a component
matters only when both contacts are actually saturated. Choosing
the ends before knowing the required operations can therefore be
too restrictive. The following test allows arbitrarily many
simultaneous conflicts and applies to matrices of any rank.
It is a sufficient condition.

## Grouping and a numerical condition

Use the maximum cut assumptions of [Representatives.md](Representatives.md),
with \(q_i\) contacts in component \(H_i\). Keep the vector set
\(\mathcal V_e\) and select the pin end at each label outside
the ordinary-only set \(B\). Partition those outside labels into
groups. Take a single vector set per group, the union of its
members' sets. Each label of \(B\) still has its own set
\(\{P_e\}\). We allow at most one operation per group.

Require that every selection of at most one potential saturated
terminal per group is safe in one of the following senses.

* In the setting of [Representatives.md](Representatives.md)
  the contacts of the selected terminals are independent and deleting
  them leaves each component nonempty and connected.
* In the setting of [Coordination.md](Coordination.md), the
  six-contact lemma is used after its indicated reductions. No
  selected terminal contains both contacts of a forbidden pair.
  If two potential saturated terminals together cover such a pair,
  require their labels to be in the same group. This ensures the
  local lemma applies, without requiring the final weighting to
  maintain prescribed parities at every vertex.

Let \(I_e\) be the set of at most four components touched by
label \(e\). For \(T\subseteq I_e\), let \(a,b\) count the contacts
in \(T\) by terminal. Set
\[
 L_e(T)=a+b+2[(a,b)=(1,1)]-2[|a-b|=2].
\]
The table indexed by \(a,b=0,1,2\) is
\[
 \begin{pmatrix}
 0&1&0\\1&4&3\\0&3&4
 \end{pmatrix}.
\]

**Theorem.** A valid weighting exists if the following system
has a feasible solution. Use nonnegative numbers \(w_{ei}\) for
\(i\in I_e\), zero elsewhere, and nonnegative \(r_e\) for labels
outside \(B\).

1. Within each group \(\sum r_e\le 4\).
2. For each label outside \(B\) and every \(T\subseteq I_e\),
   \[
       L_e(T)\le r_e+\sum_{i\in T}w_{ei}.
   \]
3. For each label of \(B\) and every \(T\subseteq I_e\)
   with \(a+b\) even,
   \[
       L_e(T)\le\sum_{i\in T}w_{ei}.
   \]
4. With \(W_i=\sum_e w_{ei}\), require
   \[
                    \sum_i \max(0,W_i-(q_i-4))<4 .
   \]

For fixed grouping and choices this only uses at most sixteen
subset tests per label. Condition 4 can be checked by minimizing
the sum of nonnegative variables bounded below by \(W_i-q_i+4\).
The number of violations of the preliminary Boolean formula does
not occur in the bound.

## Proof

Apply the independent representatives argument of
[Representatives.md](Representatives.md). After deleting any
\(f\) vector sets take a vector of support \(S\) of size
\(s\) at least the dimension of the orthogonal space of the
remaining sets. Evaluate each \(L_e\) at \(T=S\cap I_e\).
As before \(\sum_{i\in S} q_i\le\sum_e L_e\).

In an undeleted group every member has both active contacts
outside \(S\) and even total count in \(S\), so every contribution
is zero. A deleted group contributes at most four plus the weights
it assigns to \(S\). A deleted ordinary-only singleton contributes
at most four. Each remaining ordinary-only singleton has even count
in \(S\), so its contribution is covered by its weights. Thus
\[
 \sum_{i\in S}q_i\le 4f+\sum_{i\in S}W_i
       < 4f+4+\sum_{i\in S}(q_i-4).
\]
It follows that \(s\le f\). The resulting basis uses at most one
member of each group. After solving for the desired input vector,
execute exactly the operations whose coefficients are one.
In the six-contact case use the targets after reduction. The local
safety hypothesis supplies all fillings and, where necessary,
the substitutions lift them. This proves the theorem.

## Fractional choices on pairs

For the case of disjoint pairs of conflicting labels, use
\(r_e=4\) and zero weights on every unpaired label outside \(B\).
In each pair use \(r_e=2\) per label. Choose any real
\(0\le\alpha_e\le1\). Give weight \(2\alpha_e\) to each distinct
component touched by the first terminal and \(2(1-\alpha_e)\)
to each touched by the second. Add the weights if both terminals
touch the same component. Whenever \(L_e>2\), both terminals
meet the selected subset, contributing at least two in total.
This proves condition 2. For a label in \(B\) double these
weights. A positive contribution of even count then receives at
least four, proving condition 3. The weight choice is independent
of the choice of which end can saturate.

For instance, with six contacts per component and \(B\) empty,
it suffices to choose one entire terminal per paired label so
that the sets of components it touches are pairwise disjoint.
One extra overlap of multiplicity two is also affordable. More
generally the fractional test allows shared components. The same
argument permits groups of three or four with \(r_e=4/g\) for
a group of size \(g\), using \(4-4/g\) in place of the factor
two in the weight rule. Indeed \(r_e\ge1\), and any larger
contribution must touch both terminals.

A failed test does not imply impossibility. The test does not
give a universal choice of orientation, ordinary-only labels,
or groups. The local obstruction in [LocalSix.md](LocalSix.md)
explains why ignoring the conflicts outright would be unsound.
