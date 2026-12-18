# A tight cut separates all columns

On the $d$ exterior indices define $K=J+V^tV$. Its diagonal is one. Off the diagonal, entry one means disjoint supports. Since $V$ spans the even-weight space on the $r$ labels, on which the dot product has rank $r-2$, we have $\operatorname{rank}K\le r-1$. No two columns of $K$ coincide: otherwise the corresponding columns of $V$ sum to a constant by (1), contradicting distinctness or noncomplementarity.

On the indices $B$ selected by any cut, put $P=K[B,B]=J+W^tW$. Then
$$
          P^2=P,\qquad \operatorname{rank} P=r-1,\qquad
                    \operatorname{rank}(I+P)=w-r+1.             \tag{3}
$$
Indeed $W^t W$ is idempotent by (1), has rank $r-2$ by the even-weight argument and kills $\mathbf1$. The matrix $J$ is a rank-one idempotent since $w$ is odd, and the products in either order vanish. This proves the claims, the last because $I+P$ projects onto the kernel of $P$.

Thus a cut is tight exactly when no two selected supports are disjoint. For a tight $B$, $P=I$ and
$$
                         K=K[:,B]\,K[B,:].                     \tag{4}
$$
The $B$ columns are a basis of the column space and their coefficients are read off on $B$. Consequently $K[B,:]$ has distinct columns of odd weight, using the diagonal of (4). Those indexed by $B$ are precisely the coordinate vectors. Every unselected column therefore has at least three disjoint partners in $B$ and is uniquely determined by its set of such partners.

Only ranks and parity are used here. A tight cut need not be a single block.
