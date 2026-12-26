# An arbitrary matching of direct edges

**Theorem.** Let the core be any finite simple cubic graph, and keep an arbitrary matching of its edges direct. The matching may be perfect and need not be induced. Replace each other edge independently by any eligible nonempty two-terminal piece of order at most fourteen, or of order at most eighteen if the piece has no Tait coloring. The resulting graph has a locally irregular two-edge-coloring whose mixed vertices induce disjoint paths of order at most five.

A piece here is connected, simple and triangle-free. It has two distinct degree-two terminals, all other vertices cubic, and every bridge separates its terminals. A replacement deletes an edge and joins its ends to the two terminals of a disjoint piece. A Tait coloring gives the three incidences at each vertex distinct colors from a common palette of three, giving shared edges equal colors at their ends. Include one free incidence at each terminal. There is no restriction on the order of the core or the orientation of the pieces.

## Input matrices

Use the 22 incidence states in lexicographic order starting at zero. A state \((b,d,h)\) has bit \(b\), vertex sum \(b\le d\le b+2\) and capacity \(0\le h\le4\), zero when \(d=0,3\). In a word the three sums agree with the sum of the bits. At a mixed vertex (\(d=1,2\)) the three capacities sum to four and include a zero. Direct edges require equal bits, distinct sums, and combined capacity at least five if both ends are mixed. The mixed degree is at most two. On a mixed component with \(v\) vertices and \(e\) edges one has \(5e\le4v\). Thus each component is a path of order at most five. Conversely the \(i\)-th vertex of any such mixed path can use capacities \(i-1,5-i,0\), with a spare incidence for a missing direction.

The exterior relation of a piece records the possible states at the two core vertices, including both attachment edges. A piece need only contain the tested relation. Every compatible choice of core words then extends through the pieces independently. On each internal mixed path of order \(p\), the entire budget \(5-p\) can be split at its ends by replacing the first two capacities above with \(i-1+s,5-i-s\), for \(0\le s\le5-p\). An internal vertex of that path cannot use a positive external capacity. A singleton can spend all four units on its free port. These rules justify export.cpp, which records maximal terminal capacities and applies the direct test to both ports. Increasing a terminal capacity only helps the exterior test.

The enumeration in Seeds.md through order fourteen retains 67 records. The two orientations give 134 rows in a14.txt. We use 18 matrices and three Cartesian products. The 18 matrices are rows 29 and 30 of a14.txt together with rows

    13 15 17 18 19 21 33 35 41 55 57 123 127 129 215 216

of seed218.txt, counting from one. This second file supplies explicit abstract matrices. The part through order fourteen treats these as arbitrary abstract matrices. The two lists together are closed under transpose.

Encode a set of states by its decimal mask, with state \(i\) contributing \(2^i\). Put \(P=3995577\) and \(Q=2097150\). The three extra products are
\[
                Q\times Q,\qquad Q\times P,\qquad P\times Q.
\]
The verifier checks that each of the 134 oriented rows contains at least one of these 21 relations. For this theorem one may also use any larger replacement whose exterior contains one of these relations. In particular the same proof handles 212 out of the 218 rows of seed218.txt, omitting only 3, 4, 25, 26, 139 and 140. This count concerns rows in a table, not graph isomorphism classes. The six exceptions all have Tait flag one. In the enumeration through order eighteen, containment is checked only against records with the same Tait flag. Thus every eligible piece of order at most eighteen that has no Tait coloring is covered, since all 80 rows with flag zero are covered.

## Splitting off Cartesian products

Assign each replacement a contained relation. For a Cartesian product delete the corresponding core edge, and offer each of its two former incidences the associated factor, independently of the other. A word assignment respecting both offers automatically satisfies the original relation. Call a vertex eligible for selection if it touches no such deleted edge. Choose a maximal independent set \(A\) of the core induced on the vertices eligible for selection, with an extra tie-breaking rule to follow. All vertices of \(A\) will be saturated, with one bit variable per vertex.

The graph obtained from the core by removing the deleted edges and \(A\) consists of paths, including isolated vertices, and cycles. Indeed every remaining vertex has either lost an edge or had a neighbor chosen in \(A\). Each incidence leading to \(A\) receives a set of allowed states, also called an offer. For a direct edge leading to saturated bit \(c\), the offer consists of all mixed states with bit \(c\). These two masks are \(Q_0=2046\), \(Q_1=2095104\). For any remaining replacement read its matrix away from the saturated vertex. Each row at state 0 and at state 21 contains one of the six masks

    2096897 4193793 2156542 2148351 2097150 3995577

Call the six masks ordinary, and \(Q_0,Q_1\) direct. Use any contained offer of the correct kind. The offers are independent once the saturated bits are fixed. The following checks restrict to at most one direct incidence per vertex, including direct edges along paths and cycles.

1. Every isolated vertex is feasible.
2. A path with two or more vertices is feasible whenever one of its endpoints has a pair of offers outside the following five unordered pairs.
3. Every cycle is feasible.

