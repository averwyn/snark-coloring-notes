# Enlarged ordinary atoms in the marked ring theorem

Use the construction and proof of the marked ring theorem with the supplied 311-row table in place of the 264-row table. In addition to its original ordinary atoms, permit every two-terminal piece certified by the 175-row unmarked ring theorem. Such a piece can contain arbitrarily many six-port frames with two independently chosen children. These new atoms have no marks, so the original cut movement applies without change.

The 311-row table contains 89 ordinary, 92 all-\(N\), and 130 mixed rows. The original verifier with these counts additionally checks that each matrix in the 175-row table contains an ordinary row. Its flag plays no role for propagation. This inclusion proves the extended atom assertion. The unmarked ring theorem independently supplies the order-18 two-terminal enumeration. This argument imposes no additional order restriction on the ordinary atoms built by that theorem.

Place the unmarked ring directory at `../ring` relative to this file and run the following from here with assertions enabled.

~~~text
g++ -O3 -std=c++20 Larger.cpp -o larger
./larger
~~~

The run checks 4,024,253 inclusions and 21,011,156 output masks. It includes direct enumeration through order 16 for ordinary pieces, and uses the 175-row inclusion for the larger atoms. The `--full` option repeats direct enumeration through order 18 if desired.
