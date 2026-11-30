```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The general conjecture remains open, but I obtain the exact path number for every odd semi-clique and for every graph with at least floor(n/2) universal vertices.",
  "would_publish": true,
  "caveats": "These are special cases, not a general proof. The odd semi-clique result is a short application of a published rainbow Hamilton decomposition theorem; I do not claim a new proof of that theorem.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Junhao Zhang, Qinghai Liu, Yanmei Hong, Gallai's path decomposition conjecture for K_5-minor-free graphs, arXiv:2611.21673",
    "Jifu Lin, Heng Yang, Optimal path decompositions of sparse random graphs, arXiv:2610.37173",
    "Idris Ali Shaik, Gallai's conjecture with two exceptional even vertices, DOI:10.5281/zenodo.23141299",
    "Tong Zhang, Yang Zhang, Chuixiang Zhou, Gallai's Conjecture for Cartesian Product of Graphs, DOI:10.4208/aam.OA-2025-0033",
    "Yanan Chu, Genghua Fan, Chuixiang Zhou, Gallai's conjecture and the path number of odd semi-cliques, DOI:10.1016/j.disc.2025.114725",
    "Ramin Javadi, Meysam Miralaei, A conjecture on rainbow Hamiltonian cycle decomposition, arXiv:2403.17290, DOI:10.1016/j.disc.2025.114676"
  ],
  "new_relative_to": "Chu–Fan–Zhou give (4n+6)/7 as an upper bound for odd semi-cliques; the exact value obtained here is (n+1)/2, with a prescribed residual path. For graphs with at least floor(n/2) universal vertices, the second result replaces the n/2+o(n) dense-graph bound of Girão–Granet–Kühn–Osthus with an exact finite formula."
}
```

## Phase 1 — Status as of November 30, 2026

