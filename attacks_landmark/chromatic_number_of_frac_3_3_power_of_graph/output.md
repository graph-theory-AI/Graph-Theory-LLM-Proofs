```json
{
  "verdict": "proved",
  "confidence": "high",
  "one_line": "One color for a spanning star forest of incidences and two disjoint palettes of Δ colors suffice to color every G^{3/3} with Δ ≥ 2.",
  "would_publish": true,
  "caveats": "The status check describes the literature before the proof below. The graph convention is finite, simple, and undirected, as in the original conjecture.",
  "status_check": "open",
  "status_sources": [
    "Mahsa Mozafari-Nia and Moharram N. Iradmusa, A note on coloring of 3/3-power of subquartic graphs, Australasian Journal of Combinatorics 79 (2021), 454–460, Conjecture 1.9",
    "Mahsa Mozafari-Nia and Moharram N. Iradmusa, Simultaneous coloring of vertices and incidences of graphs, arXiv:2205.07189",
    "Michael Anastos, Simona Boyadzhiyska, Silas Rathke, and Juanjo Rué, On the chromatic number of powers of subdivisions of graphs, arXiv:2404.05542, DOI 10.1016/j.dam.2024.10.002, Theorem 1.1"
  ],
  "new_relative_to": "Anastos–Boyadzhiyska–Rathke–Rué imply the conjecture for sufficiently large Δ. The proof below establishes the stated bound for every Δ, including Δ = 5, 6, 7, without relying on the earlier model attempts."
}
```

## Phase 1 — Literature status

