# Checks and provenance

The source question is [Majid, Quantum Riemannian geometries on graphs over $\mathbb F_2$, Conjecture 4.7](https://arxiv.org/abs/2611.39915v1). We use the block framework from [tomato414941, Flat Co-Eulerian Graphs over F2](https://doi.org/10.5281/zenodo.24733435) as rederived in [our first paper](https://github.com/DelicateNorman/pc-90318/blob/9bae3ac8c902dddfd53f0968be74f7cacfa4043f/proof.pdf), especially pp. 4, 8–9, 15–18 and 20. No reliance on rebuilding the Lean project is needed. This extension gives the new order bound using the same finite degree certificate.

Three optional tests use only the Python standard library. They illustrate steps in the proof; they do not establish the general result by finite extrapolation.

* planes.py enumerates all 140 affine two-planes in four binary coordinates. Each of the 4,480 pairs meeting at one point contains no other plane in its union. It also constructs all 2,048 polynomials of Boolean degree at most two and checks the two parity moments and the extra unit in a transverse slice. The 420 triples of pairwise intersecting linear planes with no common line are checked against all possible further planes in this dimension.
* orthogonal.py constructs unordered orthonormal row bases without unit rows through dimension seven. For every partition satisfying the two all-ones rectangle conditions it checks the rank bound in the hyperplane argument, including empty selected parts and both patterns on the parallel half for one group. The number of bases of sizes four through seven is respectively 1, 0, 16 and 140. Row order is immaterial since all subsets are tested.

* graphs.py tests (3) and the parity degree on seven products of cliques and three signed lifts. These are even-order controls; the tested identities do not need the ban on complementary supports.

The key distinction is between an average of two excess columns and a nontight fraction of one half. In general one does not imply equality in the other. Page 10 uses an integer budget and the quadratic parity of that budget, allowing two excess units to occur at a single point.
