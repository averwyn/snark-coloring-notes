# Independent audit of the index-five layouts

This audit covers the input to the recursive check. It verifies the orbit
list and the number of initial parity masks without using the generator's
headers, shape partitions, ternary word ordering, or switch optimization.
The final section gives the graph argument applicable if the local check
leaves only the row specified there. The audit by itself does not certify
any recursive extension or any substitution theorem.

## Reproduction

With the three files in the same directory and a C++20 compiler, run

```sh
g++ -O3 -std=c++20 -Wall -Wextra -Wpedantic check_layouts.cpp -o check_layouts
./check_layouts layouts.txt
python -B test_audit.py ./check_layouts layouts.txt
```

The Python invocation is optional. On Windows use `.\check_layouts.exe`
for the executable. Supply the actual path of `layouts.txt` if it is in
another directory. The audit throws an exception on a failed check and
returns a nonzero exit status. It does not depend on C++ assertions.

The optional test runs the checker on both the original list and its
reverse, then verifies rejection of an omitted orbit, a repeated orbit
after relabeling, a nonmatching crossing pattern, a triple with a repeated
label, a suppressible two-terminal piece, and a disconnected layout. All
eight tests passed, including a run with GCC's `-ftrapv` and
`-D_GLIBCXX_ASSERTIONS` flags.

## Structural assumptions

Assume a smallest counterexample to the index-five assertion among
connected simple bridgeless triangle-free cubic graphs. Thus it admits
neither a proper three-edge coloring nor a binary edge labeling
distinguishing adjacent sums. We use the two substitution statements
that a valid binary labeling extends, preserving exterior bits, when
an edge is replaced by a connected bipartite two-terminal piece, or a
vertex by a connected bipartite three-terminal piece. A terminal counts
an incidence, so it is possible for positions of the latter to coincide.

Fix any maximum cut. Its five uncut edges form a matching \(M\), since a
single-vertex switch would improve the cut at a vertex with two uncut
edges. If the orders of the classes are \(n_i\), with \(m_i\) uncut edges
in class \(i\), then
\[
    3(n_0-n_1)=2(m_0-m_1),\qquad m_0+m_1=5.
\]
After choosing the class order the solution is \(m_0=4,m_1=1\). Denote
the ten endpoints by \(D\) and label the pairs \(01,23,45,67,89\), the
last pair in class one. Crossings \(E\) within \(D\) form a matching.
Indeed two such edges meeting at one vertex would give a path of three
vertices with three different uncut edges leaving it. Triangle-freeness
rules out the two ends of the path being mates. Switching the path
would gain three and lose only two.

Every connected component \(W\) of \(G-D\) is bipartite and all of its
edges to \(D\) cross. Record the exterior labels as a multiset, called a
word. Write \(t\) for its length and \(r\) for the number of incidences
in \(8,9\). Connectivity and bridgelessness imply \(t\ge 2\), while
subtracting the degree sums inside the component gives
\(t-2r\equiv0\pmod 3\). The total demand of a label \(v\) is
\(2-d_E(v)\).

For \(t=2\) the two exterior labels \(i,j\) are in opposite classes.
For \(t=3\) all exterior labels are in a single class. Three equal labels
would violate demand. If the word were \(i,i,j\), with \(j\) the mate
of \(i\), then \(W\cup\{i,j\}\) would have just one outgoing edge. If
\(j\) is not the mate, switching \(W\cup\{i\}\) gains the uncut edge
at \(i\) and loses only the edge to \(j\). This is a maximum cut with
two uncut edges at \(j\), impossible.

For two exterior labels that are nonadjacent and have no common
neighbor, one could replace \(W\) by the edge joining them. For a
triple of distinct mutually nonadjacent exterior labels one could
replace \(W\) by a single vertex. Both operations preserve connectedness,
simplicity, triangle-freeness and bridgelessness. For example, a bridge
in the contracted graph would yield a one-edge cut in the original by
placing the entire substituted piece on the side of its compressed
vertex. In the edge case place the piece on the side of one of the two
exterior vertices when these are separated, and with both exterior
vertices otherwise.

