```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I obtain integer-coordinate, integer-edge-length drawings for every planar graph of treewidth at most 5, every capped antiprism, and every simple planar graph on at most 15 vertices.",
  "would_publish": true,
  "caveats": "The treewidth and small-order deductions use Kintali's November 2026 quadrilateral theorems as preprint inputs; the capped-antiprism proof does not. None of the arguments handles arbitrary degree-five insertions.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Shiva Kintali, On the Harborth Conjecture. Part I. Quadrilaterals, arXiv:2607.02535v3",
    "Aaron Büngener, Henry Förster, Stephen Kobourov, Jacob Miller, Johannes Zink, Embedding Trees and Cactus Graphs with Integer Edge Lengths on a Compact Integer Grid, arXiv:2509.04168v2",
    "Daniel J. Chang, Timothy Sun, Harborth's Conjecture for 4-Regular Planar Graphs, DOI:10.4230/LIPIcs.GD.2024.38"
  ],
  "new_relative_to": "Kintali's Theorems 3.1 and 5.1 give local quadrilateral insertions. I derive an excluded-icosahedron-minor theorem for triangulations and a width-five existence result, beyond the planar 3-tree case. A separate reflection construction treats an infinite family of minimum-degree-five triangulations, extending beyond the known icosahedron example."
}
```

## Phase 1 — Status as of November 30, 2026

