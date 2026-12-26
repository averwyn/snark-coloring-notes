# Substituting every edge of an arbitrary cubic core

**Theorem.** Let G be a finite loopless simple cubic graph. Independently on every edge put a two-terminal piece whose oriented exterior relation contains one of the 218 rows in seed218.txt. Both orientations are listed. Then the substituted graph admits a locally irregular binary edge labeling whose mixed vertices induce disjoint paths of order at most five. In particular one can use any of the eligible pieces of order at most 18 from the seed enumeration, with no uniformity requirement on the edges.

An eligible piece is connected, simple and triangle-free, with distinct terminals of degree two and all other vertices of degree three. Adding a virtual terminal edge must make it bridgeless, allowing a parallel virtual edge. The finite enumeration applies to nonempty pieces. The theorem does not allow an arbitrary edge to be left bare.

## States and the finite certificate

Label a half-edge by (b,d,h), where b is its bit and d the vertex sum, with b ≤ d ≤ b+2. For d in {0,3} take h=0. For d in {1,2} take 0 ≤ h ≤ 4. Number the 22 states from 0 in lexicographic order. Encode sets by integers, with state i contributing 2^i. At each vertex a word consists of three states with common sum d equal to the sum of their bits, such that at a mixed vertex the h-values sum to four and at least one is zero. The relation C for a physical edge requires equal bits, different sums and a combined h of at least five if both ends are mixed.

These conditions give the required bound. A mixed-mixed edge consumes a positive h at each end, so the induced mixed degree is at most two. For any mixed component on t vertices and m edges, 5m ≤ 4t. This rules out cycles and gives t ≤ 5. A piece with terminal relation L has exterior relation CLC, using Boolean products. Membership of a core state pair therefore allows the two core half-edges to be extended through the whole piece, independently on every edge.

The implementation export.cpp recomputes the exterior relations. Given a fixed internal bit assignment with mixed components of order at most five, an internal path of order t leaves 5−t units for its two ends together. Any split is realized. For t>1 start with budget a on the first free end, use 4−a towards the next vertex, and increase the incoming h by one at each step. The last end retains 5−t−a. A singleton has budget four and can put all of it on a chosen free incidence. A terminal in the middle of a path has zero available. One can spend all available budget at a live terminal when the other end is not needed, because increasing capacity cannot lose an exterior pair. These observations justify the terminal computation, including shared paths.

Only inclusion is needed. The script check.py reduces the 218 oriented rows to the following 27 representatives, with indices starting at one in seed218.txt.

    3 4 13 15 17 18 19 21 25 33 35 37 38 41 55 57 61
    81 83 84 99 100 123 127 129 215 216

On each edge select one contained representative and use its transpose in the other direction. The special rows are 81, 83, 84, 99 and 100. The rest are ordinary. Rows 25, 33 and 81 are symmetric. Rows 83 and 84 are transposes, as are 99 and 100. A row number at a vertex always means the relation directed away from that vertex. This convention matters for the asymmetric rows.

Write W for all states. Use the following sets, with decimal encodings.

| Set | Encoding |
|---|---:|
| Q, all mixed states | 2097150 |
| T | 3995577 |
| F | 2156289 |
| D1 | 2096897 |
| D2 | 2148351 |
| D3 | 4193793 |
| D4 | 4192317 |
| U0 | 4194233 |
| U1 | 3995647 |

Write Qc for the mixed states with bit c. Put P={Q,T,F,D1,D2,D3,D4}. Each allowed set at an exposed incidence is called its palette. Palettes may be restricted to any desired subsets.

The following inclusions are checked directly.

* If an ordinary edge starts at state 0, the other end can use some Di, except for 33, 55 and 127. Row 33 gives Q. Rows 55 and 127 give Q together with state 21.
* Rows 81, 99 and 100 contain Q × Q and the pair (0,0). Row 83 contains T × Q, F × W, and Uc × Qc for each c.
* Rows 81, 84 and 99 contain {0} × F. Row 100 contains {0} × D3.

### Local path and cycle tests

In these tests all internal edges have ordinary rows. At a vertex of residual degree r, the other 3−r incidences have palettes in P. Unless a test explicitly changes one palette, there is no coupling between exposed incidences. The following statements are sufficient.

