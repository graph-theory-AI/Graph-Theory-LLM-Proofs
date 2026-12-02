```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Bondy's bound holds for every simple bridgeless graph of maximum degree at most four, and for every simple 2-connected graph with at most 2n−2 edges.",
  "would_publish": true,
  "caveats": "The general conjecture remains open; the proof uses the 2026 ordinary CDC theorem, and the novelty assessment is relative to the literature located.",
  "status_check": "partially_advanced",
  "status_sources": [
    "J. A. Bondy, Small Cycle Double Covers of Graphs, DOI:10.1007/978-94-009-0517-7_4",
    "Hong-Jian Lai, Xingxing Yu and Cun-Quan Zhang, Small Circuit Double Covers of Cubic Multigraphs, DOI:10.1006/jctb.1994.1012",
    "Jorik Jooken, Ben Seamone and Carol T. Zamfirescu, Counting Small Cycle Double Covers, arXiv:2506.10604",
    "Sang-il Oum, A proof of the cycle double cover conjecture by OpenAI: An exposition, arXiv:2607.16356v3",
    "Jaehoon Kim, A proof of the Erdős–Gallai cycle decomposition conjecture, arXiv:2610.07840v2"
  ],
  "new_relative_to": "Lai–Yu–Zhang plus the ordinary CDC theorem gives the stronger n/2 bound in the cubic case; Granville–Moisiadis gives Bondy's bound in the even maximum-degree-four case. The argument below covers mixed degrees up to four and gives a separate sparsity theorem with no maximum-degree or planarity assumption."
}
```

## Phase 1 — Status as of November 30, 2026

