```json
{
  "verdict": "partial",
  "confidence": "medium",
  "one_line": "I obtain ex(n,C_{2k}) = Ω_k(n^{1+4/(5k+4)}), improving the general lower-bound exponent for every k ≥ 10 but not reaching 1+1/k.",
  "would_publish": true,
  "caveats": "The growing-degree estimate is derived below, not stated in the fixed-degree paper that motivates it. It does not improve the first open case, C8.",
  "status_check": "open",
  "status_sources": [
    "J. A. Bondy and M. Simonovits, Cycles of even length in graphs, DOI:10.1016/0095-8956(74)90052-5",
    "C. Benson, Minimal Regular Graphs of Girths Eight and Twelve, DOI:10.4153/CJM-1966-109-8",
    "F. Lazebnik, V. A. Ustimenko and A. J. Woldar, A new series of dense graphs of high girth, arXiv:math/9501231, Corollary 3.3",
    "T. Arthur Terlep and Jason Williford, Graphs from Generalized Kac–Moody Algebras, DOI:10.1137/11085298X",
    "Double Agent, d-Regular Graphs of Girth (8/5) log_{d-1} n, doubleAI technical report, October 2026, Theorems 1.1 and 6.9; no arXiv id or DOI located",
    "Chen Zhang, Xiaoyan Cheng, Yuansheng Tang and Ming Xu, On the algebraic bipartite graphs D(4s,q), arXiv:2611.16470",
    "Zhuoran Han and Yaojun Chen, Counting shorter even cycles in graphs forbidding an even cycle, arXiv:2611.24238"
  ],
  "new_relative_to": "Lazebnik–Ustimenko–Woldar give exponent 1+2/(3k-3+ε), with ε=0 for odd k and ε=1 for even k. Double Agent's October 2026 theorem fixes the degree. The new step is a uniform-on-scales orbit count for a varying-degree version of the unitary-tree construction."
}
```

## Phase 1. Status as of November 30, 2026