1. An isolated vertex is feasible except possibly for the triple Q,F,F.
2. A path on at least two vertices is feasible if at least one endpoint pair is outside the three unordered pairs (F,F), (Q,T), (Q,F).
3. A path starting with (Uc,Q) is feasible for either c, with any other endpoint. A path starting with (F,Q) and ending with (F,Q) or (T,Q) is feasible if one Q anywhere, including at an endpoint, is enlarged to W.
4. Consider a fixed path with both pairs taken from F,T,Q. If putting F on all four endpoint incidences fails, every other assignment of F,T,Q to those four incidences succeeds. Interior palettes are fixed in this simultaneous assertion.
5. A cycle of length at least three is feasible unless every palette is Q and every row is 25.
6. On a row-25 cycle, prescribe a nonempty subset of vertices to be saturated, independently with state 0 or 21, and give all other vertices the palette Q. This is feasible. This last statement concerns the two cycle incidences at each prescribed vertex as well as its exposed incidence.

Here are the exhaustive recursions underlying these tests. Let O(X,Y) consist of all possible third states of a word with first two states in X,Y. For a relation M let M[X] be its forward image. Starting with X=O(a,b) at one endpoint, a step over M to an interior vertex of palette p gives X'=O(M[X],p). A final join to endpoint c,d asks whether M[X] intersects O(c,d). The script closes the sets under all steps until no new sets occur. For test 3 it places W first, in the interior, or last. For test 4 it propagates the six starting pairs from F,T,Q together along the very same sequence of rows and interior palettes. Exactly 340 such simultaneous records are reached.

For cycles the step from the incoming incidence at a vertex to the incoming incidence at the next vertex is the Boolean relation with row i equal to M[O({i},p)]. A cycle is feasible when the product has a nonempty diagonal. Rotate the cycle so that a step other than (Q,25) is last. The script computes the inclusion-minimal products of the remaining steps, first for length one, then length two, then the union of lengths two through each successive bound. Deleting supersets is valid by monotonicity of Boolean multiplication and the diagonal test. Stabilization certifies all lengths. The antichain sizes are 69, 61, 74, 64, 58 and 56. Test 6 uses the one-dimensional recursion between two consecutive prescribed vertices. Starting from row 0 or 21 of relation 25, apply X ↦ M25[O(X,Q)] until a set repeats. Every reachable set contains 0 and 21. This includes a gap of zero vertices and the case of one prescribed vertex counted as both ends.

## Choosing the saturated vertices

Consider the components of the graph of row-25 edges. Call a cycle component a candidate if the remaining incidence at every one of its vertices has type 33, 81, 84, 99 or 100. Each such vertex has exactly two row-25 edges. These candidate cycles are pairwise vertex-disjoint.

While a remaining candidate has a row-33 edge from one of its vertices v to a vertex outside the remaining candidates, remove the candidate from the list and select v. The vertices selected in this way are independent. Two of the neighbors of an earlier selection lie in its own cycle, and its third neighbor was outside the remaining list at its selection. No selected vertex meets a special edge.

Call the cycles still on the list protected. Every row-33 edge incident to a protected cycle has both endpoints on protected cycles, possibly the same one. Extend the selected vertices to a maximal independent set A among the vertices outside the protected cycles that do not meet special edges. Give every vertex in A the saturated word (0,0,0), in state numbers. Assign the indicated Di or Q at the opposite incidence of each edge from A, retaining the extra option 21 for rows 55 and 127.

Remove A and all protected cycles from consideration for the moment. Delete the special edges on the remaining vertices, using Q × Q on 81 and 99 and T × Q on 83 in the indicated orientation. Give the same default palettes on the external side of special edges coming from protected cycles, subject to the changes below. Every remaining vertex either meets a special edge or has a neighbor in A by maximality. No ordinary edge joins a protected cycle to the remainder. The residual graph thus consists of isolated vertices, paths and cycles. Call these the exterior components.

## Satisfying the protected cycles

On a protected cycle we want at least one vertex saturated with state 0. All other vertices will have Q. Test 6 permits any nonempty prescribed subset. Use the following rules.