~~~
(2096897,2156542)  (2096897,Q0)  (4193793,Q0)  (2156542,Q1)
(2148351,Q1)
~~~

There is one additional check. For each of the 189 unordered pairs of the 19 edge types leading from two selected neighbors to one endpoint (including the direct edge, but excluding two direct edges), a parity \(p\in\{0,1\}\) suffices. This means that for either choice of the saturated neighbor bits whose sum modulo two equals \(p\), some contained pair of offers is outside the five exceptions. The required parity depends only on the two oriented edge types.

To reproduce the path test let \(O(X,Y)\) be all possible third entries of words with first two entries in \(X,Y\). Start with \(O(X,Y)\) at a qualifying endpoint, recording whether the next edge may be direct. Across an edge with matrix \(M\), take the forward image of the current set. For an interior vertex apply \(O\) to this image and its third offer, updating the flag. The flag permits a direct outgoing edge exactly when neither the incoming edge nor the third incidence is direct. For a last endpoint test intersection with its set \(O(X',Y')\), allowing all valid pairs, including the five exceptions. The computation closes on 119 reachable states. Keeping all possible states at each step gives valid predecessors by construction.

For cycles use incoming and outgoing flags indicating whether the respective edges are direct. With offer \(X\) and outgoing matrix \(M\), take the Boolean step matrix whose row \(i\) is \(M[O(\{i\},X)]\). Cycle feasibility is equivalent to a diagonal entry in the product of the steps. For each ordered flag pair retain inclusion-minimal products. Form the families for lengths one, two, and three. From length three onward repeatedly include each right extension by one compatible step. The table of family sizes in flag order 00,01,10,11 is

~~~
48    6  84   0
366 131 395 207
491 507 319 417
561 796 343 545
575 880 343 587
575 930 343 587
~~~

At each round every product with equal boundary flags has a diagonal entry, and after the sixth round the families stabilize. Boolean multiplication is monotone, so this certifies all lengths.

## Satisfying all paths at once

Choose \(A\) among independent sets of vertices eligible for selection to have maximum cardinality, minimizing subject to this the number of pairs of its vertices having identical neighbor sets. Any nontrivial remaining path with a deleted edge incident at an endpoint is already feasible. Indeed neither \(P\) nor \(Q\) occurs in the exceptions. For every other nontrivial path, consider its two endpoint conditions from the finite check. Each is a candidate equation
\[
                     c_a+c_b=p \quad\text{over }\mathbb F_2,
\]
where \(a,b\) are the two distinct neighbors in \(A\) of that endpoint. Only one equation per path needs to be imposed.

Draw one edge \(ab\) per candidate equation on the variable vertices. This multigraph has maximum degree three since every candidate using \(a\) uses a different neighbor of \(a\). There is no triple edge. Indeed a triple between \(a,b\) would mean that both have the same neighbors \(x,y,z\), which are all candidate endpoints of nontrivial paths outside \(A\) and thus eligible for selection. Each has just one other neighbor, outside \(A\). If the three are independent, replacing \(a,b\) by all three increases the cardinality. Otherwise exactly one edge, say \(xy\), is present among them. Replace \(a,b\) by \(x,z\). This is still an independent set, since the third neighbor \(w\) of \(z\) is outside \(A\). The new vertices have distinct neighbor sets \(\{a,b,y\}\) and \(\{a,b,w\}\) because \(y\) already has its three neighbors \(a,b,x\). Neither has the same neighbor set as any remaining old vertex, since the latter was not adjacent to \(a\). We have removed a pair with identical neighbors and created none, a contradiction.

For any \(r\) paths take their \(2r\) candidate edges with multiplicity. A nontrivial connected component on \(m\) vertices has at most \(2(m-1)\) edges. For \(m=2\) this follows from the triple-edge exclusion, and for \(m\ge3\) from \(\lfloor 3m/2\rfloor\le 2(m-1)\). Its binary pair-difference rows span a space of dimension \(m-1\) by a spanning tree. The union of the chosen lists therefore has rank at least \(r\).

For completeness, this rank condition gives an independent choice of one row per list. Induct on the number of lists. If a nonempty proper subfamily is tight, solve it first and apply induction to the other lists modulo its span, using the inequalities for unions with that subfamily. If none is tight, choose a nonzero row of the first list and take the quotient by it. Every remaining inequality loses at most one in rank and had at least one unit of slack. The one-list case is immediate.

The independent equations are consistent with any prescribed right-hand sides. Choose the saturated bits accordingly. Every path now has a qualifying endpoint or is a singleton. The path and cycle checks finish the proof.

## Reproduction

Run `python -B verify.py` in this directory with Python 3.10 or newer and g++ supporting C++20. CXX may specify another compatible compiler. The verifier regenerates the seeds through order fourteen, checks the 134 exterior records against a14.txt, re-exports the 218 records through order eighteen from seed5.txt and runs the local calculations. Use --full to regenerate the latter seed list as well. The option `--python-only` skips the enumeration and export while checking the stored table. No third-party Python package or SAT solver is required. The default run is recorded in verified.txt.