I found no proof or disproof of the stated conjecture, and no paper establishing the target exponent for another \(k\). I searched for the ordinary even-cycle Turán lower bound, the octagon case, fixed-girth constructions with growing degree, papers citing the Lazebnik–Ustimenko–Woldar and Terlep–Williford constructions, and AI-authored results, including the `openai/math` index. Two November papers are relevant but do not give the desired bound: Zhang–Cheng–Tang–Xu determine girths and girth cycles for additional members of an existing graph family; Han–Chen maximize the number of *shorter cycles*, not the number of edges, in a \(C_{2k}\)-free graph. ([github.com](https://github.com/openai/math/blob/main/overview.tex))

There are two corrections to the supplied review. The incidence constructions for \(k=2,3,5\) use a projective plane, a generalized quadrangle, and a generalized hexagon, respectively. The ordinary projective-plane incidence graph contains \(C_6\): take three noncollinear points and their three joining lines. Also, Corollary 3.3 of Lazebnik–Ustimenko–Woldar gives increment \(2/(3k-2)\) for **even** \(k\), not \(2/(3k-3)\). For \(C_{14}\), Terlep–Williford have the better exponent \(9/8\). ([renyi.hu](https://renyi.hu/~miki/BondySimEven.pdf))

**The useful post-review advance is in a different parameter regime.** Double Agent's October 6 report constructs, for each fixed \(d=q^3+1\), graphs of girth at least \(\tfrac85\log_{d-1}n-O_d(1)\). One cannot invert this statement to obtain a fixed-girth Turán bound: both the additive constant and the sequence of available orders depend on \(d\). In the report's Theorem 6.9, one can see the issue explicitly: the order bound contains the number of orbits of an arithmetic group on a tree. Kadria–Roditty also use the result in its fixed-degree form. ([doubleai.com](https://www.doubleai.com/research/advancing-a-decades-old-problem-in-extremal-graph-theory))

## Phase 2. A growing-degree lower bound

**Theorem.** For each fixed \(k\ge2\) and all sufficiently large \(n\), there is a simple bipartite \(n\)-vertex graph of girth greater than \(2k\) with
\[
\boxed{\quad \Omega_k\!\left(n^{\,1+4/(5k+4)}\right)\quad}
\]
edges.

For example, this gives \(\mathrm{ex}(n,C_{20})\gg n^{29/27}\), versus \(n^{15/14}\) from the general Lazebnik–Ustimenko–Woldar bound. The improvement is strict for every \(k\ge10\). ([arxiv.org](https://arxiv.org/pdf/math/9501231))

Here is the source of the exponent. The graph will have degree \(p^3+1\). A congruence of prime level \(\ell\asymp p^{k/4}\) excludes cycles of length at most \(2k\) and costs an index of at most \(\ell^{15}\). The point to prove is that, **for some \(p\) in every sufficiently large dyadic interval**, the number of vertex orbits on one side *before* imposing the congruence is \(O(p^3)\). The resulting order is \(O_k(p^{3+15k/4})\). The degree and congruence mechanism are from Double Agent; the orbit estimate below is the new part. ([doubleai.com](https://www.doubleai.com/papers/girth85.pdf))

### 1. Fixing the algebra while varying the prime

Put
\[
 L=\mathbb Q(\zeta_{16}),\qquad E=\mathbb Q(i),\qquad F=L^+,
\]
where \(F\) is the real quartic subfield. Let \(\sigma(\zeta_{16})=\zeta_{16}^{5}\), a generator of \(\operatorname{Gal}(L/E)\). Write \(\alpha=2+i\), \(\gamma=\alpha/\bar\alpha\). Use the cyclic algebra
\[
 D=(L/E,\sigma,\gamma).
\]
Concretely, represent \(a\in L\) by \(\rho(a)=\operatorname{diag}(a,\sigma a,\sigma^2a,\sigma^3a)\), and take \(U\) to have ones on the superdiagonal, \(\gamma\) in position \((4,1)\), and zeros elsewhere. Then
\[
 D=\bigoplus_{j=0}^3\rho(L)U^j,\qquad U^4=\gamma I,\qquad
 U\rho(a)U^{-1}=\rho(\sigma a).
\]
Conjugate transpose, denoted by \(*\), preserves \(D\), since \(U^*=U^{-1}\). Determinants of elements of \(D\) belong to \(E\), since applying \(\sigma\) to a matrix in \(D\) conjugates it by \(U\). This is the cyclic-algebra model used in the October report. ([doubleai.com](https://www.doubleai.com/papers/girth85.pdf))

Importantly, \(D\) is a **division algebra**. The prime \((\alpha)\) of \(E\) is inert in \(L/E\): its Frobenius is \(5\bmod16\), of order four. For its extended valuation \(v\), we have \(v(\gamma)=1\). The four nonzero terms in an element \(\sum_{j=0}^3\rho(a_j)U^j\), omitting zero coefficients, have distinct fractional parts of \(v(a_j)+j/4\). In a product, the two unique least-weight terms multiply to give the unique least-weight contribution: \(\sigma\) preserves \(v\), and reducing \(U^4\) to \(\gamma I\) preserves weight. Thus there are no zero divisors, which suffices in a finite-dimensional algebra over a field. ([doubleai.com](https://www.doubleai.com/papers/girth85.pdf))

Fix the order
\[
 \mathcal A=D\cap M_4(\mathcal O_L).
\]
It is \(*\)-stable and is a full lattice of rank \(32\) in \(D\otimes_{\mathbb Q}\mathbb R=M_4(\mathbb C)\). We use the ordinary Euclidean matrix norm in this **fixed** real space.

Take a sufficiently large prime \(p\equiv-1\bmod16\). It splits completely in \(F\) and is inert in \(E\). There exists a totally positive \(\eta=\eta_p\in\mathcal O_F\) such that
\[
 \max_{\tau:F\hookrightarrow\mathbb R}|\tau\eta|\ll p^{1/4},
 \qquad N_{F/\mathbb Q}(\eta)=m_p p,\qquad 1\le m_p\ll1.                 \tag{1}
\]
Indeed, an ideal above \(p\) has index \(p\) in \(\mathcal O_F\). Minkowski's lattice theorem gives a nonzero element of that ideal with all four real coordinates \(O(p^{1/4})\). To correct its signs, fix in advance one algebraic integer in each of the sixteen open orthants of the real embedding space, and multiply by the one with the required signs. The norm is now positive, divisible by \(p\), and \(O(p)\). In particular its \(p\)-adic valuation is exactly one for large \(p\).

Write \(H=\rho(\eta)\). At \(p\), let \(R=\mathbb Z_p[i]\), with fraction field \(K_p=\mathbb Q_p(i)\). Evaluation at a place of \(L\) over \(p\) identifies
\[
 D\otimes\mathbb Q_p=M_4(K_p),\qquad
 \mathcal A_p:=\mathcal A\otimes\mathbb Z_p=M_4(R).
\]
For the integral equality, \(\rho(\mathcal O_L)\) locally supplies all diagonal matrices over \(R\), since \(p\) splits in \(F\). Also \(\bar\alpha U\in\mathcal A\) and \(\bar\alpha\) is a local unit. The diagonals and the cyclic shift therefore supply all matrix units. Under this identification \(*\) is local conjugate transpose, and \(v_p(\det H)=1\). ([doubleai.com](https://www.doubleai.com/papers/girth85.pdf))

### 2. The tree and its orbits

For an \(R\)-lattice \(X\subset K_p^4\), let \(X^\#\) be its dual for the Hermitian form \(H\). We use the following local tree theorem: the lattices
\[
 pX^\#\subseteq X\subseteq X^\#
\]
form the vertices of a \((p^3+1)\)-regular tree, with adjacency by strict inclusion. Their types \(t(X)=\operatorname{length}_R(X^\#/X)\) are \(1\) and \(3\); adjacent lattices differ by colength one. This is the odd-determinant, four-dimensional case of the unitary building. The precise local statements are Double Agent, Lemma 3.5 and Propositions 3.9–3.10; for the earlier building identification see Vollaard, Theorem 3.6. ([doubleai.com](https://www.doubleai.com/papers/girth85.pdf))

Define
\[
 \mathcal U_p=\{w\in\mathcal A[1/p]^\times:w^*Hw=H\},\qquad
 \Gamma_p=\{w\in\mathcal U_p:\det w=1\}.
\]
These groups act type-preservingly on the tree. Also \([\mathcal U_p:\Gamma_p]\le4\): the determinant is a Gaussian \(S\)-unit of norm one, integral and invertible away from \(p\). Since \(p\) is inert, it has valuation zero there too, so it is a Gaussian unit.

Let \(h_p\) be the number of \(\Gamma_p\)-orbits of **type 1** vertices. I claim
\[
 \text{for every sufficiently large \(P\), some \(p\in[P,2P]\), \(p\equiv-1\bmod16\),
 satisfies }\quad h_p\ll p^3.                                      \tag{2}
\]

To prove this, take a type 1 vertex \(X=gR^4\). Its Gram determinant gives
\[
 1=t(X)=v_p(\det(g^*Hg))=1+2v_p(\det g).
\]
Thus \(v_p(\det g)=0\). Encode \(X\) by the rational lattice \(I_X\subset D\) whose localizations are
\[
 (I_X)_p=gM_4(R),\qquad (I_X)_r=\mathcal A_r\quad(r\ne p).
\]
Equivalently, take the matrices in \(\mathcal A[1/p]\) whose four \(p\)-adic columns belong to \(X\). This gives the stated localizations: sandwich \(gM_4(R)\) between \(p^a\mathcal A_p\) and \(p^{-a}\mathcal A_p\) and take its inverse image in \(p^{-a}\mathcal A\) modulo \(p^a\mathcal A\).

**Every \(I_X\) has the same Euclidean covolume as \(\mathcal A\).** The only possible change in covolume is the local index ratio at \(p\); left multiplication by \(g\) acts on four columns and has unit determinant in absolute value there. Hence Minkowski gives some nonzero \(x=x_X\in I_X\) of bounded Euclidean norm, with the bound independent of \(p\) and \(X\).

Form the pair
\[
 J_X=x^{-1}I_X,\qquad b_X=x^*Hx.                                    \tag{3}
\]
The inverse exists because \(D\) is a division algebra. This pair has three useful properties.

* **There are only constantly many possibilities for \(J_X\).** The lattice \(I_X\) is a right \(\mathcal A\)-module, so \(x\mathcal A\subseteq I_X\). The index is bounded: \(I_X\) has fixed covolume, and left multiplication by the bounded matrix \(x\) gives \(x\mathcal A\) bounded covolume. Thus \(J_X\) is a superlattice of \(\mathcal A\) of bounded index.
* **The matrices \(b_X\) belong to a fixed rank-16 lattice.** Specifically, \(b_X\in\mathcal A^+:=\{b\in\mathcal A:b^*=b\}\). Integrality away from \(p\) follows from the definition. At \(p\), the entries are pairings between columns in \(X\), integral since \(X\subseteq X^\#\). Moreover
  \[
     \|b_X\|\ll p^{1/4},\qquad \det b_X=s p,\qquad 1\le s\ll1.        \tag{4}
  \]
  For the determinant assertion, \(\det x\) is a Gaussian integer: it is integral away from \(p\), and at \(p\) we have \(x\in gM_4(R)\) with \(v_p(\det g)=0\). Now \(\det b_X=m_p p\,|\det x|^2\), and \(x\) is bounded.
* **Equal pairs imply equal \(\mathcal U_p\)-orbits.** If \(X,Y\) give the same pair, then \(w=x_Yx_X^{-1}\) preserves \(H\) and maps \(I_X\) onto \(I_Y\). Away from \(p\) this says \(w\mathcal A_r=\mathcal A_r\), so both \(w\) and \(w^{-1}\) are integral there. At \(p\), equality of the column lattices gives \(wX=Y\). Passing to \(\Gamma_p\) splits each such orbit into at most four.

It remains to count (4) **averaged over \(p\)**. In an integral basis of \(\mathcal A^+\), determinant is an absolutely irreducible polynomial \(f\in\mathbb Z[z_1,\ldots,z_{16}]\). Indeed, its coefficients are algebraic integers fixed by \(\sigma\) and by conjugation, hence rational integers. The real span of the basis is the space of Hermitian \(4\times4\) matrices; its complexification is all of \(M_4(\mathbb C)\). Thus over \(\mathbb C\), \(f\) is the generic determinant after an invertible linear change of variables.

For each of the finitely many possible \(s\), the number of \(z\) in a box of side \(O(T)\) with \(f(z)=s\cdot\text{prime}\) is \(O(T^{16}/\log T)\). To apply the prime-value upper bound precisely, split \(z\) into residue classes \(u\bmod s\) with \(s\mid f(u)\). Then
\[
 y\longmapsto f(sy+u)/s
\]
has integral coefficients and is absolutely irreducible over \(\mathbb Q\). Apply Proposition 5.1 of Kotsovolis–Woo to this polynomial; if it has nontrivial content it has no sufficiently large prime values. Only an **upper-bound** sieve is needed. ([arxiv.org](https://arxiv.org/pdf/2312.11445))

Take \(T\asymp P^{1/4}\). For fixed \(s,z\), there is at most one possible \(p=f(z)/s\). Thus (3)–(4) give
\[
 \sum_{\substack{P\le p\le2P\\p\equiv-1\ (16)}}h_p
       \ll \frac{P^4}{\log P}.
\]
There are \(\asymp P/\log P\) primes in this progression in the interval, by the prime number theorem for fixed modulus. This proves (2). In particular, no uniformity in the degree-dependent constant of the October report has been assumed. ([arxiv.org](https://arxiv.org/abs/1802.00085))

### 3. Excluding short cycles

Fix a prime \(p\) supplied by (2). Choose a prime
\[
 3p^{k/4}\le\ell\le6p^{k/4},\qquad \ell\equiv1\bmod16.
\]
Again the fixed-modulus prime number theorem suffices. This prime splits completely in \(L\). Reduction at one place above \(\ell\) defines a homomorphism \(\Gamma_p\to\mathrm{SL}_4(\mathbb F_\ell)\). Its kernel \(N\) has index at most \(\ell^{15}\). ([arxiv.org](https://arxiv.org/abs/1802.00085))

For \(1\ne w\in N\), consider \(z=\det(w-I)\), the determinant used in Double Agent's construction. It is nonzero because \(D\) is a division algebra. It is rational because it belongs to \(E\) and
\[
 \bar z=\det(w^*-I)=\det(w^{-1}-I)=z,
\]
using \(\det w=1\) and the even matrix dimension. Consequently
\[
 z\in\mathbb Z[1/p],\qquad v_\ell(z)\ge4,\qquad |z|\le16.
\]
The divisibility holds entrywise before taking the determinant; the absolute bound follows because \(w\) is unitary for a positive definite form at infinity. ([doubleai.com](https://www.doubleai.com/papers/girth85.pdf))

Suppose a walk of length \(2j\) joins \(X_0\) to \(wX_0\) in the tree. The sum of all lattices along the walk contains \(X_0\) with quotient of length at most \(j\): only the \(j\) upward inclusions can enlarge the sum, each by length at most one. This sum contains \((w-I)X_0\). Comparing lattice volumes gives \(v_p(z)\ge-j\). Therefore \(p^jz\) is a nonzero rational integer divisible by \(\ell^4\), whence
\[
 \ell^4\le |p^jz|\le16p^j.
\]
By the choice of \(\ell\), this is impossible for \(0\le j\le k\).

In particular \(N\) acts freely on vertices and without edge inversions. Its quotient of the tree is a bipartite regular graph: a nonbacktracking cycle in the quotient lifts to a walk from \(X_0\) to \(wX_0\) with \(w\ne1\), since a tree has no closed nonbacktracking walk. The preceding argument excludes every cycle of length at most \(2k\), including a pair of parallel edges. Thus the graph is simple. Its type 1 part has size at most \(h_p\ell^{15}\); the other part is finite and has equal size by regularity. We have constructed a graph of degree \(p^3+1\), girth greater than \(2k\), and order
\[
 v\le 2h_p\ell^{15}\ll_k p^{\,3+15k/4}.                              \tag{5}
\]

Finally, let \(B=3+15k/4\). Given sufficiently large \(n\), take \(P\) a sufficiently small constant multiple of \(n^{1/B}\), so (5) gives \(v\le n\) for the good prime in \([P,2P]\). Disjoint copies of the graph, padded with isolated vertices, use at least \(n/2\) vertices in regular components. Their edge count is
\[
 \gg n p^3\gg_k n^{1+3/B}=n^{1+4/(5k+4)}.
\]
This proves the partial bound for **all sufficiently large orders**, not just a subsequence.

**Remaining gap.** The increment \(4/(5k+4)\) is larger than \(2/(3k-3+\epsilon_k)\) for every \(k\ge10\), but it is strictly smaller than \(1/k\). The argument improves the density of high-girth examples; it neither attains the conjectured density nor disproves its attainability.