I found no proof or disproof for arbitrary connected graphs. The most recent direct preprint I found is **Zhang–Liu–Hong, November 14, 2026**. Their Theorem 1.1 proves the stronger \(\lfloor n/2\rfloor\) bound for connected \(K_5\)-minor-free graphs except \(K_3\) and \(K_5-e\); both exceptions satisfy Gallai’s ceiling bound. This extends the planar result in the supplied review. The authors also record that the degeneracy frontier in that review was already out of date: their 2024 paper covered **3-degenerate** graphs. ([arxiv.org](https://arxiv.org/abs/2611.21673))

Other post-review advances include **Lin–Yang**, Theorem 1.1, obtaining exactly half the number of odd-degree vertices as the path number of \(G(n,p)\) with high probability when \(p=o(1)\) and \(np/\log n\to\infty\); and **Zhang–Zhang–Zhou**, obtaining the bound for Cartesian products with a nontrivial connected triangle-free subcubic factor. ([arxiv.org](https://arxiv.org/abs/2610.37173))

I also checked AI-assisted work. **Shaik’s October preprint**, with an accompanying Lean development and disclosed Codex assistance, gives the ceiling bound when at most two vertices have degree greater than three **in the subgraph induced by the even-degree vertices**. The OpenAI mathematics repository’s Erdős–Gallai result, by contrast, concerns partitions into cycles and single edges, not Gallai’s path bound. ([github.com](https://github.com/shaikidris/gallai-two-exception))

## Phase 2 — Two exact path-number results

Write \(p(G)\) for the minimum number of nonempty simple paths whose edge sets partition \(E(G)\). The relevant comparison for the first result is Chu–Fan–Zhou’s upper bound of \((4n+6)/7\) for odd semi-cliques. For the second, Girão–Granet–Kühn–Osthus give \(n/2+o(n)\) for graphs of linear minimum degree. I did not find the exact path-number formulas below stated in these works. ([ir.specialsci.cn](https://ir.specialsci.cn/szkj/scholar/result?scholar=c81c02b3c9222aeb:Yanan+CHU))

### 1. Every odd semi-clique attains Gallai’s bound

**Theorem 1.** Let \(G=K_{2k+1}-F\), where \(k\ge1\) and \(F\) is a set of \(m\le k\) edges. Then
\[
p(G)=
\begin{cases}
k+1,&m<k,\\
k,&m=k.
\end{cases}
\]
Moreover, if \(m<k\), **any prescribed path \(R\) of length \(k-m\) in \(G\)** can be the one remaining path in a decomposition consisting of \(k\) Hamilton paths and \(R\).

**Proof.** The input is Javadi–Miralaei’s proof of Wu’s conjecture: given **any** \(k\) marked edges of \(K_{2k+1}\), there is a Hamilton cycle decomposition in which they lie in distinct cycles. The choice of the decomposition *after* marking the edges is essential. ([arxiv.org](https://arxiv.org/abs/2403.17290))

If \(m=k\), mark \(F\). Deleting the unique marked edge of each cycle gives \(k\) Hamilton paths partitioning \(E(G)\).

If \(m<k\), mark
\[
F\ \cup\ E(R).
\]
These are exactly \(k\) distinct edges. Again, deleting one marked edge from each Hamilton cycle gives \(k\) Hamilton paths. This time their union is precisely \(G-E(R)\), so putting \(R\) back gives the claimed decomposition. Such an \(R\) always exists: excluding one endpoint of each missing edge leaves a clique of order at least \(2k+1-m\).

Finally, \(G\) has \(2k^2+k-m\) edges, and a path has at most \(2k\) edges. This forces at least \(k+1\) paths when \(m<k\), and at least \(k\) when \(m=k\). \(\square\)

There is also endpoint control: when \(m<k\), the number of paths ending at a vertex \(v\) in this construction is exactly
\[
d_F(v)+2\mathbf 1_{\{v\in V(R)\}}.
\]
Indeed, each marked edge supplies its two ends to its resulting Hamilton path; one then counts the ends of \(R\) itself. In particular, the construction does not merely establish the numerical upper bound.

The case \(m=k\) is the published rainbow theorem in path language. The deduction for **all odd semi-cliques** is to use the unmarked graph edges of one prescribed path to make up the shortfall \(k-m\). It also corrects the tightness explanation in the problem statement: the obstruction for \(K_{2k+1}\) is the number of edges that \(k\) **paths** can hold, not the number that \(k\) cycles can hold. ([openproblemgarden.org](https://www.openproblemgarden.org/op/decomposing_a_connected_graph_into_paths))

### 2. Exact answer when at least half the vertices, rounded down, are universal

**Theorem 2.** Let \(G\) have \(n\ge2\) vertices, at least \(\lfloor n/2\rfloor\) of them adjacent to every other vertex. Then
\[
\boxed{\displaystyle
p(G)=\max\left\{
\left\lceil\frac{n-1}{2}\right\rceil,\;
\left\lceil\frac{|E(G)|}{n-1}\right\rceil
\right\}.}
\]
There is no restriction on the graph induced by the remaining vertices. In particular, the number of missing edges can be quadratic in \(n\).

Both lower bounds are necessary: a path uses at most two edges at a universal vertex and at most \(n-1\) edges altogether. For the upper bound we use the following consequence of Hilton’s Hamilton decomposition theorem. ([arxiv.org](https://arxiv.org/pdf/2403.17290))

**Embedding lemma.** Suppose \(S\) is a set of \(k+1\) vertices of \(K_{2k+1}\), and \(Q_1,\ldots,Q_k\) are nonempty edge-disjoint paths on \(S\). There is a Hamilton cycle decomposition \(C_1,\ldots,C_k\) of \(K_{2k+1}\) with \(Q_i\subset C_i\) for every \(i\).

**Proof.** Give \(Q_i\) color \(i\), and greedily color the remaining edges of \(K_S\), keeping every color class a linear forest. For an uncolored edge \(uv\), there are at most \(2(k-1)\) colored edge incidences at \(u,v\) combined. Some color therefore has at most one such incidence. Adding \(uv\) in that color neither creates a cycle nor raises a degree above two.

Every completed color class is a spanning linear forest on \(k+1\) vertices with at least one edge, hence at most \(k\) components, counting isolated vertices. Hilton’s criterion for extending a coloring of \(K_s\) to Hamilton cycles of \(K_{2k+1}\) allows at most \(2k+1-s\) components per color. Here \(s=k+1\), so the criterion applies exactly. \(\square\) ([arxiv.org](https://arxiv.org/pdf/2403.17290))

**Odd order.** Let \(n=2k+1\). All missing edges \(F\) lie within a set \(S\) of size \(k+1\). If \(|F|<k\), Theorem 1 gives the formula. Suppose \(|F|\ge k\). By Lovász’s \(s-1\) path bound for a graph on \(s\) vertices, \(F\) decomposes into at most \(k\) paths. Split paths until there are exactly \(k\) nonempty ones; this is possible since \(|F|\ge k\). Apply the embedding lemma to those paths. In each Hamilton cycle the missing edges now form **one contiguous subpath**. Removing it leaves one simple path, so \(p(G)\le k\). ([researchgate.net](https://www.researchgate.net/profile/Laszlo-Lovasz/publication/268652766_On_covering_of_graphs/links/5e1465b7299bf10bc3967731/On-covering-of-graphs.pdf))

**Even order.** Let \(n=2k\), and choose a set \(S\) of size \(k\) containing both endpoints of every missing edge. We first orient a path decomposition of \(F\) so that **no two paths start at the same vertex**. To see that this is possible, take a decomposition in which each vertex is an endpoint at most twice, using Bucić–Montgomery, Corollary 22. Form the multigraph with one edge joining the endpoints of each path. It has maximum degree two, so its path and cycle components can be oriented with outdegree at most one. Orient the original paths accordingly. ([wrap.warwick.ac.uk](https://wrap.warwick.ac.uk/id/eprint/171166/1/WRAP-Towards-the-Erdos-Gallai-cycle-decomposition-conjecture-Montgomery-2022.pdf))

For each \(s\in S\), let \(P_s\) be the path starting at \(s\), taking the trivial path at \(s\) if none starts there. Adjoin a new vertex \(z\) and prepend \(zs\) to each \(P_s\). These are \(k\) **nonempty**, edge-disjoint paths on \(S\cup\{z\}\). By the embedding lemma, they belong to distinct Hamilton cycles of \(K_{2k+1}\).

Delete \(z\) from the cycle assigned to \(s\). The resulting Hamilton path of \(K_{2k}\), read from \(s\), begins with \(P_s\). Its missing edges are **exactly** \(E(P_s)\), since all missing edges were assigned before the embedding. Trimming that prefix therefore leaves a single path of length at least \((2k-1)-(k-1)=k\). The \(k\) trimmed paths partition \(E(G)\), proving \(p(G)=k\). \(\square\)

**What remains.** A counterexample must have fewer than \(\lfloor n/2\rfloor\) universal vertices. At odd order \(2k+1\), it must also have at least \(k+2\) missing edges: with \(k+1\) missing, first delete \(k\) of them as in Theorem 1, then delete the last edge, splitting at most one path. The contiguous-subpath argument cannot cover arbitrary complements: for example, the missing edges of \(K_{3,3,3}\) form three disjoint triangles and need six paths, so they cannot be removed as one subpath from each of four Hamilton cycles of \(K_9\). This is an obstruction to the method, not a counterexample to Gallai.