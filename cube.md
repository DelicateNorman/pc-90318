# The parity of minimal-edge components

The bijection preserves all the values (3), so it restricts to a bijection of the minimal directions. Each component in the spanning subgraph of minimal edges has the same local family up to relabelling and a constant number $d$ of minimal directions. Its order divides $2^d$.

For completeness, adapt the cubical argument of [Majid, Proposition 4.5](https://arxiv.org/pdf/2611.39915v1#page=14). On the binary vector spaces with coordinate sets $N(x)$ and $N(v)$ the transport along $xv$ is
$$
              (P_{xv})_{zy}=[v=y]+(1+[x=z])A_{yz}.
$$
On a minimal edge this is the matrix of the bijection just proved. Moreover $P_{vb}P_{xv}$ is independent of $v\in N(x)\cap N(b)$. In entry $(c,y)$, expanding the product and using even codegrees and even degrees gives (1) plus $(1+[x=b])A_{yb}$.

Take a vertex with a numbering of its $d$ minimal directions. Move along the direction with a specified number and transport the numbering. Each such operation squares to the identity. Two different numbered moves commute: if the directions at $x$ are $i,j$, the unique fourth corner $w_j$ from p. 6 is reached in either order. Both second edges are minimal because the bijections preserve minimality. The transported numberings agree by the product identity.

Starting at one such state, the commuting involutions therefore give a map from the $d$-cube onto the component after forgetting the numbering. This is locally bijective, so all fibres have equal size by lifting any edge in both directions. This proves divisibility, including $d=0$.

If $d>0$, the order is greater than one and hence even. In particular all vertices incident to minimal edges together contribute an even number to the sum of **any integer statistic of the local family**. This last fact allows the other edges to join different components.