I found no proof or disproof of Bondy’s general \(n-1\) bound. I searched for both “small cycle double cover” and “small circuit double cover,” for the titles and arXiv identifiers of the key papers in subsequent work, and in the OpenAI mathematics release. The July OpenAI theorem proves existence of a CDC, not the size bound. Oum’s §9.1 makes the distinction precise: Bondy’s general assertion is Conjecture 16, whereas the \(n/2\) bound for **all** simple 2-connected cubic graphs other than \(K_4\) is Corollary 17, by Lai–Yu–Zhang. The planar 4-connected existence result predates Jooken–Seamone–Zamfirescu; their advance there is a lower bound on the **number** of small covers. ([cdn.openai.com](https://cdn.openai.com/pdf/04d1d1e4-bc75-476a-97cf-49055cd98d31/cdc_proof.pdf))

There is a relevant **post-review advance**. The OpenAI manuscript dated September 24, 2026, Corollary 1.2, and Kim’s October 2026 preprint, Theorem 1.1 and its Eulerian consequence, give an absolute \(C\) such that any simple even graph on \(n\) vertices decomposes into at most \(Cn\) simple cycles. Combining this with Oum’s Theorem 18 yields a general **\(8Cn\) bound**: take the eight even subgraphs that cover each edge twice and decompose each separately. This is a deduction from the two results, not a claim that either paper proves Bondy’s coefficient. ([github.com](https://github.com/openai/math/tree/main/preprints/A-linear-cycle-and-edge-decomposition-of-every-graph-September-24-2026))

## Phase 2 — A cycle-rank bound and the maximum-degree-four case

Write \(c(G)\) for the minimum number of simple cycle occurrences in a CDC. Repeated cycles are allowed. All graphs below are simple, and \(n\ge 1\).

### 1. A bound for 2-connected graphs

**Theorem 1.** Let \(G\) be a 2-connected graph with \(n\) vertices and \(m\) edges. Then
\[
c(G)\le m-n+2.
\]
The bound improves to \(m-n+1\) if \(G\) is 3-connected or if \(m\ge 2n-2\). In particular,
\[
\boxed{m\le 2n-2\quad\Longrightarrow\quad c(G)\le n-1.}
\]

The distinction between \(m-n+2\) and \(m-n+1\) matters: it gives the endpoint \(m=2n-2\). At that endpoint the conclusion is sharp for every wheel, since exactly \(n-1\) cycle occurrences must pass through its hub.

**Proof.** Induct on \(m\), proving the bounds together. The triangle has a CDC of size two.

**A separating pair.** Suppose \(\{x,y\}\) is a vertex cut. Split the components of \(G-\{x,y\}\) into two nonempty sides. On each side include \(x,y\) and ensure that the edge \(xy\) is present; call the resulting simple graphs \(G_1,G_2\). They are 2-connected: after deleting any vertex, excursions of a path into the opposite side can be bypassed using \(xy\). Each has fewer edges than \(G\), since each side contains an \(x\)-\(y\) path with an internal vertex.

Put \(s=2\) if \(xy\notin E(G)\), and \(s=1\) otherwise. Then
\[
n_1+n_2=n+2,\qquad m_1+m_2=m+s,\qquad
c(G)\le c(G_1)+c(G_2)-s. \tag{1}
\]
For the last inequality, pair \(s\) cycle occurrences through \(xy\) on one side with \(s\) on the other. In each pair, delete \(xy\) from both cycles and join the resulting paths. Their interiors are on opposite sides, so the new cycle is simple. This leaves zero occurrences of \(xy\) if it was artificial, and two if it was original.

Substituting the inductive bounds \(m_i-n_i+2\) into (1) gives \(m-n+2\). If \(m\ge2n-2\), then
\[
m_1+m_2>2n-2=(2n_1-3)+(2n_2-3).
\]
Thus at least one side satisfies \(m_i\ge2n_i-2\), and induction saves the required extra cycle.

**The 3-connected case.** If \(G\) is planar, Richter, Seymour and Širáň’s Theorem 1.2 gives a circular embedding on a closed surface other than the sphere. Its face boundaries are simple cycles forming a CDC. The surface has Euler characteristic at most one, so there are at most \(m-n+1\) faces. ([academia.edu](https://www.academia.edu/178604532/Circular_embeddings_of_planar_graphs_in_nonspherical_surfaces))

Suppose \(G\) is nonplanar. Take a CDC \(\mathcal C\) by the ordinary CDC theorem. Form a multigraph \(D\) whose vertices are the cycle occurrences, with one edge for each edge of \(G\), joining its two covering occurrences. ([cdn.openai.com](https://cdn.openai.com/pdf/04d1d1e4-bc75-476a-97cf-49055cd98d31/cdc_proof.pdf))

If \(D\) is connected, the binary incidence vectors of the cycles have rank \(|\mathcal C|-1\): a sum of rows vanishes precisely when its coefficients agree across every edge of \(D\). The rows belong to the binary cycle space of \(G\), of dimension \(m-n+1\). Moreover, equality of the two ranks is impossible. It would make the rows other than any one row a basis in which each edge occurs at most twice, implying that \(G\) is planar by Mac Lane’s criterion. Hence \(|\mathcal C|\le m-n+1\). ([impan.pl](https://www.impan.pl/en/publishing-house/journals-and-series/fundamenta-mathematicae/all/en/publishing-house/journals-and-series/fundamenta-mathematicae/all/28/0/93405/a-combinatorial-condition-for-planar-graphs))

It remains to handle **disconnected \(D\)**; one cannot simply use the connected rank count here. The components of \(D\) partition \(E(G)\) into 2-connected subgraphs: within a component, one can add its cycles successively so that each new cycle shares an edge with the preceding union. We use the following grouping fact.

**Grouping lemma.** If the edges of a simple 3-connected graph are partitioned into at least two 2-connected subgraphs, the parts can be grouped into two 2-connected subgraphs \(A,B\) sharing at least three vertices.

To prove it, choose a coarsening into \(k\ge2\) such parts with \(k\) minimum. Each part meets the union of the others in at least three vertices. Otherwise deleting its at most two shared vertices separates a surviving vertex of the part from a surviving vertex outside it; both survive because each part has at least three vertices.

Form the bipartite incidence graph between parts and shared vertices. Part nodes have degree at least three and shared-vertex nodes degree at least two. Take a shortest cycle, containing \(\ell\) part nodes. If \(k\ge3\), then \(\ell<k\): otherwise a part on the cycle has a third neighbor, giving either a chord or a path of length two through an off-cycle shared vertex to another part on the cycle. In the latter case the path and the shorter arc give a cycle of length at most \(2+k<2k\).

The union of the \(\ell\) parts on this cycle is 2-connected. Indeed, deleting one vertex leaves each part connected and destroys at most one of the distinct shared vertices linking them cyclically. Merging these \(\ell\ge2\) parts would therefore give a smaller coarsening with at least two parts. This contradiction proves \(k=2\), and hence the lemma.

Now let \(t=|V(A)\cap V(B)|\ge3\). Apply induction to \(A,B\) and take the union of their covers. Since their edges partition \(E(G)\),
\[
c(G)\le (m_A-n_A+2)+(m_B-n_B+2)
       =m-n+4-t\le m-n+1.
\]
This completes the proof of Theorem 1. \(\square\)

One consequence is that **every simple bridgeless graph of arboricity at most two satisfies Bondy’s conjecture**. Restricting two forests to a block \(B\) gives \(|E(B)|\le2|V(B)|-2\). Apply Theorem 1 to each nontrivial block and combine the covers. Within a connected component the block budgets \(|V(B)|-1\) sum to the component order minus one.

### 2. All bridgeless graphs of maximum degree at most four

**Theorem 2.** Every simple bridgeless graph \(G\) of maximum degree at most four has a CDC with at most \(n-1\) cycles.

**Proof.** By the block argument, it suffices to treat 2-connected \(G\). We use Granville and Moisiadis’s Theorem 1: the edges of a simple even graph of order \(N\) and maximum degree at most four can be partitioned into at most \(\lfloor(N-1)/2\rfloor\) cycles. In particular, if \(G\) is even, double such a partition and we are done. ([dms.umontreal.ca](https://dms.umontreal.ca/~andrew/PDF/Hajos.pdf))

Theorem 1 handles \(m\le2n-2\). In the remaining non-even case,
\[
\sum_{v\in V(G)}(4-d(v))=4n-2m\le2.
\]
Consequently \(m=2n-1\), exactly two vertices \(a,b\) have degree three, and every other vertex has degree four.

**Case 1: two neighbors \(p,r\) of \(a\) are nonadjacent.** Let \(q\) be its third neighbor. There is a cycle \(C\) containing \(aq\) and \(b\): subdivide \(aq\) and use the fact that any two vertices of a 2-connected graph lie on a common cycle. Write \(C=P\cup Q\) as its two \(a\)-\(b\) arcs, with \(aq\in E(P)\).

Both \(G-E(P)\) and \(G-E(Q)\) are even. In the first, \(a\) has neighbors \(p,r\), so suppressing \(a\) gives a **simple** even graph on \(n-1\) vertices of maximum degree at most four. A cycle partition lifts through the suppression without changing its size. Thus the two even graphs have cycle partitions of sizes at most
\[
\left\lfloor\frac{n-2}{2}\right\rfloor
\quad\text{and}\quad
\left\lfloor\frac{n-1}{2}\right\rfloor,
\]
respectively. Take both partitions and add \(C\). An edge off \(C\) occurs in both partitions; an edge on \(C\) occurs in one partition and in \(C\). The total is at most \(n-1\).

**Case 2: the neighbors of \(a\) span a triangle \(T\).** Let \(H=G-a\). It is 2-connected: in a path avoiding any specified vertex of \(H\), a passage through \(a\) can be shortcut between its two neighbors. Also
\[
|E(H)|=2n-4=2|V(H)|-2.
\]
Theorem 1 gives a CDC of \(H\) with at most \(n-2\) cycles. We extend it at a cost of just one cycle.

For each of the three edges of \(T\), consider the pair of cycle occurrences covering it. If the three pairs have distinct representatives, replace the selected edge in each representative by the two-edge path through \(a\), then add \(T\). Each edge of \(T\) regains its removed occurrence, and each edge incident with \(a\) is used twice.

If distinct representatives do not exist, all three pairs must be identical: each has size two, so the only possible Hall obstruction is a union of size two for all three. Both common occurrences are then copies of \(T\), since a simple cycle containing all three triangle edges is \(T\). Replace those two copies by the three Hamilton cycles of the \(K_4\) on \(V(T)\cup\{a\}\). Again the cost is one and every affected edge is covered exactly twice. This proves Theorem 2. \(\square\)

**What remains.** A minimum-order counterexample to the full conjecture would have to be **3-connected, have maximum degree at least five, and have at least \(2n-1\) edges**. The connectivity assertion follows from the block argument and (1): small covers on both sides of a separating pair would give at most \(n-s\le n-1\) cycles. For denser graphs the cycle-space dimension can exceed the desired budget, and the argument above does not establish Bondy’s bound there.