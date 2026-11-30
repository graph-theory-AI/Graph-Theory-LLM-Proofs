```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Every noncomplete double-critical graph must contain two vertex-disjoint independent triples and must satisfy χ(G) − χ_f(G) ≥ 13/10.",
  "would_publish": false,
  "caveats": "These are necessary conditions, not a general resolution; novelty is relative to the literature located.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Zi-Xia Song, The Erdős-Lovász Tihany Conjecture holds for all even-hole-free graphs, arXiv:2607.20376, Theorems 1.4–1.5",
    "József Balogh, Alexandr V. Kostochka, Noah Prince and Michael Stiebitz, The Erdős-Lovász Tihany conjecture for quasi-line graphs, DOI:10.1016/j.disc.2008.11.016",
    "Ken-ichi Kawarabayashi, Anders Sune Pedersen and Bjarne Toft, Double-critical graphs and complete minors, arXiv:0810.3133",
    "Martin Rolek and Zi-Xia Song, Double-critical graph conjecture for claw-free graphs, arXiv:1610.00636",
    "Martin Rolek and Zi-Xia Song, Clique Minors in Double-critical Graphs, arXiv:1603.06964",
    "Akbar Davoodi, Local Clique Covers and Chromatic Number, arXiv:2609.07988"
  ],
  "new_relative_to": "For the double-critical case, the packing theorem extends the Balogh–Kostochka–Prince–Stiebitz result from triangle-free complements to complements with no two vertex-disjoint triangles. It does not require an even-hole restriction or an edge whose deletion destroys all independent triples."
}
```

## Phase 1 — Status

