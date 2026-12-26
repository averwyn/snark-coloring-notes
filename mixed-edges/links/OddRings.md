# A single insertion can destroy even unrestricted feasibility

**Proposition.** For every positive \(h\) there is a connected bridgeless simple triangle-free cubic graph on \(24h\) vertices with a labeling satisfying \(P_2\), and a single edge of this graph on which inserting one eligible two-terminal piece of order 12 makes *all* locally irregular two-edge-colorings impossible. There is also a family on \(28h\) vertices, of girth five, with an initial \(P_4\) labeling and a destructive insertion of order 14. All these graphs before and after the insertion are properly three-edge-colorable. Consequently this obstruction rules out an extension statement that drops the non-Tait hypothesis, without refuting either question for snarks.

Write \(K,C\) for the two pieces below, with free incidences at vertices 0 and 1 in graph6 numbering.

| Piece | graph6 | Order |
|---|---|---:|
| K | KSP@P?UCOQ?b | 12 |
| C | MSP@@?QCOS@C@Q@D? | 14 |

A ring of \(m\ge2\) copies of a single type joins terminal 1 of each copy to terminal 0 of the next, cyclically. The new edges have distinct ends, even for \(m=2\). Each piece is connected, bridgeless and triangle-free. Every new edge lies on a cycle. A cycle using a new edge goes around the whole ring, traversing every copy between its two terminals. Each such internal traversal needs four or more edges, so the resulting girths are the internal girths four and five. Each piece can be properly three-edge-colored with the same color on both free ends. Repeating such a coloring around the ring verifies the claimed Tait status.

Consider *only* the condition of unequal incident sums at the ends of every internal edge, counting the free incidences when computing these sums. There is no restriction on mixed components here. Let \(b_i\) and \(d_i\) be the bit at terminal \(i\) on its free incidence and the sum at that terminal. By taking complementary bits we can normalize \(b_0=0\). The following table counts all possibilities on each piece.

| \((b_0,d_0,b_1,d_1)\) | K | C |
|---|---:|---:|
| (0,0,0,0) | 4 | 2 |
| (0,0,1,2) | 4 | 0 |
| (0,0,1,3) | 0 | 2 |
| (0,1,0,1) | 8 | 8 |
| (0,1,1,2) | 0 | 8 |
| (0,1,1,3) | 4 | 0 |

The script odd.py loops over the eight bit triples at each successive vertex. It discards a partial assignment only if a fixed bit disagrees, two completed adjacent sums agree, or the normalization fails. It counts every complete assignment before doing any path test.

Let \(s_i\) be the indicator that \(d_i\) is 0 or 3. In both pieces every mixed terminal satisfies \(d_i=b_i+1\), and a saturated terminal has \(d_i=3b_i\). This property includes complementary assignments. Across a joining edge the two bits agree, so unequal sums require opposite values of \(s\). Set the phase of a terminal equal to \(s\) for \(C\), and to \(s\oplus b\) for \(K\). On each piece the table forces the phases to be equal, and on each joining edge they must differ. This is impossible around an odd ring.

For an even ring of \(K\)'s alternate a witness for (0,0,1,2) and its complement. For an even ring of \(C\)'s alternate witnesses for (0,0,0,0) and (0,1,0,1). In the witnesses found by odd.py the mixed components within each piece are paths of order at most two and four, respectively. Each joining edge has a saturated endpoint, so no mixed path length increases. The script prints the internal bits in increasing lexicographic order of the endpoint pairs, as well as Tait colors in this order.

Starting with \(m=2h\) and replacing a joining edge by one more copy turns the even ring into the forbidden odd ring. Every edge except that single edge of the original core remains direct.
