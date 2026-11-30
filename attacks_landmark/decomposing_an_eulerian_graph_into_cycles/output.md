```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Every simple Eulerian graph of girth at least 7 decomposes into fewer than 12n/25 cycles, and as the girth g grows the upper bound has sharp leading term n/g.",
  "would_publish": true,
  "caveats": "The general conjecture remains open; the coefficient 12/25 is not claimed to be optimal at girth 7.",
  "status_check": "partially_advanced",
  "status_sources": [
    "OpenAI, A linear cycle-and-edge decomposition of every graph, openai/math preprint 181, September 24, 2026, Theorem 1.1 and Corollary 1.2.",
    "Jaehoon Kim, A proof of the Erdős–Gallai cycle decomposition conjecture, arXiv:2610.07840v2, Theorem 1.1 and Section 7.",
    "Matija Bucić and Richard Montgomery, Towards the Erdős-Gallai Cycle Decomposition Conjecture, arXiv:2211.07689.",
    "Saieed Akbari, Jonny Aloni, Arash Beikmohammadi and Alexander Clow, Tight Bounds for Cycle-Edge Decompositions and Covers, arXiv:2509.01901v2, Proposition 2.1."
  ],
  "new_relative_to": "OpenAI and Kim give Cn cycles in general. The girth estimate in the proof of Akbari et al., Proposition 2.1, gives kn/g cycles for 2k-regular graphs. The bound here is below n/2 for every graph of girth at least 7, without a degree restriction, and is (1+o(1))n/g uniformly as g tends to infinity."
}
```

## Phase 1 — Status as of November 30, 2026

