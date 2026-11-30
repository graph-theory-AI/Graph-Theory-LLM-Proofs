```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The conjecture holds when the vertices of degree at least four induce a 2-degenerate graph, and every plane triangulation has an explicit 5-connected triangulated refinement satisfying the conjecture.",
  "would_publish": false,
  "caveats": "The refinement changes the graph, and its coloring does not descend to the original triangulation. Neither result improves the general eight-color bound.",
  "status_check": "open",
  "status_sources": [
    "O. V. Borodin, On acyclic colorings of planar graphs, DOI:10.1016/0012-365X(79)90077-3",
    "H. A. Kierstead, B. Mohar, S. Špacapan, D. Yang, X. Zhu, The Two-Coloring Number and Degenerate Colorings of Planar Graphs, DOI:10.1137/070703697",
    "Z. Dvořák, A. Kabela, T. Kaiser, Planar graphs have two-coloring number at most 8, arXiv:1506.01412, DOI:10.1016/j.jctb.2017.12.003",
    "Y. Gu, H. A. Kierstead, S. Oum, H. Qi, X. Zhu, 3-degenerate induced subgraph of a planar graph, arXiv:2002.07984"
  ],
  "new_relative_to": "Dvořák–Kabela–Kaiser give eight colors in general; Borodin gives five for the one- and two-class conditions. The results below obtain the three- and four-class conditions with the same five colors on two classes, including 5-connected examples rather than sums along separating triangles."
}
```

## Phase 1 — Status as of November 30, 2026

