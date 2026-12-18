# What a minimal edge preserves

We strengthen the propagation in [our degree-eight proof](https://github.com/DelicateNorman/flat-binary-graphs/blob/855960c0b658ea18e6a942ea83bd73af09932208/proof.md). Suppose $xi$ is minimal at $x$. The two sums in (3) each have $r-1$ positive terms. Thus for $j\in I-\{i\}$,
$$
            N(i)\cap N(j)=\{x,w_j\},\qquad S_{w_j}=\{i,j\}.
$$
The $w_j$ are distinct. The bijection $\pi:N(x)\to N(i)$ carrying $i$ to $x$ and $j$ to $w_j$ identifies **the entire families** $\mathcal F_x,\mathcal F_i$. The reverse edge gives the inverse bijection.

Members through $i$ go to precisely the pairs through $x$ by the same description at the other end. Let $S_b$ avoid $i$ and take $j\in S_b$. The distinct vertices $w_j,b$ have the common neighbour $j$, so there is another common neighbour $c$. It lies outside $I$ since $S_{w_j}\cap S_b=\{j\}$.

For $v\in S_b$ apply (1) to $xi,bc$. We have $v\ne i,c$ and $A_{xc}=0$. The bit is $A_{w_v c}$ since $N(i)\cap N(v)=\{x,w_v\}$. It is one at $j$, hence everywhere. With $T_c=N(i)\cap N(c)$ this proves $\pi S_b\subseteq T_c$.

Now $b\notin N(i)$ because $i\notin S_b$, $x\notin T_c$, and $c\ne i$. Reverse the bit argument along $ix,cb$, starting at $w_j\in T_c$ whose corresponding $j$ is adjacent to $b$. It gives $\pi^{-1}T_c\subseteq S_b$. This proves equality. The argument also runs starting from a member at $i$, giving the claimed identification. It does not require that the graph be triangle-free.