**I found recent advances, but no verified resolution of the general conjecture.** The most consequential update is Shiva Kintali’s arXiv:2607.02535v3, revised **November 8, 2026**. The precise statement matters: for a simple quadrilateral with rational coordinates, rational sides and a rational-length interior diagonal, Theorem 3.1 gives an insertion point **on that diagonal** if no three vertices are collinear. In the three-collinear case, Theorem 5.1 gives insertion points **in the interior**, not necessarily on the diagonal; indeed the diagonal can fail. These results cover the whole degree-four insertion step. Theorem 1.26 is conditional on a pentagon statement, not a proof of Harborth’s conjecture. ([arxiv.org](https://arxiv.org/abs/2607.02535v3))

There is also a **September 25, 2026** update by Büngener, Förster, Kobourov, Miller and Zink: their integer grids have side length \(O(n\log n)\) for trees and \(O(n^2\log n)\) for cacti, with integer edge lengths. An older correction to the supplied review is that Chang and Sun’s 2024 Theorem 1 covers **all** 4-regular planar graphs for the edge-length conjecture; the nonregular maximum-degree-four result and the 4-regular result should not both be attributed to Benediktovich. ([arxiv.org](https://arxiv.org/abs/2509.04168v2))

I searched under *Harborth*, *Kleber*, *integral Fáry embedding*, the titles of the graph-drawing papers, and *pentagon insertion*, including date-restricted and AI-related searches. I checked the `openai/math` results index. Kintali explicitly describes using AI and separately announced work on pentagons; I could verify the announcement and the existence of a manuscript file, but not a general pentagon theorem from it. I also checked a nominal “Theorem 33” in §2.101 of *Fundamental theory of information technology*: its argument does not connect its elliptic-curve assertion to an embedding of the given graph. I do not count it as a solution. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

## Phase 2 — Two ways to get past the known graph classes

Call a crossing-free straight-line drawing **rational** if both its vertex coordinates and its edge lengths are rational. One common scaling then makes all of them integers. The results below concern this stronger version.

### 1. Triangulations without an icosahedron minor

Let \(I\) be the icosahedral graph.

**Theorem 1.** Let \(T\) be a simple plane triangulation with no \(I\)-minor, and let \(F\) be its outer face. Any placement of \(F\) as a nondegenerate triangle with rational coordinates and rational side lengths extends to a rational drawing of \(T\) with the given embedding.

The key is to find a low-degree vertex **off the prescribed face**. Knowing merely that \(T\) has a low-degree vertex would not suffice.

**Rooted low-degree lemma.** If \(|V(T)|>3\), some vertex outside \(V(F)\) has degree at most four.

*Proof.* Suppose every vertex outside \(F\) has degree at least five. Take a tetrahedron on the sphere and fill each of its four faces with a separate copy of the triangulated disk \(T\), identifying the boundary with \(F\). Every tetrahedron vertex acquires at least one new neighbor from each incident face: a boundary vertex of \(T\) has degree at least three and only two other boundary vertices are available. Thus the resulting simple planar graph has minimum degree at least five.

By Mader’s theorem, every planar graph of minimum degree five contains \(I\) as a minor. But our graph was assembled by gluing \(I\)-minor-free graphs along triangles. Such a gluing cannot create the 4-connected minor \(I\). Indeed, in a minor model at most three branch sets meet a gluing triangle. The other branch sets must all be on the same side, since deleting the corresponding at most three vertices leaves \(I\) connected. Restrict the model to that side: excursions of a branch set through the other side can be replaced by edges of the gluing clique, as can any lost adjacency between two branch sets meeting the clique. This gives the minor in one summand, a contradiction. ([link.springer.com](https://link.springer.com/article/10.1007/BF01350657))

*Proof of Theorem 1.* Induct on \(|V(T)|\), leaving the outer triangle fixed. The three-vertex case is the prescribed placement. Choose an interior vertex \(v\) by the lemma.

* If \(\deg v=3\), delete it. In the inductive drawing, its old location is a triangular face. The rational-triangle theorem of Almering–Berry gives a point in that face at rational distances from its three corners. Its coordinates are rational: subtracting pairs of squared-distance equations gives two independent rational linear equations. ([matwbn.icm.edu.pl](https://matwbn.icm.edu.pl/ksiazki/aa/aa62/aa6246.pdf))
* If \(\deg v=4\), write its neighbors in cyclic order as \(a,b,c,d\). At least one of \(ac,bd\) is absent: if both existed, they would join alternating boundary points in the disk complementary to the star of \(v\). Say \(ac\) is absent. Delete \(v\) and draw \(ac\) topologically in the hole. The new triangulation
  \[
  T'=(T-v)+ac
  \]
  is a **minor** of \(T\): contract \(va\) and suppress duplicates. Thus the induction hypothesis applies. In its drawing, the two faces incident to \(ac\) form a simple quadrilateral with the required rational sides and rational interior diagonal. Remove \(ac\). If there is no collinear triple, apply Kintali’s Theorem 3.1. Otherwise the region is a triangle with one side subdivided, and \(ac\) joins the subdivision vertex to the opposite corner, exactly the fifth rational length required by Theorem 5.1. In either case the four open spokes lie in the face interior and meet no boundary vertex. Two spokes cannot overlap, since then the nearer endpoint would lie in the other open spoke. ([arxiv.org](https://arxiv.org/html/2607.02535v3))

These insertions restore the original cyclic orders without moving any old vertex. This proves the theorem. Notice that no pentagon conjecture was used.

**Corollary 1. Every simple planar graph of treewidth at most five has a rational drawing.** In particular, this includes every 2-outerplanar graph.

Here are the details of the cutoff **five**. The graph \(I\) has poles \(N,S\), two 5-cycles \((a_i)\), \((b_i)\), edges \(Na_i,Sb_i\), and edges \(b_i a_i,b_i a_{i+1}\), with indices modulo five. I claim \(\operatorname{tw}(I)\ge6\). In a width-five elimination order each eliminated vertex must have current degree at most five, with its remaining neighbors then completed to a clique. By symmetry eliminate \(N\) first. The following are all possible continuations up to symmetry:

| Already eliminated | Remaining vertices of degree at most five |
|---|---|
| \(N\) | \(S,b_0,b_1,b_2,b_3,b_4\) |
| \(N,S\) | none |
| \(N,b_0\) | \(b_2,b_3\) |
| \(N,b_0,b_2\) | none |

For example, eliminating \(N\) makes the \(a\)-cycle a clique; eliminating \(b_0\) then fills the clique on \(S,b_1,b_4,a_0,a_1\). The two choices in the third row are interchanged by reflection. Thus no width-five order exists. ([cgi.di.uoa.gr](https://cgi.di.uoa.gr/~sgk/teaching/GT/Bodlaender98-bt.pdf))

Now use the Biedl–Ruiz Velázquez augmentation theorem: a simple planar graph on at least four vertices of treewidth \(k\) has a planar triangulated supergraph on the same vertices of treewidth at most \(\max(3,k)\). For \(k\le5\) this triangulation excludes \(I\), by minor-monotonicity of treewidth. Apply Theorem 1 with a \(3\)-\(4\)-\(5\) outer triangle, then erase the added edges. Smaller graphs are immediate. The 2-outerplanar assertion follows from Bodlaender’s \(3k-1\) bound for \(k\)-outerplanar graphs. This is an **existence** result, not an approximation or grid-size bound. ([arxiv.org](https://arxiv.org/abs/1505.04235))

### 2. A reflection construction that works even at minimum degree five

Here is a separate construction **independent of Kintali’s quadrilateral theorems**. It uses reflection to turn four off-axis distance requirements into two, without perturbing away the reflection.

**Reflection lemma.** Suppose a graph has a reflection-symmetric straight-line plane drawing. Put the axis at \(x=0\); let \(A\) be its axis vertices and \(R\) its vertices in \(x>0\). Suppose there is a subset \(A_0\subseteq A\) and an ordering of \(R\) such that:

1. Each vertex of \(R\) has at most three neighbors among \(A_0\) and the earlier vertices of \(R\). If it has three, they are not all in \(A_0\).
2. Each vertex of \(A\setminus A_0\) has at most two neighbors in \(R\).

Then the drawing, in these coordinates, can be approximated arbitrarily closely by reflection-symmetric rational drawings.

*Proof.* Two density facts enter, one in the plane and one on the axis.

First, for any three noncollinear rational points, the points at rational distances from all three are dense in the plane, by Corvaja–Turchet–Zannier. They themselves have rational coordinates by subtraction of squared distances. For fewer centers one can adjoin dummy rational centers to obtain a noncollinear triple. ([link.springer.com](https://link.springer.com/article/10.1007/s10711-025-01019-0))

Second, fix rational points \(U=(a,b),V=(c,d)\) with \(a,c>0\). To put \((0,t)\) at rational distances from both, set
\[
\alpha=(t-b)/a,\qquad \beta=(d-t)/c,\qquad
s=a/c,\qquad r=(d-b)/c.
\]
The conditions are \(s\alpha+\beta=r\) and \(1+\alpha^2,1+\beta^2\) both rational squares. Love’s detour theorem and its real-density consequence say that the allowable \(\alpha\), hence the allowable rational \(t\), are dense provided
\[
r\ne0,\qquad s\ne\pm1,\qquad 4r^2s\ne\pm(1-s^2)^2.
\]
For a single off-axis center one may adjoin a generic rational second center. ([arxiv.org](https://arxiv.org/pdf/2310.02534))

To apply these facts sequentially, first choose small open neighborhoods for the right-half positions and open intervals for the axis positions. Make them small enough that **every** choice in them, reflected to the left, preserves the embedding. They can also be chosen so that every triple needed in step 1 is noncollinear and every pair needed in step 2 avoids the exceptional detour equations. Indeed, before imposing any length conditions the right-half positions vary independently in two dimensions and the axis ordinates independently in one. Each forbidden equality is a proper polynomial condition in those variables; the qualification in condition 1 rules out forced collinearity.

Place \(A_0\) rationally in its intervals. Place \(R\) in order by plane density, then \(A\setminus A_0\) by axis density, always within the chosen neighborhoods. Reflect \(R\). Axis-to-axis lengths are rational; an edge from a point to its own reflection has length twice its rational abscissa. These are the only possible edges directly between the two open half-planes: any other such edge would intersect its distinct reflected edge on the axis. This accounts for every edge. \(\square\)

**Corollary 2. Every capped antiprism has a rational drawing.** In particular, there is an infinite family of triangulations of minimum degree five covered by the reflection construction but not by Theorem 1.

For clarity, define \(R_m\), \(m\ge5\), by a belt \(z_0,\ldots,z_{2m-1}\) with edges between indices at cyclic distance one or two. Add a pole \(N\) adjacent to the even vertices and a pole \(S\) adjacent to the odd vertices. The belt triangulates the annulus between the even and odd cycles, and the poles triangulate the caps. The smaller cases \(m=3,4\) already have the same construction below. The case \(R_5=I\) has known integer-edge drawings; it is the entire family, not that individual example, that is relevant here. ([dmlett.com](https://www.dmlett.com/archive/v6/DML21_v6_pp60-67.pdf))

Use the reflection \(z_j\leftrightarrow z_{-j}\), fixing the poles. To obtain an initial symmetric drawing, prescribe the face \(S z_{-1}z_1\) as an isosceles outer triangle and use Tutte’s barycentric embedding with equal weights. Uniqueness forces the reflection symmetry. Taking \(z_1\) on the right, the right-half vertices are \(z_1,\ldots,z_{m-1}\): successive edges of this path cannot cross the axis without meeting their reflections. ([eecs.harvard.edu](https://www.eecs.harvard.edu/~sjg/papers/tutte.pdf))

Take \(A_0=\{N,S\}\) and place the right-half vertices in increasing index order. Each sees at most its two immediate predecessors and one pole. The two deferred axis vertices \(z_0,z_m\) each see only two right-half vertices. The reflection lemma applies. For \(m\ge5\), the minimum degree is five, so Mader’s theorem ensures that these triangulations do have an \(I\)-minor. ([citeseerx.ist.psu.edu](https://citeseerx.ist.psu.edu/document?doi=ae4dde66a8ff37a531cf99712e8553a263608f79&repid=rep1&type=pdf))

### 3. Small-order consequence: every graph on at most 15 vertices

It suffices to consider triangulations. For a triangulation \(T\) of the sphere, call a face *available* if some rational drawing of \(T\) has that face outermost. We do not prescribe its shape. The degree-three or degree-four reduction in Theorem 1 has the following useful consequence **without any minor exclusion**:
\[
\#\{\text{available faces of }T\}
\ \ge\
\#\{\text{available faces of the reduced }T'\}-2.
\]
In fact, every available face of \(T'\) except the one or two faces used for reinsertion survives as an available face of \(T\). This avoids the error of performing a valid arithmetic insertion on the wrong side of the outer face. ([arxiv.org](https://arxiv.org/html/2607.02535v3))

The finite classification input is Brinkmann and McKay, *Construction of planar triangulations with minimum degree 5*, Table 1. At orders \(12,13,14,15\) the numbers of such triangulations up to isomorphism are respectively **\(1,0,1,1\)**. I use their published enumeration, not a new computational run. ([users.cecs.anu.edu.au](https://users.cecs.anu.edu.au/~bdm/plantri/min5paper_sc.pdf))

* **Through order 12:** Every triangulation is \(I\)-minor-free except \(I\) itself: at order 12 an \(I\)-minor would already have to be a spanning subgraph with all 30 edges. Thus every face is available, by Theorem 1 or, for \(I\), by Corollary 2 and face transitivity.
* **Order 13:** There is always a degree-three or degree-four reduction. A triangulation on 12 vertices has 20 faces, so at least 18 faces are available after reinsertion.
* **Order 14:** A reducible triangulation has at least 16 available faces. The unique minimum-degree-five triangulation is \(R_6\), since \(R_6\) has the right order and degrees. It has at least six available faces: rotate the bottom cap face used in Corollary 2 around the belt.
* **Order 15:** A reducible triangulation therefore has at least four available faces. It remains to treat the unique minimum-degree-five triangulation.

For that last graph, start with \(R_6\) and split \(N\) into adjacent vertices \(P,Q\), giving them belt neighbors
\[
N_{\rm belt}(P)=\{z_0,z_2,z_4,z_6\},\qquad
N_{\rm belt}(Q)=\{z_6,z_8,z_{10},z_0\}.
\]
This splits the fan over the even hexagon along its two opposite vertices \(z_0,z_6\). It is a triangulation: the two faces incident to \(PQ\) have third vertices \(z_0,z_6\), and the remaining cap faces follow the two boundary arcs. Both new vertices have degree five, the two common neighbors gain one degree, and no other degree decreases. Thus this is the enumerated graph.

The reflection \(j\mapsto6-j\pmod {12}\) fixes \(P,Q,S,z_3,z_9\). Use \(Pz_2z_4\) as the symmetric outer face for a Tutte drawing. The right-half vertices can be taken as \(z_4,z_5,z_6,z_7,z_8\). Take \(A_0=\varnothing\) and use that order. Each has at most two predecessors. The right-half neighbors of the five fixed vertices, in the order just listed for the fixed vertices, have index sets
\[
\{4,6\},\quad \{6,8\},\quad \{5,7\},\quad \{4,5\},\quad \{7,8\}.
\]
Thus the reflection lemma applies to the last case as well.

**Conclusion.** Taking the cited quadrilateral theorems as input, a counterexample to Harborth’s conjecture would have to have **at least 16 vertices and treewidth at least 6**. If sought among triangulations, it must also contain an icosahedron minor. The remaining gap is not the icosahedron itself: it is how to handle minimum-degree-five triangulations without a usable symmetry or some other way of controlling the fifth distance.