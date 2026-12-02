```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The general conjecture remains open; I extend a 2026 family with a quantitative Hamilton-cycle bound and prove the conjecture whenever two facets cover all vertices.",
  "would_publish": false,
  "caveats": "Neither result covers arbitrary simple 4-polytopes; the novelty comparison is limited to the literature located.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Guillermo Pineda-Villavicencio, Connectivity, toughness, and hamiltonicity of simplicial polytopes, arXiv:2610.12836, Theorem 1.5 and Proposition A.1",
    "Julian Pfeifle, Kalai's squeezed 3-spheres are polytopal, arXiv:math/0110240, Theorem 3",
    "Moshe Rosenfeld and David Barnette, Hamiltonian circuits in certain prisms, DOI:10.1016/0012-365X(73)90132-5, Theorem 3",
    "Moshe Rosenfeld, Are all simple 4-polytopes Hamiltonian?, DOI:10.1007/BF02761949"
  ],
  "new_relative_to": "Theorem 1 extends the dimension-four case of Pineda-Villavicencio's Proposition A.1 from a direct sum of polygons to an arbitrary simplicial starting 4-polytope, allows independent subdivision lengths, and gives at least 2^s Hamilton cycles for s marked edges. Theorem 2 extends the Rosenfeld–Barnette simple-prism case to two covering facets that may intersect."
}
```

## Phase 1 — Status as of November 30, 2026

