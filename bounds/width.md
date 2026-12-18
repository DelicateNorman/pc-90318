# Width of a cut

Choose an odd number of blocks and let $u$ indicate their union of labels. Select the columns of $V$ pairing to one with $u$. Call the submatrix $W$, of width $w$. This selection is unchanged on complementing the list of blocks. The [parity-cut identity](https://github.com/DelicateNorman/pc-90318/blob/9bae3ac8c902dddfd53f0968be74f7cacfa4043f/parity.md) gives
$$
 WW^t=I+u\mathbf1^t+\mathbf1u^t,\qquad
 W^tu=\mathbf1,\qquad W^t\mathbf1=0 .                           \tag{1}
$$
Indeed the first identity sums triple counts over the labels in $u$, with repeated labels counted as pairs or singles. Inner columns contribute zero. Its right side has kernel spanned by $\mathbf1,u$; thus $\ker W^t$ consists just of constants. Consequently $\operatorname{rank} W=\operatorname{rank}V=r-1$ and $W\mathbf1=WW^tu=\mathbf1$.

There is a congruence in addition to this rank bound:
$$
              w\ge r-1,\qquad w\equiv r-1\pmod4 .              \tag{2}
$$
Count the columns meeting the union of $k$ labels oddly, including inner columns (none selected). Modulo four, a parity indicator is the sum of its bits minus twice the sum of their pair products. Hence $w\equiv k(r-1)-2\binom k2=k(r-k)$. Since $k$ is odd and $r$ even, this gives (2).

Call a cut **tight** when $w=r-1$. Suppose, towards a contradiction, that $d\le 2r+2$ and no footprint is full. Cuts are uniform on the affine space $\mathcal A$ of odd block lists modulo complementation. Each selection bit is then a nonconstant affine function and is one half the time. Write
$$
        H=(w-r+1)/4\in\mathbb Z_{\ge0}.
$$
We have $\mathbb E H\le1/2$, so at least half the cuts are tight.
