# Why the excess has quadratic parity

We need to control multiplicities as well as the union of witnesses. The parity of $H$ is a Boolean polynomial of degree at most two on $\mathcal A$.

Let $t_i$ be the vector of touches of block $i$, indexed by exterior columns. Choose the origin corresponding to the last block $p$ and use as translation basis the lists $\{i,p\}$ for $1\le i\le p-2$. These are a basis modulo complementation since they all avoid block $p-1$. In the resulting coordinates $z_i$ the selection vector is
$$
             t_p+\sum_i z_i(t_i+t_p)
$$
over the binary field.

Write a binary xor as an integer multilinear polynomial: for bits $b_i$ it equals $(1-\prod_i(1-2b_i))/2$. For $w$, summing coordinatewise over the selection vector gives degree-$j$ terms divisible by $2^{j-1}$. In a coordinate where the constant term is one we take one minus the xor, which only changes the sign of the nonconstant coefficients.

Each cubic coefficient is divisible by eight. Indeed after removing the factor four its parity is
$$
             \sum_{\rm columns}(t_i+t_p)(t_j+t_p)(t_k+t_p)
$$
for distinct $i,j,k<p-1$. All sums of terms with three distinct indices vanish. The three remaining pair sums and one single sum are odd by p. 2, giving zero in total.

Finally $w-r+1$ takes values divisible by four on the Boolean cube by (2). Each of its multilinear coefficients is therefore divisible by four, by finite differences at zero. Dividing and reducing modulo two kills all terms of degree three and higher, proving the assertion. A change of affine coordinates or restriction to an affine subspace does not increase Boolean degree.