The bipartite index stays equal to five. The original cut induces a cut
of the smaller graph with the same number of uncut edges. Conversely
an arbitrary cut of the smaller graph can be lifted with the same
number of uncut edges by orienting the bipartition of \(W\). In the
edge case make the first attachment cross and the second has the
status of the compressed edge. In the vertex case give every contact
the bit of the compressed vertex. A proper three-edge coloring also
lifts. Close \(W\) by an edge or a new vertex as appropriate, allowing
parallel edges. The closure is cubic bipartite and splits into three
perfect matchings, by repeated use of Hall's theorem. Permute their
colors to fit the exterior. The substitution theorems lift a binary
labeling. Thus minimality forbids the two-terminal suppression and
forces every independent exterior triple to correspond to a singleton.

In a two-letter word write \(i\) in \(0,\ldots,7\) and \(j\) in \(8,9\).
A common neighbor must use one uncut edge, since \(i,j\) have opposite
bits. Consequently the necessary test for a two-letter word is
the presence in \(E\) of one of
\(ij,\ (i\mathbin{\mathrm{xor}}1)j,\ i(j\mathbin{\mathrm{xor}}1)\).
A triple containing a matched pair cannot be a singleton by
triangle-freeness. All other triples are singletons as proved above.

For a piece put \(\sigma=\sum_{v\in W}p(v)\bmod2\). A singleton has its
bit fixed by its neighbors. The local check treats a two-terminal
piece independently of its bit. All other words receive one freely
enumerated bit each. In particular the count includes a bit for every
triple containing a matched pair. Counting only words of length at
least four would undercount.

## Orbit certificates

The pair group consists of \(4!\) choices of order for the first four
pairs and \(2^5\) independent swaps of their ends. Choosing neighbors
of \(8,9\) independently in the other class or choosing no neighbor,
excluding a common selected endpoint, gives \(9^2-8=73\) crossing
matchings. Minimizing their images in the group yields the four
representatives in the table.

For each representative of \(E\), let \(S\) be its stabilizer. Each
input row is checked for exact demands and each word is checked as
above. For each of the 1,022 nonempty proper subsets \(U\) of \(D\),
let \(m\) be the number of pairs of \(M\) separated by \(U\) and let
\(a_W\) be the number of occurrences from \(U\) in a word. Write
\[
    q=|\delta_E(U)|+\sum_W\min(a_W,t_W-a_W).
\]
Switch \(U\) and choose independently whether to switch each whole
piece. The least possible loss of crossing edges is \(q\) and the gain
is \(m\). Maximality and bridgelessness require \(q\ge m\) and
\(q+m\ge2\). Constant choices on \(D\) satisfy these conditions on
every nontrivial switch since every piece has at least two exits.

A row is canonicalized by minimizing its sorted multiset of words
over all of \(S\). Every supplied row must have a different canonical
form within its family. Its orbit size is \(|S|\) divided by the
number of permutations of \(S\) fixing the row. The sum of these sizes
counts distinct labeled layouts covered by the list. Weighting each
orbit size by \(2^b\), with \(b\) free bits on the representative,
similarly counts the labeled layouts with parity choices. No
identification of masks by residual automorphisms is required.

## Separate exhaustive count

The second count starts with the ten label demands. Choose any nonempty
subinventory meeting the arithmetic and triple conditions as the next
word. Use nondecreasing keys (length, base-four encoding of multiplicities).
The whole remainder can be the last word if its key is large enough and
it is allowed. Otherwise, or in addition, enumerate every acceptable
next word of length at most half of the remaining total. In any sorted
sequence with at least two remaining words this bound is automatic.
This enumerates each labeled multiset exactly once before the final
filters. It does not assume a prescribed multiset of word shapes.

To evaluate cuts, fix a switched subfamily of words, recording its
vector \(z\) of label counts. At label \(i\) of demand \(h_i\) the
crossing loss on incidences to the pieces is \(z_i\) when unswitched
and \(h_i-z_i\) otherwise. This is evaluated simultaneously on ten
labels using a pair of bits per label, representing counts \(0,1,2\)
by \(00,01,11\). The popcount of the XOR with the vector equal to
\(h_i\) on switched labels and zero elsewhere gives the total loss.
The program precomputes incompatibility for each feasible \(z\) by
testing all 1,024 switches on \(D\), skipping the two trivial cuts.
It then considers every subfamily omitting the final word, which is
sufficient by complementation. The prefix sums for these tests are
stored in a separate array. If an obstruction occurs, extensions of
the prefix are still counted in the raw enumeration but never accepted.

