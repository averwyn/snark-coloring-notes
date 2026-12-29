# A terminal alternative with one exceptional edge

Fixed.pdf is the reference manuscript. Fixed.tex is standalone. Figure 1 and the table on page 3 state the incidence setup and give a reading path. For a single repeated pair of fixed product in the defect list see Sections 3–10. The main theorem covers all multiplicity and overlap patterns in the six-vertex setting. Section 16 handles additional marks. Sections 17–21 prove the alternative for every nonbipartite deletion with a bridge that becomes bipartite after removal of one further edge. The general one-edge deletion question and the full triangle-free snark conjecture remain open in this work.

中文说明见 Progress-zh.md。证明依赖及验证范围见 Proof-map.md。解压后在本目录运行以下命令即可核验本版文件与程序结果。

~~~sh
python -B verify.py
~~~

Use Python 3.10 or later with assertions enabled. No external packages are needed. The driver checks the manifest, then compares the output of eleven separate processes with the saved records and verified.txt. The finite runs are deterministic. The new driver does not rerun earlier manuscripts. Repeated.zip contains its own tests and the earlier OddEdge.zip with the bipartite-tail supplements. The proof map specifies where those results and the included Double.pdf are used.

## Verification and notation

- Boundary.py checks signed paths, Heawood constructions and small labelled incidence systems. It includes repeated rows where permitted by the degree bound. Counts do not represent isomorphism classes.
- Layouts.py and BranchDefect.py check the local formulas of the exterior and direct attachment arguments. Saturated.py tests a prescribed switch, including the small-instance calculations.
- Three.py checks all five stated layouts with three active phases containing the private position and local formulas for four active phases. Literal.py constructs and checks words when all three shared phases are active at a single triple and the private phase is absent.
- Examples.py prints the ordered adjacency lists, sizes of ordinary internal solution sets, and four word-index lists per complete graph. Vertex 0 is the exit. At each vertex, read states in the printed order of neighbors, followed by the free incidence if present. Word indices are zero-based in W from base.py. Verifier.py checks the resulting graph and each complete word assignment. All 32 assignments in Examples.txt have a saturated exit.
- Central.py, OneNear.py and Peel.py check local paths, signs, moment formulas and the restoration of two marked neighbors. BridgeExamples.py tests the two exceptional even tails on ten central pieces. It varies all central marks and both choices of the singleton mark. On the square the two opposite marks are P. The same certificate can serve more than one input. For each input the code checks the assignment at all vertices and edges using the printed neighbor order and zero-based word indices.
- The supplementary Markdown proofs use local notation. Wire.md is Section 3, PairAlternative.md is Section 4, and Crossed.md is Section 5. Shared.md and Reverse.md in these working notes refer to the corresponding files in Repeated.zip. The main text is authoritative for cross-references.

## Status and rights

This AI-assisted research draft has received internal mathematical checks. It has not undergone external peer review. The scripts check finite evidence and do not formalize the arbitrary-order proof. Cite the manuscript by title and section together with the archive checksum. CITATION.cff is for the software. Original Python sources use LICENSE-MIT. Rights in the manuscript, notes, verification records, data and certificates are reserved. Earlier archives retain their original notices.
