```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Tuza's inequality holds whenever the subgraph formed by edges lying in at least three triangles is 4-degenerate, with no bound on how many triangles can share an edge.",
  "would_publish": true,
  "caveats": "The reduction does not settle graphs with an arbitrary nonempty overlap core or improve the worst-case universal coefficient.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Lixing Yi, An improved upper bound for Tuza's conjecture via 2-colorable triangle families, arXiv:2608.23010",
    "Sichen Wang, A Bound Below 2.8 for Tuza's Conjecture, arXiv:2609.13831",
    "Tyler B. Hughes, An 81/29 Upper Bound for Tuza's Conjecture via Helper Arborescences and Opposite-Edge Elimination, draft 5, project archive DOI:10.5281/zenodo.24490771",
    "Yasuhito Tsujimura, Triangle-overlap cores and density bounds for Tuza's conjecture, arXiv:2611.11128v2",
    "Amrit Kandasamy, Tuza's Conjecture for Graphs of Maximum Degree at Most 10, arXiv:2610.15269",
    "Zhen Liu and Qinghou Zeng, Tuza's Conjecture under an Edge-Count Condition, arXiv:2610.15539",
    "Patrick Bennett, Ryan Cushman, Andrzej Dudek and Xavier Pérez-Giménez, Almost-perfect packings and Tuza's conjecture in the random geometric graph, arXiv:2606.09736"
  ],
  "new_relative_to": "Tsujimura's Theorem 1.2 and Corollary 1.3(2) localize to the 4-core under two overlap restrictions. I localize to the smaller 5-core with neither restriction, and to the 6-core when every edge is in at most three triangles."
}
```

## Phase 1 — Status as of November 30, 2026

