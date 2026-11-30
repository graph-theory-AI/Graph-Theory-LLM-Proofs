```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I prove that for every fixed ε>0, the square of a planar graph satisfies χ(G²) ≤ max{ω(G²), (5/4+ε)Δ} + Oε(1), so a large-degree counterexample to Wegner must contain a clique within an absolute constant of the conjectured bound.",
  "would_publish": true,
  "caveats": "This is an ordinary-coloring result, not a list-coloring result. The additive constant is large, and the argument does not settle the near-extremal clique case.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Stephen G. Hartke, Sogol Jahanbekam, Brent Thomas, The chromatic number of the square of subcubic planar graphs, arXiv:1604.06504",
    "Carsten Thomassen, The square of a planar cubic graph is 7-colorable, DOI:10.1016/j.jctb.2017.08.010",
    "Frédéric Havet, Jan van den Heuvel, Colin McDiarmid, Bruce Reed, List Colouring Squares of Planar Graphs, arXiv:0807.3233",
    "Daniel W. Cranston, Bounding Clique Size in Squares of Planar Graphs, arXiv:2308.09585",
    "Zakir Deniz, A 2-distance (2Δ+7)-coloring of planar graphs, arXiv:2403.12302",
    "Jiahao Yu, Min Chen, On 2-distance (2Δ+6)-coloring of planar graphs, DOI:10.1016/j.dam.2025.12.063",
    "Boštjan Brešar, Přemysl Holub, Marko Jakovac, Petra Melicharová, Frugal coloring in planar graphs with maximum degree 4 and 5, arXiv:2610.12640"
  ],
  "new_relative_to": "Havet et al. give a (3/2+o(1))Δ list bound, and Cranston controls the clique number rather than the chromatic number. The improvement here is a clique-dependent ordinary-coloring bound with a constant additive error for each fixed ε. I do not claim priority for a degree-only 3Δ/2+O(1) bound."
}
```

## Phase 1 — Status as of November 30, 2026

