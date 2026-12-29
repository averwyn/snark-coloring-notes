# Four shared parts

Use the ten-position setting of *Repeated contacts at small edge
cuts*. Suppose \(W,F\) both occupy four maximal tight parts and
these are the same four parts. The following argument completes
this case. It uses Theorem 1 and the signed-incidence facts of
Wire.md.

## A rigid boundary triple

Let \(T\) be a connected simple tight piece with the three
variable-side boundary positions \(w,d,z\). All triple vertices
are cubic, and so are all variable vertices when positions
are counted. Suppose for some \(\rho\in\{+1,-1\}\) every
ordinary assignment satisfies
\[
                       d=-w,\qquad z=\rho w
\]
in actual spins. Then \(T\) has an assignment with all three
boundary vertices saturated, \(w=d\) in spin and all mixed paths
of order at most three.

We prove this by induction. Ordinary assignments exist by the
forest rule, so the vertices \(w,d\) are distinct. If \(z=w\)
as vertices, remove \(w\). It has one internal neighbor \(j\).
The remaining connected balanced piece has cut ends \(d,j\).
Theorem 1 of Wire.md permits the prescribed saturated spin at
\(d\) and the same input spin at the mixed vertex \(j\).
Restore \(w\) saturated at this spin. The case \(z=d\) is
symmetric.

With three distinct contacts, close \(T\) by a new triple vertex
\(m\) adjacent to \(w,d,z\) with signs \(+1,-1,\rho\). All other
signs are positive. The signed closure \(C\) has no ordinary
solution, since the new triple would be constant. Hence this
signing is Pfaffian. Complement the signs at \(m\) if necessary
to obtain exactly one negative edge. By Lemma 4.9 of Funk et al.
as stated in Wire.md, \(C\) cannot be 3-connected. It is simple,
cubic and bipartite, hence has no bridge and must have a two-edge
cut. Here we use the equality of edge and vertex connectivity
for simple cubic graphs. Each shore of such a cut is connected
and has one cut end of each class by degree balance.

If a two-edge cut separates \(m,z\), the shore away from \(m\)
is a balanced piece \(U\) with cut ends \(z\) and \(g\), the
latter adjacent to \(z'\) on the shore of \(m\). Deleting \(m\)
from its shore gives a smaller tight piece \(T'\) with positions
\(w,d,z'\). It is connected, since any component has strictly
positive difference by degree count and connectivity of \(C\),
and the total difference is one.

There is an ordinary assignment of \(U\) with input \(+1\)
at \(g\), using its variable class saturated. Indeed a fresh
degree-one variable for that input gives the forest rule by
degree count and connectivity. Complement if necessary. Denote
its spin at \(z\) by \(\sigma\). Any ordinary assignment in
\(T'\) extends through this pattern or its complement, so
\(d=-w\) and \(z'=\sigma\rho w\) hold in every such assignment.
Apply induction and restore \(U\) with \(z\) saturated and input
at \(g\) equal to the resulting spin at \(z'\), by Theorem 1 of
Wire.md. No paths join across the cut.

Otherwise choose any two-edge cut. Its shore \(U\) away from
\(m,z\) has cut ends \(a\) in the variable class and \(b\) in
the triple class. At most one of \(w,d\) lies there, necessarily
at \(a\). In the exterior represent \(a\) by a fresh degree-one
variable. Delete the incidence \(mz\) and use \(m\) as a binary
row with signs \(+1,-1\) requiring equality at \(w,d\).
The forest rule holds. Indeed any \(s>0\) rows use at least
\(s\) variables. Equality without \(m\) would close a component
of \(C\). With \(m\), equality leaves just one spare incidence
at the variables, excluding the fresh variable. It also excludes
\(z\), since restoring \(mz\) would then close a component.
Thus the selected vertices in \(C\) give a two-edge cut
separating \(m,z\), a contradiction. Solve the exterior, then
use Theorem 1 of Wire.md to prescribe both spins on the cut
of \(U\), with \(a\) saturated and \(b\) mixed. Drop the binary
row. Again no paths join across the cut. This proves the claim.

## Application

If the product of the four ratios of \(F\) spins to \(W\)
spins can be positive, choose these patterns on the four parts.
The two-row test gives an odd \(W\) and a split \(Y\). The
supports have sizes four and two, and a difference-two subgraph
cannot accommodate the eight positions of \(W,F\). Then \(F\)
is odd as well, proving the terminal alternative. This step also
works with an internal pattern from the preceding claim, since
all boundary vertices are saturated and the pattern and its
complement provide a phase.

Otherwise every ratio is fixed under ordinary assignments, with
negative total product. Choose a part \(T\) of negative ratio.
Denote its \(W,F\) contacts by \(w,d\), and its last position by
\(z\). They have \(d=-w\). A repeated vertex at \(z\) has already
been handled by the first step of the claim, which used no
hypothesis on the third spin. If the three vertices are distinct
and \(z\) is a mark or leads anywhere except \(y\), the reversal
theorem of Reverse.md applies.

It remains that \(z\) leads to \(y\). In any fixed ordinary
assignment of \(T\), the other parts permit equal spins on
\(W\), by the four-shared-parts argument of Shared.md.
Indeed a subgraph containing the four shared phases has
difference at least four. The same bound with four replaced
by the number of shared phases in any subgraph follows by
adjoining the missing phases. Hence Hall matching can avoid
all four phases, and directing the matched phases to free
roots sets the four spins arbitrarily. With \(W\) constant,
\(F\) is odd and the common \(W\) spin is the exposed spin
at \(x\). Any assignment with \(z=-w\) therefore finishes the
proof. Otherwise \(z=w\) in every ordinary assignment of \(T\).
The claim gives a new pattern with \(w=d\). Its use changes
the total product of ratios to positive and completes the proof.
