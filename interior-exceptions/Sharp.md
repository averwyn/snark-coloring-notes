# Sharp terminal and contact counts in the twisted family

Use the order-\(240m+50\) graph and the cuts of Section 2 of
[Contacts.md](Contacts.md). A terminal is an endpoint of an uncut
edge. A contact is a vertex outside the terminals adjacent to a
terminal. A deviation is a sum parity differing from the chosen side.

**Proposition.** At every maximum cut, every valid binary weighting
has at least \(13m\) terminal deviations and at least \(m\) contact
deviations. The same weighting attains both bounds with no further
deviations. Thus the minimum total number of deviations is \(14m\).

## Lower bound without any restriction on the remainder

If both terminals of an uncut edge on side \(c\) have their
prescribed parities, their sums must be \(c,c+2\). Their common edge
then has bit \(c\), and the attachment pairs are \(00,11\) in some
order. Call this an ordinary label.

Consider adjacent contacts \(x,y\) of sides zero and one, respectively,
each attached to an ordinary label. Both necessarily retain their
parities. Indeed the exterior bit \(b\) at \(x\) forbids \(1+2b\)
there. An odd sum at \(x\) is possible only for \(b=1\) and sum one.
Then \(xy\) has bit zero. If the bit at \(y\) from its terminal is
zero, the terminal forbids zero and \(y\) must have sum one. If that
bit is one, the terminal forbids two and \(y\) must again have sum
one. Both contradict validity. Complementation proves the assertion
at \(y\).

In a complete six-vertex block \(B\), suppose that the labels at its
two pairs of contacts are ordinary, each sending its two opposite
attachment bits into the block. The edges \(x_i y_i\) for \(i=1,2\)
force the four contact parities by the preceding observation.
The center \(x_0\) cannot have sum one, since both \(y_i\) would
then have sum three, forcing two ones at \(x_0\). It cannot have
sum three, since both \(y_i\) would then have sum one, forcing both
their exterior bits to be zero. Thus \(x_0\) is even, and by
complementation \(y_0\) is odd. Summing the prescribed parities
requires odd total input, but the two labels send two ones.

Consequently every even ring block requires at least one deviating
terminal among its two incident ring labels. Different even blocks
use disjoint pairs of labels. The intact block inside each copy of
\(T\) gives the same obstruction on its own two labels.

In the four-square part of \(W'\), suppose all four labels
\(L,R,S_0,S_1\) are ordinary. In each intact square all four
vertices are contacts attached to those labels. Applying the
adjacent-contact observation along the square forces all four
prescribed parities. The total input must be even. The ordinary
diagonal label contributes one, so \(L,R\) must send different bits
there. But the two
attachment bits at an end of either label are equal, and the bits
at its other end are opposite. Thus the two labels differ at just
two of the four index pairs, insufficient for the three intact
squares. This forces at least one deviating terminal among the eight
of the four-square part.

These sets of terminals are pairwise disjoint. There are \(m\) even
ring blocks and \(4m\) pieces \(W'\), each with two copies of \(T\)
and one four-square part. The terminal bound is therefore
\[
                         m+4m(2+1)=13m .
\]
The separate \(m\)-contact lower bound is the one proved in
[Contacts.md](Contacts.md), with no hypothesis on the terminals.

## Checking the common witness

For the certificate of Contacts.md, the following table gives
the side bits and the actual integer sums, one digit per listed
vertex. The orientations are the displayed ones before any local
complementation. In a complemented piece \(p\) becomes \(1-p\) and
\(s\) becomes \(3-s\), preserving the deviation indicators.

| Terminals in local order | Row | \(p\) | \(s\) | Deviating terminal |
|---|---|---|---|---|
| \(u_i,v_i\) | \(i\) even | 00 | 12 | \(u_i\) |
| \(u_i,v_i\) | \(i\) odd | 11 | 31 | none |
| \(L_1,L_2,R_1,R_2\) in \(T\) | \(t=0\) | 0011 | 2331 | \(L_2\) |
| \(L_1,L_2,R_1,R_2\) in \(T\) | \(t=1\) | 0011 | 0201 | \(R_1\) |
| Four-square labels, vertices \(0,\ldots,7\) | exterior bit at \(A\) zero | 00001111 | 02201013 | 5 |
| Four-square labels, vertices \(0,\ldots,7\) | exterior bit at \(A\) one | 00001111 | 02323113 | 2 |
| Each uncut Petersen edge, lower sum first | side \(c\) | \(c,c\) | \(c,c+2\) | none |

The ring sums come from the three bits at each terminal in
[BeyondEndpoints.tex](BeyondEndpoints.tex). In \(T\), add the two
attachment bits at each terminal to its matching bit in the two
displayed rows of Contacts.md. The four-square sums come from the
two 47-bit rows of BeyondEndpoints.tex. Replacing the cube preserves
the bit at the four-square terminal because the two consecutive
copies transmit the bit twice. The expanded Petersen assignment
preserves the sums on every uncut edge.

This gives exactly \(m+8m+4m=13m\) deviations at terminals. For
completeness the two six-vertex blocks inside \(T\), in the order
\(x_0,x_1,x_2,y_0,y_1,y_2\), have side word 000111 and sum words
020111 and 020111 for \(t=0\), or 222113 and 220131 for \(t=1\).
Thus all those parities are preserved. The remaining vertices have
the parities verified in the original assignment, with the sole
exceptions \(y_1\) of the \(m\) even ring blocks. Those are contacts.
The two lower bounds are attained simultaneously.
