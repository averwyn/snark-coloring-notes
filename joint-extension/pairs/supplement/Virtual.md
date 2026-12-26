# Two charged ends and elimination of the auxiliary vertices

Use the branch matching theorem and its notation. In particular \(D[F]\) is a matching together with isolated vertices and the degree-two vertices of \(D\) receive \(P\). Here the leaves may also receive \(Q,Q\). Some leaves may receive \(P,Q\), in either order.

## Theorem

Charge a position at a branch vertex when it goes directly to a leaf carrying \(P,Q\) or \(Q,Q\). Call these charges \(X\) and \(Y\) respectively. The following construction gives a sufficient condition for the five-vertex bound.

A vertex of \(F\) is eligible for saturation when each incidence other than its possible pair edge is either charged or belongs to a length-three chain between branch vertices. Select a maximal independent set of eligible vertices, using the pair edges and the length-three chains for adjacency. Saturate the selected vertices. Delete their charges and group the remaining pairs, leaving all other unselected vertices singly as in the branch matching theorem.

In the graph of remaining length-three chains between unselected vertices, count each remaining charge as one extra incidence at its vertex. Require that **no component has two \(X\) charges**. Then the five-vertex bound holds.

This applies for every assignment in which each leaf adjacent to \(F\) receives \(P,P\) or \(Q,Q\). A sufficient test permitting mixed leaves is to require at most one \(X\) charge in each component formed by the pair edges and length-three chains even before selecting vertices.

## Positions and path components

The arrival masks from the two types of charged leaves are
\[
 X=M[O(P,Q)]=3729201,\qquad Y=M[O(Q,Q)]=4126653 .
\]
Both allow either saturated state, \(X\subseteq Y\), and all mixed states of capacity at least three belong to \(X\). Every mixed state of positive capacity belongs to \(Y\).

After the selection, the graph of length-three chains has maximum degree two counting charges. For a surviving pair, either side that originally had two such positions was eligible, so at least one length-three neighbor on that side was selected. In particular two surviving positions of this kind at the pair lie on different sides. An unpaired vertex with three such positions lost at least one by maximality. A mate of a selected vertex has at most two other positions. Hence the components containing two charges are paths with a charge at each end, including the possibility of a single vertex with two charges.

Components having at most one charge use the original marking rule. Orient away from the charge if there is one, mark each head and the charge, and give the charge capacity at least three. Its bit is free. Cycles contain no charge.

## Paths with two charges

Choose a \(Y\) end as the start. At a positive-length path, a transmission to the next vertex means that the next incidence accepts every mixed state of one specified bit. The exact set from which such a transmission can be made is
\[
             \{i:M[0]\subseteq T_3[i]\ \text{or}\ M[21]\subseteq T_3[i]\}=X.
\]
Recall that \(M[0]\) and \(M[21]\) are the two sets of mixed states with specified bit. A mixed output of capacity at least three always permits a transmission.

All external positions away from the start may receive arbitrary **bits** on mixed states. To see this, fix those bits first. At an interior pair the two path incidences are on opposite sides. The incoming bit and the two external bits determine the outgoing bit by odd parity. Mark this outgoing incidence. At an interior single vertex choose the outgoing bit to avoid a constant triple and put capacity four there. If its third incidence leads to a selected mate, that mate's bit may be set afterwards. At the far end use the charge in place of the outgoing position and give it capacity at least three. These steps propagate any first transmission to the end, independently of all the external bits.

The free external positions here meet only length-two, length-four, length-five or longer chains, leaf contacts, or contacts to selected vertices. Their mixed capacities do not matter when using the usual equal-bit rule on length two, opposite-bit rule on length five and unrestricted bits elsewhere. If two such positions meet one another, choose a compatible bit pair before propagation. If one meets a remaining vertex, the latter receives a free mixed bit position. The components containing these free positions will be solved without saturation repairs.

At a single start, put capacity one on \(Y\), three on the outgoing incidence and zero on the remaining position. The \(Y\) bit can prevent a constant triple. At length zero put the other charge in place of the outgoing incidence. Such a path introduces no constraints on its external mixed bits.

At a paired start, write the two words as \((a,b,l)\) and \((c,d,r)\), with \(l,r\) on the pair edge. The state \(a\) serves the \(Y\) charge, and \(c\) makes the first transmission, or serves the other charge if the path has length zero. In every case it suffices to use \(c\in X\). Replace this start by the binary relation
\[
 Z(b,d)\ \Longleftrightarrow\
 \exists a\in Y,\ c\in X,\ l,r:\quad
 (a,b,l),(c,d,r)\text{ are words and }M(l,r).
\]
The same condition works for two \(Y\) ends because \(X\subseteq Y\). It uses the other charged end's free bit to finish the propagation. In particular there is no need to keep a four-position constraint joining the two ends of the path.

## Signed components and exact elimination

The table \(Z\) has 40 entries. Among two mixed states it has exactly the pairs \((1,16)\) and \((16,1)\). Thus a temporary degree-two vertex with this relation can use opposite bits on its two positions. The actual mixed states 1 and 16 work for every adjoining signed edge: by construction a position of \(Z\) cannot lie on another retained length-three chain. It also works at a free mixed position. All length-three incidences in the two-charge component have already been handled by the transmission rule.

Apply the original signed-graph construction, retaining the temporary vertices with opposite-bit constraints. Solve components with free positions or unconstrained vertices by a spanning tree and those with a degree-three nonconstant vertex by a cycle through such a vertex. The degree-two equations are bijections and do not affect either argument. In this stage every temporary vertex uses its mixed states. Thus every interface to the external bits fixed above remains mixed as required.

A closed component left over has only ordinary four-incidence pairs and temporary degree-two vertices. Each edge at a temporary vertex now carries either \(T_2\) or \(T_5\). There are no free positions, and all original contacts from these two positions to previously selected or removed vertices would have supplied a free position. We may therefore use the full relation \(Z\) at such vertices, allowing saturated states as well.

Let \(U\) be the full relation on the 22 states, and multiply relations in Boolean order. For \(A=Z\) or \(Z^{\mathsf T}\), and \(L,R\in\{T_2,T_5,U\}\), the exact identities are
\[
              L A R=
              \begin{cases}
                T_5& L=R=T_2,\\
                U & \text{otherwise}.
              \end{cases}
\]
Also \(L A\) always has a diagonal entry.

Eliminate a temporary vertex by composing its two incident edges with its relation. Both possible readings of its ports are covered. This procedure is closed under repetition because the resulting relation belongs to the same list of three. It handles two parallel edges by making a loop at the surviving neighbor. A component reduced to one temporary vertex and one loop closes by the diagonal test. In particular an entire cycle of temporary vertices is covered. No new length-two or length-three loop is introduced.

After eliminating all temporary vertices, treat full relations as free incidences. On the remaining ordinary pairs use the original signing and the closed four-regular repairs. A new \(T_5\) has exactly the original matrix, including the saturated pairs needed for a same-side loop and the high-capacity option used for changing parity. The length-three graph on the remaining pairs was untouched by this elimination. Reverse the Boolean products and recover words witnessing each temporary relation. A recovered \(c\) on a nontrivial path still gives a valid first transmission for every choice of the other external bits. Thus restoring a reduced component cannot disturb a path or a free bit solved elsewhere. Finally expand the chains and the Cartesian products.

## Verification

Run `python -B Virtual.py` with the branch theorem's verify.py in the sibling release directory. It checks the two transmission masks, arbitrary continuation and absorption at singles and pairs, the 40-entry table and its two mixed pairs, all 18 ordered composition identities, and all six loop tests.
