# Reducing degree twelve to 11 bits

We now prove the degree exclusion. Only the finite local step on pp. 12–15 uses a computer. Let $r=12$, $d=r-1=11$ and mark a label $i$ maximizing $L(x,i)$. The $d$ members of $\mathcal F_x$ through $i$, with $i$ deleted, form a binary orthonormal basis on the other $d$ labels. Each has odd weight; two have even intersection after deletion by the intersection rule.

We can permute the $d$ remaining labels and ignore the order of the $d$ members. The file bases.txt gives a proposed list of representatives. Each line contains $d$ decimal integers describing rows by their binary digits, with bit zero the least significant. Verification does **not** assume that the generator found every class.

The number of unordered orthonormal bases in dimension $d=2h+1$ is
$$
        \frac{1}{d!}\prod_{j=1}^{h}(2^{2j}-1)\,2^{2j-1}.        \tag{5}
$$
Indeed every orthogonal transformation fixes the all-ones vector, which represents the linear functional $v\mapsto v\cdot v$. Its norm is one and the orthogonal complement is a nondegenerate alternating space of dimension $2h$. Conversely each symplectic automorphism extends by fixing the vector. Count the images of a fixed symplectic basis in pairs. When $2j$ dimensions remain, choose a nonzero vector and a partner pairing to one, then continue on their orthogonal complement. This gives the numerator, also the count of ordered orthonormal bases by taking the images of the standard basis. Now remove the order.

For $d=11$ this gives $621{,}674{,}496$. The coverage calculation requires neither a graph classification theorem nor a library of finite groups.
