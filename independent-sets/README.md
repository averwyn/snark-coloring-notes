# Independent sets and binary edge labellings of cubic graphs

This working bundle concerns [Botler and Lomenha, Conjecture 2](https://arxiv.org/abs/2612.37965). It contains partial results. A proof or refutation for all triangle-free snarks remains outstanding. All three documents were developed with AI assistance and await external review.

## Reading order

1. **independent/Independent.pdf** contains the fixed-set extension theorem, bounded complementary paths, cut constructions at unbounded index, the gap construction, and finite tests. A maximum independent set need not work. The structural result on paths of order at most 21 concerns a maximum set without the extra bit conditions.
2. **index-five/IndexFive.pdf** establishes the index-five result with the stated boundary condition. In particular it applies at cyclic edge connectivity at least five. The small-cut hypothesis is used in the proof.
3. **cutwidth/Width.pdf** gives a separate finite-state proof under an ordering condition and a hand argument for cyclic connectivity at least five and cutwidth at most six.

All graph and table witnesses needed for the main arguments are included. Only the optional catalogue comparison needs additional files. No third-party Python packages are needed. The recorded environment used Python 3.12.10 and GCC 14.2.0 with C++20. For each section below run the commands in its folder. Use normal assertions, without Python optimisation or the C++ NDEBUG flag. The g++ commands below use executable names ending in .exe for Windows. OpenMP is optional and affects elapsed time. The TeX sources use the article class and Latin Modern fonts and were compiled with Tectonic. The tables and PDFs are included for reading without a TeX installation.

## Independent sets

```
python -B check_independent.py
python -B check_cut.py
python -B certificate.py
python -B path24.py
python -B verify_wiring.py
```

- The **solve(adj, S)** entry in independent.py takes an adjacency list of neighbor sets for a simple cubic graph with vertex labels 0 through n-1 and a specified independent set. It returns an edge-bit dictionary or None, together with diagnostic counts. The answer for the specified set is exact. Each edge key is the smaller endpoint followed by the larger.
- **construct(adj, p)** in cut.py takes a side bit per vertex, with uncut edges forming a matching. It returns the saturated set, edge bits and correction vertex when its affine construction succeeds. A None return gives no general impossibility conclusion. The checks use two families with prescribed cuts, plus the Petersen graph and its terminal expansions.
- fixed.log records all 792 fixed-set comparisons and the 1,200 seeded rank tests. cut.log records the separate cut tests. In the path-joined cycles test there are 269 trials with no even bridge and 231 additional trials. These are deterministic trials, without a claim of pairwise nonisomorphism.
- certificate.log concerns the 26-vertex graph. path24.log contains the counterexample to imposing paths of order at most three. The program for the latter tests all possible saturated sets and directly exhausts the assignments to those with the required shapes.
- verify_wiring.py reads wiring.md, including the seven 37-bit words and three 26-bit words. The text file is supplied so that the finite tables can be parsed directly. wiring.log records 800 local incidence checks and all connected port permutations on at most three labelled blocks. The general proof is in the paper.

### Optional catalogue check

The nine inputs are identified by SHA-256 of the decompressed files in input.sha256. The source is the [House of Graphs snark catalogue](https://houseofgraphs.org/meta-directory/snarks). The precise filenames and base URL are in inputs.py. Only the records of the named files were checked. The catalogue data are not redistributed.

```
g++ -O3 -std=c++20 -fopenmp sample.cpp -o sample.exe
python -B inputs.py data --download --run ./sample.exe
```

If you already have the decompressed files s10.g6 through s32.g6 listed in input.sha256, replace data by that directory and omit --download. Omitting --run checks only the input files. The download option accesses the catalogue for missing files and refuses mismatched hashes. A newer catalogue snapshot may differ. The logs were obtained from the specified local files.

Mode 5 allows at most four vertices per remaining path. Mode 4 allows at most three. For instance, running the following on the 24-vertex file gives one failure in the stricter mode. Its graph6 string is embedded in path24.py.

```
./sample.exe 4 data/s24.g6
```

The sample.log column named bad records failures of the requested mode. The last three diagnostic counts split any failures by whether a maximal solution, an unrestricted solution, or no solution was found. The nodes field is the largest search count for an input graph in the file.

## Index five

Run the input audit first. Use the supplied layouts.txt with its word order unchanged. As in the paper, the first word uses the low bit of the parity mask.

```
g++ -O3 -std=c++20 layout_audit.cpp -o layout_audit.exe
./layout_audit.exe layouts.txt --matching
g++ -O3 -std=c++20 -fopenmp cover.cpp -o cover.exe
./cover.exe layouts.txt
```

The complete comparison must recover 14,160 layouts, 240,028 parity states and 73 labelled crossing patterns. The cover program requires exactly the two displayed exceptions, with zero additional failures. Its 9,454,084 calls include 3,922,548 audited local choices and 752,869 exact cache hits. Compare layout.log and cover.log. The cache uses full typed adjacency lists. The proof uses the two-star argument for the exceptions, not a search for a colouring of those two abstract states.

The optional cross-check uses the same local word engine and a different recursion with no state cache. It adds two explicit reductions. A hidden word of length t from 5 through 8 can be enlarged by adjoining exterior vertices occurring twice, choosing at most one endpoint of each original uncut pair. Each addition reduces the boundary by one and the first creates a cycle. The enlarged induced graph remains bipartite since all added edges cross the cut. A boundary of at most four therefore violates the hypothesis. For a split, the verifier also groups the original uncut pairs with identical side, explicit-neighbor and hidden-incidence signatures. It fixes every original endpoint on an explicit crossing edge inside the original ten. Equal signatures allow swapping endpoints in a pair and permuting equally oriented pairs while preserving all explicit adjacencies and hidden words. Sorting the counts selected for the first child within these symmetries covers every partition up to relabeling. This version checks 139,384,175 calls. Neither extra reduction is needed for the main cover program.

```
g++ -O3 -std=c++20 -fopenmp verify.cpp -o verify.exe
./verify.exe layouts.txt
```

All three executables are intended to consume only the audited input. The second and third runs share local.hpp, so agreement does not constitute an independent review of every line of the implementation.

## Cutwidth

```
g++ -O3 -std=c++20 cutwidth6.cpp -o cutwidth6.exe
./cutwidth6.exe 5
g++ -O3 -std=c++20 gap.cpp -o gap.exe
./gap.exe 6 7
./gap.exe 6 9
```

Compare the final PASS lines with width5.txt, gap7.log and gap9.log. The last run checks 76,794 stored states and 173 closures, none with both tables empty. A run limit of nine means every ten consecutive gaps include one of size at most three. The run without a limit at width six has not been verified.

## Integrity and limitations

At the extracted package root, run `python -B integrity.py` to check the supplied files against SHA256SUMS. The manifest checks file integrity only. The programs do not formalise the hand proofs. All three papers are research drafts. No claim of publication priority or resolution of the unrestricted conjecture is made.
