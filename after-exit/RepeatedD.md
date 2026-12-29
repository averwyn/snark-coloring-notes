# An internal repeat in the three positions

Use the notation of the seven-position calculation in RepeatedW.md.

**Theorem.** If \(W\) occupies four different maximal tight parts and \(D\) has a repeated part, the terminal alternative holds.

Let \(Q\) be the repeated part. It cannot contain all of \(D\), since adjoining \(a,u\) would leave only the edge to \(x\). Fix a pattern of \(Q\) with product \(\epsilon\) at its designated pair, and denote the remaining spin of \(D\) by \(I\). If the last position of \(Q\) occurs at \(W\), omit that position from \(W\) and require the product of the three remaining spins to be \(-\epsilon I\). This single row is available, since three distinct phases cannot all cancel against one more. The omitted part has no other attachment. Use its complement to set the omitted spin to the majority of the three, and take \(x\) at \(-\epsilon I\). This is exactly the second reservation test of Adjacent.md.

If the last position is free, the pair cannot be \(m,n\), since adjoining \(a\) would leave only \(au\). Thus the pair is \(v,m\) up to exchanging \(m,n\). A free position at \(y\) gives the cut containing \(uv\) that separates the terminals, already solved in Adjacent.md. For a mark use Section 5 of Fixed.pdf with the mixed edge \(ua\), external inputs from \(x,n\), and the mark version of the crossed-pair theorem. Impose negative product on the four \(W\) spins and take \(x\) at the opposite of their majority. This completes \(b,p,c\), with both terminals saturated.

Otherwise the last position is an edge from a vertex \(z\) of \(Q\) to an exterior vertex \(h\) on the triple side. We shall use the following two prescriptions outside \(Q,h\).
\[
           \prod W=-1,\qquad
           \text{a prescribed product on the two other positions of }h.
\]
A mark at \(h\) supplies the second condition directly. Otherwise these are independent rows on the original remaining phases, since the first has support four and the second has support two by maximality. The two-row criterion could fail only in a subgraph of difference two containing all their supports. Its six spare slots are used by the four \(W\) positions and the two positions at \(h\), even when some of the supporting phases agree. In particular \(I\) is outside. Expanding this subgraph, adjoining \(Q,h\) and the six vertices \(x,p,u,a,b,c\) leaves only the edge at \(I\), a bridge. Thus both rows are available.

Set \(x\) at \(X\) opposite the majority of \(W\). For a pair \(v,m\) apply Section 5 of Fixed.pdf again, now choosing the prescribed product at \(h\) to be its sufficient sign, independent of \(X,I\). For a pair \(m,n\) reverse \(Q\) in the ordinary orientation with equal incoming spins at \(m,n\), choosing the third input freely. Such a choice exists by the three-contact identity, since the mean product on the two reversed inputs has magnitude at most \(1/3\). Keep the off-pair at the third position, including an input from \(a\) if its vertex is repeated. Prescribe the opposite of its product at \(h\). Complement the reversal to set both inputs from \(a\) to \(-X\) and saturate \(a\) at this spin. Then \(u\) is isolated mixed, and \(zh\) is an allowed mixed edge, even with a mark at \(h\). Both terminals are saturated. This proves the theorem.