**The general factor-two conjecture remains open; the May review’s general upper bound is out of date.** Yi’s Corollary 1 gives \(63/22\) in place of Haxell’s \(66/23\), and Wang’s Theorem 1 gives \(165/59\). The strongest general bound I found is Hughes’s Theorem 2, \(29\tau(G)\le 81\nu(G)\); Corollary 3 subtracts one from the right-hand side when \(G\) contains a triangle. I opened the November 28 draft, which credits AI research agents and reports a Lean formalization. It is unrefereed; I did not independently replay the formalization. I also checked the `openai/math` overview and found no Tuza resolution there. ([arxiv.org](https://arxiv.org/pdf/2608.23010))

Other advances include Kandasamy’s result for maximum degree at most ten, Liu–Zeng’s result for sufficiently large graphs with at least \(n^2/4-cn\) edges for fixed \(c<2\), and Bennett–Cushman–Dudek–Pérez-Giménez’s result for random geometric graphs over a range of densities. ([arxiv.org](https://arxiv.org/abs/2610.15269))

The starting point for the attack below is **Tsujimura’s Theorem 1.2**. Call an edge *heavy* if it lies in at least three triangles. Tsujimura localizes a possible counterexample to the **4-core of the heavy-edge graph**, assuming every edge lies in at most four triangles and the edges in exactly four triangles form a graph of maximum degree at most two. The result below removes both assumptions and replaces the 4-core by the 5-core. The new ingredient is a matching lemma for vertex neighborhoods. ([arxiv.org](https://arxiv.org/html/2611.11128v2))

## Phase 2 — An unrestricted overlap-core reduction

Let \(H(G)\) be the spanning subgraph of heavy edges. Write \(C_j\) for the vertex set of its \(j\)-core, obtained by repeatedly deleting vertices of current degree less than \(j\) from \(H(G)\). Define
\[
\Phi(G)=\tau(G)-2\nu(G).
\]

**Theorem.** For every finite simple graph \(G\), there is a subgraph \(R\subseteq G[C_5]\) such that
\[
\Phi(G)\le \Phi(R).
\tag{1}
\]
If every edge of \(G\) belongs to at most three triangles, the same assertion holds with \(C_6\) in place of \(C_5\).

Consequently, **Tuza’s inequality holds if \(H(G)\) is 4-degenerate**. Under the three-triangles-per-edge assumption, 5-degeneracy suffices. The survivor \(R\) need not be induced: deleting certain edges between surviving vertices is what lets the packing extend.

### The local matching lemma

A *witness* in a graph \(L\) is a matching \(M\) and a set \(Q\subseteq V(L)\) such that
\[
|Q|\le |M|,\qquad E(L-Q)\subseteq M.
\tag{2}
\]
This is Puleo’s weak König–Egerváry condition. Its relevance is that an edge \(xy\) of a matching in the neighborhood of \(v\) gives a packed triangle \(vxy\), while a vertex \(x\) of the cover gives a transversal edge \(vx\). ([arxiv.org](https://arxiv.org/pdf/1308.2211))

**Lemma.** If at most four vertices of \(L\) have degree at least three, then \(L\) has a witness. The degrees of those four vertices are unrestricted.

**Proof.** Suppose \(L\) is a counterexample of minimum order. Witnesses combine over components, so \(L\) is connected. An isolated vertex can be discarded. If \(x\) is a leaf with neighbor \(y\), take a witness on \(L-\{x,y\}\), add \(xy\) to its matching and \(y\) to its cover. Thus \(\delta(L)\ge2\).

We use the double-subdivision observation from Tsujimura’s Appendix C.1. Replacing \(uv\) by \(u-a-b-v\) preserves the existence of a witness: if \(uv\in M\), replace it by \(ua,bv\) and add \(a\) to \(Q\); otherwise assume by symmetry \(u\in Q\), add \(ab\) to \(M\) and \(b\) to \(Q\). In either case both sizes grow by one. In particular every cycle has a witness, by starting with \(C_3\) or \(C_4\). ([arxiv.org](https://arxiv.org/html/2611.11128v2))

Let \(B\ne\varnothing\) be the set of vertices of degree at least three, called branches. Between branches, \(L\) consists of direct edges and paths with degree-two internal vertices; a path can also return to its starting branch. By double subdivision and minimality, it suffices to treat the following lengths:

- a direct edge has length one;
- a nondirect path between distinct branches has length two or three;
- a cycle returning to one branch has length three or four.

Indeed, shortening to these lengths preserves simplicity and the branch degrees, and the original lengths can be restored by double subdivisions.

A returning cycle can be removed together with its branch \(a\). For \(a-x-y-a\), use \(Q_0=\{a\}\), \(M_0=\{xy\}\). For \(a-x-y-z-a\), use \(Q_0=\{a,y\}\), \(M_0=\{ax,yz\}\). These choices cover every edge incident with the removed vertices except matching edges, since only \(a\) has neighbors outside the cycle. They therefore combine with a witness on the remainder.

Now form a multigraph \(T\) on \(B\) using **only the nondirect paths**; let \(D=L[B]\) consist of the direct edges. The key observation is that **\(T\) must be a forest**. Otherwise orient a cycle of \(T\) cyclically, allowing a cycle of two parallel edges. For each oriented path \(u-x-v\) take \(xv\) in a matching; for each \(u-x-y-v\) take \(xy\). These edges are disjoint: the internal vertices are private to their paths, and the heads on the cycle are distinct. Take all branches of the cycle in \(Q_0\). There is one matching edge per branch, and every edge incident with the branches or the chosen paths’ internal vertices is covered by \(Q_0\) or belongs to the matching. Delete those vertices and use minimality on the remainder. This proves the observation.

For a rooted tree in \(T\), use the following **root rule**: orient away from the root, take the edge at the child on a length-two path, and take the middle edge on a length-three path. This gives one matching edge per tree edge, uses no root, and includes every edge of those paths having no branch endpoint.

If \(T\) is a tree with at least two vertices, choose a leaf \(r\) with parent \(p\), rooting at \(p\). If the leaf path has length two, the root rule gives a witness with \(Q=B\setminus\{r\}\): the only path edge at the omitted leaf is matched. If the leaf path is \(p-y-x-r\), use the root rule on \(T-r\), add \(py,xr\) to the matching, and set \(Q=(B\setminus\{r\})\cup\{x\}\). The root \(p\) was free, all direct edges meet \(Q\), and \(|M|=|Q|=|B|\).

It remains to treat disconnected forests and the edgeless case. An isolated branch in \(T\) must have at least three neighbors in \(D\), so \(|B|=4\) and that branch is adjacent in \(D\) to all other branches. If there is no isolated branch, a disconnected forest on at most four vertices must have component sizes \(2+2\). Thus the following list is exhaustive:

- **\(1+1+1+1\).** Here \(L=K_4\). Take a perfect matching and put the endpoints of one matched edge in \(Q\).
- **\(3+1\).** Let \(d\) be the isolated branch. Root the three-vertex tree at \(p\), use the root rule, and add \(dp\) to the matching. Take the three tree vertices as \(Q\).
- **\(2+1+1\).** Let \(ab\) be the tree edge and \(c,d\) the isolates. Take \(Q=\{a,b\}\). Match \(cd\), and take one edge of the \(ab\)-path, choosing the middle edge if it has length three.
- **\(2+2\).** Write the two paths as the \(ab\)-path and the \(cd\)-path. Every branch has at least two direct neighbors. If one path has length two, name it \(a-x-b\) and label the other pair so that \(bc\in D\). Take \(Q=\{b,c,d\}\), match \(ax,bc\), and apply the root rule to the \(cd\)-path rooted at \(c\). If both paths have length three, take \(Q=B\) and match both middle edges. Add a perfect matching of \(D\), which exists since \(D\) has four vertices and minimum degree at least two.

In each case (2) holds, a contradiction. \(\square\)

Four is sharp **for the lemma**: in \(K_5\) a matching has size at most two, but deleting at most two vertices leaves a triangle, whose edges cannot all belong to a matching.

### Proof of the core reduction

Consider a current graph \(F\) and a vertex \(v\) incident with at most four currently heavy edges. In the link \(L=F[N_F(v)]\),
\[
d_L(u)=\#\{\text{triangles of }F\text{ containing }uv\}.
\]
Thus the lemma gives a witness \((M,Q)\). Put \(F'=(F-v)-M\). Puleo’s packing and cover extensions in this notation are
\[
\nu(F)\ge \nu(F')+|M|,\qquad
\tau(F)\le \tau(F')+|M|+|Q|.
\]
For the first inequality, add \(vxy\) for every \(xy\in M\); the base edges were deleted from \(F'\), and the spokes are disjoint. For the second, add \(M\) and the spokes \(vx\) for \(x\in Q\) to a transversal of \(F'\). A triangle through \(v\) is hit by (2), and a triangle not through \(v\) either survives or uses a deleted base edge. Hence \(\Phi(F)\le\Phi(F')\). ([arxiv.org](https://arxiv.org/pdf/1308.2211))

Follow a peeling order for the **initial** 5-core of \(H(G)\). A heavy edge in the current graph was heavy in the initial graph, since deletions cannot create triangles. Therefore every vertex outside \(C_5\) has at most four currently heavy incident edges when its turn comes. The preceding reduction deletes it without decreasing the defect. The final graph is a subgraph of \(G[C_5]\), proving (1).

For the **6-core refinement**, suppose the initial maximum edge codegree is at most three. Before each peeling step, repeatedly discard edges in no triangle. For an edge \(e\) in exactly one triangle \(A\), delete all of \(E(A)\): a packing extends by \(A\), and a cover extends by the two edges of \(A\) other than \(e\). These operations also do not decrease the defect. Now every remaining edge has codegree two or three. In each link, the number of degree-three vertices is therefore **even**, by the handshaking lemma. A vertex due for removal in the initial 6-core order has at most five currently heavy edges, hence at most four. The same witness reduction applies. \(\square\)

**Scope.** For an example separating the hypotheses, replace every vertex of \(K_{r,r}\) by a \(K_5\) with two marked vertices, and for every original edge join its two marked pairs by all four cross edges. Each cross edge lies in exactly two triangles, whereas each marked pair lies in \(2r+3\). Thus the heavy-edge graph is a disjoint union of \(K_5\)’s: its 4-core is the entire vertex set, its 5-core is empty, and its edges can have arbitrarily large triangle multiplicity. The theorem applies even though a triangle inside any of the cliques has **three** heavy edges.

For a nonempty core there is still a quantitative consequence. Applying Hughes’s \(81/29\) bound **only to the survivor** gives
\[
\boxed{\displaystyle
\tau(G)\le 2\nu(G)+\frac{23}{29}\,\nu\bigl(G[C_5]\bigr).
}
\]
Indeed, \(\Phi(G)\le\Phi(R)\le(23/29)\nu(R)\), and every packing in \(R\) is a packing in \(G[C_5]\). Thus only the packing number inside the core contributes to the possible excess over factor two. When the core is all of \(G\), this gives no improvement on the universal bound; that case remains unresolved. ([mathdiscoveries.org](https://mathdiscoveries.org/static/papers/tuza-triangle-cover/2026-11-28-v5/tuza-triangle-cover-2026-11-28-v5-paper.pdf))