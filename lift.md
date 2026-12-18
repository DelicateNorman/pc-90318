# The signed bipartite construction

Layer two has $2r-2$ vertices $b$, seeing $S_b$ in $I$ and exactly $\bar S_b$ in the copy $W$ (indexed by omitted labels). If two such supports $S_b,S_c$ are disjoint then they are complementary. Otherwise $\bar S_b\cap\bar S_c$ is positive and even, violating the triple rule applied to $b,c$ and the last vertex.

Group supports into classes up to taking the complement. Choose one from each class. In the even-weight subspace of $\mathbb F_2^r$ the dot product has rank $r-2$, with radical spanned by the all-ones vector. The Gram matrix of the chosen vectors is $I+J$ and has rank at least the number of classes minus one. There are therefore at most $r-1$ classes, and all of them are complementary pairs by the total size.

We now have $r$ pairs on either side: on the left, $x$ with the last vertex, then the $r-1$ pairs of layer two; on the right, the pairs $(i,w_i)$. Between any left and right pair we have a perfect matching. Encode this by bits $H_{ij}$, with vertices $(i,s)$ on the left and $(j,t)$ on the right adjacent precisely when
$$
                            t=s+H_{ij}.
$$
Here $s,t$ are bits and the side labels are implicit. By naming the two members in each pair, arrange that the first row and column of $H$ vanish. Write $M$ for the remaining square minor of size $r-1$.

Rows of $M$ describe the omitted labels of chosen layer-two vertices (the first label is never omitted). They have even weights and pairwise odd intersections. Consequently $MM^t=I+J$ and
$$
                      O=M+J,\qquad OO^t=I .
$$
The order $r-1$ is odd. This shows that every connected cover obtained above is a signed two-sheeted lift of $K_{r,r}$ of this form.
