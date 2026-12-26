# Scope of the independent-pair reduction

This optional supplement uses the same 27 minimal exterior relations as induced/fullseeds/Proof.md. Row numbers always refer to seed218.txt. Use 27 possible arm inputs and 27 possible outputs. At a bare edge, read all four arm matrices toward that edge.

## A sufficient pattern test through order 18

For four distinct outside vertices, the three pairings give the following counts.

| First success | Cases |
|---|---:|
| Same-side pairing | 68,605 |
| Either crossed pairing | 1,681 |
| None | 1,345 |
| Total | 71,631 |

For a triangle-free simple cubic core with an induced matching of direct edges, all four outside vertices are distinct at every direct edge. Arbitrary eligible pieces of order at most 18 may be used at all other positions if one can assign each arm a contained representative so that the four rows of every local test avoid uncovered.txt. To look up a quadruple, sort the pair at each endpoint, then sort the two pairs lexicographically. The proof is the direct case of the simultaneous elimination in induced/Proof.md. Every exceptional quadruple contains a 3, 18 or 25 arm. These are sufficient lower-relation tests. The failure to find two independent virtual edges is an obstruction to the reduction only.

## Six forbidden quadruples

Consider four instances of the same 16-vertex two-terminal piece given by the graph6 string OqG___GA?H?a?g?a?IOAI, terminals 0 and 1. Its exact exterior matrix is the symmetric row 25 computed by export.cpp. With the arms ordered \((a,b)\) at one endpoint and \((c,d)\) at the other, the following quadruples are infeasible.

| Pairing of interest | Forbidden exterior states |
|---|---|
| \(ab,cd\) | \((0,13,15,18),(0,14,4,12),(0,1,2,9)\) |
| \(ac,bd\) | \((0,8,13,21),(8,0,21,13),(0,1,1,0)\) |

For every ordered choice of two output matrices among the 27, the product for the indicated pairing contains at least one of the three forbidden quadruples in the corresponding row. Interchanging \(c,d\) gives the third pairing. The short script six.py checks both assertions from the supplied matrix table and all 74 legal words. Thus independent pair elimination with these output choices cannot be applied uniformly to all order-16 pieces. It does not follow that the expanded graph lacks a valid coloring, nor that this construction alone is a snark.

## Verification

From this directory run

~~~text
python -B six.py ../induced/fullseeds/seed218.txt
g++ -std=c++20 -O3 pairs18.cpp -o pairs18
./pairs18 ../induced/fullseeds/seed218.txt > regenerated.txt
~~~

The last output should match uncovered.txt line by line. Both programs take an explicit path to the order-18 table. The census uses only the unrelated pairs of distinct outside vertices, without the separate shared-vertex computations in induced/pairs.cpp.
