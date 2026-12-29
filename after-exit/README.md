# Two boundary sets for locally irregular colorings after deleting an exit

AfterExit.pdf is the reference manuscript. AfterExit.tex is self-contained for compilation. Theorem 1 proves the terminal alternative, Theorem 3 proves the two-set assertion for the deletion class and Corollary 4 applies it to trees of blocks. See Proof-map.md for the case division and dependencies. The section notes use local notation. Their filenames serve as cross-references before assembly. The numbered PDF takes precedence.

## Scope

A block is finite, connected, simple, triangle-free and bridgeless, with degrees two and three and at least two degree-two ports. Choose one port r. Assign P or N independently at every other port. The theorem assumes that deleting r and at most one edge makes the graph bipartite. It gives an exterior offer containing P or N, with separate witnesses allowed for different states. It imposes no bound on the order. It does not assert that r is always saturable or that all triangle-free snarks satisfy the original conjecture.

## Reproduction

Use CPython 3.10 or newer with assertions enabled and the standard library. Run from an extracted copy of this archive. Neither command needs network access.

    python -B verify.py
    python -B verify.py --full

Both commands check the manifest, execute 21 finite test scripts and three short graph audits in isolated interpreters, and compare each record and the aggregate with the enclosed text files. The second command also repeats all three larger graph audits. Expect several minutes for the second command on a desktop. The recorded full output is verified-full.txt. For a local test run, for example, python -B DualContacts.py. The published counts of finite contact choices are part of the proof. The separate counts of graphs are supplementary evidence.

- CheckAdjacent.py 14 enumerates the bridgeless H with x,y distinguished, the oriented exceptional edge uv and the edge xu. Here y is off uv and H−uv has x in one class and y,u,v in the other. The two terminals have degree two in H, every other degree-two vertex is marked and at least one mark is present. Adjacency columns and permutations fixing the distinguished data remove symmetry of the underlying graph. All tag vectors are tried on the representatives.
- CheckR.py 12 audits the auxiliary three-terminal assertion in Section 13, using the larger class specified there.
- ExteriorV.py 11 audits the signed exterior of Section 23 with three exposed positions. The columns are the order, the number of generated graphs, the number of signed input tests including the two ratios, and the failure count. A failure raises an exception.
- These audits use exact propagation and branching on the 74 words. LocalWords.py instead checks small signed diagrams, propagating capacities along mixed paths. The program for each finite reduction is listed in Proof-map.md. A full run can still only test the stated finite instances.

Compile the manuscript with a current LaTeX distribution supporting the packages listed at the top of AfterExit.tex. For example, use tectonic -X compile --untrusted AfterExit.tex. The precompiled PDF is provided. The compiled document and the tests are independent of one another.

## Earlier work

Enclosed predecessor PDFs have their original numbering. Fixed.zip contains Repeated.zip, with OddEdge.zip inside. Double.zip is provided separately. PN.zip contains the earlier two-set tests. Their original README files and drivers remain available there. This archive's driver checks these archives as files and runs the new tests. It does not recursively execute old code. The supplemental computations in Transfer.py beyond the five rows in Section 31 are independent of Theorem 3. See Transfer-extra.md for their statements.

## Status and terms

AI-assisted research draft, internally checked, without external peer review. The programs do not formalize the general graph arguments. Cite by title, section, and archive checksum. CITATION.cff refers to the software. Original Python sources are under LICENSE-MIT. All rights in the manuscript, notes, records, and data are reserved. Earlier packages retain their original notices.