**The general linear bound has been proved; the sharp Hajós bound has not been settled in the literature I found.** The September 24 OpenAI manuscript proves the Erdős–Gallai cycle-and-edge theorem and explicitly deduces the \(Cn\) cycle-only bound for Eulerian graphs in Corollary 1.2. Jaehoon Kim gives an independent proof in arXiv:2610.07840v2, Theorem 1.1, and explicitly lists Hajós’ conjecture as open in Section 7. Kim also documents the use of ChatGPT and Claude. These proofs improve the previous general \(O(n\log^*n)\) bound, not the constant down to \(1/2\). ([github.com](https://github.com/openai/math/tree/main/preprints/A-linear-cycle-and-edge-decomposition-of-every-graph-September-24-2026))

I searched for recent Hajós *cycle* and *circuit* decomposition preprints, follow-ups citing the small-order and pathwidth papers, work citing Kim, and results specifically on high-girth Eulerian graphs. The closest girth-specific decomposition estimate I found was the \(kn/g\) count for \(2k\)-regular graphs in the proof of Akbari–Aloni–Beikmohammadi–Clow, Proposition 2.1. Sudakov–Verstraëte prove much stronger large-average-degree estimates for the length of a longest cycle; the issue here is to get useful explicit constants **throughout** a decomposition, including when the remaining average degree is small. I did not find the following degree-independent decomposition bound in those sources. ([arxiv.org](https://arxiv.org/abs/1705.08724))

## Phase 2 — A high-girth case and a short-cycle obstruction

Write \(\operatorname{cd}(G)\) for the minimum number of simple cycles partitioning \(E(G)\).

**Theorem.** Let \(G\) be a simple graph on \(n\ge1\) vertices with all degrees even.
1. If \(G\) has girth at least \(7\), then \(\operatorname{cd}(G)<12n/25\). In particular, \(G\) satisfies Hajós’ conjecture.
2. More generally, if \(G\) has girth at least \(g\), then, uniformly in \(n\) and the degrees,
   \[
   \operatorname{cd}(G)\le \frac{n}{g}\left(1+O\!\left(\frac{\log g}{g}\right)\right)
   \qquad(g\to\infty).
   \]
   The leading constant \(1\) is best possible.

The construction repeatedly takes a longest **fundamental cycle of a depth-first search forest**. It does not require finding a longest cycle of the graph.

### 1. A lower bound on the cycle found by depth-first search

Let \(H\) be a graph containing a cycle, with \(n\) vertices, \(m\) edges and girth at least \(g\ge7\). Put
\[
t=\frac mn,\qquad k=\left\lfloor\frac{g-1}{2}\right\rfloor,\qquad
A_g=\sum_{j=2}^{k}(g-2j)=\left\lfloor\frac{(g-3)^2}{4}\right\rfloor.
\]
Fix a depth-first search forest \(T\). Let \(L\) be the maximum length of a cycle consisting of one non-tree edge and the tree path between its endpoints. I claim that
\[
L\ \ge\ \max\left\{g,\ (g-2)t+\frac{A_g}{2}t(t-1)-(g-4)\right\}.
\tag{1}
\]

Every edge of \(H\) joins a vertex to an ancestor in \(T\). Let \(b_v\) count the neighbors of \(v\) that are strict ancestors of \(v\), so \(\sum_v b_v=m\). We count paths that start at a vertex \(x\), end at a strict ancestor \(y\) of \(x\), and have all internal vertices strictly below \(x\).

* Count each edge once, directed toward its ancestor, as a path of length \(1\).
* For each pair of ancestor-neighbors \(w,y\) of \(v\), with \(y\) above \(w\), count one path of each length \(j=2,\ldots,k\). Take \(x\) to be the ancestor \(j-2\) tree steps above \(w\), and use the path
  \[
  x\ \xrightarrow{\ T\ }\ w\;v\;y.
  \]
  This is well-defined: the tree segment from \(y\) to \(w\), together with \(wv,vy\), is a cycle, so the tree distance from \(w\) to \(y\) is at least \(g-2\). In particular \(x\) is strictly below \(y\). These paths are distinct since their length and last two edges determine their construction.

Fix the starting vertex \(x\). For a counted path of length \(\ell\) ending at \(y\), let \(d\) be the tree distance from \(x\) up to \(y\). The key observation is that the intervals
\[
\left[d-\left(\frac g2-\ell\right),\
      d+\left(\frac g2-\ell\right)\right]
\tag{2}
\]
have pairwise disjoint interiors.

Indeed, two distinct counted paths from \(x\) cannot have the same endpoint: their union would contain a cycle of length at most \(2k<g\). For two distinct endpoints \(y,y'\), the union of the two paths contains a simple \(y\)-\(y'\) path of length at most \(\ell+\ell'\) whose interior lies in the subtree rooted at \(x\). The tree segment between \(y\) and \(y'\) lies strictly above \(x\), and has length \(|d-d'|\). Together they give a cycle. Hence
\[
|d-d'|\ge g-\ell-\ell',
\]
which is exactly the disjointness assertion.

Also \(d+\ell\le L\). For a non-tree edge this follows from its fundamental cycle, and for a parent edge it just says \(2\le L\). For a path constructed from \(w,v,y\), writing \(h\) for tree depth gives
\[
d+\ell=h(w)-h(y)+2
       \le h(v)-h(y)+1\le L,
\]
where the last expression before \(L\) is the length of the fundamental cycle of \(vy\).

It follows that all intervals (2) lie in \([\,2-g/2,\ L-2+g/2\,]\). Their total length for each \(x\) is therefore at most \(L+g-4\). Summing over \(x\) gives
\[
n(L+g-4)\ \ge\ (g-2)m+A_g\sum_v\binom{b_v}{2}.
\]
Finally, \(\sum_v b_v^2\ge nt^2\), so \(\sum_v\binom{b_v}{2}\ge nt(t-1)/2\). This proves (1).

### 2. Counting the cycles removed

Keep all \(n\) vertices, including isolates, throughout the algorithm. Let \(F_g(t)\) be the right-hand side of (1). It is positive and nondecreasing for \(t\ge0\): it equals \(g\) on \([0,1]\), and the quadratic term is increasing thereafter.

Whenever edges remain, evenness guarantees a cycle. Run depth-first search and remove a longest fundamental cycle, of length \(L\). Evenness and the girth lower bound are preserved. If the edge density drops from \(t\) to \(t'=t-L/n\), then
\[
n\int_{t'}^t\frac{ds}{F_g(s)}
\ \ge\ \frac{L}{F_g(t)}\ \ge\ 1.
\]
The density intervals for successive removals are disjoint. Thus the number of cycles used is at most
\[
n\int_0^{|E(G)|/n}\frac{ds}{F_g(s)}.
\tag{3}
\]

For \(g=7\), we have \(A_7=4\), so \(F_7(s)=\max\{7,2s^2+3s-3\}\). The switch occurs at \(s=(\sqrt{89}-3)/4\). Substituting \(u=\sqrt{89}/(4s+3)\) in the tail gives
\[
\int_0^\infty\frac{ds}{F_7(s)}
=\frac{\sqrt{89}-3}{28}
+\frac{2}{\sqrt{89}}\int_0^1\frac{du}{1-(33/89)u^2}
<\frac{12}{25}.
\]
For an explicit check of the strict inequality, put \(r=33/89<3/8\). The last integral is at most
\[
1+\frac r3+\frac{r^2}{5(1-r)}<1.17.
\]
Since \(9.4<\sqrt{89}<9.44\), the two terms are respectively less than \(0.23\) and \(0.25\). By (3), the cycle count is strictly below \(n/2\), hence at most \(\lfloor(n-1)/2\rfloor\).

For growing \(g\), use \(F_g(s)\ge g\) everywhere and \(F_g(s)\ge A_gs(s-1)/2\) for \(s>1\). Splitting the integral at \(1+1/g\) gives
\[
\frac{\operatorname{cd}(G)}n
\le \frac{1+1/g}{g}+\frac{2}{A_g}\log(g+1)
=\frac1g+O\!\left(\frac{\log g}{g^2}\right).
\]
For sharpness, take \(q\) cycles of length \(g\) sharing one vertex and otherwise disjoint. The graph has \(1+q(g-1)\) vertices and requires exactly \(q\) cycles, since a simple cycle cannot pass between two of the constituent cycles. This proves the claimed leading constant.

### 3. What this forces in a counterexample

**In any counterexample, every inclusion-maximal family of edge-disjoint cycles of length at most six has more than \(n/50\) members.** Indeed, deleting such a family \(\mathcal S\) leaves an even graph of girth at least seven, or an edgeless graph. Consequently
\[
\operatorname{cd}(G)<|\mathcal S|+\frac{12n}{25}.
\]
A counterexample has \(\operatorname{cd}(G)\ge n/2\), giving the assertion.

Thus the gap is not merely the possibility of a single short cycle: failure of the conjecture requires a **linear-sized packing of short cycles**. The argument does not settle graphs with such a packing.