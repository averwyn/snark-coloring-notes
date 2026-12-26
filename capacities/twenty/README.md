# A direct order-20 test for four exterior pairs

**Proposition.** Let a piece be simple, connected and triangle-free with two distinct ordered terminals of degree two and all other vertices cubic. Suppose every bridge separates the terminals. Every such piece of order at most 20 satisfies the four-pair criterion in petersen.md for the five-vertex mixed-path bound. Thus every graph obtained by replacing an induced matching of Petersen edges by arbitrary such pieces admits the required labeling. Orientations are arbitrary, and the direct edge is allowed.

This is a direct order-20 test. It does not assert that the two-terminal closure beginning with all order-20 pieces has been computed.

## Verification

Run the following using Python 3.10 or newer and a C++20 compiler, by default g++ with -march=native. CXX can specify another compatible compiler. No SAT library is required.

~~~text
python -B run.py
~~~

The driver tests all eligible rows through order twenty, compares the output with expected.txt, checks the exceptional graph H separately and checks both Petersen templates. See capacity.md for the local capacity criterion, generation.md for the representative enumeration and petersen.md for the two-template argument. The counts in expected.txt refer to rows of the generator and may include isomorphic duplicates.

## Local constraints checked by twenty.cpp

There are 22 incidence states in increasing order of bit, sum and capacity. Use 0-based indexing. Let an incidence word at a terminal have binary value between 0 and 7 with its external bit in position two, counting from zero. A bit mask with bit i set allows word i. A live mixed port on a path of order t can assign capacity at most 5−t to that port. It must be a path endpoint to assign any positive capacity there.

* A is the pair (0,9). At the first terminal a half-edge bit zero and a nonzero sum allow words 1, 2 and 3, mask 14. At the second terminal a half-edge bit zero and a sum different from 2 allow words 0, 1 and 2, mask 7. If mixed it must be a path endpoint of order at most three, since capacity at least two is needed. Assign the full available budget to that port.
* B is (9,0), with the two terminal roles exchanged.
* D is (18,18). Each half-edge bit is one and each sum differs from 2. This allows words 4 and 7, mask 144. A mixed terminal needs capacity at least three, so it is an endpoint of a path of order at most two. Two mixed terminals cannot share this path as their required capacities already total six.
* F is (6,6). A mixed terminal cannot meet an exterior mixed incidence with capacity zero. Both terminals must therefore be saturated with bit zero, mask 1.
* The separate probe (0,15) uses masks 14 and 224, the latter for words 5, 6 and 7. At the second terminal a mixed path endpoint needs capacity at least one and so has path order at most four.

All three incident bits at every vertex are considered. Propagation requires edge-bit agreement and distinct sums along every internal edge. At each node the vertices whose surviving words exclude both saturated words must be mixed. A branch, cycle or path of order exceeding five among such vertices is permanent. The extra endpoint, order and separation conditions above are likewise necessary on each such partial subgraph. At a leaf all word domains are singletons, all constraints have been propagated, and the local tests are sufficient by the capacity criterion. The first branching choice ranges over all remaining admissible words at a vertex with a smallest nonsingleton domain.

If A is absent the program requires B, D and F. All terminal orders are covered, so a piece lacking only B is tested in the reverse orientation. This proves the four-pair criterion.

Of the 18,049,933 eligible generated rows at order 20, none lacks A. Through order 20 only one generated ordered row lacks A, at order 12. It is KSP@P?TC_W?J. Only one generated ordered row lacks (0,15), namely the order-20 H in extra.txt. Hcheck.py verifies its complete normalized table independently. These exceptional rows show that a proof demanding one of those individual pairs for all pieces would fail. They do not refute the five-vertex conjecture.
