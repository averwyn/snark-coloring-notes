# A 131-representative two-terminal closure

**Theorem.** Start with all eligible two-terminal pieces through order eighteen, the particular 20-vertex H and the five named framed pieces, allowing reversal. Take arbitrary iterations of series, parallel, direct parallel, square extension and the five-edge diamond operation. Suppose a snark is formed by closing a sequence of at least two pieces of this class. Then it admits a locally irregular binary edge labeling whose mixed vertices induce paths of order at most five.

The code verifies all operations in the statement. To include arbitrary four-terminal frames beyond the five specific constructions used here, a further frame-containment check is required. The last section of frames.md explains why that check on the same 131 rows suffices for the resulting combined class.

Read basic.md for the capacity criterion and operations, seeds.md for the initial enumeration, frames.md for the five additional seed constructions, and diamond.md for the rest of the closure and the finite-state proof.

## Verify

Use Python 3.10 or newer and g++ with C++20, or set CXX to a compatible compiler executable supporting -march=native. No SAT software is needed. In this directory run

~~~text
python -B run.py
~~~

The default run takes the 109 rows in seed5.txt as given. It recalculates their intrinsic relations and those of H and the five framed pieces. It runs the closure, verifies all applicable ring tests and compares the final set of labeled matrices to profiles.txt. The option --full first reruns the independent order-18 seed enumeration. The order-18 generation requires the same seed5.cpp and seed5.txt as the other 90-representative and 126-representative checks, and need only be verified once.

## File layout

* seed5.cpp and seed5.txt provide the raw seed enumeration and retained rows. Hcheck.py gives an independent direct bit check for H, the graph6 string in extra.txt.
* raw.hpp is the initial seed evaluator. extra.hpp parses and validates the five extra graph expressions and their component graphs. frames.hpp enumerates assignments and terminal capacities for those four-terminal frames. kclosure.cpp contains the closure driver and diamond calculations.
* profiles.txt gives one row per representative. The fields are a Tait flag, construction name, cardinality and 22 integer row masks with the low bit at column zero. The comparison ignores row order and names while requiring identical matrices with matching flags. The five bracketed names are also used as input graph specifications. Their attached numeric data are checked independently.
* In expression names K(a,b,c,d,f) puts these choices in order on xu, xv, uv, yu and yv. The lowercase e denotes a direct edge. R reverses a piece, S joins in series, P in parallel, D by direct parallel and X by square extension. The H reversal is named HR when needed.
* verified.txt records a run with the supplied seeds and machine-specific command paths removed. Temporary executables and intermediate profiles are generated outside this directory. Keep C++ assertions enabled.
