# Two disjoint pairs cannot be forced

Suppose $S_b,S_c$ are distinct intersecting members of the family at $x$. Then
$$
 \boxed{\text{There are no two disjoint two-set members inside } S_b\cup S_c.}
                                                               \tag{4}
$$
Here both two-sets must themselves be members of $\mathcal F_x$, not merely pairs of labels.

Indeed $b,c$ have oddly many common neighbours in $I$, but an even total number of common neighbours. Choose a common neighbour $w$ outside $I$. The columns $b,c$ of the p. 3 matrix for $x,w$ belong to one component, since they share a row. All of $S_b\cup S_c$ are row vertices of this component.

By (2) every two distinct such rows have a common column in that component. If the corresponding pair is itself a family member, that member is the only possible column containing the pair, by p. 4. Hence it must occur in the component. Two disjoint forced columns are impossible by the second half of (2).

This test can be applied before constructing any further graph layers. It excludes 19 of the marked completions remaining at the relevant stage in degree 12. Pair, triple and size conditions alone would retain them.
