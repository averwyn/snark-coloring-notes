# Reduction of arbitrary bipartite tails

Use the word and edge rules and the incidence lemma of *Simultaneous saturation after deleting an exit*. In a graph whose deletion \(H=G-r\) is nonbipartite and \(H-f\) bipartite, all bridges separate the two terminals. Exactly one of the pieces left after deleting every bridge is nonbipartite. Call it \(K\). The edge \(f\) is in \(K\). Everything before or after \(K\), if nonempty, is a connected bipartite tail.

Let \(L\) be such a tail. It has a free position at the vertex \(p\) facing \(K\) and another at \(u\) facing the deleted exit. Each vertex has three positions including at most one ordinary mark. The two positions may belong to the same vertex only for a marked singleton. For each \(i\in\{0,1\}\), let \(Q_i\) denote the mixed states of bit \(i\). Write \(S_i\) for the saturated state of bit \(i\) and \(T=\{S_0,S_1\}\), \(Q=Q_0\cup Q_1\).

Let \(X\) be the states at the facing vertex **in** \(K\) which can join to \(L\) with \(u\) saturated. Define \(Y\) similarly requiring \(u\) mixed with free bit zero. These two sets need not be witnessed by the same assignment. Empty tails have \((X,Y)=(T,Q_0)\). To settle the terminal alternative it suffices to realize a pair in \(X_1\times X_2\) or \(Y_1\times Y_2\) at the two exposed positions of \(K\), with the subscripts now indexing its two tails.

## Opposite colors at \(p,u\)

We always have \(X\supseteq T\) and \(Y\supseteq Q_i\) for some bit \(i\). If \(L\) has a mark then \(Y\supseteq Q\), and \(X\) accepts either mixed type of either bit at capacities at least three. When \(p\) is unmarked, \(X\) includes both bits of at least one mixed type at all positive capacities, and with a mark elsewhere this holds for both mixed types.

Indeed saturating the color of \(u\) and using the incidence lemma makes \(p\) isolated mixed. It can place four units at the position toward \(K\), or at least two if marked. In the latter case, for either bit at its single neighbor we can use either type at \(p\). A majority free position can be achieved by the neighboring bit and a minority mark, and a minority free position by the opposite bit and a majority mark. These two choices cost one and two units in some order. The mark cost is assigned at the mark and all spare capacity at the free position. For an unmarked \(p\), one of the two types is available with four units. Complementation gives either bit. Compatibility gives the stated claim on \(X\), since in the unmarked case four units at \(p\) allow even one at a mixed partner, while in the marked case the charge-one choice gives one type with three units at \(p\). In particular \(X\) always accepts either saturated state.

For \(Y\), saturate the color of \(p\) and mix the color of \(u\). Complementation can set the free bit at \(u\) to zero, giving one \(Q_i\) in \(Y\). If \(u\) has a mark, set the bit at its saturated neighbor arbitrarily and adjust the mark at \(u\), allowing both bits at \(p\). If \(u\) has no mark and neighbors \(v,w\), we can make \(v\) or \(w\) differ from \(p\) whenever \(L\) has a mark. Otherwise the one-row incidence test fails for both differences, so by the union property of tight subgraphs a single tight subgraph contains \(v,w,p\). This reasoning includes coincidences with \(p\). Its three spare positions go to \(u,u\) and the free position of \(p\), leaving no mark and no edge to any further vertex. Adding \(u\) exhausts \(L\), a contradiction. We now have either a nonconstant pair at \(v,w\) or a pair constant at the bit opposite to \(p\). To choose the relative bit at \(u\) either way, use this construction when we want the free bit at \(u\) to equal that at \(p\). When we want them different, use the same proof with \(v=p\) or \(w=p\) as desired equalities instead of differences. A coincidence is then already a success. The one-row test is independent of the right side, so at least one assignment achieves either requested relative bit. Complement to give free bit zero at \(u\).

To prove the stronger claim for \(X\) in a marked tail, induct on its size. If \(p\) is marked, both types have two units available in the calculation above. Otherwise prescribe either parity at the neighbors of \(p\) in the system saturating the color of \(u\). Success gives both types at \(p\) with four units. Failure gives a tight subgraph containing its two neighbors. This consumes two of the three spare positions. If the third were a free position, adding \(p\) would exhaust the tail. The third would have to be the position at \(u\), leaving no mark. Thus there is exactly one edge out to the rest. Adding \(p\) to that tight subgraph gives an unmarked prefix \(J\) with terminals \(p,q\) of opposite colors, where \(q\) has the outgoing edge. No other vertex in \(J\) has a free position, so \(u\) lies beyond that edge. The remaining tail has opposite colors at its two terminals and retains all marks. Induction allows it to accept either mixed type of either bit with four units at \(q\) when \(u\) is saturated. Saturate the color of \(p\) in \(J\), leaving \(q\) isolated mixed with four units available. Both bits at \(p\) can be used and hence \(X\) contains all \(Q\).

