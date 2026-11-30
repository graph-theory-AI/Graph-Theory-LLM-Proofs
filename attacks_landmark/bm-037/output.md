```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The asymptotic problem remains open, but every sufficiently large N-vertex Ihringer–Mattheus trace-ratio graph has a homogeneous set of size at least 2^{Ω(sqrt(log N))}, regardless of the vertex order.",
  "would_publish": true,
  "caveats": "The literal statement fails at k=1. The new result is an obstruction for a particular algebraic construction, not an upper bound on Ramsey numbers or on arbitrary explicit constructions.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Xin Li, Two Source Extractors for Asymptotically Optimal Entropy, and (Many) More, arXiv:2303.06802, Corollary 1.9",
    "Ferdinand Ihringer and Sam Mattheus, An improved algebraic construction for Ramsey numbers, arXiv:2608.21769, Definition 2.1, Theorem 1.3, and Section 5",
    "Brecht F. Verbeken, Polynomial families of incident flags and explicit off-diagonal Ramsey graphs, arXiv:2610.06081",
    "Yue Ma, R(12,12) ≥ 1661 by extending the Mathon–Shearer coloring, hexagon:2611.00248v2, Theorem 1.1; witness archive DOI:10.5281/zenodo.23963534",
    "Xin Li, Asymptotically Optimal Two Source Extractors for Arbitrary Constant Entropy Rate, arXiv:2611.32086, Section 1"
  ],
  "new_relative_to": "Ihringer–Mattheus bound clique and independence numbers from above for their trace-ratio construction and ask about its diagonal potential. I give a lower bound on homogeneous-set size for every choice of its parameters and order: the full construction can witness at most 2^{O((log k)^2)} vertices with no homogeneous k-set. This does not improve Li's unrestricted construction."
}
```

## Phase 1 — Status as of November 30, 2026

