# One noncontact deviation in any two-contact component

**Theorem.** Let \(C=(X,Y;E)\) be a finite connected simple bipartite
graph. Exactly two vertices have degree two and the others have degree
three. Give the contacts (the degree-two vertices) one exterior bit
each, counted in their sums. Prescribe parity zero on \(X\) and one on
\(Y\). There is an assignment of bits to the internal edges such that
adjacent sums differ on every internal edge and all prescribed parities
hold except possibly at a single noncontact. There is no assumption on
bridges, distances or size.

In particular the comparison across each boundary edge follows whenever
the corresponding exterior sum has parity opposite to its contact.
No other assumption on exterior sums enters the theorem.

## Proof

The contacts must lie in opposite classes by counting edges. Write
\(x\in X\), \(y\in Y\) for them, \(a,b\) for their exterior bits, and
\(n=|X|=|Y|\). Simplicity and the degrees imply \(n\ge3\).
If \(a+b\equiv n\pmod2\), use ordinary parity completion. On any
connected graph with prescribed entering bits, the sum of the target
parities must agree modulo two with the total incoming bit sum. This
condition suffices by taking the bits outside a spanning tree zero and
solving from its leaves. In the present bipartition adjacent parities
then differ. Assume henceforth that the congruence fails.

An exceptional vertex \(j\in X\setminus\{x\}\) can be given sum
three by assigning one on its three edges and zero on all other
incidences of its neighbors. Each neighbor has sum one. We require
\(y\notin N(j)\) if \(b=1\). Thus the prescription is consistent
with the exterior bits, and the total congruence on the remaining
graph holds, because exactly one parity has changed. We need only
check the separate congruences on components of \(C-N[j]\). All
further comparisons hold by parity. The complementary rule applies
to a noncontact of \(Y\).

### The maximal root component

Among the permitted candidates in \(X\setminus\{x\}\), choose \(j\)
to maximize the order of the component \(D\) containing \(x\) in
\(C-N[j]\). We check nonemptiness of the candidate set when applying
this choice. A shortest path from \(j\) to \(x\) gives a neighbor
\(t\) of \(j\) with a neighbor in \(D\).

Every such \(t\) is adjacent to every surviving candidate outside
\(D\). Indeed, if \(j'\) is a surviving candidate outside \(D\),
no vertex of \(D\) lies in \(N[j']\). If \(t\) missed \(j'\), then
\(D\) together with \(t\) would remain connected after deleting
\(N[j']\), contradicting maximality. The degree bound at \(t\)
allows at most one such surviving candidate \(j'\).

### A favorable boundary bit

For \(b=0\) all of \(X\setminus\{x\}\) are candidates. Every
surviving vertex of \(Y\) retains all its neighbors, at least two.
Hence the only possible vertex outside \(D\) in the remaining graph
is an isolated \(j'\in X\). Its three entering bits are zero and
its target is even. This settles this case by parity completion on
\(D\). Complementing bits and interchanging the class names also
settles \(a=1\).

### The two remaining bits

Now \((a,b)=(0,1)\), and failure of the original congruence means
\(n\) is even. Since \(n\ge4\), the candidate set
\(X\setminus(\{x\}\cup N(y))\) is nonempty. Use the maximal choice
above. The contact \(y\) survives. If \(y\in D\), both its neighbors
are there too, so the isolated-vertex argument again suffices.

Suppose \(y\notin D\). Write \(c_1,c_2\) for its neighbors. Both
are outside \(D\), so neither is \(x\). The only other possible
surviving vertex of \(X\) outside \(D\) is a candidate \(j'\).
Every surviving vertex of \(Y\) outside \(D\) other than \(y\)
must be a common neighbor of \(c_1,c_2,j'\), because all three of
its neighbors survive. Let \(k\) count these common neighbors,
taking \(k=0\) if \(j'\) is absent. We have \(k\le2\).

The component containing \(y\) has \(1+k\) odd targets, and the
only entering one is the prescribed bit at \(y\). Any additional
component outside \(D\) is an isolated \(j'\) with three entering
zeros. Thus even \(k\) suffices.

For \(k=1\), let \(z\) be the unique common neighbor. The other two
neighbors of \(j'\) belong to \(N(j)\). Name them \(t_1,t_2\) and
write \(t_3\) for the third neighbor of \(j\). Since \(t_3\)
misses \(j'\), it has no neighbor in \(D\) by the maximal choice.
Also \(t_3\ne y\), so its two other neighbors must be \(c_1,c_2\).
These vertices now have all three neighbors \(y,z,t_3\). The third
neighbor of each of \(t_1,t_2\) therefore belongs to \(D\).

Discard the tentative assignment at \(j\). Instead give \(t_3\in Y\)
sum zero and give all other incidences at its neighbors \(j,c_1,c_2\)
bit one. None of these neighbors is a contact. Their sums are two.
In \(C-N[t_3]\) the vertex \(y\) is isolated and has sum three,
including its prescribed one. The rest is connected, consisting of
\(D\) together with \(t_1,t_2,j',z\). Its congruence follows from
the total after the single parity change at \(t_3\). Completion there
finishes the proof.

## Independent bounded check

[ShallowTwo.py](ShallowTwo.py) is optional. It directly constructs
internal assignments in the special case where every vertex is at
distance at most two from the contacts and the component is
bridgeless. Each class has size at most seven, counting its contact,
at most two neighbors of the opposite contact and at most four
vertices at distance two from its own contact. For each class
size the script fixes the contacts as row and column zero of the
bipartite adjacency matrix. Noncontact rows and columns can be
permuted independently. A lexicographically greatest row-major
matrix in every orbit has both its noncontact rows and noncontact
columns in descending order, so it suffices to enumerate those
matrices. There can be duplicate representatives of the same graph.

Run `python -B ShallowTwo.py` with assertions enabled. It tests both
incompatible input pairs per retained matrix. For each it tries all
noncontacts in sequence until it constructs a weighting, then checks
all sums, all internal comparisons and the exact deviation set. The
27 retained matrices give 54 successful tests. The proof above is
independent of this finite check.
