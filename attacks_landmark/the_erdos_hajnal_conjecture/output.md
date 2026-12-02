```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The general conjecture remains open; for the forbidden induced matching H = rK₂, I obtain a homogeneous set of size at least c_r [n(log n)^(2r−2)]^(1/(2r−1)).",
  "would_publish": false,
  "caveats": "This improves a quantitative bound for a known family, not the power of n or the universal lower bound. I did not find the stated refinement in the literature checked, but do not claim priority.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Maria Chudnovsky, Alex Scott, Paul Seymour, Sophie Spirkl, Erdős–Hajnal for graphs with no 5-hole, arXiv:2102.04994",
    "Matija Bucić, Tung Nguyen, Alex Scott, Paul Seymour, Induced subgraph density. I. A loglog step towards Erdős–Hajnal, arXiv:2301.10147",
    "Shenwei Huang, Yiao Ju, Yidong Zhou, Erdős-Hajnal conjecture beyond five-vertex graphs, arXiv:2606.06258v3",
    "Shuang Sun, Yan Wang, Jiasheng Zeng, A Single-Exponential Erdős–Hajnal Bound for Graphs of Bounded VC-Dimension, arXiv:2607.09049",
    "Viet-Hoang Tran, Tan M. Nguyen, The Erdős-Hajnal Property for the six-vertex Graph with Edge Set {ab,bc,cd,de,af,bf,df}, arXiv:2608.28551",
    "Tung H. Nguyen, Erdős-Hajnal for excluding paths, arXiv:2610.24887v2",
    "Shenwei Huang, Yidong Zhou, Yuwen Zhou, The Erdős–Hajnal property for paths, arXiv:2611.01963",
    "Alexander Engström, Chromatic numbers from edge ideals: Graph classes with vanishing syzygies are polynomially χ-bounded, arXiv:2512.21800v3"
  ],
  "new_relative_to": "For fixed r, Engström's Corollary 8 gives n/α(G) = O_r(ω(G)^(2r−2)) for induced-rK₂-free graphs. I obtain O_r((ω(G)/log(eω(G)))^(2r−2)), also for the fractional chromatic number. This does not improve the ordinary coloring theorem."
}
```

## Phase 1 — Status on November 30, 2026