The conjecture is due to **Mahsa Mozafari-Nia and Moharram N. Iradmusa**: it is Conjecture 1.9 of their 2021 paper, not a conjecture first posed in 2023. Iradmusa posted it to Open Problem Garden on April 20, 2023. The strongest general result I located was Theorem 1.1 of Anastos, Boyadzhiyska, Rathke, and Rué: \(\chi(G^{3/3})\le \Delta+C\log\Delta\). This is stronger asymptotically, but does not give the conjectured inequality for every \(\Delta\). ([ajc.maths.uq.edu.au](https://ajc.maths.uq.edu.au/pdf/79/ajc_v79_p454.pdf))

For the update through November 30, 2026, I searched the conjecture under “\(3/3\)-power,” “3-power of 3-subdivision,” and “vi-simultaneous coloring,” as well as the authors, arXiv identifier, citing papers, and AI-assisted proof claims. I checked the `openai/math` manuscript index and overview. A citing paper by Abiad and Zhou and an October 2026 preprint on graph powers concern spectral bounds; I found no post-review resolution or improvement to this particular conjecture. ([epubs.siam.org](https://epubs.siam.org/doi/full/10.1137/25M1746057))

## Phase 2 — Proof

**Theorem.** If \(G\) is a finite simple graph of maximum degree \(d\ge 2\), then
\[
\chi(G^{3/3})\le 2d+1.
\]

For each edge \(uv\), write its subdivided path as
\[
u,\quad (u\to v),\quad (v\to u),\quad v.
\]
Thus we color the original vertices, called **branches**, and the two arcs of every edge. The requirements are:

1. adjacent branches have different colors;
2. an arc avoids the branch colors of both endpoints;
3. the arcs leaving each vertex have distinct colors;
4. at each vertex, no incoming arc has the color of an outgoing arc.

Two arcs entering the same vertex need **not** have different colors. These rules follow by inspecting distances at most three in the subdivision; they are the vertex-incidence formulation of Mozafari-Nia and Iradmusa, Theorem 1.6. ([ajc.maths.uq.edu.au](https://ajc.maths.uq.edu.au/pdf/85/ajc_v85_p287.pdf))

The idea is to color branches first and then process forward and backward arcs separately. One extra color removes a carefully chosen arc at each vertex from the palette that must also accommodate its branch.

### A greedy coloring lemma

Let the branches already be properly colored. Suppose \(D\) is an acyclic digraph of arcs to be colored from a palette \(P\) of size \(d\). Write \(b(v)\) for the branch color at \(v\). The following two conditions suffice:
\[
\begin{aligned}
d_D^-(v)+d_D^+(v)+\mathbf 1_{\{b(v)\in P\}}&\le d
&&\text{for every }v; \tag{1}\\
d_D^+(v)>0&\ \Longrightarrow\
\text{some arc }v\to w\text{ of }D\text{ has }b(w)\notin P. \tag{2}
\end{aligned}
\]

Indeed, process vertices in topological order. At \(v\), delete from \(P\) all incoming arc colors and \(b(v)\), if present. By (1), at least \(r=d_D^+(v)\) colors remain. Each outgoing arc forbids at most one further color, that of its head. If \(r>0\), save the arc supplied by (2) for last. Color the other \(r-1\) arcs greedily with distinct colors: each has at least \(r-1\) choices before these assignments. The saved arc can take any remaining color. This proves the lemma.

### Reduction and choice of the exceptional arcs

It suffices to prove the theorem for connected \(d\)-regular graphs. Indeed, take two disjoint copies of \(G\) and join corresponding vertices wherever their degree is less than \(d\). Repeating this operation at most \(d\) times gives a simple \(d\)-regular supergraph. A coloring of the power of its subdivision restricts to the required coloring of the original graph.

First dispose of \(K_{d,d}\). Index its parts as \(\{x_i\}\) and \(\{y_j\}\) by \(\mathbb Z_d\). With colors \(\star,a_i,b_i\), set
\[
c(x_i)=\star,\qquad c(y_j)=a_j,\qquad
c(x_i\to y_j)=a_{j+1},\qquad c(y_j\to x_i)=b_i.
\]
As \(d\ge2\), these satisfy all four rules.

Now let \(G\) be connected and \(d\)-regular, but not \(K_{d,d}\). Choose a maximal independent set \(S\) such that \(R=V(G)\setminus S\) contains an edge. If \(G\) is nonbipartite, any maximal independent set works. If \(G\) is bipartite, choose two nonadjacent vertices in opposite parts and extend them to a maximal independent set \(S\). Then \(R\) cannot also be independent, by uniqueness of the bipartition of a connected bipartite graph.

Think of \(S\) as a set of star centers. There is a matching from \(S\) into \(R\) saturating \(S\): for \(T\subseteq S\), the \(d|T|\) edges out of \(T\) end in \(N(T)\), so \(|N(T)|\ge |T|\). Apply Hall's theorem and write \(p(s)\) for the matched neighbor of \(s\). Choose a **parent** \(f(x)\in S\cap N(x)\) for every \(x\in R\), with
\[
f(p(s))=s\qquad(s\in S).
\]
This is possible by maximality of \(S\). Give all arcs \(x\to f(x)\) the extra color \(\star\). They have distinct tails in \(R\) and all heads in \(S\), so they do not conflict.

### Assigning the two palettes

We need to give every vertex a type \(\tau(v)\in\{1,2\}\) with two properties:
\[
\begin{split}
\tau(s)&=\tau(p(s)) \qquad(s\in S); \tag{3}\\
\text{every }x\in R&\text{ has a neighbor }w\ne f(x)
                 \text{ with }\tau(w)\ne\tau(x). \tag{4}
\end{split}
\]

To do this, first assign types to the nonisolated vertices of \(G[R]\) by two-coloring a spanning tree of each nontrivial component. Each such vertex has a tree neighbor of opposite type, so already satisfies (4). A center \(s\) receives the type of \(p(s)\) as soon as that type is assigned.

For the remaining vertices, use the following rule: if an unassigned \(x\in R\) has a neighbor \(s\in S\setminus\{f(x)\}\) whose type is assigned, give \(x\) the opposite type. We claim this rule finishes.

Suppose it stops with a nonempty unassigned set \(U\subseteq R\), and put
\[
T=\{s\in S:p(s)\in U\}.
\]
Every \(x\in U\) is isolated in \(G[R]\), so has \(d\ge2\) neighbors in \(S\). Every one other than \(f(x)\) must belong to \(T\), or the rule could continue. In particular \(T\ne\varnothing\). Now for each \(s\in T\), **all** neighbors of \(p(s)\) lie in \(T\): its parent is \(s\), and the assertion for its other neighbors follows from the stopping rule. Thus there are \(d|T|\) edges from \(p(T)\) into \(T\). These exhaust the degrees on both sides. Consequently \(p(T)\cup T\) has no edge to its complement. By connectedness this is all of \(G\), contradicting the fact that \(G[R]\) contains an edge. This proves (3)–(4).

Let \(R_i=\{x\in R:\tau(x)=i\}\). Each \(x\in R_i\) has **two distinct neighbors outside \(R_i\)**: its parent and the neighbor from (4). Hence
\[
\Delta(G[R_i])\le d-2.
\]
Take disjoint palettes \(P_1,P_2\) of \(d\) colors each, neither containing \(\star\). In \(P_i\), reserve one color for the centers of type \(i\), and greedily color \(G[R_i]\) from the other \(d-1\) colors. This gives a proper branch coloring: centers form an independent set, and different types use disjoint palettes.

### The two sweeps

Linearly order the vertices in three blocks
\[
R_1,\qquad S,\qquad R_2,
\]
arbitrarily within each block. Among the arcs not colored \(\star\), let \(D_1\) consist of the forward arcs and \(D_2\) of the backward arcs. We apply the lemma to \(D_i\) with palette \(P_i\).

Before deleting the \(\star\)-arcs, each vertex is incident with exactly \(d\) forward arcs and \(d\) backward arcs, one of each per incident edge. For \(x\in R_i\), the deleted arc \(x\to f(x)\) belongs to direction \(i\). For a center \(s\) of type \(i\), the deleted arc \(p(s)\to s\) also belongs to direction \(i\), by (3). Thus **every vertex loses an arc in the direction corresponding to its own branch palette**. This is exactly the degree allowance (1).

For (2), the processing order for \(D_i\) has blocks \(R_i,S,R_{3-i}\). If \(x\in R_i\), its opposite-type neighbor \(w\) from (4) is in \(S\) or \(R_{3-i}\), hence later in this order. The arc \(x\to w\) was not deleted, since \(w\ne f(x)\), and its head has branch color outside \(P_i\). If instead the tail is in \(S\) or \(R_{3-i}\), **every** outgoing arc of \(D_i\) has head in \(R_{3-i}\), since \(S\) is independent. This verifies (2) in all cases.

The lemma now colors both digraphs. Their palettes are disjoint, the \(\star\)-arcs do not conflict, and no branch uses \(\star\). All four coloring requirements hold, using
\[
|P_1|+|P_2|+1=2d+1
\]
colors. \(\square\)