**I found a new finite diagonal lower bound, but no solution of the asymptotic problem.** The endpoint in the question needs a correction: \(r(1,1)=1\), since a single vertex is a \(1\)-clique. I take the intended question to be for all sufficiently large \(k\), equivalently for all \(k\ge2\) after decreasing \(c>1\). Here “explicit” means at least that one deterministic algorithm can output the \(N\)-vertex graph in time polynomial in \(N\); even this version is listed as open. ([cdn.openai.com](https://cdn.openai.com/pdf/6dc7175d-d9e7-4b8d-96b8-48fe5798cd5b/Ramsey.pdf))

The main omission from the supplied review is **Li’s Corollary 1.9**: for an absolute \(C>1\), there are strongly explicit \(N\)-vertex graphs with no homogeneous set of size \((\log N)^C\). Inverting gives an explicit witness on \(2^{\Omega(k^{1/C})}\) vertices, not \(2^{\Omega(k)}\). Li’s November 24, 2026 preprint still identifies the 2023 result as the best known explicit Ramsey graph construction; the new paper improves extraction at much higher entropy, not the homogeneous-set threshold here. ([arxiv.org](https://arxiv.org/pdf/2303.06802))

There is a genuine post-review advance at \(k=12\). Yue Ma’s Theorem 1.1 gives a coloring of \(K_{1660}\) with no monochromatic \(K_{12}\), hence \(r(12,12)\ge1661\), beyond the August 2026 bound of \(1641\). The graph, exhaustive-check programs and Lean proof are public; the paper credits Claude for the searches and formalization. I checked the paper and repository, not by rerunning the computation. ([hexagonmath.org](https://hexagonmath.org/pdf/2611.00248v2))

I searched for “explicit Ramsey graphs,” “constructive diagonal Ramsey lower bound,” and low-entropy two-source dispersers, and checked papers citing the extractor and algebraic constructions. In particular, Verbeken’s October follow-up to Ihringer–Mattheus gives explicit **off-diagonal** bounds; its growing-\(s\) result requires \(s^2(\log s)^2=o(\log t)\), excluding \(s=t\). I also checked the `openai/math` Ramsey entries and recent diagonal-upper-bound work. Neither the fixed-\(s\) results nor the improved upper bounds supply the requested witnesses. ([arxiv.org](https://arxiv.org/abs/2610.06081))

## Phase 2 — A limit on the trace-ratio construction

A natural place to attack the problem is the binary specialization of Ihringer–Mattheus. It has \(N=2^d-1\) vertices, and their rank argument **already bounds its independence number by \(d+1\)**. Thus an \(O(d)\) clique bound for a suitable order would solve the problem. I show instead that **every order has a clique of size \(2^{\Omega(d/\log d)}\)**. Allowing the base field to grow does not rescue the full construction. ([arxiv.org](https://arxiv.org/pdf/2608.21769))

Write \(H(G)=\max\{\alpha(G),\omega(G)\}\), and use base-two logarithms unless a base is displayed. Let \(q=2^h\), \(d\ge3\), \(E=\mathbb F_{q^d}\), and \(T=\operatorname{Tr}_{E/\mathbb F_q}\). Fix \(a\in E^\times\) with \(T(a)=0\). The vertices are the projective points \([x]\in E^\times/\mathbb F_q^\times\), in any total order \(\prec\). For \([x]\prec[y]\), join the two points if
\[
T(ax/y)=0.
\]
The zero test is independent of representatives. Ihringer–Mattheus take \(a=\beta+\beta^q\) for a normal element \(\beta\); the obstruction needs only \(T(a)=0\). ([arxiv.org](https://arxiv.org/pdf/2608.21769))

**Theorem.** For all sufficiently large \(d\), uniformly in \(q,a,\prec\), put
\[
\ell=\lceil\log_q d\rceil,\qquad m=\left\lfloor\frac{d}{3\ell}\right\rfloor .
\]
Then
\[
\omega(G)\ \ge\ \binom{m}{\lfloor m/2\rfloor},
\qquad
\alpha(G)>q/2.
\tag{1}
\]
Consequently, for some absolute \(\eta>0\), every sufficiently large graph in this family satisfies
\[
H(G)\ \ge\ 2^{\eta\sqrt{\log N}},
\qquad N=\frac{q^d-1}{q-1}.
\tag{2}
\]

The idea is to find many field elements whose **ratios in both directions** pass the trace test. This makes their clique immune to reordering. Equal-degree divisors of one squarefree polynomial provide these elements: after putting their ratios over a common denominator, all the required trace tests follow from just \(D\) linear conditions, where \(D\) is the degree of that denominator.

### A lemma on quotients

Let \(L:E\to\mathbb F_q^b\) be a surjective \(\mathbb F_q\)-linear map, with \(b\ge1\). Let \(F\in\mathbb F_q[X]\) be monic and squarefree of degree \(D\ge1\), with \(bD\le d/3\). For all sufficiently large \(d\), there is a \(z\in E\) of degree \(d\) over \(\mathbb F_q\), with \(F(z)\ne0\), such that
\[
L\!\left(\frac{u(z)}{v(z)}\right)=L(1)
\tag{3}
\]
for **every** pair of monic divisors \(u,v\mid F\) of equal degree.

**Proof.** By the nondegenerate trace pairing, write the coordinates of \(L\) as \(T(a_i\,\cdot)\), where \(a_1,\ldots,a_b\) are linearly independent over \(\mathbb F_q\). Put \(Q=q^d\) and \(U=\{z\in E:F(z)\ne0\}\). We count \(z\in U\) satisfying
\[
T\!\left(\frac{a_i z^j}{F(z)}\right)=0
\qquad(1\le i\le b,\ 0\le j<D).
\tag{4}
\]
For a nontrivial additive character \(\psi\) of \(\mathbb F_q\), put \(\Psi=\psi\circ T\). By character orthogonality the count is
\[
q^{-bD}\!
\sum_{P_1,\ldots,P_b\in\mathbb F_q[X]_{<D}}
\ \sum_{z\in U}
\Psi\!\left(\frac{\sum_i a_iP_i(z)}{F(z)}\right).
\tag{5}
\]

The zero tuple contributes \(|U|/q^{bD}\). For any other tuple, \(A=\sum_i a_iP_i\) is nonzero by linear independence and has degree \(<D\). After cancellation, \(A/F\) has at least one pole, all its poles are simple, and it has no pole at infinity. The additive Weil bound for rational functions therefore bounds the complete sum over its regular finite arguments by \(2D\sqrt Q\). In particular there is no Artin–Schreier exception: a pole of \(g^2-g\) has even order. Removing the at most \(D\) additional points excluded from \(U\) costs at most \(D\). This is the pure-additive case of the Cochrane–Pinner bound. ([math.ksu.edu](https://www.math.ksu.edu/~cochrane/research/stepmix.pdf))

Thus (5) is
\[
q^{d-bD}+O(Dq^{d/2})
\]
with an absolute implied constant. At most \(\sum_{j\le\lfloor d/2\rfloor,\ j\ge1}q^j\le 2q^{d/2}\) elements lie in proper subfields over \(\mathbb F_q\). Since \(d-bD\ge2d/3\), some solution of (4) has degree \(d\), uniformly for \(q\ge2\).

For equal-degree monic divisors \(u,v\), the polynomial \(u(F/v)-F\) has degree \(<D\): its leading terms cancel. Applying (4) to its coefficients gives \(L(u(z)/v(z)-1)=0\). This proves (3). \(\square\)

### Proof of the theorem

Choose \(m\) distinct monic irreducibles of degree \(\ell\) over \(\mathbb F_q\). There are enough: since \(q^\ell\ge d\), the number of degree-\(\ell\) elements in \(\mathbb F_{q^\ell}\) is at least \(q^\ell-2q^{\ell/2}\ge d/2\) for large \(d\), and each irreducible accounts for \(\ell\) such elements. Let \(F\) be their product, so \(D=m\ell\le d/3\).

Apply the lemma with \(b=1\) and \(L(x)=T(ax)\). For each product \(u\) of exactly \(\lfloor m/2\rfloor\) of the chosen factors, take the vertex \([u(z)]\). These points are distinct: if \(u(z)=\lambda v(z)\) with \(\lambda\in\mathbb F_q^\times\), then \(u-\lambda v\), of degree \(<d\), vanishes at the degree-\(d\) element \(z\). Thus \(u=\lambda v\); monicity and unique factorization give the same product. By (3),
\[
T(au(z)/v(z))=T(a)=0
\]
for every ordered pair of products. This proves the clique bound in (1). It also gives a way to locate the clique: scan \(E\) for a degree-\(d\) element satisfying the \(D\) tests (4), rather than searching over vertex subsets.

For the independence bound, let \(B=(q^{d-1}-1)/(q-1)\), the number of projective points in the trace-zero hyperplane. For fixed \([x]\), exactly \(B\) projective points \([y]\) satisfy \(T(ax/y)=0\), since \([y]\mapsto[ax/y]\) is a bijection. The reverse test also has \(B\) solutions. Both lists include \([x]\). Hence the maximum degree is at most \(2(B-1)\), and greedily taking an independent set gives
\[
\alpha(G)\ge\frac{N}{2B-1}>\frac q2,
\]
using \(N=qB+1\).

Finally, \(\log\binom{m}{\lfloor m/2\rfloor}\ge m-\log(m+1)=\Omega(d/\ell)\). If \(h\ge\log d\), then \(\ell=1\), so (1) gives \(\log H(G)=\Omega(\max\{d,h\})=\Omega(\sqrt{dh})\). If \(h<\log d\), the clique alone gives
\[
\log H(G)=\Omega\!\left(\frac{dh}{\log d}\right)=\Omega(\sqrt{dh}),
\]
since \(\log d=O(\sqrt d)\). Bounded \(d\) and growing \(h\) are covered by \(\alpha(G)>q/2\). Now \(\log N\le dh\), proving (2). \(\square\)

**What this rules out.** Ihringer–Mattheus construct full trace graphs with no homogeneous \(k\)-set and with \(\log N\ge(1-o(1))(\log k)^2/\log\log k\). Theorem (2) puts an upper limit of \(O((\log k)^2)\) on \(\log N\) for that same construction. Thus even a sharp analysis of its clique and independence numbers, with an optimally chosen order, cannot reach Li’s bound, let alone an exponential witness. This does not rule out selecting a sparse subset of the projective points or choosing a different point–hyperplane assignment. ([arxiv.org](https://arxiv.org/pdf/2608.21769))

There is also a restriction on modifying the binary construction. On \(\mathbb F_{2^d}^{\times}\), suppose the color of \(xy\) is any fixed function of \(L(x/y)\) and \(L(y/x)\), for a binary linear map of rank \(b\) and a fixed vertex order. Put \(s=d/b\). When \(s\to\infty\), taking \(\ell=\lceil\log_2 s\rceil\) and \(m=\lfloor s/(3\ell)\rfloor\) in the same divisor argument gives a homogeneous set of size \(2^{\Omega(s/\log s)}\): both measurements equal \(L(1)\) throughout it. Consequently, obtaining \(H(G)=O(d)\) this way would require
\[
b=\Omega\!\left(\frac{d}{\log d\,\log\log d}\right).
\]
Adding a bounded number of trace tests therefore cannot fix the binary construction. The unrestricted constructive exponential lower bound remains open.