```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Every 4-edge-connected graph with no essential bond of size 6 through 10 has a nowhere-zero 3-flow; if it is essentially 11-edge-connected, its circular flow number is at most 80/27.",
  "would_publish": true,
  "caveats": "The unrestricted conjecture remains open. The proof uses two theorems from Jafari's November 2026 preprint; the circular bound is not claimed after gluing across essential 4- or 5-bonds.",
  "status_check": "partially_advanced",
  "status_sources": [
    "L. M. Lovász, C. Thomassen, Y. Wu and C.-Q. Zhang, Nowhere-zero 3-flows and modulo k-orientations, DOI:10.1016/j.jctb.2013.06.003",
    "H.-J. Lai and J. Li, Packing spanning trees in highly essentially connected graphs, DOI:10.1016/j.disc.2018.09.005",
    "Jiaao Li and Xinyuan Li, Nowhere-zero 3-flows in graphs with forbidden edge-cuts, arXiv:2609.08377",
    "Amir Jafari, Graphic additive bases and graph flows, arXiv:2610.07034v3; superseded by The Modular Nash--Williams Theorem, arXiv:2610.07034v4",
    "Milad Ahanjideh and István Kovács, On nowhere-zero 3-flows in Cayley graphs on groups of order p^2 n, arXiv:2610.42099",
    "Amir Jafari, Circular flows and bisections of random regular graphs, arXiv:2611.03763v2",
    "Reza Naserasr, Jaeger conjecture and Jaeger-Zhang conjecture, arXiv:2611.08862"
  ],
  "new_relative_to": "Li–Li's Theorem 2.8 excludes essential bonds of sizes 6 through 40; here 6 through 10 suffice. The essential-connectivity threshold is 11 rather than 23 in their Theorem A.1 or 14 from Lai–Li plus Jafari. A second case below strengthens Jafari v3, Proposition 5.2, by allowing trivial 8-bonds."
}
```

## Phase 1 — Status as of November 30, 2026