## Equal colors at \(p,u\)

Write \(H_{i,j}\) for the majority states of bit \(i\) and capacity at least \(j\), and \(L_{i,j}\) for the corresponding minority states. We have \(X\supseteq Q\). For some bit \(i\) one of the following holds.
\[
\begin{split}
 Y&\supseteq T\cup L_{i,2}\cup L_{1-i,3}\cup H_{1-i,3},\\
 Y&\supseteq T\cup L_{i,3}\cup L_{1-i,2}\cup H_{1-i,2}.
\end{split}
\]
These are exactly the two single-mark profiles with a possible interchange of bit labels in \(Y\). When \(p\) has two neighbors in \(L\), we can strengthen these bounds to
\[
 Y\supseteq T\cup L_{0,1}\cup L_{1,1}\cup H_{i,1}
\]
for some \(i\). In particular all such tails accept at least one bit of either mixed type with capacity at least three in \(Y\).

For \(X\), saturate the part of \(p,u\). The saturated bit at \(p\) can be either. For \(Y\), we can always make \(p,u\) both mixed with free bits of either prescribed relative parity. To see this, place a new variable on the two free contacts and flip one occurrence if necessary. Apply the ordinary incidence lemma with no extra rows. A signed occurrence changes only the right side of a selected pair difference. The new variable has at most two incidences so no component is closed cubic. Marks allow direct choice at their vertices. When \(u=p\) choose the remaining marked bit to make the three bits nonconstant. Thus \(Y\supseteq T\).

We prove the other claims by induction on tail size. For a marked singleton \(p=u\), fix free bit zero on the position at \(u\). For a \(P\) mark the compatible mixed states across the other position are
\(L_{0,2}\cup L_{1,3}\cup H_{1,3}\).
For an \(N\) mark the corresponding set is
\(L_{0,3}\cup L_{1,2}\cup H_{1,2}\).
These follow by considering the three nonconstant triples with the first bit zero and assigning all available capacity to the second position after meeting the minimum mark charge. For \(p\ne u\) and \(p\) of degree one, saturate its neighbor by the ordinary opposite-part assignment and choose the free bit zero at \(u\). Now \(p\) has exactly the same choices as in the singleton calculation with its neighbor bit in place of zero. This gives the required possible bit interchange.

It remains to treat \(p\) with its two neighbors \(v,w\). Saturate the opposite part, using ordinary triples except at the free positions. If the row \(v+w\) passes the incidence test then impose parity one. At \(p\) either free bit is now a majority bit with capacity four. Complementing to set the free bit zero at \(u\) preserves this freedom. Imposing parity zero instead gives a minority bit of capacity four at \(p\) for at least one bit after the complementation. These assignments prove the strengthened bounds.

If the test fails, take a tight subgraph \(C\) containing \(v,w\). Its last spare slot must be an edge to a vertex outside \(J=C\cup\{p\}\), because \(u\notin J\) and \(L\) is connected. Thus \(J\) has no marks. Its two terminals \(p,q\), where \(q\) is at that last slot, are of opposite colors. The remaining connected tail \(R\) starts at the other endpoint of this single edge out of \(J\), hence its start and \(u\) have equal colors. By induction \(Y_R\) accepts the minority type with four units in both bits and the majority type with four units in at least one bit. Saturate the color of \(p\) in \(J\), so \(q\) is isolated mixed with all four units available. For either bit at \(p\), if the remaining contacts at \(q\) are equal use a minority bit, and otherwise select the available majority bit. This joins to \(R\) with free bit zero at \(u\). Consequently \(Y\) contains all \(Q\) as well as \(T\). This completes the induction.

## Consequences and scope

After these replacements a nonbipartite central piece need only be tested against the empty-tail profile, its possible bit interchange and the four signed single-mark profiles. A replacement is a sufficient relation bound. It need not preserve every attainable state. At an opposite-color marked tail the empty-tail mixed condition can be weakened further to allow all of \(Q\).

A separate caveat is that deleting tails can leave no marks or expose adjacent terminals of \(K\). A proof for the original class cannot be applied to the reduced piece without checking those cases. The replacements apply to the two-terminal alternative only. They do not control the capacity of the other mixed type at the restored exit.
