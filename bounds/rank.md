# Rank on the other half

Take a cut outside $L$. Let $A',B'$ denote the selected portions of the two sides of a group. Every selection function from $A'$ is opposite, on the whole space, to every function from $B\setminus B'$. They are opposite on $L$ and also at this outside point, which together affinely span $\mathcal A$. Their footprints are therefore complementary. This gives
$$
           C[A',B\setminus B']=J.
$$
Put $X=C[A',B']$. From $CC^t=I_A$ it follows that
$$
        XX^t=I_{A'}+(m-|B'|)J,\qquad
                      \operatorname{rank}X\ge |A'|-1.
$$
On selected columns of this group the disjointness matrix with zero diagonal, $I+P$ from (3), restricts to
$$
              \begin{pmatrix}0&X\\ X^t&0\end{pmatrix}.
$$
Its rank there is $2\operatorname{rank}X$. Different groups have no links, so these ranks add on the principal submatrix consisting of the groups. Ignoring the other columns gives a valid lower bound on full rank.

Average over the parallel half outside $L$. Each selection function in this group is nonconstant there too (the two patterns for this group are complements), so $\mathbb E|A'|=m/2$. The group's mean contribution is at least $m-2\ge2$. Thus the conditional mean of $w-r+1$ outside $L$ is at least $2(p-3)$, by (3). Its overall mean is at least $p-3\ge3$, contradicting $4\mathbb E H\le2$.

Hence no affine hyperplane consists entirely of tight cuts. In particular each possible selection function takes each value on some tight cut. Nor can a hyperplane be a witness: that would exhaust the nontight budget and leave the other half tight.
