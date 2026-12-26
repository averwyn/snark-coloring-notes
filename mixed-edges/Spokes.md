# Explicit bit assignments for the example following Theorem 10

For any odd \(h\ge3\), use the cycle \(0,\ldots,3h-1\), with center \(3h+(i\bmod h)\) serving the spoke at \(i\). The ten vertices of the Petersen piece on that spoke have offset \(4h+10i\). In the following order of local edges the table supplies the internal bits.

~~~text
02 03 14 15 26 46 27 57 38 48 78 39 59 69
~~~

Here 02 means edge \(\{0,2\}\). Terminal 0 attaches to the center and terminal 1 to the cycle. Give the outgoing cycle edge from \(i\) bit one exactly when \(i\bmod3=1\). Always give the cycle attachment bit one exactly when \(i\bmod3=2\).

| Residue of \(i\) | Center attachment | Internal word |
|---|---:|---|
| 0 | 0 | 11101110110100 |
| 1 | 0 | 11001111000000 |
| 2 | 0 | 10001010001001 |
| 2, optional when \(3\mid h\) | 1 | 00110000111111 |

Use the optional row at all residue-2 spokes when \(3\mid h\). A center is always saturated, since in that case all three of its spokes have the same residue. The sums around the cycle repeat 0, 1, 2. The internal sums at terminals 0 and 1, including the two attachments, are respectively (2,1), (2,0), (1,1), and (1,3) in the four rows. The internal mixed components have at most two vertices, and terminal 1 is isolated within the mixed subgraph whenever it is mixed. Only at the third row does an internal mixed component meet a mixed cycle vertex. Thus the two adjacent mixed cycle vertices of each triple form a path of order two, extended by one vertex when the third row is used. This proves the three-vertex bound for the family and the two-vertex bound when \(3\mid h\). An odd cycle excludes a bound of one.

Run python -B spokes.py. The script checks the Petersen piece by an explicit isomorphism after restoring edge 01 and exhausts its proper three-edge-colorings. The common color required at the two free ends of a Tait piece would allow restoring that edge. Hence each graph is a snark, with bridgelessness and triangle exclusion as in the paper. The script independently checks cubicity, triangle exclusion, a return route for every edge, all adjacent sums, and all mixed components at \(h=3,5,7,9\). G102.txt gives the sorted 153-edge witness at \(h=3\) with zero-based endpoints and one bit per edge. The flag --write regenerates that file.
