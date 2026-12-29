# Independent full-label audit at index four

Run `python -B check_four.py four.txt --mutations` with Python 3.10 or
newer, substituting the path of the index-four layout list. No third-party
libraries or imports from the generator are needed. Omitting `--mutations`
skips only the order and rejection tests. The audit uses explicit checks
and remains active in optimized Python.

## Why the input has this form

Let \(m_i\) count the uncut edges in class \(i\) of a maximum cut of a
simple bridgeless triangle-free cubic graph of bipartite index four.
If \(n_i\) denotes its class size, then
\(3(n_0-n_1)=2(m_0-m_1)\), and \(m_0+m_1=4\), giving \(m_0=m_1=2\).
A single-vertex switch proves that the uncut edges form a matching.
Label these pairs \(01,23,45,67\), with \(0,\ldots,3\) on one side.
Write \(D\) for the eight labels. A two-edge path of crossing edges in
\(D\) has three distinct mate edges leaving it by triangle-freeness.
Switching it gains three and loses two. Thus the crossing edges inside
\(D\) form a matching \(E\) as well.

The same two- and three-terminal minimality arguments used at index
five apply here. In brief, record every component of \(G-D\) by its
multiset of exterior labels. The label \(i\) must occur \(2-d_E(i)\)
times in total. Each word has length \(t\ge2\) by bridgelessness, with
the incidence counts on the two sides congruent modulo three by
subtraction of degree sums. A triple \(i,i,j\) is impossible. If \(i,j\)
are mates, the component with \(i,j\) would have a one-edge boundary.
Otherwise switching the component and \(i\) preserves the cut size
and produces two uncut edges at \(j\). A legal triple has three distinct
labels in a class of order four, so it contains a matched pair. It cannot
correspond to a singleton, since that would make a triangle. Consequently
every word of length at least three receives one free parity bit. A
two-terminal piece uses the unrestricted two-terminal result, which does
not need this bit.

A two-letter word has exterior labels in opposite classes. These must
be adjacent or share a neighbor, since otherwise suppressing the piece
preserves all required graph hypotheses and both kinds of solution
would lift by the substitution results. A shared neighbor is necessarily
among the eight labels, since one of the two incident edges is uncut.
The audit checks these conditions directly on the graph with edges
\(M\cup E\).

## Independent enumeration

The checker chooses any subset of \(c\) left vertices and any injection
from that subset to the four right vertices. This gives
\(\sum_{c=0}^4\binom4c^2c!=209\) labeled crossing patterns. No orbit
reduction is used for the target enumeration.

Words are base-four numbers with digits \(0,1,2\) for multiplicities.
A word is ranked by its length and then by this number. Choose a
subinventory as the next word with rank at least its predecessor's.
The entire remaining inventory is a possible last word if it is legal
and has sufficient rank. In every longer sequence, its first word has
length at most half the remaining total. Testing all such subinventories
therefore enumerates every multiset exactly once.

For each resulting layout the program tests the two-terminal condition.
Then fix a switched subfamily of whole components, recording its vector
\(z\) of incidence counts at the labels. At label \(i\) of demand \(h_i\),
the crossing loss from its links to the components equals \(z_i\) when
the label stays and \(h_i-z_i\) when it switches. The program maps each
digit \(0,1,2\) to \(00,01,11\) and counts the differing bits between
\(z\) and the vector of demands of switched labels. Adding the split
edges in \(E\) gives the total crossing loss \(q\). Let \(m\) count the
split mate pairs. For all 256 choices of switched labels the requirements
on a nontrivial switch are \(q\ge m\) by maximality and \(q+m\ge2\) by
bridgelessness. The checker skips label choices imposing no positive
requirement on incidence loss and excludes the empty switch. By
complementation it is enough to test subfamilies omitting the last
word. The full switch is thereby excluded as well.

Independently the checker obtains the 128 relabelings by filtering all
\(8!\) permutations for preservation of mate pairs and of the unordered
two classes. It expands each input representative under the entire
group. The orbits must be disjoint and their union must equal the
full labeled target set. For each row with \(b\) words of length at least
three it counts \(2^b\) parity masks. Swapping sides can flip a parity bit
on an odd-order component, but it permutes this full set of masks.
The total over labeled rows is separately checked against the orbit-size
weighted sum on the input representatives.

## Counts

Here the first four count columns after \(c\) include every labeled
crossing matching with \(c\) edges. The raw column uses the size, side
congruence and distinct-triple rules, the next column adds the two-letter
rule, and the labeled column also adds all cut tests. The last two columns
count the layout representatives and their initial masks.

| \(c\) | Matchings | Raw | After two-letter test | Labeled | Labeled with masks | Orbits | Roots |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 213,045 | 28,459 | 9,971 | 102,510 | 248 | 2,518 |
| 1 | 16 | 405,104 | 72,288 | 21,904 | 161,600 | 317 | 2,282 |
| 2 | 72 | 262,080 | 64,680 | 15,752 | 83,696 | 216 | 1,176 |
| 3 | 96 | 62,688 | 21,984 | 3,808 | 14,592 | 43 | 166 |
| 4 | 24 | 3,720 | 2,168 | 192 | 592 | 9 | 28 |
| Total | 209 | 946,637 | 189,579 | 51,627 | 362,990 | 833 | 6,170 |

The list passed the audit in both orders. Mutation tests detected an
omitted orbit, a duplicate, a nonmatching crossing pattern, missing
incidences, a suppressible two-terminal piece, and a disconnected
boundary. This establishes coverage of the stated finite layout model.
The recursive extension check and the mathematical substitution
arguments are separate parts of the proof.
