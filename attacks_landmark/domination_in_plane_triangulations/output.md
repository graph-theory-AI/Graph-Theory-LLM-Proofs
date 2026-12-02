```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I prove that a plane triangulation has four disjoint dominating sets if every face meets a vertex belonging to a K4, and obtain a separate 4n/15 bound for recursive Eulerian triangulations.",
  "would_publish": false,
  "caveats": "The face condition is sufficient, not necessary; neither result settles the unrestricted conjecture.",
  "status_check": "open",
  "status_sources": [
    "L. R. Matheson and R. E. Tarjan, Dominating Sets in Planar Graphs, DOI 10.1006/eujc.1996.0048",
    "A. B. G. Christiansen, E. Rotenberg and D. Rutschmann, Triangulations Admit Dominating Sets of Size 2n/7, arXiv:2310.11254, DOI 10.1137/1.9781611977912.47",
    "P. Francis, A. M. Illickan, L. M. Jose and D. Rajendraprasad, Face-hitting Dominating Sets in Planar Graphs, arXiv:2403.02808",
    "J. Renders, S. Tokunaga and C. T. Zamfirescu, Domination of Triangulated Discs and Maximal Outerplanar Graphs, DOI 10.1016/j.amc.2024.128648",
    "F. Botler, C. G. Fernandes and J. Gutiérrez, Independent Dominating Sets in Planar Triangulations, arXiv:2308.02754, DOI 10.37236/12548",
    "T. Biedl, Face-hitting dominating sets in planar graphs: Alternative proof and linear-time algorithm, arXiv:2508.11444, DOI 10.46298/dmtcs.17747",
    "P. Bose, V. Dujmović, H. Houdrouge, P. Morin and S. Odak, Connected Dominating Sets in Triangulations, arXiv:2312.03399v3",
    "H. Kwon, B. Park and Y. Sano, Total dominating sets and four-colorings of planar triangulations, arXiv:2611.00572"
  ],
  "new_relative_to": "The face criterion gives n/4 rather than the general 2n/7, and guarantees four dominating color classes rather than merely three colors in each open neighborhood. For recursive Eulerian triangulations, a complementary estimate to Botler–Fernandes–Gutiérrez's Claim 14 gives the uniform ordinary-domination bound 4n/15."
}
```

## Phase 1 — Status as of November 30, 2026

