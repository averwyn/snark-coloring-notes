# Two extensions of the branch matching theorem

Use the notation of the accompanying branch matching theorem. Its proof permits the following two changes, singly or together. All vertices of direct degree two still receive \(P\).

## Preliminary saturation at leaves of \(D[F]\)

The graph \(D[F]\) itself need not have maximum degree one. Let \(S\) be a set of vertices of degree one in \(D[F]\), no two joined by a direct edge or a length-three chain. Assume \(D[F]-S\) has maximum degree one. For every member of \(S\), its two incidences outside \(D[F]\) must go to leaves of \(D\) by chains of any length, or to vertices of \(F\) by chains of length three, five, or at least six.

First saturate all of \(S\). Either saturated bit is possible at each vertex. All three leaf arrivals admit both saturated states. Lengths five and at least six admit every pair with one saturated end, and length three accepts every mixed partner. Hence the selected vertices do not constrain one another. Give a free mixed incidence at every remaining end of a chain from \(S\), including each direct edge from \(S\). In the direct case the free incidence sets the unknown saturated bit of its unique neighbor in \(S\). Different such incidences set different bits even when concentrated at one vertex.

Require that these free incidences stay mixed on the residual side. Their vertices cannot be selected at the next stage, and any component containing one has a free position, so none is changed by a closed-component parity repair. A vertex with such a position and no remaining pair edge has at most two other incidences. A vertex with such a position and one remaining pair edge has at most one other incidence on its side. Thus excluding these vertices from the next selection preserves the degree bound used for marking. The original proof now applies on the remaining vertices with these additional free positions.

## Charged leaf positions

Drop the \(P,P\) requirement at leaves adjacent to \(F\). On a residual branch vertex call a position charged if it receives \(P,Q\) or \(Q,Q\) from a single edge to a leaf. More precisely the masks are assigned at the leaf and its chain has length one. These arrivals allow either saturated state and every mixed state with capacity at least three. Treat a charged position as a free bit that requires a mark if the branch vertex is mixed.

In the second-stage selection, a vertex is a candidate when all incidences other than its possible pair edge are length-three chains to remaining branch vertices or charged positions. The preliminary free positions remain excluded. Select a maximal independent set using the pair edges and length-three chains as before. After removing the selected vertices, group pairs as in the theorem. Count a charged position as one extra incidence in the length-three graph. The maximum degree is still two. Indeed a candidate left unselected with no selected mate must have lost at least one actual length-three chain. A mate of a selected vertex has at most two remaining positions.

A sufficient extra hypothesis is that no connected component of this last graph of length-three chains has more than one charged position. A simple test before the second-stage choice is to check the same condition on the residual branch graph using all its pair edges and length-three chains. Deletions and grouping cannot merge components of this graph.

To verify the extension, orient a path containing one charged position away from that position, marking each head. Mark the charged position itself. Such a position can occur only at a path end or at an isolated vertex by the degree bound. A cycle cannot contain one. Thus each vertex still receives at most one mark. Since a charged position is a free bit, no closed parity repair changes its vertex. The rest of the proof is unchanged.

One may further allow a component with two charged positions provided that at one of its ends a \(Q,Q\) arrival occurs on a vertex not grouped in a pair. Mark the two charged positions and orient every length-three edge towards this end. Only this vertex receives two marks, one of which comes from \(Q,Q\). Put capacity one there, three on the other mark, and zero in its third position. If both charges are at this same vertex the same allocation works. All mixed states with positive capacity are accepted by the \(Q,Q\) arrival. If the vertex has a saturated mate, a zero capacity on their direct edge is permitted.

The local numerical assertions used here are independently checked by Extra.py.