I found no resolution of Wegner’s full conjecture. The ordinary \(\Delta=3\) case is proved; the conjecture dates to **1977**, not to the 2013 Open Problem Garden posting. A 2026 paper on the \(\Delta=4\) case still identifies 12 as the best unrestricted upper bound there, versus the conjectured 9. ([openproblemgarden.org](https://www.openproblemgarden.org/op/colouring_the_square_of_a_planar_graph))

There is an update to the supplied review: **Yu and Chen** give \(2\Delta+6\) for \(\Delta\ge8\), in *Discrete Applied Mathematics* 384 (2026), 256–267. **Deniz**, Theorem 1.2, gives \(2\Delta+7\) without a maximum-degree restriction. The October 8, 2026 preprint of **Brešar, Holub, Jakovac and Melicharová** proves bounds for *2-frugal* coloring; it allows a color to occur twice in a neighborhood and therefore does not establish the corresponding square-coloring bounds. ([eurekamag.com](https://eurekamag.com/research/102/896/102896477.php))

I searched for “Wegner square coloring,” “2-distance coloring,” recent papers citing the planar-square bounds, and language-model-assisted results, and checked the `openai/math` overview. The most useful AI-assisted source I found was a **November 29, 2026** draft posted under Jonathan A. Noel’s name, *Borodin’s cyclic colouring bound for large maximum face size*. Its problem is **cyclic coloring**, not Wegner’s conjecture. Its idea of distributing multigraph edges among palettes and repairing omitted conflicts motivates the proof below. I do not assume the draft’s main theorem. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

One priority qualification matters: a 2003 technical report of Andreou and Spirakis explicitly claimed \(3\Delta/2+26\) for \(\Delta>8\). I did not verify that proof. The contribution below is **not** a better value than 26; it is a bound that falls below Wegner’s target when the square does not contain a nearly extremal clique. The unrestricted asymptotic list bound and the sharp large-degree clique bound are due to Havet et al. and Cranston, respectively. ([cs.au.dk](https://www.cs.au.dk/~gerth/alcom-ft/TR/ALCOMFT-TR-03-171.html))

## Phase 2 — A clique-dependent coloring bound

**Theorem.** Let \(G\) be a finite simple planar graph of maximum degree \(\Delta\ge3\). For \(0<\varepsilon\le1/4\), let
\[
C_\varepsilon=525\left\lceil\frac{30}{\varepsilon}\right\rceil+7075.
\]
Then
\[
\boxed{\displaystyle
\chi(G^2)\le
\max\!\left\{\omega(G^2),\left(\frac54+\varepsilon\right)\Delta\right\}
+C_\varepsilon.}
\tag{1}
\]

In particular, take \(\varepsilon=1/12\). If \(\Delta\ge1{,}200{,}000\), then any counterexample to Wegner must satisfy
\[
\omega(G^2)\ge \left\lfloor\frac{3\Delta}{2}\right\rfloor+2-196075.
\tag{2}
\]
Thus even a clique deficit tending to infinity *arbitrarily slowly* suffices for the conjectured coloring bound to hold eventually.

The reason for \(5/4\) is that an odd set of at least five vertices in a multigraph of maximum degree \(\Delta\) has edge-coloring density at most \(5\Delta/4\). Only triples can exceed this. The key to the constant error in (1) is to distribute the edges of each such triple **together**, so rounding does not cost an extra color per palette on the very triples that determine the bound.

### 1. Representing square conflicts by multigraph edges

Make two copies of \(V(G)\), called *sites* and *centers*. Site \(x\) has an incidence with center \(y\) when \(xy\in E(G)\). We can designate incidences as **kept** or **rejected** so that each site keeps at most two, and each center rejects at most eight.

Indeed, for site set \(X\) and center set \(Y\), regarded as subsets of the original vertex set, the number of incidences between them is at most
\[
2(|X\setminus Y|+|Y|)+6|Y|\le 2|X|+8|Y|.
\]
The first term bounds the edges of the planar bipartite graph between \(X\setminus Y\) and \(Y\); the second bounds the directed incidences internal to \(Y\). Give each site two slots and each center eight slots. The displayed inequality is Hall’s condition for matching every incidence to a slot at one of its ends. An incidence matched at its site is kept.

Build a loopless multigraph \(M\) with one edge \(e_x\) per site \(x\). Its endpoints are the centers kept by \(x\), supplying a new private degree-one endpoint for each missing endpoint. Then \(\Delta(M)\le\Delta\). Two incident edges of \(M\) represent vertices with a common neighbor in \(G\). Thus, under the identification \(x\leftrightarrow e_x\),
\[
G^2=L(M)\cup F,
\]
where \(F\) consists of the square conflicts not represented in the line graph. We need two sparsity properties.

**(a) Every site set \(Z\) spans at most \(131|Z|\) edges of \(F\).** Direct adjacencies of \(G\) contribute at most \(3|Z|\). For a common-neighbor conflict where one site kept the witnessing center and the other was rejected there, the count is at most \(2\cdot8|Z|\).

It remains to count pairs rejected at the same center. Centers in \(Z\) witness at most \(\binom82|Z|\) pairs. For centers outside \(Z\), number the rejected incidences at each center from 1 to at most 8. Fix two slot numbers. Each outside center now witnesses at most one pair in \(Z\); the corresponding two-edge paths have distinct internal vertices outside \(Z\). Suppressing those vertices and discarding parallel edges gives a simple planar graph on \(Z\), with at most \(3|Z|\) edges. Summing over slot pairs gives the claimed coefficient
\[
3+16+28+3\cdot28=131.
\tag{3}
\]

**(b) The simple support of \(M\) has an orientation of outdegree at most four.** For a set \(R\) of real centers, the distinct pairs in \(R\) represented by sites outside \(R\) form a planar graph, by the same suppression argument. Sites in \(R\) itself contribute at most \(|R|\) additional pairs. Hence \(R\) spans at most \(4|R|\) support edges. Including private endpoints preserves this bound for every vertex set. Hall’s theorem, matching each support edge to one of four slots at its tail, gives the orientation.

### 2. Partitioning the edges without rounding losses on dense triples

For a triple \(U\subseteq V(M)\), write \(t(U)=|E(M[U])|\), counting multiplicities. Put \(T=\max_U t(U)\), taking \(T=0\) if necessary. The edges on a triple are pairwise incident, so
\[
T\le\min\!\left\{\omega(G^2),\left\lfloor\frac{3\Delta}{2}\right\rfloor\right\}.
\tag{4}
\]

Call \(U\) **heavy** if \(t(U)>5\Delta/4\). Heavy triples are vertex-disjoint. In fact, at each vertex of a heavy triple the internal degree is at least \(2t(U)-2\Delta>\Delta/2\), by summing the degrees at the other two vertices. This excludes two triples sharing just one vertex. If two distinct triples share \(u,v\), their two edge counts sum to at most \(d_M(u)+d_M(v)\le2\Delta\), excluding that case too.

Set
\[
a=\frac54+\varepsilon,\qquad
p=\left\lceil30/\varepsilon\right\rceil,\qquad
B=\max\{T,a\Delta\},\qquad m=\left\lceil B/p\right\rceil .
\]
We will use \(m\) palettes of \(p\) colors each, followed by a bounded repair palette.

Arrange \(E(M)\) into sequences as follows:

* For each heavy triple, put **all** its internal edges in one sequence.
* Orient every remaining parallel class according to (b). At each vertex put all remaining incoming edges in one sequence.
* Within every sequence, keep each parallel class consecutive. Split each sequence into successive blocks of \(m\) edges, with the last block possibly shorter.

Assign distinct labels from \([m]\) within each block. For now the assignment is arbitrary. A whole sequence of length \(h\) meets at most \(h/m+1\) blocks; a consecutive run of length \(h\) meets at most \(h/m+2\). The edges incident to any vertex \(v\) come from its incoming sequence, at most four outgoing parallel classes, and at most two classes in its unique heavy triple. Consequently they meet at most
\[
d_M(v)/m+13
\tag{5}
\]
blocks.

Let \(M_i\) consist of the edges labeled \(i\). **Each \(M_i\) is \(p\)-edge-colorable.** We use the proved Goldberg–Seymour bound: it suffices that \(\Delta(M_i)+1\le p\) and that \(2|E(M_i[W])|/(|W|-1)\le p\) for every odd \(W\) of size at least three. ([arxiv.org](https://arxiv.org/abs/1901.10316))

The available slack is
\[
p-\frac{5\Delta}{4m}\ge \frac{p\varepsilon}{a}\ge20.
\tag{6}
\]
By (5), \(\Delta(M_i)+1\le\Delta/m+14\le p\). For odd \(|W|\ge5\), its density is at most
\[
\frac54\Delta(M_i)\le\frac54(\Delta/m+13)<p.
\]
A nonheavy triple consists of at most three parallel classes, so its label-\(i\) count is at most \(5\Delta/(4m)+6\le p\). For a **heavy** triple the count is at most \(\lceil t(U)/m\rceil\le p\), because its edges constitute one whole sequence. This checks every odd set.

### 3. Choosing the labels and repairing the omitted conflicts

Form an auxiliary multigraph on the blocks, with one edge per conflict of \(F\) between their members. There are no loops: within a block, the edges of \(M\) either share a head or belong to a single triple, and in both cases are already pairwise incident.

By (3), any \(k\) blocks span at most \(131mk\) auxiliary edges. Repeated minimum-degree deletion, in reverse order, gives an ordering in which each block has at most \(262m\) conflicts with earlier blocks, counted with multiplicity.

Process blocks in this order. A uniformly random injection of the current block into \([m]\) gives each of its edges a uniform label. Hence at most \(262\) conflicts with earlier blocks have equal labels **in expectation**. Choose an injection attaining at most that many, and mark the current endpoint of every such conflict. This marks at most \(262\) edges of \(M\) in each block and covers every equal-label conflict of \(F\).

Use the \(p\)-edge-coloring of each \(M_i\) on the unmarked edges, using disjoint palettes for distinct labels. This is a valid square coloring on all unmarked sites.

For the marked edge set \(D\), (5) gives
\[
\Delta(M_D)\le262(\Delta/m+13),
\]
where \(M_D\) is the multigraph with edge set \(D\). In every subset of marked sites some site has \(F\)-degree at most \(262\), by (3), and every site has line-graph degree at most \(2\Delta(M_D)\). Reverse greedy coloring therefore colors all marked sites with at most
\[
524(\Delta/m+13)+263
\]
fresh colors. Since \(pm<B+p\) and \(\Delta/m\le p\), the total is at most
\[
B+525p+7075.
\]
Together with (4), this proves (1). \(\square\)

### What this says about a counterexample

The proof bounds \(\chi(G^2)\) in terms of **\(T\)**, not merely \(\omega(G^2)\). With \(\varepsilon=1/12\) and \(\Delta\ge1{,}200{,}000\), the term \(4\Delta/3+196075\) is below Wegner’s target. Thus a counterexample forces a triple with
\[
t(U)\ge \left\lfloor3\Delta/2\right\rfloor+2-196075.
\]
These must be three real centers: a triple containing a private endpoint spans at most \(\Delta+1\) edges. Moreover, each of its three parallel classes has size at least \(t(U)-\Delta\), since the other two classes share a vertex. In the original planar graph this gives **three vertices with disjoint sets of assigned common neighbors, at least \(\lfloor\Delta/2\rfloor+2-196075\) for each pair**. Thus the obstruction left by the proof has the three-center structure of Wegner’s sharp examples up to a constant number of missing incidences.

The coefficient \(5/4\) also has a reason independent of the proof. Replace each edge of a 5-cycle by \(s\) parallel edges and subdivide each edge once. The resulting simple planar graph has \(\Delta=2s\) and square clique number \(2s+1\): a clique of subdivision vertices corresponds to pairwise incident cycle edges, and a clique containing two original vertices can use only subdivision vertices between those two. But a color occurs on at most two of the \(5s\) subdivision vertices, so \(\chi(G^2)\ge\lceil5s/2\rceil\). In particular one cannot replace \(5/4\) by a smaller fixed coefficient and retain a constant additive error. This example also rules out the \(\omega(G^2)+1\) claim in a separate 2002 technical-report abstract. ([cs.au.dk](https://www.cs.au.dk/~gerth/alcom-ft/TR/ALCOMFT-TR-02-89.html))

**Remaining gap.** The repair palette is bounded independently of \(\Delta\), but it is an *additional* palette. When a three-center clique already uses essentially all \(\lfloor3\Delta/2\rfloor+1\) colors, the proof gives no way to fit the marked sites into those same colors. That is precisely the case one must still handle to settle the large-degree conjecture.