I found no resolution and no improvement on the **unrestricted** bound \(\gamma(G)\le\lfloor 2n/7\rfloor\) for \(n>10\), which is Corollary 1.1 of Christiansen–Rotenberg–Rutschmann. The conjecture dates to Matheson and Tarjan’s **1996** paper; May 4, 2009 is the date of the Open Problem Garden posting. ([backend.orbit.dtu.dk](https://backend.orbit.dtu.dk/ws/portalfiles/portal/356869036/1.9781611977912.47.pdf))

Two results omitted from the supplied review are relevant. Francis–Illickan–Jose–Rajendraprasad proved \(\gamma(G)\le (n-\alpha(G))/2\), where \(\alpha(G)\) is the independence number. Renders–Tokunaga–Zamfirescu, Proposition 4, found exactly six exceptions to \(\lfloor n/4\rfloor\) through order 21: one at order 6, two at order 7, and three at order 11. These are not counterexamples to the sufficiently-large-order statement. ([arxiv.org](https://arxiv.org/abs/2403.02808))

The most relevant post-review preprint I found is Kwon–Park–Sano. Their Theorem 1.5 guarantees a possibly improper four-coloring with at least three colors in every **open** neighborhood. This does not guarantee four colors in every **closed** neighborhood: the vertex’s own color may already occur on a neighbor. Their Theorem 1.2 disproves a different conjecture about total dominating sets. Biedl’s August 2026 publication gives a linear-time face-hitting algorithm, and the November 3 revision by Bose et al. bounds **connected** domination by \(10n/21\); neither lowers the unrestricted ordinary-domination bound. ([arxiv.org](https://arxiv.org/abs/2611.00572))

I searched for “Matheson Tarjan” with “triangulations,” “domination number,” “proof,” “counterexample,” and language-model terms; searched for work citing the \(2n/7\) paper; and checked the OpenAI math release overview and history for “Matheson” and “triangulation.” I found no matching AI resolution. A June 2026 note on this precise problem explicitly says it does not prove the conjecture. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

## Phase 2 — A face condition giving the exact \(n/4\) bound

Let \(K(G)\) be the set of vertices that belong to at least one copy of \(K_4\). All triangulations below are simple, and the outer face counts as a face.

**Theorem 1.** If \(G\) is a plane triangulation on \(n\ge4\) vertices and \(K(G)\) meets every face, then \(V(G)\) can be partitioned into four dominating sets. In particular,
\[
\gamma(G)\le \lfloor n/4\rfloor.
\]

The point is that the vertices **outside** \(K(G)\) need not have nonbipartite neighborhoods. The proof coordinates the coloring at vertices having only two neighbors in \(K(G)\).

### Proof

Write \(C=K(G)\) and \(R=V(G)\setminus C\). We seek a coloring in which every closed neighborhood contains all four colors. Properness on \(G[C]\) is sufficient for the vertices of \(C\), since each lies in a \(K_4\) entirely contained in \(C\).

For \(v\in R\), put \(d_C(v)=|N(v)\cap C|\). Every degree-three vertex belongs to a \(K_4\), so \(v\) has degree at least four. No two \(R\)-neighbors are consecutive around \(v\), since they would form a face disjoint from \(C\). Consequently \(d_C(v)\ge2\). Set
\[
P=\{v\in R:d_C(v)=2\},\qquad Q=R\setminus P.
\]
Every \(x\in P\) has degree exactly four, with its two \(C\)-neighbors alternating with its two \(R\)-neighbors. In particular, **both** its \(R\)-neighbors are adjacent to **both** its \(C\)-neighbors.

**First round of flips.** Flip every \(R\)-\(R\) edge to the diagonal joining the third vertices of its two incident faces. These third vertices are distinct and belong to \(C\). The flips can be made simultaneously: no face contains two edges being flipped. We permit parallel edges in the auxiliary plane graph. Around each \(y\in Q\), its \(d_C(y)\) original \(C\)-neighbors now form the rim of a wheel centered at \(y\). The two \(C\)-neighbors of every \(x\in P\) are now adjacent as well.

We want each wheel at \(y\in Q\) to have an odd rim. For even \(d_C(y)\), we will omit one spoke. The choices must satisfy the following condition:
\[
\tag{*}
\begin{gathered}
\text{For every isolated vertex \(x\) of \(G[P]\), at least one of its two}\\
\text{\(Q\)-neighbors retains the spokes to both \(C\)-neighbors of \(x\).}
\end{gathered}
\]

**Choosing the omitted spokes.** Form a multigraph on \(Q\) with one edge for every isolated \(x\in G[P]\), joining its two \(Q\)-neighbors. At an endpoint \(y\), this edge occupies a particular *gap* between consecutive \(C\)-neighbors of \(y\): the gap containing \(x\) in the original embedding. The ends of that gap are exactly the two \(C\)-neighbors of \(x\). Each gap holds at most one such edge.

Fill every unused gap with a dummy pendant edge. At a vertex with an even number \(d\) of gaps, we have \(d\ge4\). Number its gaps cyclically and pair their incidences: pair \(1\) with \(3\), \(2\) with \(4\), and pair the rest arbitrarily. Leave incidences at odd-degree vertices and dummy endpoints unpaired. These pairings decompose the edges into trails and circuits; orient each consistently.

At an even vertex, exactly half the incidences are incoming. They cannot alternate incoming and outgoing around the vertex, since incidences \(1\) and \(3\) have opposite directions. Thus two consecutive gaps are incoming. Omit the spoke between those two gaps. At an odd vertex omit nothing.

A genuine edge representing \(x\) can lose a bordering spoke only at an endpoint where that edge is incoming. It cannot be incoming at both ends. This proves \((*)\).

**Coloring.** At each even wheel, flip the omitted spoke to the edge joining its predecessor and successor on the rim. These are distinct vertices, and the flips at different centers use disjoint face interiors. Each \(y\in Q\) now has an odd rim, all of whose vertices are genuine neighbors of \(y\) in \(G\).

Properly four-color the resulting loopless plane multigraph, ignoring parallel multiplicities. Each \(y\in Q\) sees the three colors other than its own on its odd rim. Every vertex of \(C\) sees all four colors in its original closed neighborhood, since no edge of \(G[C]\) was removed. It remains only to recolor \(P\). ([lix.polytechnique.fr](https://www.lix.polytechnique.fr/~werner/PI-4C/robertson.pdf))

* If \(x\) is isolated in \(G[P]\), its two \(C\)-neighbors have distinct colors. By \((*)\), one of its \(Q\)-neighbors has a color different from both. Give \(x\) the fourth color.
* If \(T\) is a nonsingleton component of \(G[P]\), all its vertices have the **same pair** of \(C\)-neighbors: this holds across each edge of \(T\) by the degree-four alternation above. Use the other two colors on \(T\), bipartitioning a spanning tree. Every vertex of \(T\) then has a neighbor in \(T\) of the opposite color.

The recoloring does not affect the witnesses already established for \(C\) and \(Q\). Every original closed neighborhood now contains all four colors, proving the theorem. \(\square\)

For example, take a bipyramid over an \(m\)-cycle, \(m\ge5\), and insert a degree-three vertex in each of the two faces incident with one rim edge. Both poles now belong to \(K_4\)'s, so \(K(G)\) meets every face. Yet the other \(m-2\) rim vertices all have open neighborhood \(C_4\). Thus the criterion allows both unbounded maximum degree and unboundedly many bipartite open neighborhoods.

### A quantitative consequence for arbitrary triangulations

Let \(s(G)\) be the minimum number of faces one can mark so that every face disjoint from \(K(G)\) shares a vertex with a marked face. Then
\[
\boxed{\displaystyle \gamma(G)\le\left\lfloor\frac{n+s(G)}4\right\rfloor.}
\]

Indeed, insert one new vertex into each marked face and join it to the three corners. In the enlarged triangulation, every marked face’s corners now belong to a \(K_4\), so Theorem 1 applies. Project its smallest dominating set back to \(G\) by replacing each selected new vertex by any corner of its face. This loses no domination of an original vertex, since the three corners are pairwise adjacent. In particular, the unrounded estimate improves on \(2n/7\) whenever \(s(G)<n/7\).

## A complementary bound for recursive Eulerian triangulations

The face criterion gives nothing directly for \(K_4\)-free graphs. Here is a separate estimate for one such family. A *recursive Eulerian triangulation* is obtained by gluing octahedra successively along facial triangles. This is the class studied by Botler–Fernandes–Gutiérrez. ([combinatorics.org](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v31i2p12/pdf/))

**Theorem 2.** Let \(G\) be a recursive Eulerian triangulation on \(n\ge9\) vertices, \(p\) of which have degree four. Then
\[
\gamma(G)\le
\left\lfloor\min\left\{\frac{n+p}{6},\frac{2(n-p)}3\right\}\right\rfloor
\le \left\lfloor\frac{4n}{15}\right\rfloor.
\]
In particular, the conjectured \(n/4\) bound holds if \(p\le n/2\) or \(p\ge5n/8\).

**Proof.** The first term is already known: Claim 14 of Botler–Fernandes–Gutiérrez proves it even for independent domination. The new estimate is the second term. ([combinatorics.org](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v31i2p12/pdf/))

Properly three-color \(G\), extending across each glued octahedron by giving opposite vertices the same color. Call a vertex *high* if its degree exceeds four. Since there are at least two octahedra, **each octahedral piece has a gluing triangle**. All three vertices of that triangle are high: each has neighbors in both pieces in addition to the other two vertices of the triangle.

Choose any two of the three colors and take only the high vertices of those colors. This dominates every piece. Indeed, two vertices of its gluing triangle are selected, and any two vertices of a facial triangle dominate the whole octahedron: each vertex outside the triangle misses only one of its corners. Averaging over the three choices gives a dominating set of size at most \(2(n-p)/3\). The two bounds cross at \(p=3n/5\), where both equal \(4n/15\). \(\square\)

The remaining gap is genuine: there is no bound here forcing \(s(G)\) to be small for an arbitrary triangulation, and even the recursive Eulerian estimate leaves the range \(n/2<p<5n/8\) undecided at the \(n/4\) threshold. Nor can four disjoint dominating sets be the universal conclusion: Honjo–Kawarabayashi–Nakamoto’s Proposition 17 constructs triangulations without such a partition. That obstruction is to the coloring, not to the Matheson–Tarjan conjecture. ([citeseerx.ist.psu.edu](https://citeseerx.ist.psu.edu/document?doi=5340dccf34969489979d04434ca5d8bcaa7957ee&repid=rep1&type=pdf))