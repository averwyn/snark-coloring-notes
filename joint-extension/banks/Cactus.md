# Cactus assemblies with arbitrarily many cycles

Use the definitions in `Proof.md` and `Unicycle.md`. The next rule allows many cycles in the same component of the ordinary links.

**Theorem.** Take banks and single vertices as the nodes. Ordinary links are direct or table pieces. Assume each ordinary edge lies on at most one cycle and every cycle has length at least three and consists entirely of banks. Each link declared split must supply a contained product of its two designated offers.

1. Every split incidence at a cycle bank must supply \(U=3991353\).
2. Off the cycles use the forest rule, including its option with \(Q\).

Then the resulting simple cubic graph has \(\mathcal P_5\).

In particular, replace each vertex of an arbitrary simple cubic skeleton by a bank. Keep any cactus subgraph of the skeleton as ordinary links and put a piece containing \(P\times P\) at each remaining link. This meets the assumptions since \(U\subseteq P\). The number of ordinary cycles and the number of banks on each cycle are unbounded.

## A cycle can transmit \(U\)

Designate one bank \(v\) on a cycle and consider its port off the cycle as the output. Every other bank receives \(U\) at its port off the cycle. We claim the offer at the output includes \(U\).

Use the two terminal types and the notions of supported and free type pairs from the ring note. Consider a bank other than \(v\) and restrict the off-cycle incidence to \(U\). The verified list of signatures has the following properties.

* The bank supports at least three type pairs.
* It has at least three free pairs, or its free pairs contain a permutation, or it supports all pairs and has at least one free pair.

As in the unicyclic proof, these are lower bounds. The direct seams use the permutation that exchanges the two types. Table pieces admit a permutation. For two separate banks on the path left after removing \(v\), keep any supported permutation through all other intermediate sides.

The resulting path permits at least three free pairs. If one bank has three free pairs, compose it with a supported permutation at the other. If one has a free permutation, compose it with the three supported pairs at the other. In the remaining case both banks support all pairs. A selected free pair in the first bank yields an entire row of free pairs in the composite and one in the second yields an entire column. Their union has size at least three. Precomposing or postcomposing by supported permutations preserves this conclusion. In each composition with a free pair the two bits at the path ends are independent. Starting at the prescribed path ends, use simultaneous complementation on successive sides toward the free pair, which can then meet both bit requirements.

Now prescribe any exterior state \(x\in U\) at the output of \(v\). At its off-cycle incidence this requires a state in \(M[x]\). The verifier checks that the two remaining ports of \(v\) still support at least two type pairs. Only \(x=0,3,8\) need be tested. The complementary states \(21,18,13\) follow by flipping all bits. Every \(M[x]\) for \(x\in U\) contains one of these six rows. Each test uses one direct row, so it is preserved by inclusion of exterior tensors as in the forest proof.

Of the two supported type pairs at \(v\), at least one can meet a free pair on the rest of the cycle, with the direct seam permutations included. Take any witness at \(v\) for this pair. Its actual bits can be met on the remaining path by freedom of that pair. This proves the claim for the prescribed exterior state.

## Recursive assembly

Cycles are vertex-disjoint since the nodes have degree at most three and no edge lies in two cycles. After contracting each ordinary cycle into one node, the ordinary links form a forest. At every contracted cycle we may use any one incident port as output with inputs \(U\) on all others. The preceding claim therefore lets us propagate \(U\) up the tree exactly as in the forest proof. At a cycle chosen as root, designate one off-cycle incidence as output and close it using \(U\cap S_U\ne\varnothing\). Uncontract the cycles, attach child solutions and restore all split links.

## Reproduction

Run `python -B banks/cactus.py` from the verification directory. It performs the forest, unicyclic and cactus checks with a single regeneration of the 6,110 ordered representatives. The completed output is in `cactus.txt`.

