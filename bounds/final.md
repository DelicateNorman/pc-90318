# Excluding orders 49 and 51

Suppose that $n\le51$. From the earlier degree exclusion, divisibility by four, and $n\ge2(r+p-2)+1$ with $p\ge4$, the only possible degrees are $16,20$.

At any vertex
$$
                     d\le n-r-1\le34\le 2r+2.
$$
The main lemma forces a full footprint. The bounds on p. 12 exclude blocks of size three or five. Thus every nonsingleton block has at least seven labels.

At least **three** blocks must be nonsingletons. Otherwise choose two blocks containing all nonsingletons between them. Some exterior column misses both by p. 2. It consists only of singleton labels, so is contained in a column of full footprint. Its size is positive and even, contrary to the intersection condition.

This forces
$$
                      r\ge 3\cdot7+(p-3)\ge22 ,
$$
a contradiction. Odd order therefore means $n\ge53$. We do not establish existence at that order, or resolve the full conjecture.

## A general consequence

Whenever $n\le 3r+3$, every neighbourhood of a counterexample must have a full footprint and at least three blocks of size at least seven. In fact $d\le 2r+2$; for $r\ge16$ this contradicts any of the small-block lower bounds on p. 12. In particular the same proof gives $n\ge3r+5$ for counterexamples of degree 16 or 20 (so at least **65** in degree 20).
