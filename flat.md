# Graph form of flatness

Let $G$ be finite, connected, simple and undirected. Use $n$ for its order, $A$ for adjacency, $N(x)$ for the open neighbourhood, and $[P]$ for an indicator. Our two tests are:

* All pairs of distinct vertices have even codegree, i.e. an even number of common neighbours.
* For every ordered choice of edges $xy,bc$, including all coincidences allowed by simplicity, the following bit is constant for $v\in N(x)\cap N(b)$:
$$
 [v=y]+(1+[v=c])\big(|N(v)\cap N(y)\cap N(c)|+A_{xc}\big).
                                                               \tag{1}
$$

We use [Majid, Theorem 4.1, Lemma 4.2 and Proposition 4.4](https://arxiv.org/abs/2611.39915v1). Outside the cycles in the question, flatness requires these tests and the graph is regular. At odd order the degree $r$ is even by handshaking. In fact $4\mid r$: the binary adjacency matrix has $A^2=0$, so its characteristic polynomial is $t^n$, and the coefficient of $t^{n-2}$ is the number $nr/2$ of edges modulo two. We assume even $r\ge4$ from here on. All parity and rank calculations are over $\mathbb F_2$.

**Triple rule.** Three distinct vertices sharing a neighbour have an odd number of common neighbours. Use that neighbour as $x=b$ in (1) and compare the value at $y$ with that at the third vertex $v$, for distinct $y,v,c\in N(x)$. The first is zero by even codegree. The second is the triple count plus one.

In particular there are no twins (distinct vertices with identical neighbourhoods). At a common neighbour of twins take a third neighbour. The triple has positive even intersection by the pair rule, a contradiction.