**I found a post-review advance, but no proof or counterexample for the general conjecture.** On October 9, 2026, Guillermo Pineda-Villavicencio posted arXiv:2610.12836. The distinction between the two graphs in that paper matters: Theorem 1.5 produces **simplicial** polytopes whose graphs have no Hamilton path, whereas Proposition A.1 proves that their **polars**, which are simple, have Hamilton cycles. Thus the paper supplies positive cases of the problem here, not counterexamples. It explicitly retains the general statement as Conjecture 1.11 and credits a language model in §4. ([arxiv.org](https://arxiv.org/html/2610.12836v1))

I searched for “simple 4-polytopes Hamiltonian,” “Hamiltonian dual graph simplicial 4-polytope,” the Pfeifle and Rosenfeld titles and citing literature, and post-September 10 results on arXiv and in `openai/math`. Two close-looking results concern different graphs: OpenAI’s September 24 preprint treats **cubic bipartite planar graphs**, and Robert Lauff’s arXiv:2609.19938 treats the **cover graph of the face lattice**, not the polytope’s 1-skeleton. Pfeifle’s earlier result is indeed about the correct graph, for polars of squeezed 4-polytopes. ([github.com](https://github.com/openai/math/blob/main/preprints/Paired-states-and-Hamiltonian-cycles-in-cubic-bipartite-planar-graphs-September-24-2026/build/paper.tex))

## Phase 2 — Two partial results

### 1. A quantitative extension of the October construction

In dimension four, Pineda-Villavicencio starts with the direct sum of two polygons, stacks over every tetrahedral facet, and then subdivides the edges of one polygonal factor into paths of a common length. The following argument removes the product structure. Its key is to lift an **Euler tour** of the old facet-adjacency graph; no Hamiltonicity assumption on the starting polytope is needed. ([arxiv.org](https://arxiv.org/html/2610.12836v1))

**Theorem 1.** Let \(Q\) be any simplicial convex 4-polytope. Mark a set \(S\) of its edges such that no triangular face contains two marked edges. Perform these operations in order:

1. Stack once over every original tetrahedral facet of \(Q\).
2. For each \(e\in S\), replace \(e\) by a path of any prescribed length \(\ell_e\ge 2\), by successive stellar subdivisions along that edge.

Let \(R\) be the resulting polytope. Then the graph of the simple 4-polytope \(R^*\) has at least \(2^{|S|}\) distinct Hamilton cycles, counted as edge sets.

**Proof.** These operations preserve simplicial polytopality. Combinatorially, the tetrahedra replacing an original facet \(T\) are cones from its stacking vertex over the small triangles in the refined boundary of \(T\). Call their dual vertices the *block of \(T\)*. Within a block, two vertices are adjacent when their small triangles share an edge. Across an original triangular face, the two cones over the same small triangle are adjacent. This description also follows directly from the facet rule for repeated stellar subdivision. ([arxiv.org](https://arxiv.org/html/2610.12836v1))

Orient each marked edge independently. In every original triangle containing a marked edge, select the small triangle on the **first segment** of that oriented edge. In an unrefined triangle select the triangle itself. We will use exactly one dual edge across each original triangle: the one at its selected small triangle. Thus each block has four specified vertices, called its *ports*, one for each face of \(T\). The choices agree between neighboring blocks.

**Local claim.** At least two of the three pairings of a block’s four ports can be realized by two vertex-disjoint paths that together cover the block.

To see this, the marked edges in \(T\), if there are two, must be opposite. Choose two opposite edges containing all the marks in \(T\), allowing unmarked edges of length one. Write their replacement paths as
\[
u_0,\ldots,u_m \qquad\text{and}\qquad v_0,\ldots,v_n
\]
in the chosen orientations. Label the block vertices by their small triangles:
\[
\begin{aligned}
 A_i&=\{u_{i-1},u_i,v_0\},&
 B_i&=\{u_{i-1},u_i,v_n\} &&(1\le i\le m),\\
 C_j&=\{v_{j-1},v_j,u_0\},&
 D_j&=\{v_{j-1},v_j,u_m\} &&(1\le j\le n).
\end{aligned}
\]
There are two ladders, with rails \(A,B\) and \(C,D\), respectively, and rungs between vertices of the same index. The edges joining the ladders are
\[
 A_1C_1,\qquad A_mD_1,\qquad B_1C_n,\qquad B_mD_n.
\]
The ports are \(A_1,B_1,C_1,D_1\).

One pairing is always possible: join \(A_1\) to \(B_1\) by going out along the \(A\)-rail and back along the \(B\)-rail, and do the same for \(C_1,D_1\).

For a second pairing, use this elementary ladder path: in a ladder with rails \(X,Y\) of length \(k\) vertices each, delete \(Y_1\) and start at \(X_1\). Visit both vertices of each successive column, entering in the row where the preceding column ended. This covers the remaining ladder and ends at \(Y_k\) for even \(k\), at \(X_k\) for odd \(k\). It includes the singleton case \(k=1\).

- If \(n\) is even, use \(A_1\cdots A_mD_1\) as one path. Use \(B_1\cdots B_mD_n\) and then the reverse ladder path from \(D_n\) to \(C_1\) omitting \(D_1\) as the other. If \(m\) is even, the same construction is available with the ladders exchanged.
- If \(m,n\) are both odd, use the edge \(A_1C_1\) as one path. For the other, take the ladder path from \(B_1\) to \(B_m\) omitting \(A_1\), cross \(B_mD_n\), and take the reverse ladder path to \(D_1\) omitting \(C_1\).

In each case the second pairing joins ports in different ladders. This proves the claim, including blocks with zero or one marked edge.

**Joining the blocks.** The old facet-adjacency graph \(H=G(Q^*)\) is connected and 4-regular. A realizable port pairing at a vertex of \(H\) pairs its four incident edges. Choose such a pairing at every vertex so as to minimize the number of circuits into which the pairings partition \(E(H)\).

If there were two or more circuits, connectedness would give a vertex where the two local pairs belong to different circuits. Switching to **either** other pairing there merges those two circuits. At least one other pairing is realizable by the local claim, contradicting minimality. Hence the transitions give one Euler tour. Replacing the two visits to each old vertex by its two disjoint covering paths turns that tour into one cycle visiting every vertex of \(G(R^*)\) exactly once.

Finally, reversing the orientation choice on a marked edge changes the unique crossing used at each original triangle containing it: the first and last segments are different. Consequently different orientation assignments yield different Hamilton-cycle edge sets. This proves the bound. \(\square\)

For example, in the two-polygon construction one may now subdivide the polygon edges in **both** factors, by independently chosen amounts. Every original tetrahedron is the join of one edge from each factor, so the two marked edges in it are opposite. ([arxiv.org](https://arxiv.org/html/2610.12836v1))

### 2. An intrinsic case: two facets cover the vertices

**Theorem 2.** Let \(P\) be a simple 4-polytope with two distinct facets \(A,B\) such that
\[
V(P)=V(A)\cup V(B).
\]
Then \(G(P)\) is Hamiltonian. If \(A\cap B\ne\varnothing\), the cycle can avoid any one prescribed edge of \(A\cap B\).

The extra point beyond the prism theorem is that when the facets meet, an arbitrary prism Hamilton cycle does **not** suffice: one needs a cycle using all the rungs that will be contracted. The construction below preserves those rungs simultaneously.

**Facial-rung lemma.** Let \(G\) be the graph of a simple 3-polytope and \(C\) the boundary cycle of any facet. The prism \(G\square K_2\) has a Hamilton cycle using every rung over \(V(C)\) and neither copy of any one prescribed edge \(e\in E(C)\).

**Proof.** Take a proper 3-edge-coloring of \(G\), which exists by the Four Color Theorem in Tait’s formulation. Let \(M\) be the color class of \(e\). The other two colors form a spanning union of even cycles. We use the cycle-splicing construction of Rosenfeld and Barnette, with a restriction on where to splice. ([oc.grenoble-inp.fr](https://oc.grenoble-inp.fr/conf/icgt2014/seymour.pdf))

Delete from \(G\) the edges of \(M\) incident with \(V(C)\). The resulting graph is **connected**. Indeed, \(G-V(C)\) is connected: for a linear functional minimized on the chosen facet, every vertex off the facet has an increasing edge path to the maximizing face, which is itself connected. On \(C\), at least the edge \(e\) was deleted. Each remaining path of \(C\) has an endpoint incident with a deleted boundary edge. That endpoint’s third edge goes off the facet and was not deleted, since its \(M\)-edge was on \(C\).

It follows that the even cycles of \(G-M\) can be joined into a tree after contraction, using only edges of \(M\) with **both endpoints off \(C\)**. Over each even cycle, start with the prism cycle using all its rungs and taking its horizontal edges alternately in the two layers. For each joining edge \(xy\) of the tree, replace the rungs at \(x,y\) by the two horizontal copies of \(xy\). Each replacement merges two cycles; no rung is requested twice because \(M\) is a matching. The final cycle is Hamiltonian, all rungs over \(C\) survive, and neither copy of \(e\) was used. \(\square\)

**Proof of Theorem 2.** Put \(F=A\cap B\). By simplicity, \(F\) is empty or a polygon. Each vertex \(x\in V(A)\setminus V(F)\) has exactly one edge leaving \(A\). Its endpoint \(\phi(x)\) lies in \(B\setminus F\), and the same edge is the unique one there leaving \(B\). This gives a bijection off \(F\); extend it by the identity on \(F\). ([academia.edu](https://www.academia.edu/83477984/Are_all_simple_4_polytopes_Hamiltonian))

This bijection identifies \(G(A)\) with \(G(B)\). Indeed, take an edge \(xy\) of \(A\) with \(x\notin F\). The edges \(xy\) and \(x\phi(x)\) determine a 2-face \(D\) at the simple vertex \(x\). Its intersection with \(A\) is \(xy\). If \(y\notin F\), the other edge of \(D\) at \(y\) must therefore be \(y\phi(y)\); if \(y\in F\), then \(\phi(y)=y\). In either case the proper face \(D\cap B\) contains the two distinct vertices \(\phi(x),\phi(y)\), so it is their edge. Edges in \(F\) are fixed, and the reverse implication follows by symmetry.

Consequently \(G(P)\) is the prism over \(G(A)\) with the rungs over \(F\) contracted and duplicate edges suppressed. If \(F\) is empty this is the ordinary prism. Otherwise apply the facial-rung lemma to \(G(A)\) and \(F\). Every edge to be contracted lies on the constructed Hamilton cycle, and these edges are disjoint, so contraction gives a Hamilton cycle of \(G(P)\). The prescribed boundary edge is still avoided. \(\square\)

In particular this covers the wedge of **any** simple 3-polytope over **any** facet, without assuming the 3-polytope itself Hamiltonian. A wedge over an odd-sided facet has an odd number of vertices, so this case cannot simply be reinterpreted as an ordinary prism. ([arxiv.org](https://arxiv.org/pdf/2002.00999))

**Remaining gap.** The first proof needs the two covering paths supplied by each refined tetrahedron; it gives no cycle on the unrefined \(G(Q^*)\). The second needs the two covering facets. These hypotheses do not exhaust simple 4-polytopes: even the product of two pentagons has 25 vertices, whereas every graph constructed in Theorem 1 has even order, and each facet of the product contains only 10 vertices. Thus neither argument resolves the unrestricted conjecture.