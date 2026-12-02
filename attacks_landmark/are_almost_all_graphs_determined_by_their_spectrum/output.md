```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The adjacency-only conjecture remains open, but with high probability every nonempty set of at most n/(100 log₂ n) edge edits changes the spectrum of G(n,1/2), and no cospectral mate has a rational orthogonal witness of height at most c√(n/log n).",
  "would_publish": true,
  "caveats": "Distant mates without a small-height rational witness are not excluded. The matching upper bound on the edit radius is only for the characteristic polynomial modulo 2.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Ziqing Xiang, Almost all graphs are determined by their generalized spectrum, arXiv:2610.11047v2",
    "Illya Koval and Matthew Kwan, Exponentially Many Graphs Are Determined By Their Spectrum, arXiv:2309.09788, DOI:10.1093/qmath/haae030",
    "Da Zhao, Almost all graphs have no cospectral mates with height relative small to its order, arXiv:2604.02165v2",
    "Wei Wang and Da Zhao, Almost all graphs have no cospectral mate with fixed level, arXiv:2509.05781",
    "Alexander Van Werde, Finding all cospectral mates over a number field, arXiv:2608.12410",
    "Zhipeng Lu, Integral saturation of adjacency-degree lattices, arXiv:2611.01838"
  ],
  "new_relative_to": "The first result gives an n/log n edit radius in the direction of Koval–Kwan's conjectured linear radius, with no restriction on the conjugating matrix. The second improves the ordinary-cospectrality height range in Zhao's Theorem 1.2 from o((n/log n)^(1/10)) to c_p(n/log n)^(1/2)."
}
```

## Phase 1 — Status as of November 30, 2026

