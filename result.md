# Flat binary graph geometries beyond degree eight

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 18 December 2026 / PC-90318, [proposal #3002](https://github.com/OpenRSI-Foundation/physics-commons/issues/3002)

Shahn Majid asks whether a connected graph of odd order greater than three with a flat quantum Levi-Civita connection over $\mathbb F_2$ must be a cycle. We use the minimal calculus and Euclidean metric of [Conjecture 4.7](https://arxiv.org/pdf/2611.39915v1#page=15).

**Theorem.** A counterexample must have degree at least **16** and order at least **49**. In particular:

1. Every connected 12-regular graph satisfying the two flat co-Eulerian tests on p. 2 has even order. There is no bound on the number of vertices in this assertion.
2. In odd order, the tests together with degree at least 16 force order at least 49 by a separate argument without enumeration.

The first assertion uses a finite proof by exhaustion of **neighbourhood intersection families**, with a standard-library Python certificate. We include smaller degrees as well. The second uses parity cuts of the neighbourhood and an analysis of the equality case in a dimension bound.

There are structural results at all even degrees $r\ge4$. Edges on just $r-1$ simple four-cycles form components of power-of-two size and preserve the full intersection family. A complementary pair in one family forces an even-order graph; the connected bipartite cover is described by a binary orthogonal matrix.

These improve on our [earlier degree-eight result](https://github.com/DelicateNorman/flat-binary-graphs/blob/855960c0b658ea18e6a942ea83bd73af09932208/proof.pdf) and on the [reported 29-vertex lower bound](https://doi.org/10.5281/zenodo.24733435). We rederive the local block and rank facts used from that work. The full conjecture remains open here.
