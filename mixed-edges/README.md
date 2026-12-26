# Mixed edge substitutions in cubic graphs

Read Mixed.pdf first. Mixed.tex is its source. These are sufficient conditions for the five-vertex property. The general triangle-free snark problem remains open in this work. Table indices start at one, state indices at zero.

## Reproduction

Run one of the following from the extracted directory.

~~~text
python -B verify.py --python-only
python -B verify.py
python -B verify.py --extra
python -B verify.py --full
~~~

Use Python 3.10 or later. No third-party Python modules or SAT solvers are needed. The last three commands need a GNU-compatible C++20 compiler with support for -march=native and 128-bit unsigned integers. By default this is g++. CXX can name a compatible compiler executable. Keep assertions enabled. Temporary binaries are built in a temporary directory.

* The Python-only mode checks the supplied local tables, matching and direct paths on stored rows, parity and propagation, the direct-chain test, endpoint masks for edge covers, the cuts, the odd rings and the six local pairing obstructions. It omits C++ enumeration and the C++ cycle, arm and three-link calculations.
* The default mode additionally regenerates the order-14 seed table, re-exports the 218 oriented rows from the retained order-18 seed list, checks cycle products for the edge cover, and reruns the induced matching and extended pairing calculations. Its standard output is recorded in verified.txt. It checks the eleven misses in projected.txt for Tait colorability. It does not regenerate the projection.
* The extra mode additionally recomputes the three-link results using links/run.py. The separate run is recorded in links/verified.txt.
* The full mode adds the order-18 seed enumeration in induced/verify.py and the order-20 projection in offer.cpp with arguments 4 and 20. It compares the latter line by line with projected.txt. The large calculations may take several minutes each. An earlier completed seed computation is documented in induced/fullseeds/recheck.txt. The projection in projected.txt was generated for this study. Counts of search leaves may include repetitions.
* To rerun only the projection, compile with g++ -O3 -std=c++20 -march=native offer.cpp -o offer and run the resulting executable with arguments 4 20. The default upper limit when arguments are omitted is 18.

The profile tables are fixed lower relations in several tests. The main program checks agreement of their copies. For the previous 131-profile construction and its hypotheses, extract Capacity.zip into a separate directory and follow its own README. SHA256SUMS lists all other files in this archive.

## Two standalone supplements

For a direct check of the stronger explicit witnesses in Spokes.md, run python -B spokes.py. It verifies G102.txt without using any seed tables. For a further relaxation of the odd cycle hypothesis of paired18, run python -B pairbonus/verify.py. These two short checks are separate from the default log.

## Guide to the arguments

| Result | Main supporting files |
|---|---|
| Theorem 2 and Corollary 3 | Mixed.tex, cuts/TwoForests.md, cuts/Bridges.md |
| Lemmas 4 and 5, Theorems 6 and 7 | check.py, offer.cpp, generation.md, projected.txt |
| Lemma 8 and Corollary 9 | strong.py, check.py |
| Theorem 10 | cover.py, cycles.cpp, cycles.txt |
| Theorem 11 | runs.py, matching14/verify.py, matching14/Proof.md |
| Corollary 12 | matching14/Proof.md, matching14/Seeds.md |
| Theorem 13 | chains.py |
| Second matching criterion | paired18/Proof.md and paired18/verify.py |
| Proposition 14 | induced/Proof.md, induced/fullseeds/Proof.md, limits/README.md |
| Three links and odd rings | links/ThreeLinks.md, links/OddRings.md, links/README.md |
| Infinite families | cuts/Splices.md, cuts/Chain.md, cuts/ChainIndex.md, cuts/Twists.md |

The unindexed P and Q in Section 6 are masks. The indexed P and Q are exterior relations from profiles.txt and seed/seed218.txt respectively. The Petersen piece is record 25 of the first list and 15 of the second. Record 25 of the second list represents a different piece. In matching14 the two additional ordinary relations are records 29 and 30 of a14.txt.

The order-18 matching criteria have different hypotheses on the whole input. Their union as sets of allowed individual edge labels would be an unjustified strengthening. The 1,345 failures in limits/uncovered.txt concern a particular pairing reduction. The Tait rings in links/OddRings.md fail even unrestricted local irregularity but lie outside the snark hypothesis.

The tests certify finite subclaims. The graph decompositions, rank bounds and conclusions for all orders use the accompanying mathematical arguments. No external peer review or formal proof assistant certification is claimed.