* If a special edge joins two protected vertices, its types must be 81 or 99/100. Prescribe both vertices.
* For a row-100 edge directed from a protected cycle to an exterior component, prescribe the protected vertex and give its opposite incidence D3.
* On each row-33 edge between protected vertices, prescribe exactly one end. This gives Q at the other end. The choice of end is made below, including when the edge is a chord of a single cycle.
* On a special edge from a protected vertex to an exterior vertex of type 81, 84 or 99 **as read from the protected vertex**, we may activate the edge. Activation prescribes the protected vertex and puts F on the exterior incidence. Without activation the protected vertex has Q and the exterior incidence its default Q or T.

It remains to coordinate the last two choices. Call the exterior incidences in the last rule available. Form the following resources.

* Each row-33 edge between protected vertices has capacity one, with two incident protected vertices.
* Each available incidence on a residual cycle or in the interior of a residual path is its own resource of capacity one.
* Group the available incidences at an isolated vertex into one resource of capacity one. There are at most three of them.
* Group the available incidences at **both endpoints together** of a residual path on at least two vertices. Use capacity one if there are at most three incidences, and capacity two if there are four.

A protected cycle not already prescribed in the first two rules needs one resource incident to it. For any collection of s such cycles, their vertices contribute at least 3s incidences to neighboring resources. No resource receives more incidences than three times its capacity, even counting repetitions from a single cycle. Thus their neighboring resources have total capacity at least s. Hall's marriage theorem, with capacity copies of each resource, gives a choice for every needy cycle. At a chosen resource use an incident edge from the cycle making that choice. Distinct cycles use distinct incidences. Prescribe accordingly on row 33, choosing either end on any unused row-33 edge. Activate the chosen special edges, leaving other available incidences unactivated for now.

The interior palettes are now fixed. On a path with four available endpoint incidences, try activating all four. If feasible, do this. If infeasible, retain just the at most two chosen activations at its ends. Test 4 guarantees feasibility in the latter case. Extra activations only add prescriptions to protected cycles and affect no other exterior component. Fix the resulting choices and solve every protected cycle by test 6. All incidences left unprescribed there use Q, as required.

## Completing the exterior components

Every isolated vertex has at most one F and is feasible by test 1. A residual cycle is feasible by test 5 unless it has only row-25 edges and Q palettes. In that exceptional case, if a palette came from row 55 or 127, use its extra state 21 at one vertex and apply test 6. Otherwise every third incidence is of type 33, 81, 84, 99 or 100, because type 83 supplied T or F. Such a cycle would have been a candidate. Each discarded candidate meets A and the protected ones are outside the residual graph. This is impossible.

The paths with four available endpoint incidences have already been settled. On each other path at most one F occurs among all its endpoint incidences. Test 2 settles all but those paths on which both endpoint pairs belong to (T,Q), (F,Q). Each outstanding path has at least one endpoint (T,Q). The incidence carrying this T is the origin of an edge of type 83 whose opposite incidence has Q. Choose one such outgoing edge for each outstanding path.

Solve the settled components using the default restrictions still in force. If a chosen edge points to an already solved component, its target state belongs to Qc for a definite bit c. The origin may then use Uc. Test 3 solves the origin path without any further change. Repeat as long as possible.

If any paths remain, each points to another remaining path or to itself. Take a directed cycle, allowing a loop. On its chosen edges use F × W in place of T × Q. Each path of this directed cycle now starts with F in place of T, and exactly one of its Q incidences has been enlarged to W. The latter may be at either endpoint or in the interior. Test 3 solves these paths independently. Target incidences of distinct special edges are distinct, so this change does not invalidate any other edge. Repeat until no path remains.

All assigned state pairs are allowed on their respective representatives. Extending through the pieces independently proves the theorem.

## Reproduction

Run these commands from this directory, with Python 3.10 or later and a C++20 compiler.

    python check.py
    g++ -std=c++20 -O3 export.cpp -o export
    ./export seed5.txt > regenerated.txt
    python check.py regenerated.txt

The first command checks the supplied oriented rows. The export command reconstructs both orientations from the listed piece graphs. The rows in each pair are the indicated orientation, then its transpose. To repeat the earlier seed enumeration use the following commands, which take longer.

    g++ -std=c++20 -O3 seed5.cpp -o seed5
    ./seed5 18 > seeds-again.txt
    ./export seeds-again.txt > rows-again.txt
    python check.py rows-again.txt

The file Seeds.md explains the enumeration and its coverage argument. The scripts require enabled C++ assertions. Use ASCII or UTF-8 without a byte-order mark for redirected text files.