**I found no proof or disproof for arbitrary \(H\). The major advance since May 8 is that every path has the Erdős–Hajnal property.** This is Theorem 1.2 of Tung H. Nguyen’s October preprint and Theorem 1.1 of the November 1 preprint by Huang, Zhou, and Zhou. Nguyen’s Theorem 1.3 goes further: it covers the subdivided claws with arm lengths \(1,2,t\), and the graphs obtained by joining the first vertices of the short and length-two arms. The \(C_5\) question singled out in the catalog had already been answered affirmatively by Chudnovsky, Scott, Seymour, and Spirkl, Theorem 1.4. For arbitrary \(H\), the strongest bound I located is still \(2^{c_H\sqrt{\log n\,\log\log n}}\). ([arxiv.org](https://arxiv.org/html/2610.24887v2))

Other post-review advances include Huang, Ju, and Zhou’s E-graph and Bird cases, Theorems 1.10–1.11 of their revised preprint; Tran and Nguyen’s further six-vertex case, Theorem 1.1; and Sun, Wang, and Zeng’s exponent \((Cd)^{-d}\) for host graphs of VC-dimension at most \(d\). The last result has an additional hypothesis on the host and is not a universal EH bound. ([arxiv.org](https://arxiv.org/html/2606.06258v3))

I checked the AI-produced work as well. Nguyen specifies the mathematical contributions of ChatGPT-6 Astra; Huang, Zhou, and Zhou describe developing their proof with Claude and ChatGPT; and the Google DeepMind repository reports a separate Cogentic/Gemini proof for paths and other families. I also checked the `openai/math` overview and found no entry claiming the general conjecture. These are reports from the primary sources, not a claim that I independently checked their Lean developments. ([arxiv.org](https://arxiv.org/html/2610.24887v2))

## Phase 2 — A quantitative bound for adjoining a disjoint edge

Write \(rK_2\) for the disjoint union of \(r\) edges, and put \(g(x)=x/\log(ex)\) for \(x\ge1\), with natural logarithms. My partial result is the asymmetric bound
\[
\boxed{\quad |G|\le C^{r-1}\alpha(G)\,g(\omega(G))^{2r-2}
       \qquad\text{if \(G\) has no induced \(rK_2\)}.\quad} \tag{1}
\]
Here \(C\) is absolute. In particular, for \(r=2\), every induced-\(2K_2\)-free graph, and by complementation every induced-\(C_4\)-free graph, has a homogeneous set of size \(\Omega(n^{1/3}(\log n)^{2/3})\).

The comparison is with the **homogeneous-set consequence** of the coloring bounds, not with the coloring bounds themselves. Engström’s Corollary 8 gives \(\chi(G)\le\binom{\omega(G)+2r-3}{2r-2}\), which yields (1) without the logarithmic saving. For \(C_4\), Gyárfás explicitly recorded the classical order-\(n^{1/3}\) guarantee. ([arxiv.org](https://arxiv.org/html/2512.21800v3))

### The nonedge codegree lemma

**Lemma.** Suppose \(X\) is a nonempty graph, \(\omega(X)\le B\), and every two **nonadjacent** vertices have at most \(B\) common neighbors. Then
\[
|X|\le C B\,g(\alpha(X))^2. \tag{2}
\]

The distinction between all pairs and nonadjacent pairs matters. Bounding the codegree of *every* pair amounts to forbidding an ordinary complete bipartite subgraph; the corresponding logarithmic Ramsey bound is known. For nonedges alone, the elementary maximum-stable-set cover gives \(|X|\le \omega(X)\alpha(X)+B\binom{\alpha(X)}2\). We need to recover the logarithmic saving without imposing any codegree bound on edges. ([homepages.math.uic.edu](https://homepages.math.uic.edu/~mubayi/papers/finite-field-ams.pdf))

**Proof.** First I claim that every \(m\)-vertex induced subgraph \(J\) of \(X\) satisfies
\[
e(J)\le 5\sqrt B\,m^{3/2}. \tag{3}
\]
Take any \(U\subseteq V(J)\) of size \(s\ge8B\). The vertices with at least \(3s/4\) neighbors in \(U\) form a clique: any two of them have at least \(s/2>B\) common neighbors. There are therefore at most \(B\) such vertices in \(U\). Each of the others misses at least \(s/4-1\ge s/8\) other vertices of \(U\). Thus \(U\) contains at least \(s^2/32\) unordered nonedges.

Apply this to \(U=N_J(v)\) for each vertex of degree \(d_v\ge8B\). Each nonedge is counted in at most \(B\) neighborhoods, so
\[
\sum_{v:d_v\ge8B}d_v^2\le 32 B\binom m2 .
\]
If \(m\ge B\), the smaller degrees contribute at most \(64B^2m\le64Bm^2\). If \(m<B\), trivially \(\sum_v d_v^2\le m^3\le Bm^2\). In either case \(\sum_v d_v^2\le80Bm^2\), and Cauchy–Schwarz proves (3).

Now use the local-sparsity estimate of Lenz and Mubayi, Corollary 8: if the average degree is at most \(d\) and every subset of at most \(2d\) vertices in a vertex neighborhood spans at most \(d^2/f\) edges, then \(\alpha(X)\ge c(|X|/d)\log f\) in the range \(2\le f\le d^2\). The reason to prove (3) **hereditarily** was to apply it both to the graph and to these neighborhood subsets. ([homepages.math.uic.edu](https://homepages.math.uic.edu/~mubayi/papers/finite-field-ams.pdf))

Set \(n=|X|\) and \(d=\lceil10\sqrt{Bn}\rceil\). By (3) the average degree is at most \(d\), and the required local edge bound holds with
\[
\frac{d^2}{f}=5\sqrt B\,(2d)^{3/2}.
\]
Thus \(f\asymp(n/B)^{1/4}\). Whenever \(n/B\) exceeds a sufficiently large absolute constant, we obtain
\[
\alpha(X)\ge c'\sqrt{n/B}\,\log(e n/B).
\]
To invert this, write \(a=\alpha(X)\) and \(q=n/B\). If \(q>a\), then \(\log(eq)\ge\log(ea)\); if \(q\le a\), use \(a=O(g(a)^2)\). Bounded \(q\) is absorbed by increasing \(C\). This proves (2). \(\square\)

### Transfer to forbidden induced subgraphs

For positive integers \(a,w\), let \(M_F(a,w)\) be the largest order of an induced-\(F\)-free graph with independence number at most \(a\) and clique number at most \(w\). Then, for every nonempty \(F\),
\[
\boxed{\quad M_{F\sqcup K_2}(a,w)
   \le C\,\max\{a,M_F(a,w)\}\,g(w)^2.\quad} \tag{4}
\]

Indeed, let \(G\) avoid \(F\sqcup K_2\). For every edge \(xy\), the vertices adjacent to neither endpoint induce an \(F\)-free graph: an induced \(F\) there would combine with \(xy\) to give the forbidden graph. In \(X=\overline G\), this says exactly that each nonedge has codegree at most \(M_F(a,w)\). Also \(\omega(X)\le a\) and \(\alpha(X)\le w\). Equation (2) proves (4), since \(g\) is nondecreasing.

This transfer can take the new all-path theorem as input. If \(\delta_s\) is an EH exponent for \(P_s\), \(s\ge2\), then
\[
M_{P_s\sqcup K_2}(t,t)\le C\,t^{1/\delta_s}g(t)^2.
\]
The qualitative case is not new: \(P_s\sqcup K_2\) is itself induced in \(P_{s+3}\). What (4) supplies is a quantitative comparison with the bound for the **shorter** path. ([arxiv.org](https://arxiv.org/html/2610.24887v2))

For the matching family, \(M_{K_2}(a,w)=a\), and \(M_{jK_2}(a,w)\ge a\) by the edgeless graph. Iterating (4) proves (1). Writing \(h=\max(\alpha(G),\omega(G))\), it follows that
\[
n\le C^{r-1}\frac{h^{2r-1}}{\log(eh)^{2r-2}},
\qquad
h\ge c_r\bigl[n\log(en)^{2r-2}\bigr]^{1/(2r-1)}.
\]
For the second inequality, first drop the logarithmic denominator to get \(\log(eh)=\Omega_r(\log(en))\), then substitute back.

There is also a weighted consequence: \(\chi_f(G)\le C^{r-1}g(\omega(G))^{2r-2}\). To see it, replace each vertex by as many independent copies as its nonnegative integer weight. An induced matching projects injectively to an induced matching, since two copies of the same vertex cannot be endpoints of different edges of an induced matching. The clique number does not increase, and the new independence number is the maximum weight of a stable set of \(G\). Hence (1) gives a stable set carrying at least the reciprocal of the claimed bound times the total weight. Scaling and fractional-coloring duality give the assertion.

**Limit of the argument.** The numerical loss in (2) cannot in general be reduced even to \(o(Ba^2/\log^2 a)\) when \(B\asymp a\): Lenz–Mubayi’s Proposition 3 gives ordinary \(K_{2,t}\)-free graphs of order \(\Omega(t^3/\log^2t)\) with independence number below \(t\). These have all codegrees below \(t\) and clique number at most \(t+1\). This is a barrier for the **lemma**, not a sharpness example for (1). To go further one must use the structure inside the common neighborhoods, not just their cardinalities; and for a general forbidden \(H\) there need not be a disjoint edge to which (4) applies. ([homepages.math.uic.edu](https://homepages.math.uic.edu/~mubayi/papers/finite-field-ams.pdf))