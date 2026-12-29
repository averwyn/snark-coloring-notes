# Reconstructing the local computations

Read Sections 1–5 of PN.pdf for the order of the states, the word rules and the graph constructions. All vertex labels in the edge lists start at zero. An input mask applies on the input vertex itself, and an offer is measured after crossing an additional edge.

## The two checks of the finite boundary calculation

Normal.py uses one bit of an eleven-bit integer per complementary pair of terminal states. It enumerates all 2,048 complement-invariant sets of internal states. For each set it computes the direct image by the defining rule for \(M\). It checks both implications of the two tests on the largest available capacities. It does not assume that each internal set occurs on an actual graph.

Frontier.py also computes the images, keeping each distinct image once. For each it checks the three pentagons by Boolean matrix multiplication. There are 28 images. The only ones passing all three tests, as masks, are 3995577, 4122429, 4126653 and 4194303. The same program checks the singleton steps and the common exterior test 4 used with \(\Lambda\).

For G16.txt the ordered input and exit are 14 and 15. For G22.txt they are 20 and 21. These files are regenerated from the ingredient strings and compared with the distributed lists. Gfull.txt has terminals 0 and 1. The code adds one leaf at each terminal for the proper edge-coloring search and tries all allowed colors until either it finds a solution or all branches fail. The piece has no solution. Its exterior relation under the word rules has all 484 pairs. A connectivity test after adding the temporary terminal link ensures that any original bridge separates the two terminals.

The relation calculation uses the routine frame in ../recursion/Example.py. It reads the upper triangle in graph6 order and enumerates assignments of triples of bits, propagating already fixed bits and testing unequal sums. For each mixed component, degree at most two and edge count one less than order make it a path. The maximum outward capacity at a single exposed endpoint of a path of order \(p\) is \(5-p\). Two exposed endpoints share this amount in all integral splits. At an internal mixed vertex the exposed capacity is zero. Keeping only maximal tuples is valid for the upward-closed inputs used in these computations and for composition across direct edges. An arbitrary exact lower-capacity input should not be substituted in this procedure without checking monotonicity.

The chain calculation in ../recursion/Sharp.py tests the two five-element majority sets. Each is upward closed at fixed bit and sum. The separate exclusion of every state other than 1 and 16 for a saturated exit identifies the exact input in the two tests. Frontier.py checks the 404 exterior pairs of G74.txt by applying the direct relation at both ends. Sixty.py is the earlier independent computation of the 60-vertex example used to produce exact \(N\) inputs. It includes the result of joining its ports. The line reduced 23 False records the failure of proper three-edge-coloring on a reduced graph with 23 edges in that example.

## Direct bit witnesses

Normal.py reads G60.txt with input 0 and exit 59 and G74.txt with input 30 and exit 73. It checks simplicity, degrees, triangle exclusion and connectivity after every single edge deletion. It also reconstructs G74.txt from the five graph6 pieces and six joining edges.

Each line of witness.txt consists of the graph order, input, exit condition and a bit string. Read one bit per edge in file order, then the input bit and finally the exit bit. \(T\) permits either saturated state. The labels 1 and 16 require the indicated individual input state, including free capacity zero. The label sat requires saturation at the exit. The labels i1 and a1 mean isolated minority and isolated majority. The label a2 asks for a majority exit on a path of order two whose other vertex is cubic.

The checker computes every sum and every mixed component from the bits. It applies the path budget to each component and tests the endpoint condition at positive-charge inputs. A fixed zero capacity at an input costs nothing. If that input is a path endpoint, any leftover capacity can be put on its other nonpath position. Thus the positive certificates do not rely on the search code or a solver.

## Exclusions by reverse unit propagation

The Boolean formulas are necessary conditions on labelings. That suffices because only refutations are used.

* With \(m\) edges, use variables 1 through \(m\) in edge order followed by two variables for the free bits at input and exit. Next come one saturation variable per vertex and four degree indicators per vertex, in vertex order.
* For every bit triple, the conjunction fixing that triple implies the correct saturation value and requires the corresponding degree indicator. Adjacent vertices cannot both assert the same degree. Other indicators need not be forced false. Every true labeling has an extension using exactly its actual indicators.
* Every mixed vertex has at most two mixed neighbors. For each simple walk with distinct vertices, forbid an all-mixed path of order six or an all-mixed cycle of at most five vertices. The recursion may stop after finding either event. A longer cycle contains a forbidden path.
* A positive input charge forbids two mixed neighbors there. A path starting there cannot exceed five minus that charge. The input U- consists of all states except 1 and 16. Its minimum charge is one for a mixed majority bit and zero for a mixed minority bit. The other two exclusions use the usual charges for \(P\).
* When saturation at the exit is required, fix the sum there to zero by complementation for the three symmetric exclusion inputs used here. For an isolated majority witness require both neighbors saturated and a mixed majority bit at the exit.

| Files | Order | Input | Excluded exit | Variables | Clauses | RUP additions |
|---|---:|---|---|---:|---:|---:|
| zero | 74 | U- | sat | 482 | 4753 | 5867 |
| isolated | 60 | P | a1 | 391 | 3928 | 269 |
| saturated | 60 | P | sat | 391 | 3929 | 7051 |

Normal.py rebuilds the three DIMACS files. The checker rup.cpp verifies each added clause by assuming its negation and deriving a conflict by unit propagation using the original formula and previously verified additions. Deletion lines can be ignored since retaining proved clauses preserves soundness. The last required addition is the empty clause. Verification requires no SAT library. Only optional regeneration of witnesses and proofs via Normal.py --produce uses python-sat and Glucose4. Regeneration rewrites the local records, so do it on a copy if needed.

Together the 60-vertex witnesses and exclusions make its offer exactly \(N\) under \(P\). On the 74-vertex graph, both isolated types occur even under \(T\). The refutation and the two individual state witnesses characterize precisely when saturation is possible. The induction for the infinite family uses the equality of exterior relations in Sharp.py, independently of these three finite refutations.
