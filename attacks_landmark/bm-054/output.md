```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The plane still requires either six or seven colours, but every finite unit-distance graph in it with at most 245,590 edges is six-colourable, improving the previous threshold by 80 edges.",
  "would_publish": false,
  "caveats": "This bounds the size of a possible seven-chromatic witness, not the chromatic number of the whole plane. The proof uses existing numerical estimates whose certificates I did not independently rerun.",
  "status_check": "partially_advanced",
  "status_sources": [
    "OpenAI, The Euclidean plane is not five-colorable, openai/math manuscript dated September 23, 2026, Theorem 1.1",
    "Charles O'Neill, Max Kirkby, Astra and Fable, Six colours suffice for every unit-distance graph with at most 10,689 vertices or 245,510 edges, preprint dated November 24, 2026, Theorems 1–3 and Proposition 25",
    "István Tomon, Geometric triangle-free graphs of large chromatic number, arXiv:2610.03517, Theorem 1.3",
    "Marijn J. H. Heule and Benjamin Przybocki, From two heptagrams to a 449-vertex 5-chromatic unit-distance graph, arXiv:2611.28518",
    "Eric W. Weisstein, Pegg-Filho Graphs, recording personal communications from Ed Pegg Jr. and Haroldo Filho, November 2026"
  ],
  "new_relative_to": "O'Neill, Kirkby, Astra and Fable, Theorem 2: their 245,510-edge guarantee becomes 245,590 for all finite unit-distance graphs in the plane and 245,631 for triangle-free ones, using the same periodic colouring and numerical estimates."
}
```

## Phase 1 — Status as of November 30, 2026

**The unrestricted problem has advanced but remains open: \(6\leq\chi(\mathbb R^2)\leq7\).** OpenAI’s September 23 manuscript states the lower bound in Theorem 1.1 for arbitrary colour classes in ZFC. I also checked the statement in its Lean source: `no_proper_five_coloring` excludes a proper colouring of \(\mathbb C\) by `Fin 5`, without a measurability hypothesis. I found no result deciding between six and seven. The seven-colour lower bound for locally finite polygonal colourings does not decide this distinction. ([github.com](https://github.com/openai/math/tree/main/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026))

The most relevant subsequent advance for the attack below is the November 24 preprint of O’Neill, Kirkby, Astra and Fable. Their Theorems 1 and 2 show that a finite seven-chromatic witness, if one exists, must have **at least 10,690 vertices and at least 245,511 edges**. Tomon’s Theorem 1.3 gives another reason to study the finite problem: any chromatic number attained by a unit-distance graph in the plane is also attained by an induced unit-distance graph of arbitrarily large prescribed girth. ([charlesponeill.com](https://charlesponeill.com/maths-releases/hadwiger-nelson/hadwiger-nelson.pdf))

The review’s 509-vertex figure is also out of date. Heule and Przybocki constructed a **449-vertex** five-chromatic graph; Pegg and Filho subsequently reported a **448-vertex** example in a November 27 personal communication recorded by Weisstein. These are witnesses against *four* colours, not against six. ([arxiv.org](https://arxiv.org/abs/2611.28518))

## Phase 2 — A stronger finite-obstruction bound

**Theorem.** Every finite unit-distance graph in \(\mathbb R^2\) with at most **245,590 edges** is six-colourable. If the graph is triangle-free, **245,631 edges** suffice for the same conclusion. The graph need not be induced.

The improvement comes from repairing **two** monochromatic edges at once. This uses a geometric fact absent from the one-edge repair: a unit-distance graph in the plane contains no \(K_4\). Indeed, the two points that complete a given unit edge to an equilateral triangle are \(\sqrt3\) apart.

### The repair inequality

Fix an assignment of six colours to a finite graph \(G\). Call a monochromatic edge *bad*, and let \(X\) count the bad edges. A vertex is *locked* if all six colours occur among its neighbours; let \(L\) count the locked vertices.

If an independent set of unlocked vertices meets every bad edge, the assignment can be repaired: give each vertex of the set a colour absent from its neighbourhood. The recoloured vertices are pairwise nonadjacent, so none of these changes interferes with another.

I claim that if \(G\) is \(K_4\)-free and not six-colourable, then **every** assignment satisfies
\[
X+L\geq 3. \tag{1}
\]
There are only two cases to check, since \(X=0\) is impossible and \(X\geq3\) suffices.

* If \(X=1\), both endpoints are locked: recolouring either unlocked endpoint would repair the assignment.
* If \(X=2\), suppose \(L=0\). If the bad edges meet, recolour their common endpoint. If they are disjoint, some endpoint of the first is nonadjacent to some endpoint of the second; otherwise the four endpoints form a \(K_4\). Those two nonadjacent endpoints form an independent set meeting both bad edges. Again the assignment is repairable.

This proves (1).

### Applying the periodic colouring

Place \(G\) in the complete periodic six-colouring of O’Neill et al. by a uniform random rotation followed by an independent uniform translation modulo its period lattice. Write \(C_v\) for the number of neighbours sharing \(v\)’s colour and \(L_v\) for its locked indicator. The two numerical inputs, from their Theorem 3 and Proposition 25 respectively, are
\[
\Pr(e\text{ is bad})\leq p=4.077146893978\cdot10^{-6},
\qquad
\mathbb E(C_v-L_v)\geq\beta\deg(v),\quad \beta=8\cdot10^{-9}.
\]
The second estimate holds for **every** arrangement of the unit edges at \(v\); no independence between the edges is assumed. ([charlesponeill.com](https://charlesponeill.com/maths-releases/hadwiger-nelson/hadwiger-nelson.pdf))

Set \(m=|E(G)|\). Since \(\sum_v C_v=2X\),
\[
\mathbb E X\leq mp,\qquad
\mathbb E L\leq 2\mathbb E X-2m\beta.
\]
If \(G\) were not six-colourable, (1) would give
\[
3\leq \mathbb E(X+L)\leq m(3p-2\beta).
\]
But, using the stated decimals as exact rationals,
\[
245{,}590(3p-2\beta)=2.999990077076171060<3.
\]
This proves the unrestricted finite bound.

### Triangle-free refinement

For a triangle-free graph that is not six-colourable, the stronger pointwise inequality is
\[
2X+3L\geq8. \tag{2}
\]
For \(1\leq X\leq2\), the bad-edge endpoints induce a triangle-free graph on at most four vertices, hence a bipartite graph. If there were at most one locked vertex, the side of a bipartition avoiding it would be an independent set of unlocked vertices meeting every bad edge. Thus \(L\geq2\).

For \(X=3\), it suffices to exclude \(L=0\). If two bad edges share a vertex \(v\), select \(v\). If the third edge does not meet \(v\), also select an endpoint of it nonadjacent to \(v\); triangle-freeness guarantees one. If instead the three bad edges form a matching, their six endpoints contain an independent triple: any vertex has either three neighbours, which are independent, or three nonneighbours, two of which must be nonadjacent and can be taken with the vertex. An independent triple meets each of the three matching edges exactly once. In both cases the assignment would be repairable. Finally, \(X\geq4\) implies (2) immediately.

Taking expectations in (2) now gives \(1\leq m(p-3\beta/4)\), whereas
\[
245{,}631(p-3\beta/4)=0.999999882714710118<1.
\]
This proves the refinement.

**What remains open.** The argument rules out finite witnesses through the stated edge counts. It neither rules out larger seven-chromatic graphs nor constructs a six-colouring of the whole plane.