**I found no resolution of Tutte’s conjecture.** Jaeger’s *weak* conjecture was proved by Thomassen at edge-connectivity \(8\), and Lovász–Thomassen–Wu–Zhang lowered this to \(6\). More recently, Naserasr’s Theorem 1 gives a bound for the original graph class: take all edges negative in his convention, so negative cuts are odd cuts. In a \(4\)-edge-connected graph every odd cut has size at least \(5\), giving circular flow number **strictly less than \(10/3\)**. This does not give the required bound \(3\); §7.1 explicitly lists the connectivity-\(4\) and connectivity-\(5\) cases as unresolved. ([orbit.dtu.dk](https://orbit.dtu.dk/en/publications/the-weak-3-flow-conjecture-and-the-weak-circular-flow/))

The advances most relevant to the proof below are:

- **Li and Li, September 8, 2026.** Their Theorem 2.8 excludes only *essential* bonds of sizes \(6,\ldots,40\). Their AI-assisted appendix improves the essential-connectivity threshold from \(41\) to \(23\) in Theorem A.1, and shortens the interval to \(6,\ldots,20\) when *all* bonds in that interval are excluded, in Theorem A.2. These are distinct hypotheses. ([arxiv.org](https://arxiv.org/html/2609.08377))
- **Jafari, October–November 2026.** Proposition 5.2 of v3 gives a \(3\)-flow if there are no bonds of sizes \(6,7,8\), including trivial bonds. The superseding November 4 version proves the prescribed-residue theorem for three edge-disjoint spanning trees and a circular-flow bound in terms of fractional tree packing. It credits ChatGPT and Codex with assistance. These are the packing results used below. ([arxiv.org](https://arxiv.org/html/2610.07034v3))

I also found Ahanjideh–Kovács’s October 30 Cayley-graph theorem and Jafari’s November 6 bound of \(3-1/24006\) asymptotically almost surely for random simple \(5\)-regular graphs. Neither is a universal result. I checked the November 24 `openai/math` manuscript overview and found no entry claiming a resolution. ([arxiv.org](https://arxiv.org/html/2610.42099v1))

## Phase 2 — A shorter interval of forbidden essential bonds

A **bond** is a minimal edge cut. It is **essential** if both shores contain an edge. A graph is essentially \(h\)-edge-connected if every essential bond has size at least \(h\). Graphs below are finite multigraphs; loops may be discarded and restored. A *valid* preorientation at a vertex has outdegree minus indegree zero modulo \(3\). A modulo-\(3\) orientation is equivalent to a nowhere-zero \(3\)-flow. ([arxiv.org](https://arxiv.org/html/2609.08377))

**Theorem.** Let \(G\) be \(4\)-edge-connected. Any one row of the following table suffices for \(G\) to have a nowhere-zero \(3\)-flow. Moreover, every valid preorientation at a vertex of degree \(4\) or \(5\) extends to a modulo-\(3\) orientation.

| \(h\) | Forbidden essential bond sizes | Bond sizes forbidden even for trivial bonds |
|---:|---|---|
| 9 | \(6,7,8\) | \(6,7\) |
| 10 | \(6,7,8,9\) | \(7\) |
| 11 | \(6,7,8,9,10\) | none |

If \(G\) satisfies a row and is essentially \(h\)-edge-connected, then its circular flow number satisfies
\[
F_c(G)\le \frac{80}{27}<3.
\]

The first row allows the degree-\(8\) stars excluded by Jafari’s Proposition 5.2. The last row places **no restriction on vertex degrees or on the number of \(5\)-bonds**. For comparison, applying Lai–Li’s tree-packing Theorem 1.2 directly with \(g=4,k=3\), then applying Jafari, gives a \(3\)-flow at essential connectivity \(14\). The improvement to \(11\) comes from packing trees **after** splitting off vertices of degrees \(4\) and \(6\), not from asserting that the original graph has three spanning trees. ([arxiv.org](https://arxiv.org/html/2610.07034v3))

### 1. The packing estimate

Fix a row. First suppose \(G\) is essentially \(h\)-edge-connected and has at least five vertices. There may be a distinguished root \(z\) of degree \(4\) or \(5\).

For distinct vertices \(u,v\), their local edge-connectivity satisfies
\[
\lambda_G(u,v)\ge \min\{d_G(u),d_G(v),h\}. \tag{1}
\]
Indeed, a minimum \(u,v\)-cut can be taken to be a bond. If it is not essential, it isolates \(u\) or \(v\).

For adjacent \(u,v\), we also have
\[
|\delta_G(\{u,v\})|\ge h. \tag{2}
\]
If the complement contains an edge, deleting this cut separates two edge-containing components, so it contains an essential bond. If the complement is independent, its vertices contribute at least \(4(|V(G)|-2)\ge12\) edges to the cut.

Consequently every neighbor of a degree-\(5\) vertex has degree at least \(h-3\), and every neighbor of a degree-\(4\) vertex has degree at least \(h-2\). Also, the star of every vertex of degree at most \(7\) is a bond: two components after deleting that vertex would each need at least four edges to it. Applying the last column of the table now gives the same conclusion in all three rows:
\[
\boxed{\text{Every neighbor of a vertex of degree \(4\) or \(5\) has degree at least \(8\).}} \tag{3}
\]

Completely split off every vertex of original degree \(4\) or \(6\), except the root if present. Use Mader’s splitting theorem to preserve all local edge-connectivities between remaining vertices. Each successive complete splitting is available because the surviving graph remains \(4\)-edge-connected and unprocessed vertices of even degree retain even degree. Loops produced by splitting can be set aside. Denote the resulting graph by \(J\). By (3), no splitting changes an edge at the root or at a surviving degree-\(5\) vertex. ([pagesperso.g-scop.grenoble-inp.fr](https://pagesperso.g-scop.grenoble-inp.fr/~szigetiz/articles/ESPLECG_Sz.pdf))

Let \(K=J-z\) in the rooted case and \(K=J\) otherwise. I claim that for every partition \(\mathcal P\) of \(V(K)\) into \(p\ge2\) nonempty parts,
\[
e_K(\mathcal P)\ge \frac{40}{13}(p-1), \tag{4}
\]
where \(e_K(\mathcal P)\) counts the edges between parts.

Label each vertex \(v\) of \(K\) by \(\min\{8,d_G(v)\}\), using its **original** degree. The possible labels are \(5,7,8\). Vertices labelled \(5\) are independent and have all five edges to vertices labelled \(8\). Thus we may refine every part consisting only of vertices labelled \(5\) into singletons: the crossing-edge count does not change.

Choose a part \(R\) containing a vertex of maximum label. Give each part \(A\) initial charge \(|\delta_J(A)|\), measured **before** deleting the root. For each singleton labelled \(5\), transfer \(3/13\) to it along each of its five edges from the part at the other end. The resulting charges satisfy:

- A singleton labelled \(5\) has charge \(5(1+3/13)=80/13\).
- A part \(A\ne R\) of maximum label \(7\) starts with at least \(7\), by (1) applied between \(A\) and \(R\), and pays nothing.
- A part \(A\ne R\) of maximum label \(8\) starts with at least \(8\), again by (1), and retains at least \(10/13\) of its charge. Thus it retains at least \(80/13\).

In the unrooted case \(R\) retains nonnegative charge. In the rooted case it retains at least \(d_G(z)\): if two parts contain label \(8\), the same estimate gives \(R\) at least \(80/13>5\). Otherwise, all root edges end in \(R\) by (3), and none of those edges pays a transfer. The total initial charge is \(2e_K(\mathcal P)\) in the unrooted case and \(2e_K(\mathcal P)+d_G(z)\) in the rooted case. Summing proves (4).

### 2. Obtaining the flow and the rooted extension

For a graph on at least two vertices, the fractional spanning-tree packing number is
\[
\tau_f(K)=\min_{\mathcal P:\,|\mathcal P|\ge2}
\frac{e_K(\mathcal P)}{|\mathcal P|-1}.
\]
Jafari’s v4, Theorem 8, realizes every zero-sum boundary modulo \(3\) when \(\tau_f(K)\ge3\). Theorem 20 gives \(F_c(K)\le 2+2/(\tau_f(K)-1)\) for bridgeless \(K\). ([arxiv.org](https://arxiv.org/html/2610.07034))

In the unrooted case, an all-even \(G\) already has a \(2\)-flow. Otherwise at least two odd vertices survive. Applying (4) to \(J\) gives
\[
F_c(J)\le 2+\frac{2}{40/13-1}=\frac{80}{27}.
\]
Undo each split by sending the flow value on its replacement edge along the corresponding two-edge path. A set-aside loop can first be given value \(1\). This preserves conservation and the range of flow magnitudes, so the bound holds for \(G\).

In the rooted case, keep the prescribed root edges. Their imbalances on \(J-z\) sum to zero modulo \(3\), since the root preorientation is valid. By (4) and Theorem 8, orient \(J-z\) to cancel those imbalances. If \(J-z\) has only one vertex, there is nothing to cancel modulo \(3\). Undoing the splits as directed paths preserves the root preorientation and gives zero imbalance at every restored vertex.

**Small orders.** For the rooted assertion on at most two vertices, validity suffices. On three or four vertices, \(G-z\) contains a parallel pair: otherwise the nonroot vertices would need at least six edges in total to \(z\). Contract the endpoints of a parallel pair and extend by induction. On expansion, two parallel edges can supply any residue at one endpoint, since their possible imbalances are \(-2,0,2\); the equation at the other endpoint then follows.

For the unrooted circular bound on at most four vertices, the all-even case is immediate. With exactly two odd vertices, split off the even vertices. The two survivors have an odd number of parallel edges between them, at least five by preserved connectivity, so \(\tau_f\ge5\). With four odd vertices, all four degrees are at least five. Partitions into two, three, or four parts have at least \(4,7,10\) crossing edges, respectively, giving \(\tau_f\ge10/3>40/13\). This completes the essentially \(h\)-edge-connected case.

### 3. Gluing across the remaining bonds

Prove the unrooted existence and rooted extension assertions together by induction on order. If a graph satisfying the chosen row is not essentially \(h\)-edge-connected, it has an essential bond of size \(4\) or \(5\). Contract each shore in turn. Both quotients are smaller and satisfy the same row: a quotient bond lifts to a bond of the same size because the contracted shore is connected, and an essential quotient bond lifts to an essential bond. This is the small-bond reduction used by Li and Li. ([arxiv.org](https://arxiv.org/html/2609.08377))

Orient first the quotient retaining the original root, or either quotient if there is no root. Its orientation on the bond gives a valid preorientation at the contracted vertex of the other quotient. That vertex has degree \(4\) or \(5\), so induction extends the preorientation. The two orientations now agree on every bond edge and glue to a modulo-\(3\) orientation of \(G\). This proves the table. \(\square\)

**Where the argument stops.** There is a concrete obstruction to simply replacing \(11\) by \(10\) in this packing proof. Lai–Li’s incidence graph between the \(5\)-subsets and \(4\)-subsets of an \(11\)-set is \(5\)-edge-connected and essentially \(10\)-edge-connected. Its degrees are \(5\) and \(7\), so there is nothing to split. It has \(792\) vertices and \(2310<3(792-1)\) edges: even the singleton partition fails the three-tree test. This is not a counterexample to Tutte’s conjecture. It shows why the packing estimate, rather than just the gluing step, would need a new idea to go further. ([math.wvu.edu](https://math.wvu.edu/~hlai2/Pdf/Hong-Jian_Lai_Pdf/242_DM_2019.pdf))