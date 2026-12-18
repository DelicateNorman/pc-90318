# Excluding every odd order below 49

Suppose there is a counterexample with $n\le47$. By the degree exclusions and (6), $r=16$ or $20$. At any vertex
$$
 d\le n-1-r\le30\le2r-2 .
$$
So there is a full footprint by pp. 18–19. All nonsingleton blocks have size at least seven by p. 20.

There are **at least two** nonsingleton blocks. If all were singletons then a full footprint would contain all $r$ labels. If only one block were nonsingleton then any exterior column missing it would consist exclusively of singleton labels and be contained in the full-footprint column. This violates the rule against positive even intersection. Hence that block would touch every exterior column, contradicting p. 17.

Now $p$ is even and at least four. For $r=16$ the two nonsingleton blocks leave room for at most two further blocks. For $r=20$, (6) gives $p\le5$. Thus $p=4$ in either case. Since $3\cdot7+1>20$, at least two blocks are singletons.

Call two such singleton labels $i,j$. The number of full footprints is even: an exterior column touching three prescribed blocks must touch the fourth, and the triple count on p. 16 is even. The number of exterior columns touching the two prescribed singletons is odd. Therefore there exists a column whose footprint consists precisely of these two singletons, since every footprint has even cardinality.

That column is the pair $\{i,j\}$ itself. It is contained in a full-footprint column, which is impossible. This proves the order bound.

We have not eliminated higher degrees in general, or shown that order 49 is attainable. The proofs concern full flatness for the specified calculus; no implication from scalar curvature alone is used.