The number of words is at most eight. Indeed for \(c=|E|\), at most
\(4-c\) words have length two, so \(n\) words need at least
\(3n-(4-c)\) incidences and there are only \(20-2c\). Hence
\(n\le8-c\). A prefix before the last word has length at most seven,
so the array of 128 subfamily totals suffices. Every base-four word
fits in 20 bits and the sorting key in 25. All multiplicities are
at most two, with no interdigit carries in prefix sums. All shifts
of the unit for an incidence are by at most 18 bits. The count
accumulators are 64-bit unsigned integers.

## Results

All columns refer to the displayed crossing pattern, without multiplying
by the size of its orbit. The raw column includes the size, congruence
and distinct-triple tests. The next column also enforces the two-letter
test. The two labeled columns additionally enforce all switch tests,
and they agree exactly with the two orbit-size sums from the input.
The last column counts all initial parity masks over the supplied
representatives.

| \(E\) | Stabilizer | Raw | After two-letter test | Labeled | Labeled with masks | Orbits | Roots |
|---|---:|---:|---:|---:|---:|---:|---:|
| none | 768 | 50,653,453 | 12,769,665 | 2,062,979 | 28,530,294 | 6,872 | 97,920 |
| 08 | 48 | 3,906,560 | 1,378,086 | 162,950 | 1,811,172 | 6,467 | 72,292 |
| 08 19 | 96 | 341,192 | 146,882 | 11,091 | 108,758 | 417 | 4,012 |
| 08 29 | 16 | 341,192 | 172,812 | 14,450 | 136,928 | 1,642 | 15,546 |
| Total | | 55,242,397 | 14,467,445 | 2,251,470 | 30,587,152 | 15,398 | 189,770 |

Each listed orbit is valid and the orbits are disjoint. Equality of
cardinalities with the exhaustive labeled count proves coverage.
This certifies the finite input. It makes no claim that each retained
layout occurs in an actual graph.

## Eliminating the paired-star state

Suppose the local verification on every other root succeeds and the
only state left is the row

```text
- 024 135 6789 0123456789
```

with mask one on its two free words in order from the low bit. In the
supplied ordering this is row 4,224 counting from zero, with piece
parities \(1,1,1,0\). The following argument only needs the word
structure.

In a smallest counterexample every maximum cut then has exactly two
singleton components of \(G-D\). Their centers \(s_0,s_1\) have
disjoint neighborhoods \(T_0,T_1\), each of size three, joined to
one another by three matching edges of \(M\). Write \(F\) for the two
remaining uncut edges. Switch \(s_1\) and all three vertices of \(T_1\).
The three matching edges become crossing and the three unused edges
of \(T_1\) become uncut. The leaves of a star are independent by
triangle-freeness, so these are three separate edges. The resulting
cut is maximum. Their far ends form a new triple \(T_2\) of distinct
vertices avoiding the ends of \(F\) because the new uncut edges form
a matching. The center \(s_1\) is again a singleton after deleting
the new endpoints of the uncut edges. Since every maximum cut has
the stated form, the second singleton has neighborhood exactly \(T_2\).

Inductively assume there is a chain of disjoint stars ending at \(s_j\)
with perfect matchings between consecutive leaf triples and with
the last matching uncut. All these stars avoid the endpoints of \(F\).
Switch the last star as before. All centers and intermediate triples
have their degrees filled, so the only possible old leaf reached by
an unused edge is in \(T_0\). If such a leaf is reached, its three
neighbors are \(s_0\), its original partner in \(T_1\), and the newly
matched partner in \(T_j\). The newly matched partner is in the new
endpoint set. The original partner has a neighbor \(s_1\) outside
the new triple, since every center already has degree three entirely
within its star. Thus only \(s_0\) could be a center for the new
triple, and that triple must be all of \(T_0\). The resulting closed
chain is a component of \(G\) with every degree filled, disjoint
from \(F\), contradicting connectedness.

If no old leaf is reached, the new center cannot be old either,
since every old vertex has at least one neighbor in the chain. It
cannot be an endpoint of \(F\) since it is outside the new endpoint
set. The larger disjoint chain therefore has the same properties.
Finite order precludes indefinite extension, proving the contradiction.