**As of November 30, 2026, I found a post-review advance, but no general proof or counterexample.** On July 22, 2026, Zi-Xia Song posted *The Erdős-Lovász Tihany Conjecture holds for all even-hole-free graphs*. Theorem 1.5 proves the full Tihany partition statement for that class. Taking the requested chromatic numbers to be \(2\) and \(k-1\) gives an edge whose deletion leaves a \((k-1)\)-chromatic or higher subgraph whenever \(\omega(G)<\chi(G)=k\). Thus a noncomplete double-critical graph must contain an induced even cycle. Theorem 1.4 gives a more general sufficient condition involving bisimplicial vertices. ([arxiv.org](https://arxiv.org/html/2607.20376v1))

I searched under both “double-critical graph” and “Erdős–Lovász Tihany,” including recent arXiv results, papers citing Kawarabayashi–Pedersen–Toft or Rolek–Song, and AI-produced work. Davoodi’s September 7, 2026 preprint uses double-critical graphs in proving a **local clique-cover inequality**, not the double-critical conjecture. I found neither “double-critical” nor “Tihany” in the OpenAI mathematics manuscript index; the Erdős Problem a Day report for problem 628 gives finite computations, not a general resolution. The unrestricted classification I found still stops at \(k=5\); the claw-free classification through \(8\) and the clique-minor result through \(9\) are distinct partial results. ([arxiv.org](https://arxiv.org/abs/2609.07988))

## Phase 2 — Two independent triples in a counterexample

Call an independent set of three vertices a **triple**. The closest prior result for this attack is that graphs with independence number two satisfy the Tihany conjecture. For the double-critical case, one can allow triples: what matters is whether two of them can be packed disjointly. ([experts.illinois.edu](https://experts.illinois.edu/en/publications/the-erdodouble-acutes-lov%C3%A1sz-tihany-conjecture-for-quasi-line-gra/))

**Theorem.** Suppose \(G\) is a finite, noncomplete, double-critical graph with \(\chi(G)=k\). Then:

1. \(G\) has two vertex-disjoint independent triples. More precisely, if \(x,y\) are nonconsecutive vertices of an induced cycle of length at least four in \(\overline G\), then **every** \((k-2)\)-coloring of \(G-\{x,y\}\) has at least two color classes of size at least three. Such a cycle exists.
2. For every maximal independent set \(S\) of \(G\), there is an independent triple \(T\) with \(|T\cap S|\le 1\).
3. The fractional chromatic number satisfies
   \[
   \chi_f(G)\le k-\frac{13}{10}.
   \]
   If \(\alpha(G)\ne4\), then \(\chi_f(G)\le k-\frac43\).

In particular, the conjecture holds if \(\overline G\) has no two vertex-disjoint triangles, or if \(\chi(G)-\chi_f(G)<13/10\).

### Two facts about critical colorings

Double-criticality implies vertex-criticality: to color \(G-v\), delete \(v\) and a neighbor, then give the neighbor one fresh color. A useful consequence is that **if \(S\) is maximal independent, then \(H=G-S\) is itself vertex-critical of chromatic number \(k-1\)**. Indeed, \(\chi(H)=k-1\) because \(S\) costs at most one color and \(H\) is a proper induced subgraph. For each \(z\in H\), maximality gives a neighbor \(s\in S\); now \(H-z\subseteq G-\{s,z\}\), so \(\chi(H-z)\le k-2\).

We also need the following counting observation. Let \(J\) be vertex-critical, and suppose deleting the endpoints \(u,v\) of an edge lowers \(\chi(J)\) by two. If \(u,v\) lie in the same component \(B\) of \(\overline J\), every optimal coloring of \(J-\{u,v\}\) has a class of size at least three in \(B\).

To see this, the subgraphs induced by different components of \(\overline J\) are completely joined, so their chromatic numbers add and their palettes are disjoint. Thus \(J[B]\) is vertex-critical, and, writing \(r=\chi(J[B])\), exactly \(r-2\) colors are used on \(B-\{u,v\}\). Gallai’s order bound for a vertex-critical graph with connected complement gives \(|B|\ge2r-1\). There are therefore at least \(2r-3\) vertices to color, one more than \(r-2\) classes of size two can hold. ([pagesperso.g-scop.grenoble-inp.fr](https://pagesperso.g-scop.grenoble-inp.fr/~stehlikm/papers/Ste03.pdf))

### Proof of the packing assertion

Write \(F=\overline G\). First, \(F\) has an induced cycle of length at least four. Indeed, for adjacent \(a,b\) in \(F\) we cannot have \(N_F[a]\subseteq N_F[b]\): this would give \(N_G(b)\subseteq N_G(a)\), allowing \(b\) to take the color of \(a\) in a coloring of \(G-b\), contrary to vertex-criticality. In a component of \(F\) containing an edge, take a longest induced path \(v_0,\ldots,v_m\). There is a neighbor \(z\) of \(v_0\) outside \(N_F[v_1]\). It is outside the path and must see some \(v_i\) with \(i\ge2\), or the path extends. The least such \(i\) gives the required induced cycle \(zv_0\cdots v_i z\).

Now choose nonconsecutive \(x,y\) on any such cycle. They are adjacent in \(G\). In a given \((k-2)\)-coloring of \(G-\{x,y\}\), the counting observation gives a color class \(C\) of size at least three. Both \(x\) and \(y\) have a neighbor in \(C\): otherwise one endpoint could take the color of \(C\) and the other a fresh color. Enlarge \(C\) to a maximal independent set \(S\) of \(G\); neither endpoint enters \(S\).

The key point is that **\(S\) cannot separate \(x\) from \(y\) in \(F\)**. It is a clique in \(F\), whereas the interiors of the two \(x\)-to-\(y\) arcs of the induced cycle are nonempty and anticomplete to one another. At least one arc survives.

By the first fact, \(H=G-S\) is vertex-critical and \(\chi(H)=k-1\). The inherited coloring of \(H-\{x,y\}\) uses at most \(k-3\) colors because the entire class \(C\) was removed. It uses exactly \(k-3\), since deleting two vertices lowers chromatic number by at most two. Now \(x,y\) are still in the same component of \(\overline H=F-S\). Applying the counting observation **a second time** gives a class of size at least three disjoint from \(S\), hence different from \(C\). This proves assertion 1.

This case is not just the supplied single-edge deletion test. For example, if the complement consists of a \(K_5\) linked by a bridge to a triangle-free graph, it has no two disjoint triangles, yet deleting **any** two vertices leaves a triangle of the \(K_5\).

### Proof of the maximal-independent-set assertion

Suppose, to the contrary, that every triple meets a maximal independent set \(S\) at least twice. Then \(H=G-S\) has independence number at most two. It is vertex-critical of chromatic number \(k-1\), and it is not complete: a noncomplete double-critical \(k\)-chromatic graph contains no \(K_{k-1}\), by Kawarabayashi–Pedersen–Toft, Proposition 3.1. ([combinatorics.org](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v17i1r87/pdf/))

Choose a nonsingleton component \(B\) of \(\overline H\), and put \(r=\chi(H[B])\). Again \(H[B]\) is vertex-critical. Gallai gives \(|B|\ge2r-1\); conversely, deleting any vertex of \(B\) leaves \(r-1\) color classes of size at most two. Thus \(|B|=2r-1\).

There is an edge \(xy\) of \(H[B]\), since a nonsingleton edgeless graph is not vertex-critical. The \(2r-3\) vertices of \(B-\{x,y\}\) require exactly \(r-1\) colors: the lower bound follows from independence number two, and the upper bound from vertex-criticality. Consequently \(\chi(H-\{x,y\})=k-2\).

Take a \((k-2)\)-coloring of \(G-\{x,y\}\). Its restriction to \(H-\{x,y\}\) uses the entire palette. In \(B-\{x,y\}\) all classes are pairs except for one singleton \(\{v\}\). No vertex of \(S\) can take the color of a pair there, since it would form a triple meeting \(S\) only once. Thus all vertices of \(S\) using the \(B\)-palette have the color of \(v\).

We can now restore **all** of \(B\) at a cost of only one additional color. Recolor \(H[B]\) with \(r\) colors with \(v\) singleton, possible by vertex-criticality, and put those same vertices of \(S\) back with \(v\). Keep all other palettes unchanged. This colors \(G\) with \(k-1\) colors, a contradiction proving assertion 2.

### The fractional chromatic gap

Use the dual description of \(\chi_f\): maximize \(w(V(G))\) over nonnegative vertex weights such that \(w(I)\le1\) for every independent set \(I\). Fix any such weighting, and put
\[
\lambda=\min_{uv\in E(G)}(w(u)+w(v)),\qquad \mu=\min_v w(v).
\]
Coloring the remainder after deleting an edge attaining \(\lambda\) gives
\[
w(V(G))\le k-2+\lambda.
\]
Also \(\mu\ge\lambda-\tfrac12\): every vertex has two nonadjacent neighbors, one of weight at most \(1/2\). Indeed, a vertex with clique neighborhood in a vertex-critical \(k\)-chromatic graph has degree at least \(k-1\) and hence belongs to a \(K_k\), impossible here. ([sites.math.washington.edu](https://sites.math.washington.edu/~thomas/teaching/m514_web/Lovasz_semidef.pdf))

Let \(S\) be a maximum independent set, of size \(a\). Any independent set \(U\) disjoint from \(S\) can be matched into \(S\): a Hall-deficient subset \(U'\) would replace its fewer neighbors in \(S\) to make a larger independent set.

If \(a=3\), assertion 1 lets us choose \(S\) and a disjoint triple \(T\). If \(a\ge4\), choose \(T\) by assertion 2. Whenever \(T\cap S=\varnothing\), its three matching edges into \(S\) have total endpoint weight at most \(w(T)+w(S)\le2\), giving \(\lambda\le2/3\).

It remains that \(a\ge4\) and \(T=\{s,p,q\}\) with \(T\cap S=\{s\}\). Match \(p,q\) to distinct \(u,v\in S-\{s\}\). Then
\[
\begin{aligned}
2\lambda
&\le w(p)+w(q)+w(u)+w(v)\\
&\le (1-w(s))+\bigl(1-w(s)-(a-3)\mu\bigr)\\
&\le 2-(a-1)\mu.
\end{aligned}
\]
Substituting \(\mu\ge\lambda-\tfrac12\) yields
\[
\lambda\le \frac12+\frac1{a+1}.
\]
This is at most \(7/10\) for \(a=4\) and at most \(2/3\) for \(a\ge5\). Maximizing \(w(V(G))\) proves assertion 3.

The remaining gap is structural: deleting a maximal independent set preserves **vertex-criticality**, but the argument does not show that it preserves **double-criticality**. The second counting step works because the chosen edge remains double-critical after that deletion; it does not give an induction that rules out all counterexamples.