I found **no resolution** of the five-color conjecture. There is, however, a correction to the May 8 review. Theorem 1 of Kierstead–Mohar–Špacapan–Yang–Zhu gives **nine** for both the two-coloring number and the degenerate list chromatic number. The improvement to **eight** is Theorem 1 of Dvořák–Kabela–Kaiser, *J. Combin. Theory Ser. B* **130** (2018), 144–157. The paragraph immediately following that theorem gives eight for degenerate list coloring as well. It is the **two-coloring number** bound that is known to be sharp; this does not rule out Borodin’s five colors. Gu et al. explicitly distinguish the open conjecture from the eight-color result in their introduction. ([sfu.ca](https://www.sfu.ca/~mohar/Reprints/Inprint/BM08_SIDMA08_Kierstead_ColoringsofPlanarGraphs.pdf))

I searched for “strong acyclic 5-coloring,” “degenerate chromatic number” with “planar” and “Borodin,” and papers citing the two-coloring-number results, including searches restricted to after May 8, 2026. I also checked the `openai/math` overview and searched for papers crediting a language model. Two recent hits illustrate the distinction: Zhou’s paper citing Kierstead et al. treats diagonal coloring and facial sums, and Noel’s model-assisted counterexample treats **list total coloring**. Neither concerns degeneracy of unions of vertex color classes. I found no post-review advance on the stated conjecture. ([github.com](https://github.com/openai/math/blob/main/overview.tex?utm_source=chatgpt.com))

## Phase 2 — Two partial results

Call a coloring **strong** if it satisfies the question for \(1\le k\le4\). In particular, no condition is imposed on the union of all five classes. This is the strong acyclic coloring formulation used by Borodin. ([sciencedirect.com](https://www.sciencedirect.com/science/article/pii/S0012365X12005031/pdf))

### 1. Localizing every three-color obstruction

**Theorem 1.** Every finite simple planar graph \(G\) has an acyclic five-coloring in which every subgraph of minimum degree at least three using at most three colors lies entirely in
\[
H=G[\{v:\deg_G(v)\ge4\}].
\]
Consequently, if \(H\) is 2-degenerate, then \(G\) has a strong five-coloring.

**Proof.** Let \(D\) be the set of vertices of degree exactly three. Choose one representative from every component of \(G[D]\). The representatives are independent. At each representative \(v\), add any missing edges among its three neighbors, making \(N[v]\) a \(K_4\). This can be done planarly: draw the three sides of the neighbor triangle in a thin neighborhood of the three edges at \(v\). Distinct chosen stars share no edge, and at a shared endpoint the drawings use separate sectors. Suppress duplicate edges.

Apply Borodin’s acyclic five-color theorem to the resulting simple planar graph and restrict the coloring to \(G\). In particular, each chosen \(N[v]\) has four distinct colors. ([sciencedirect.com](https://www.sciencedirect.com/science/article/pii/S0012365X12005031/pdf))

Now let \(F\subseteq G\) have minimum degree at least three. If \(F\) contains a vertex \(u\) of \(D\), it contains **all** of \(u\)’s neighbors. Iterating along paths of \(G[D]\), it contains the representative of \(u\)’s component and all three neighbors of that representative. Thus \(F\) uses at least four colors. This proves the localization claim.

If \(H\) is 2-degenerate, it cannot contain a three-color obstruction. Moreover, *any* subgraph of minimum degree at least four would lie in \(H\), so there is no four-color obstruction either. Properness and acyclicity already handle one and two colors. \(\square\)

The five here is sharp even for this class: the 2-degenerate bipartite planar examples of Kostochka and Mel’nikov already require five colors merely for acyclicity. ([kostochk.web.illinois.edu](https://kostochk.web.illinois.edu/docs/2000/JLMS1999BorWoo.pdf))

### 2. A five-color construction for 5-connected triangulations

**Theorem 2.** Every finite simple sphere triangulation \(T\) has a 5-connected triangulated refinement \(R(T)\) with a strong five-coloring. Each original edge becomes a path of length four.

The key is a disk whose interior can be peeled **without deleting any boundary vertex**. This is what makes it possible to color many disks independently, even when their boundaries overlap.

**Disk lemma.** Let \(n\ge8\) be divisible by four. Take a boundary cycle \(b_0,\ldots,b_{n-1}\), an inner cycle \(x_0,\ldots,x_{n-1}\), and a hub \(p\). Join \(x_i\) to \(b_i,b_{i+1},p\), with indices modulo \(n\). Use the palette \(\mathbb Z_4\cup\{*\}\). Suppose the boundary has color \(i+2\bmod4\) at \(b_i\), except that one \(b_j\) has color \(*\). Set
\[
c(x_i)=i\bmod4,\qquad c(p)=*.
\]
For every set \(S\) of \(k\le4\) colors, all interior vertices of colors in \(S\) can be deleted at current degree at most \(k-1\) in the \(S\)-induced graph, with the boundary held fixed.

**Proof.** The coloring is proper. The useful invariant is that
\[
x_i,\quad x_{i+1},\quad b_i,\quad b_{i+1}
\]
have pairwise distinct colors, including at the exceptional boundary position. Thus, once \(x_{i-1}\) and the hub are absent, \(x_i\) has at most \(k-1\) remaining neighbors of colors in \(S\).

If \(*\notin S\), the hub is absent. A gap in the selected inner cycle lets us delete each consecutive run in increasing index order. The only gapless case is \(S=\mathbb Z_4\). Then \(x_j\) has degree at most three because \(b_j\) and \(p\) are absent. Delete \(x_j\) to create the gap.

If \(*\in S\), put \(t=k-1\). Every selected run of inner vertices has length at most \(t\): the inner colors repeat with period four and at most three of them are selected. At most one run meets \(\{x_{j-1},x_j\}\), since these two vertices are consecutive. Delete all other runs in increasing index order while retaining the hub. At each deletion the possible remaining neighbors are
\[
x_{i+1},\ b_i,\ b_{i+1},\ p,
\]
whose colors are distinct and different from \(c(x_i)\): neither boundary neighbor is the exceptional \(b_j\). The hub now has at most \(t\) surviving neighbors, all in the one remaining run. Delete the hub, then that run by the invariant. \(\square\)

**Construction of \(R(T)\).** Take the barycentric subdivision of \(T\), with vertex types \(A,B,C\) for original vertices, edge midpoints, and face centers. Every small face has types \(ABC\). Replace its edges consistently across the whole graph by paths with the following color sequences, endpoints included:
\[
\begin{array}{c|c}
\text{edge direction}&\text{color sequence}\\ \hline
A\to B&0,\ *,\ 2\\
B\to C&2,\ 3,\ 0\\
C\to A&0,\ 1,\ 2,\ 3,\ 0 .
\end{array}
\]
Call this subdivided graph the skeleton. It is 2-degenerate: a subgraph containing a path-interior vertex has a vertex of degree at most two, and the old skeleton vertices are independent. Its coloring is acyclic because every cycle traverses a whole replacement path, and every such path uses at least three colors. Hence the skeleton coloring is strong.

Each small face now has the boundary word
\[
0,\ *,\ 2,\ 3,\ 0,\ 1,\ 2,\ 3.
\]
This is exactly the disk lemma’s pattern up to cyclic indexing. Fill every face with that disk. For each fixed \(S\), peel all disk interiors first, then the skeleton. This proves the coloring assertion. An original edge of \(T\) consists of two \(AB\) paths, giving the claimed length four.

**Connectivity.** The skeleton has girth at least six and its facial boundaries are induced cycles. All triangles of the refinement are facial, and there is no induced 4-cycle, as follows.

* Within one disk, the annulus on the \(b_i,x_i\) is the square of the 16-cycle in alternating boundary–inner order. A cycle of length at most four takes steps of length at most two, so one can cut the cyclic order at a gap traversed by none of its steps. In the resulting linear order, the two cycle neighbors of its least vertex are adjacent. Thus its triangles are elementary annular faces and its 4-cycles have chords. A triangle through the hub is also facial. In a 4-cycle through the hub, either the opposite vertex is an \(x_i\), giving a hub chord, or it is a \(b_i\), whose two inner neighbors are adjacent.
* A cycle of length at most four visiting interiors of two disks must alternate two interior vertices with two skeleton vertices. Those skeleton vertices are consecutive on a disk boundary, hence give a chord. If it visits just one disk interior but also a skeleton vertex outside that disk, its excursion through the interior must likewise be a two-edge path between consecutive boundary vertices, again giving a chord.

A minimal vertex cut in a simple sphere triangulation induces a chordless separating cycle. The two checks therefore give 5-connectivity. In fact every \(x_i\) has degree five. ([gyu.people.wm.edu](https://gyu.people.wm.edu/Linkage%20for%20the%20diamond%20and%20the%20path%20with%20four%20vertices.pdf))

This family is distinct from the earlier triangular-face gluing construction: its graphs have no separating triangle, yet contain subdivisions of arbitrary plane triangulations. The limitation is equally explicit: **all original vertices of \(T\) receive color \(0\)**. The proof colors the refinement, not the graph obtained by contracting its edge paths. There is no resulting general five-color proof or counterexample.