**I found no resolution for the adjacency spectrum alone.** The important post-review advance is Ziqing Xiang’s preprint, submitted October 8 and revised November 10, 2026. Theorem 1.1 states that \(G(n,1/2)\) is determined with high probability by the **pair** consisting of its adjacency spectrum and its complement’s adjacency spectrum. The paper credits collaboration with Claude Opus 5.5. It explicitly identifies the adjacency-only conjecture as still open. Thus the conclusion for the present problem is that, with high probability, **any ordinary cospectral mate must have a different complement spectrum**, not that there is no mate. ([arxiv.org](https://arxiv.org/abs/2610.11047v2))

Two other distinctions matter for the attack. First, Zhao’s April 27 revision, already available but omitted from the supplied review, excludes ordinary cospectral mates witnessed by rational orthogonal matrices of entrywise denominator height \(o((n/\log n)^{1/10})\), extending Wang–Zhao’s fixed-level theorem. Van Werde’s August preprint subsequently gave arithmetic restrictions and a finite algorithm over a prescribed totally real field for simple-spectrum input; it does not give typical uniqueness. Second, Lu’s November preprint obtains reconstruction using adjacency **and degree** operators, not adjacency eigenvalues alone. I checked searches for papers citing Koval–Kwan, Zhao and Xiang, for “Haemers conjecture adjacency spectrum,” “cospectral mates height,” and “spectral rigidity edge edits,” as well as the OpenAI math results index. ([arxiv.org](https://arxiv.org/pdf/2604.02165))

## Phase 2 — Two partial results for the ordinary spectrum

Koval–Kwan proved that at least \(e^{cn}\) unlabelled graphs are determined by their adjacency spectrum. In §1.1 they also proposed a more local target: with high probability, every nontrivial edit of at most \((1/2-\varepsilon)n\) edges of a labelled random graph changes its spectrum. The first result below reaches that target within a logarithmic factor. It concerns **edges actually changed**, not vertices supporting an orthogonal similarity. The second result concerns the complementary question of how complicated a rational similarity must be, regardless of how many edges change. Neither proof assumes Xiang’s generalized-spectrum theorem. ([arxiv.org](https://arxiv.org/abs/2309.09788))

### 1. An \(n/\log n\) edge-edit radius

**Theorem 1.** Let \(G\sim G(n,1/2)\) on \([n]\), and put
\[
k_n=\left\lfloor\frac{n}{100\log_2 n}\right\rfloor .
\]
With probability \(1-2^{-\Omega(n)}\), every labelled graph \(H\) satisfying
\[
1\le |E(G)\mathbin{\triangle}E(H)|\le k_n
\]
has a different adjacency characteristic polynomial from \(G\), **even modulo \(2\)**.

The key is to leave one untouched vertex unexposed. Its random neighbourhood tests a linear number of independent equations distinguishing the edited and unedited graphs.

**The bordering identity.** Work over \(\mathbb F_2\). Write \(P_X(z)=\det(I-zX)\), which encodes the characteristic polynomial when the order is known. If \(X\) is symmetric with zero diagonal, \(e\) is the all-ones vector, and \(u\) is a binary column, then
\[
P_{\left(\begin{smallmatrix}X&u\\u^\top&0\end{smallmatrix}\right)}(z)
=P_X(z)\left(1+z^2\sum_{j\ge0}z^{2j}u^\top X^j e\right). \tag{1}
\]
Indeed, take the Schur complement over formal power series. The odd moments \(u^\top X^{2j+1}u\) vanish because \(X\) is alternating, while
\[
u^\top X^{2j}u=(X^ju)^\top(X^ju)=e^\top X^ju.
\]
In particular, the dependence on \(u\) in (1) is **linear**, not quadratic.

**A fixed edit pattern.** Set \(m=n-1\). Fix a nonempty set of edges to toggle touching at most \(m/4\) vertices, and put an untouched vertex last. On the other \(m\) vertices let \(F\ne0\) be the binary matrix of the toggles, \(X\) the original adjacency matrix modulo \(2\), and \(Y=X+F\). The last vertex has the same neighbourhood vector \(u\) in both graphs, uniform and independent of \(X\).

Write
\[
a_j=X^je,\qquad b_j=Y^je.
\]
By (1), equality of the two bordered polynomials imposes affine equations on \(u\). For each \(j\ge0\), the equation from the coefficient of \(z^{2j+2}\) has coefficient vector \(w_j\) satisfying
\[
w_j\equiv a_j+b_j
 \pmod{\operatorname{span}\{a_i,b_i:0\le i<j\}}. \tag{2}
\]
This uses only \(P_X(0)=P_Y(0)=1\). We show that, except with exponentially small probability over \(X\), at least \(L=\lfloor m/32\rfloor\) of the \(w_j\) are independent.

We use the following exposure rule. If \(X\) is uniform alternating and its action has been exposed on a space \(U\), then for a fresh input \(v\notin U\), the possible values of \(Xv\) are uniform on a coset of
\[
(U+\langle v\rangle)^\perp.
\]
Indeed, differences of admissible matrices are alternating matrices killing \(U\). For any \(t\perp U,v\), choose \(y\perp U\) with \(y^\top v=1\); then \(ty^\top+yt^\top\) is such a difference and maps \(v\) to \(t\). The rule holds for adaptive queries by conditioning on the exact previous answers. Xiang’s Lemma 8.4 uses the corresponding one-chain exposure; here it is important to expose **two chains of the same random matrix with a known perturbation**. ([arxiv.org](https://arxiv.org/html/2610.11047v2))

Let \(E\) be the coordinate space on the vertices touched by \(F\), so \(\dim E\le m/4\), \(e\notin E\), and \(\operatorname{im}F\subseteq E\). Expose \(a_0,a_1,\ldots\) until the first \(s\) such that \(Fa_s\ne0\), or until \(L\) steps have passed.

* As long as \(a_0,\ldots,a_j\) are independent modulo \(E\), the probability that \(a_{j+1}\) spoils this independence is at most
  \[
  \frac{2^{\dim E+j+1}}{2^{m-j-1}}\le 2^{-m/2}\qquad(j\le L)
  \]
  for large \(m\), by the exposure rule.
* Fix a nonzero row \(g^\top\) of \(F\). Since \(g\in E\), under the same independence condition \(g\notin\operatorname{span}(a_0,\ldots,a_j)\). Hence \(g^\top a_{j+1}\) is a fair bit conditional on the history. Continuing without a split requires this bit to be zero.

Consequently, except with probability \(2^{-L}+(L+1)2^{-m/2}\), there is a split at \(s\le L\), and \(a_0,\ldots,a_{s+1}\) are independent modulo \(E\), including the one query made at the split. Up to index \(s\) the two chains agree. At the next index
\[
b_{s+1}=a_{s+1}+Fa_s.
\]
Because \(0\ne Fa_s\in E\), the vectors \(a_{s+1},b_{s+1}\) are linearly independent modulo the span through index \(s\).

Now generate pairs up to index \(s+L\). Given a history in which the list consisting of the common prefix and all subsequent pairs is independent, query \(Xa_j\) and \(Xb_j\) successively. Both inputs are fresh relative to the previously queried inputs, including the first input when making the second query. The second output used in the list is \(Xb_j+Fb_j\), a known translate of the answer. Throughout, the span of vectors already listed and the span of queried inputs each have dimension at most \(3L+2\). Thus the conditional probability that an output lies in the span already listed is at most
\[
2^{\,2(3L+2)+1-m}\le 2^{-m/2}.
\]
There are at most \(2L\) such queries. This proves, outside the stated small failure events, independence of the common prefix followed by the \(L\) pairs. By (2), each \(w_j\), \(s+1\le j\le s+L\), is outside the span of all preceding coefficient vectors.

Condition now on the whole of \(X\). The independent uniform \(u\) satisfies the resulting \(L\) affine equations with probability at most \(2^{-L}\). Combining the bounds, the probability that this fixed edit pattern preserves the polynomial modulo \(2\) is at most
\[
2^{1-L}+O(m2^{-m/2})\le 2^{-n/40}
\]
for all sufficiently large \(n\).

Finally, every pattern of at most \(k_n\) toggles touches at most \(2k_n\le m/4\) vertices. There are at most \(k_n n^{2k_n}=2^{n/50+O(\log n)}\) nonempty such patterns. The union bound proves Theorem 1. \(\square\)

**Why the logarithm matters.** The order \(n/\log n\) is best possible for this modulo-two conclusion. There are at most \(2^{\lfloor n/2\rfloor}\) possible \(P_X\bmod 2\): all its odd-degree coefficients vanish, since odd-order principal minors of an alternating matrix vanish. Within each polynomial class, graphs having no other member within edit distance \(r\) form a binary code of minimum distance greater than \(r\). Packing balls of radius \(\lfloor r/2\rfloor\) in the \(\binom n2\)-dimensional edge cube shows that the fraction of such graphs, summed over all classes, is at most
\[
\frac{2^{\lfloor n/2\rfloor}}
{\displaystyle\sum_{i=0}^{\lfloor r/2\rfloor}\binom{\binom n2}{i}}.
\]
For \(r=\lfloor(1+\varepsilon)n/\log_2 n\rfloor\), the denominator is at least \(2^{(1+\varepsilon+o(1))n/2}\), by retaining its last term. Thus a typical graph **does** have a modulo-two collision at distance \(O(n/\log n)\). This is not an ordinary cospectral mate; it shows precisely why reaching Koval–Kwan’s linear radius requires more spectral information than parity.

### 2. A larger exclusion range for rational conjugators

**Theorem 2.** Fix \(0<p<1\), and let \(A\) be the adjacency matrix of \(G(n,p)\). There exists \(c_p>0\) such that, with probability \(1-e^{-\Omega_p(n)}\), every rational orthogonal \(Q\) satisfying
\[
Q^\top A Q\in M_n(\mathbb Z),\qquad
h(Q)\le c_p\sqrt{n/\log n}
\]
is a signed permutation matrix. Here \(h(Q)\) is the largest reduced denominator of an entry, **not** the common denominator of the matrix. In particular, no ordinary cospectral mate is witnessed at these heights. This improves Zhao’s Theorem 1.2 without requiring \(Qe=e\). ([arxiv.org](https://arxiv.org/pdf/2604.02165))

**Proof.** The idea is to count possible invariant subspaces modulo a denominator prime, rather than count conjugating matrices. The arithmetic connection to isotropic invariant spaces also appears, in a stronger deterministic form, in Van Werde’s Theorem 2.9. ([arxiv.org](https://arxiv.org/html/2608.12410v1))

Suppose \(Q\) is nonintegral, let \(\ell\) be its least common denominator, and write \(D=\ell Q\) and \(B=Q^\top A Q\). For any prime \(q\mid\ell\), the column space
\[
U=\operatorname{im}(D\bmod q)\subseteq\mathbb F_q^n
\]
is nonzero by minimality of \(\ell\). It is \(A\)-invariant since \(AD=DB\), and totally isotropic since \(D^\top D=\ell^2 I\). In particular \(r=\dim U\le n/2\). If \(h(Q)\le h\), then \(q\le h\), and \(U\) has a basis of vectors with support at most \(h^2\): every nonzero entry of a unit column of \(Q\) has absolute value at least \(1/h\).

Fix such a totally isotropic \(r\)-space \(U\). After choosing pivot coordinates, give it the basis matrix \(\binom{I_r}{C}\), so \(C^\top C=-I_r\). Write, modulo \(q\),
\[
A=\begin{pmatrix}A_0&X^\top\\X&A_1\end{pmatrix}.
\]
Condition on \(A_0,A_1\). Invariance requires
\[
X-CX^\top C=CA_0-A_1C. \tag{3}
\]
The linear map on the left has kernel of dimension at most \(r(r+1)/2\). Indeed a kernel element has \(X=CM\), where
\[
M=X^\top C=M^\top C^\top C=-M^\top.
\]
The dimension bound holds also in characteristic two. Hence (3) has rank at least
\[
r(n-r)-\frac{r(r+1)}2\ \ge\ r(n/4-1/2).
\]
The entries of \(X\) are independent Bernoulli variables. With \(\rho=\max(p,1-p)<1\), a consistent rank-\(R\) affine system on these variables has probability at most \(\rho^R\): after all nonpivot variables are fixed, each pivot variable has at most one allowed value.

For a given \(q\le h\), there are at most \((1+nq)^{h^2}\) vectors of support at most \(h^2\), by listing their nonzero positions and values with padding. The number of candidate \(r\)-spaces is at most the \(r\)-th power of this bound. Thus the failure probability is bounded by
\[
\sum_{\substack{q\le h\\q\ \mathrm{prime}}}
\sum_{r=1}^{\lfloor n/2\rfloor}
(1+nq)^{rh^2}\rho^{\,r(n/4-1/2)}.
\]
Take \(c_p^2=-\log(\rho)/32\). For \(h\le c_p\sqrt{n/\log n}\) and large \(n\), we have \(\log(1+nq)\le2\log n\); the sum is \(e^{-\Omega_p(n)}\). On the complementary event \(Q\) must be integral, hence a signed permutation. If its conjugate is a graph adjacency matrix, its nonzero pattern is just a permutation of that of \(A\), so the graph is isomorphic to the original. \(\square\)

**Remaining gap.** The two restrictions are independent: Theorem 1 applies even when there is no rational witness, and Theorem 2 applies even when the graphs differ on quadratically many edges. Neither excludes a distant ordinary cospectral mate whose rational witnesses all have large height, or which has only irrational witnesses. That is why these bounds do not establish that almost all graphs are determined by their adjacency spectrum.