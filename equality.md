# Rigidity at equality

Suppose $d=2r-2$ and there is no full footprint. Every odd cut has exactly $r-1$ columns by averaging. If two exterior columns have footprints which are not complementary, then some odd cut retains both. For equal footprints this is immediate. Otherwise the two footprint vectors and the all-ones vector on the $p$ blocks are linearly independent: neither footprint is empty or full and their sum is not all ones. Set the three prescribed dot products to one.

Hence two distinct exterior columns pair to one unless their footprints are complementary, in which case their supports are disjoint. Form the $d$-square binary matrix
$$
                            K=V^t V+J .
$$
It has diagonal one. Its only off-diagonal ones link columns having complementary footprints, with every possible link between the two classes. Since the columns of $V$ lie in the even-weight subspace on $r$ coordinates, $\operatorname{rank} K\le(r-2)+1=r-1$. Thus the nullity is at least $r-1=d/2$.

A footprint class without a complementary class contributes no kernel. Two nonempty complementary classes together contribute nullity at most one. A kernel vector is constant on either class, with each constant the sum of entries on the other class. This already determines both from one. Since each pair of classes uses at least two columns, equality forces **every class to be a singleton with a partner**.

For two partnered columns $v,w$, $K$ has identical columns there, so $V^t(v+w)=0$. By p. 18, $V$ has rank $r-1$, and $\ker V^t$ is spanned by $\mathbf1$. The columns are distinct, hence they are complementary as actual neighbourhood sets. Pages 8–9 now force even order.

We conclude that in odd order, at every vertex with $d\le2r-2$ some exterior column touches **all** blocks. This is not the same as one block touching all columns, which was ruled out on p. 17.
