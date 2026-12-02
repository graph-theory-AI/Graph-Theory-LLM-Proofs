```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "A single removable edge exists if deleting at most six edges of one perfect matching makes the graph bipartite; in general, a nonempty 4-removable matching of size O(sqrt(log n / log log n)) exists.",
  "would_publish": true,
  "caveats": "The general bound does not give a singleton, and the six edges in the exact result must belong to one perfect matching.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Yilun Luo, Rong-Xia Hao and Cun-Quan Zhang, Removable edges and stability of 4-flow, Discrete Mathematics 349(10) (2026), 115233, DOI: 10.1016/j.disc.2026.115233",
    "Davide Mattiolo, On removable edge subsets in graphs with a nowhere-zero 4-flow, arXiv:2511.01556",
    "Ajit Diwan, Chords of 2-factors in planar cubic bridgeless graphs, arXiv:2110.12584"
  ],
  "new_relative_to": "The general bound improves the |E(G)|/6 bound for a nonempty 4-removable set in Mattiolo's Corollary 1.7, not his stronger conclusion about 3-flows. The single-edge result extends the bipartite case in a direction not requiring a Petersen-minor exclusion or bounded girth."
}
```

## Phase 1 — Status as of November 30, 2026

**I found a published advance, but no general resolution.** Luo, Hao and Zhang, *Removable edges and stability of 4-flow*, appeared in the October 2026 issue of *Discrete Mathematics*. Their Theorem 1.6 covers Petersen-minor-free cubic graphs under the colorability hypothesis. Their Theorem 4.1 covers 3-edge-colorable cubic graphs of girth at most seven. Both results find a coloring with a chorded bicolored circuit, which suffices for removability. I verified the authors’ abstract in an accessible copy and checked the numbered theorem statements in the publisher’s preview; I did not have the full publisher PDF. ([eurekamag.com](https://eurekamag.com/research/107/086/107086738.php))

For the quantitative problem, the relevant baseline is Mattiolo’s Corollary 1.7: a nonempty 4-removable set of size at most \(|E(G)|/6\), and a singleton in the bipartite case. Diwan had previously explained the connection with chords of bicolored circuits, including the bipartite case. ([arxiv.org](https://arxiv.org/html/2511.01556v1))

I searched for the two paper titles and identifiers, works citing them, and the terms “4-removable edge,” “stability of 4-flow,” and “bicoloured circuit with a chord,” including arXiv and AI-assisted-proof searches. I also checked the `openai/math` manuscript map. I did not locate a proof or counterexample there. Two recent items are worth distinguishing: the August 2026 apex-graph preprint addresses **Tutte’s** edge-coloring conjecture, and Hoffmann-Ostenhof’s September 21, 2026 *Black and White Cycle Conjecture* is a stronger **conjecture**, not a solution. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/CONTENTS.md))

## Phase 2 — Two partial results

Call \(R\subseteq E(G)\) **4-removable** if \(G-R\) has a nowhere-zero 4-flow. For a singleton this is exactly the question asked: suppressing degree-two vertices preserves the existence of the flow. Neither argument below uses the earlier model’s girth-nine claim. ([openproblemgarden.org](https://www.openproblemgarden.org/op/3_edge_coloring_conjecture))

### 1. A sublogarithmic bound for all graphs in the conjecture

**Theorem 1.** Given any proper 3-edge-coloring of an \(n\)-vertex cubic graph, one can find a nonempty 4-removable set, all of whose edges have the same color in the given coloring, of size
\[
O\!\left(\sqrt{\frac{\log n}{\log\log n}}\right).
\]
In particular, **two edges suffice for \(n<1806\)**, and **three suffice for \(n<32768\)**. These are analytical bounds, not enumeration results.

**Proof.** Regard the colors as the three nonzero elements of \(K=\mathbb F_2^2\). The given coloring \(f\) is a \(K\)-flow. We will construct another flow whose zero set is exactly the set to be removed.

For a color \(x\), let \(\mathcal C_x\) be the circuits formed by the other two colors. Contract each member of \(\mathcal C_x\) to one vertex, retaining the \(x\)-edges, to obtain a multigraph \(Q_x\). There are two ways to certify a removable set.

1. **A circuit in \(Q_x\).** Its edges correspond to a 4-removable set of \(x\)-edges. Indeed, lift the circuit to \(G\) by joining its two attachment points in each visited member of \(\mathcal C_x\). Add \(x\) to the flow along the lifted circuit. Precisely its \(x\)-edges become zero. This works for loops and for circuits of two parallel edges as well.
2. **An intersection of two bicolored circuits.** Take \(C\in\mathcal C_x\) and \(D\in\mathcal C_y\), where \(x\ne y\). The flow
   \[
   f+x\mathbf1_{E(C)}+y\mathbf1_{E(D)}
   \]
   vanishes precisely on \(E(C)\cap E(D)\). On the intersection the original color is \(x+y\); on either circuit alone the increment is its missing color. Thus every nonempty such intersection is 4-removable.

Let \(d\) be the smallest size of a nonempty set from these two constructions. If \(d\ge3\), every \(Q_x\) is simple and has girth at least \(d\), and every nonempty intersection in construction 2 has at least \(d\) edges.

The key is to use the girth bound **twice**. Write \(B(k,g)\) for the elementary Moore lower bound on the order of a graph of minimum degree \(k\) and girth at least \(g\):
\[
B(k,2r+1)=1+k\sum_{i=0}^{r-1}(k-1)^i,\qquad
B(k,2r)=2\sum_{i=0}^{r-1}(k-1)^i.
\]
These follow by expanding nonbacktracking paths from a vertex or from the two ends of an edge, respectively. ([web.math.princeton.edu](https://web.math.princeton.edu/~nalon/PDFS/ahl1.pdf))

Fix \(C\in\mathcal C_y\) and a color \(x\ne y\). In \(Q_x\), take the subgraph \(H\) consisting of the \(x\)-edges of \(C\) and their endpoints. At a vertex corresponding to \(D\in\mathcal C_x\), one has
\[
\deg_H(D)=2|E(C)\cap E(D)|.
\]
Indeed, each common edge has the third color, and at each of its two ends \(C\) uses an \(x\)-edge. This accounts for all incidences in \(H\). Hence \(H\) has minimum degree at least \(2d\), and, as a subgraph of \(Q_x\), girth at least \(d\). Consequently
\[
|C|=2|E(H)|\ \ge\ 2d\,B(2d,d)=:L_d.
\]
This holds for **every** bicolored circuit. But the degree of a vertex of \(Q_x\) is the length of the circuit contracted there. Applying the Moore bound now to \(Q_x\) itself gives
\[
\boxed{\qquad n\ \ge\ L_d\,B(L_d,d),\qquad L_d=2d\,B(2d,d)\qquad(d\ge3).}
\]
Here the factor \(L_d\) comes from expanding each vertex of \(Q_x\) back to its circuit in \(G\).

For \(d=3\) the right side is \(42\cdot43=1806\); for \(d=4\) it is \(128\cdot256=32768\). In general, \(\log L_d=\Omega(d\log d)\), so the boxed inequality gives \(\log n=\Omega(d^2\log d)\). Inverting proves the theorem. The construction only requires shortest circuits in three multigraphs and counts of pairwise circuit intersections. ∎

### 2. A single edge when a perfect matching contains a small bipartizing set

**Theorem 2.** Let \(G\) satisfy the hypotheses of the conjecture. If \(G-X\) is bipartite for some set \(X\) of at most six edges contained in a perfect matching \(M\), then \(G\) has a 4-removable edge.

**Proof.** Fix a bipartition \(A,B\) of \(G-X\), and put \(F=G-M\). All edges of \(F\) cross the partition. Since \(F\) is a spanning 2-factor, \(|A|=|B|\). Thus \(M\) has the same number \(s\) of edges internal to \(A\) as internal to \(B\), and \(s\le3\). The case \(s=0\) is bipartite. By the published small-girth result, we may assume \(G\) has girth at least eight. ([arxiv.org](https://arxiv.org/html/2511.01556v1))

Orient \(F\) from \(A\) to \(B\) and contract \(M\), obtaining a digraph \(D\). Its vertices have three types: \(s\) sources of outdegree four, \(s\) sinks of indegree four, and **balanced** vertices of indegree and outdegree two.

**Bypass criterion.** If an arc \(e\) of \(D\) has another directed path from its tail to its head, then the corresponding edge of \(G\) is 4-removable. To see this, give the oriented \(F\)-edges value \(1\) in \(\mathbb Z_4\), and give every \(M\)-edge value \(2\) with arbitrary orientation. This is a flow: the two \(F\)-edges at each vertex contribute \(2\) or \(-2\), canceled modulo four by its matching edge. Traverse the alternative path and then \(e\) backwards. Taking the path simple, this traversal lifts to a circuit in \(G\), using a matching edge only where needed to join successive arcs. Add one unit along it. The path edges become \(2\), any used matching edge becomes \(1\) or \(3\), and **only \(e\) becomes zero**.

Suppose for contradiction that no arc has a bypass. In the condensation of \(D\) into strongly connected components, there are then no parallel arcs and no arc with an alternative directed path. In particular, the predecessors of each component are pairwise incomparable by reachability: otherwise one incoming arc could be bypassed, using strong connectivity inside the components.

We need one bound on nontrivial components. Let \(S\) be such a component, with \(t\) vertices and \(k\) arcs entering it from outside. Its vertices are all balanced, so it contains \(2t-k\) arcs. Start with a directed circuit of length \(h\) in \(S\), and extend it to a spanning strongly connected subgraph by adding directed paths whose ends are already present and whose internal vertices are new. Strong connectivity ensures that such a path exists until all vertices are present; its two ends may coincide. Each path adds at most twice as many arcs as new vertices. The resulting subgraph has at most \(h+2(t-h)=2t-h\) arcs. It cannot omit an internal arc of \(S\), since that arc would have a bypass. Hence \(k\ge h\). A directed circuit of length \(h\) lifts to a circuit of length \(2h\) in \(G\): at each balanced vertex it enters the \(B\)-end of the matching edge and leaves its \(A\)-end. The girth assumption therefore gives
\[
k\ge4.
\]
It follows that **every nonsource component with fewer than four predecessors is a balanced singleton with exactly two predecessors**.

There is one further restriction: two balanced singletons cannot have the same two singleton predecessors. The four arcs would form an undirected 4-cycle after contraction. At each of the two balanced singletons both incoming arcs meet the same original \(B\)-vertex. Thus lifting the cycle uses at most two matching edges, one at each predecessor, giving a cycle of length at most six in \(G\).

Now fix a source \(p\), and let \(T\) consist of the components not reachable from \(p\). This set is closed under predecessors and contains at most two sources other than \(p\). In topological order, the only possible nonsource in \(T\) is a single balanced vertex \(z\) with those two sources as parents. Indeed, the first nonsource needs both sources as parents. A second nonsource could not use \(z\) together with either parent, by incomparability, and could not use the same two parents again, by the 4-cycle restriction. Thus \(T\) has at most three members, all singletons, and no antichain in \(T\) has more than two members.

Consider any outneighbor \(U\) of \(p\). Every other predecessor of \(U\) must lie in \(T\), or the arc from \(p\) could be bypassed. Hence \(U\) has at most three predecessors. It must be a balanced singleton with exactly one other parent in \(T\). Two outneighbors of \(p\) cannot use the same other parent. This leaves at most \(|T|\le3\) outneighbors for \(p\), contradicting its four outgoing arcs to distinct components. ∎

In particular, Theorem 2 covers every graph in the question that can be made bipartite by deleting **two arbitrary edges**. In the nonbipartite case the two internal edges must lie one on each side: cubic degree counting gives \(3(|A|-|B|)=2(|E(A)|-|E(B)|)\). The sides are therefore equal, and counting the endpoints of each perfect matching in a 3-edge-coloring shows that the two internal edges have the same color. They do belong to one perfect matching, as required.

The remaining gap is a singleton in the unrestricted case. Theorem 1 produces a set that is removable **as a whole**; its proof gives no reason that any one member is separately removable. Theorem 2 forces a single edge by a different argument, but its source count need not be small for a general 3-edge-colorable cubic graph.