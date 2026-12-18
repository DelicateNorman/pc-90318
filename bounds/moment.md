# A sixteen-point calculation

Use the four independent normal coordinates of $E_1,E_2$ as the first four affine coordinates, choosing an origin in their intersection. Complete to an affine coordinate system. On fixing all other coordinates we have a slice of 16 points. The two events restrict to complementary coordinate two-planes meeting at zero, so their union contains seven points.

On the slice, $H$ is an integer at least one on these seven points and nonnegative elsewhere. Also
$$
        \sum_z H(z)=0\pmod2,\qquad
        \sum_z z H(z)=0\quad\text{in }\mathbb F_2^4 .
$$
Indeed the parity polynomial and its products with any single coordinate have degree at most three. Each such monomial sums to zero modulo two over four binary variables.

Thus the integer sum is at least eight. Its average across slices is at most eight since $\mathbb E H\le1/2$. Every slice has exactly one extra unit beyond the seven required. The vector sum of the points of the union is already zero (both planes sum to zero and their meeting point is zero). The vector identity puts the extra unit at zero. In the whole space we obtain
$$
                         H=1_{E_1}+1_{E_2}.                    \tag{5}
$$

In particular these are the only witnesses as subsets. Project any witness onto the first four coordinates. Its affine image has at least four points and fits within the seven-point union, so is a plane. A plane with three points on either of the two coordinate planes equals it. The remaining possibility would be two points on each outside their intersection. But their sum cannot vanish: the two pair sums are nonzero vectors in complementary subspaces. Therefore the projection is one coordinate plane and the witness is its whole inverse image by cardinality.
