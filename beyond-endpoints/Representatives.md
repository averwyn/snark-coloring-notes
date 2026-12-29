# Coordinating corrections with unrestricted contact counts

Let \(p\) be a maximum cut of a finite connected simple cubic graph.
Assume its nonempty set \(M\) of uncut edges is an induced matching.
Delete the endpoints \(D\) to obtain a nonempty graph \(H\) of
minimum degree at least two. Write \(H_i\), \(1\le i\le k\), for its
components and \(q_i\) for their numbers of contacts with \(D\).
Every contact is at a distinct vertex. Index the columns of \(P\)
by \(e\in M\), here called labels, and count their contacts at
each component modulo two. Either side of the cut can have labels.

## A sufficient condition

Declare some labels ordinary only, forming a set \(B\).
On each other label choose one terminal at which saturation
will be allowed. Call it the pin end and call the other terminal
active. Let \(Z\) comprise the two contacts of every pin end.
Assume that

* \(Z\) is independent and each \(H_i-Z\) is nonempty and connected,
* \(q_i\ge4\) for all \(i\),
* for every set \(S\) of components,
  \[
    4b(S)\le 3+\sum_{i\in S}(q_i-4),                         \tag{1}
  \]
  where \(b(S)\) counts labels of \(B\) meeting the union in one
  contact per terminal or in two contacts per terminal.

**Theorem.** There is a valid weighting inducing the prescribed
parities on all of \(H\) and changing parities at at most \(k\)
terminals. The rank of \(P\), the number of components, the
number of contacts per component and the orders are unrestricted
apart from the hypotheses above.

For \(B=\varnothing\), (1) is automatic. A simpler sufficient check
for (1) is that each \(H_i\) has at most \((q_i-4)/2\) contacts
from labels in \(B\), since every counted label uses at least
two contacts in \(S\). Only a subset of contacts must be available
for pinning. No independence condition is imposed on all contacts.

## Choices on a label

Use the binary field. At a label on side \(c\), first give its edge
bit \(c\), the active end two attachments of bit \(c\), and the pin
end two of bit \(1-c\). For labels in \(B\) choose either direction
for this starting assignment. All these terminal sums have parity
\(c\), with different values at the two ends. At label \(e\) we may
perform one of the following operations, or leave it unchanged.

1. Exchange the two pairs of attachment bits. This changes the
   component input vector by \(P_e\).
2. For \(e\notin B\), flip the bit of \(e\) and one active attachment
   in \(H_i\). This changes the vector by the unit \(\delta_i\).
   For \(c=0\) the pin terminal has sum three and the active terminal
   sum two. Both contacts of the pin terminal are assigned zero on
   each of their two internal edges and hence have sum one. For
   \(c=1\) complement all these bits and sums.

Offer one vector set \(\mathcal V_e\) per label, consisting of \(P_e\)
and, if allowed, the units of the two active contacts. We prove that
there is a basis of \(k\) vectors from distinct sets. Express the
difference between the initial input vector and the target
\((|p^{-1}(1)\cap H_i|\bmod2)_i\) in this basis. Execute just the
operations with coefficient one. This uses at most \(k\) operations,
and only the second kind changes a terminal parity.

The actual pinned contacts form a subset \(U\) of \(Z\). They have
consistent internal bits by independence. Each \(H_i-U\) remains
connected, since each vertex of \(Z-U\) has its internal neighbors
outside \(Z\). The congruence for the remaining graph follows by
subtracting the already satisfied vertex equations of \(U\).
Complete the parities on a spanning tree. Edges in \(H\) and all
attachments at nonsaturated terminals compare opposite parities.
At saturated terminals the comparison was checked explicitly.

## The basis

The independent representatives criterion used here says that
deleting any \(f\) sets must leave rank at least \(k-f\).
For a self-contained proof of sufficiency see the first paragraph
of [The rank condition](Coordination.md#the-rank-condition).

Delete \(f\) sets and let \(W\) be the orthogonal space of the
remaining vectors. It has a vector with support \(S\) of size
\(s\ge\dim W\), by setting all pivot coordinates of a row-reduced
basis to one. At each label let \(a,b\in\{0,1,2\}\) count the
contacts of its two terminals in \(S\). Define
\[
  \Delta(a,b)=[(a,b)=(1,1)]-[(a,b)=(2,0)\text{ or }(0,2)].
\]
When the components of \(S\) are switched, the least change in
the number of uncut edges at that label is \(\Delta(a,b)\).
Indeed minimize
\[
 a+(2-2a)x+b+(2-2b)y-[x\ne y]
\]
over the two terminal switches \(x,y\). Here a switch replaces
a count by two minus that count. The terminal decisions are
independent since \(M\) is induced. Thus \(\sum_e\Delta_e\ge0\)
by maximality. This aggregate inequality is all that is needed
from the maximum cut assumption.

Each label contributes \(a+b+2\Delta\) between zero and four.
An undeleted label outside \(B\) contributes zero, because its
two active contacts are outside \(S\) and its total count in
\(S\) is even. An undeleted label in \(B\) contributes zero
unless counted in \(b(S)\). Hence
\[
 \sum_{i\in S}q_i
 \ \le\ \sum_e(a_e+b_e+2\Delta_e)
 \ \le\ 4f+4b(S)
 \ \le\ 4f+3+\sum_{i\in S}(q_i-4).
\]
Consequently \(4s\le4f+3\), giving \(\dim W\le s\le f\) as needed.

## Scope

The basis argument needs no bound on the number of simultaneous
corrections. Its geometric condition supplies a common choice of
possible pins before the basis coefficients are known. Failure of
that condition is inconclusive. In particular, the family in
[BeyondEndpoints.pdf](BeyondEndpoints.pdf) shows that in general
even the conclusion about preserving all remainder parities is false.
