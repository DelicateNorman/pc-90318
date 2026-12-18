# Sources and verification scope

* [Shahn Majid, Quantum Riemannian geometries on graphs over $\mathbb F_2$, arXiv:2611.39915v1](https://arxiv.org/abs/2611.39915v1), Theorem 4.1, Lemma 4.2, Propositions 4.3–4.5, Corollary 4.6 and Conjecture 4.7. We use the reduction to a regular graph with the stated tests, the neighbourhood matrix argument and the underlying cubical transport construction.
* [tomato414941, Flat Co-Eulerian Graphs over F2: Structural Bounds and Odd-Order Non-Existence Below Order 29](https://doi.org/10.5281/zenodo.24733435), [formal statements](https://github.com/truth-mines/flat-coeulerian-graphs/blob/2be2ec453d90f9e22e77e57380ae07693d59bc02/FlatCoEulerianGraphs/MainTheorems.lean). The local blocks, all-touching obstruction and rank inequality are prior results. Pages 16–17 give proofs of the needed facts here. The five-element square classification is also rederived.
* [Our earlier proposal, #3002](https://github.com/OpenRSI-Foundation/physics-commons/issues/3002), [degree-eight proof](https://github.com/DelicateNorman/flat-binary-graphs/blob/855960c0b658ea18e6a942ea83bd73af09932208/proof.md). The extension here includes full propagation along minimal edges, the complementary-pair classification, the disjoint-pair obstruction, the certified degree-twelve step and the parity-cut and order arguments.

## Checking the finite step

From the supplied directory run the following with Python 3.10 or later and assertions enabled:

~~~text
python3 -B mass.py
python3 -B complete.py
python3 -B small.py
~~~

The first program is also called by the second. The optional independent C++ completion, full-list comparison, whole-graph examples and damaged-certificate tests are described in the accompanying README. The logical inputs to the finite proof are bases.txt, the smaller arrays in small.py, and the algorithms on pp. 12–15. The separate order argument uses none of these files after the degree bound has been established.
