```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Almost every labelled simple cubic graph has star chromatic index at most six, but a published proof claiming the bound for every such graph misses cases.",
  "would_publish": true,
  "caveats": "The density-one result is not a worst-case bound; the example exposing the gap in the published proof is not a counterexample to the conjecture.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Zdeněk Dvořák, Bojan Mohar, Robert Šámal, Star chromatic index, arXiv:1011.3376, DOI:10.1002/jgt.21644",
    "Kavita Pradeep, V. Vijayalakshmi, Star Edge Coloring of Subcubic Graphs, DOI:10.18576/amis/130216",
    "Carl Johan Casselgren, Jonas B. Granholm, André Raspaud, On star edge colorings of bipartite and subcubic graphs, arXiv:1912.02467, DOI:10.1016/j.dam.2021.03.007",
    "C. L. R. Fernando, A. M. C. U. M. Athapattu, An upper bound for star chromatic index of simple connected sub-cubic graphs and applications, DOI:10.4038/jnsfsr.v53i4.12645",
    "Lily Chen, Chenghao Nan, Xiangqian Zhou, On the packing edge-colorings of subcubic K4-minor free graphs, DOI:10.1016/j.dam.2026.06.012"
  ],
  "new_relative_to": "Dvořák–Mohar–Šámal give seven colors in general. Using their matching-contraction approach, I obtain six colors with probability tending to one in the uniform labelled cubic graph, without imposing a girth, planarity, or cycle-factor hypothesis."
}
```

## Phase 1 — Status as of November 30, 2026

**I found a published claim of a full solution, but its case analysis is not exhaustive.** Fernando and Athapattu, Theorem 18, p. 322, state the six-color bound for every simple connected subcubic graph. This is in the December 2025 issue of the *Journal of the National Science Foundation of Sri Lanka*, posted online January 30, 2026, so it predates the supplied review. The relevant proof is on pp. 325–326. ([reference-global.com](https://reference-global.com/article/10.4038/jnsfsr.v53i4.12645))

**The missing case.** In the 2-connected cubic case, let \(M\) be the perfect matching in the paper's decomposition and let \(H=G/M\). Two distinct matching edges are at distance two in the line graph of \(G\) exactly when their vertices are adjacent in \(H\). Thus Step II of the paper requires a proper vertex coloring of \(H\). Cases I and II use at most two colors on \(M\); Cases III, IV and V require, respectively, three, four and five matching edges pairwise at distance two. Consequently, a triangle-free, nonbipartite \(H\) is not handled. ([researchgate.net](https://www.researchgate.net/publication/400932495_An_upper_bound_for_star_chromatic_index_of_simple_connected_sub-cubic_graphs_and_applications/fulltext/699f93c07247bc6473e43280/An-upper-bound-for-star-chromatic-index-of-simple-connected-sub-cubic-graphs-and-applications.pdf))

Here is a graph for which **no choice of perfect matching** avoids this problem. Take the bipartite incidence graph \(G\) between the 15 edges of \(K_6\) and its 15 perfect matchings, with incidence meaning membership. It is cubic. It is connected because disjoint edges of \(K_6\) belong to a common perfect matching, and two intersecting edges have an edge disjoint from both. The permutations of the six points act transitively on incidences, so \(G\), having a cycle, has no bridge. A connected bridgeless cubic graph has no cut vertex, so this is in the paper's 2-connected case.

The girth is at least eight: two disjoint edges determine a unique perfect matching containing them, excluding a 4-cycle; and three pairwise disjoint edges themselves form a perfect matching, excluding a 6-cycle. Now take any perfect matching \(M\) of \(G\); one exists by bipartite regularity. Parallel edges or a triangle in \(G/M\) would lift, by inserting at most one matching edge at each visited contracted vertex, to a cycle of length at most four or six in \(G\). Thus \(G/M\) is simple, triangle-free and 4-regular. It has **15 vertices**, so it cannot be bipartite: the two sides of a regular bipartite graph of positive degree have equal size. This proves the gap. It does not disprove Theorem 18's conclusion.

There is also genuine progress omitted from the review. Chen, Nan and Zhou's November 2026 paper, Theorem 1.1, gives one matching and five induced matchings partitioning the edges of every subcubic \(K_4\)-minor-free graph. This implies a star six-coloring: in an alternating four-edge path or cycle, *both* colors have two edges joined by an intervening edge, so neither color class can be an induced matching. For simple graphs, an older omission is Pradeep and Vijayalakshmi's Theorem 2, giving six colors for \(\operatorname{mad}(G)<8/3\), rather than \(5/2\). ([research.wright.edu](https://research.wright.edu/en/publications/on-the-packing-edge-colorings-of-subcubic-k4-minor-free-graphs/))

I searched for the conjecture under both “star chromatic index” and “star edge coloring,” for papers citing the original work and the claimed solution, and for the random cubic case. I also checked recent arXiv results and the `openai/math` manuscript index. The October 2026 truncation paper concerns **strong** colorings of particular cubic graphs; the Prove2Me entry poses the six-color statement as a goal. I found neither a repair of Theorem 18 nor an independent general proof. ([arxiv.org](https://arxiv.org/abs/2610.41950))

## Phase 2 — Six colors for almost every cubic graph

**Theorem.** Let \(G_n\) be uniform among simple cubic graphs on the labelled vertex set \([n]\), with \(n\) even. Then
\[
\Pr\bigl(\chi_s'(G_n)\le 6\bigr)\longrightarrow 1.
\]
More precisely, for every fixed \(\varepsilon>0\), with probability tending to one, \(G_n\) has a perfect matching and at least a \(1-\varepsilon\) fraction of its perfect matchings \(M\) have \(G_n/M\) 3-colorable.

The main point is the density-one conclusion, not the introduction of the contraction. Dvořák–Mohar–Šámal already use the matching conflict graph and a special treatment of pentagons in their seven-color proof. Casselgren–Granholm–Raspaud use a 3-colorable contraction in Proposition 3.2 for planar subcubic graphs of girth at least seven. Here the residual 2-factor may have arbitrary cycle lengths. ([arxiv.org](https://arxiv.org/pdf/1011.3376))

### 1. The deterministic coloring

**Lemma.** If a simple subcubic graph \(G\) has a perfect matching \(M\) such that \(H=G/M\) is 3-colorable, then \(\chi_s'(G)\le6\). Parallel edges of \(H\) are allowed.

Give each matching edge the color of its contracted vertex, from \(A=\{1,2,3\}\). Write \(a(v)\) for the color of the matching edge at \(v\). On every edge \(uv\) of \(F=G-M\), we have \(a(u)\ne a(v)\).

Use a second palette \(B=\{4,5,6\}\) on the paths and cycles of \(F\), with one exception per pentagon. Paths admit the periodic three-color pattern. For a cycle of length other than five, cyclically concatenate blocks \(456\) and \(4546\): every integer at least three other than five is a sum of threes and fours, and every four consecutive entries in such a cyclic word contain all three colors.

On a pentagon, the five vertex labels \(a(v)\) give a proper 3-coloring. Its multiplicities must be \(2,2,1\). If \(v_0\) has the singleton label \(t\), write the cycle as \(v_0v_1v_2v_3v_4v_0\). Color the **opposite edge** \(v_2v_3\) with \(t\), mark it, and color the remaining four-edge path \(4,5,6,4\). The useful property is that none of \(v_1,v_2,v_3,v_4\) has matching label \(t\).

The coloring is proper. To verify the star condition, consider the palettes of a putative bichromatic four-edge path or cycle.

* **Both colors in \(B\):** it lies in one of the star-colored paths or cycles just constructed.
* **Both colors in \(A\):** the \(A\)-edges are the union of two matchings, \(M\) and the marked edges. A four-edge sequence in their union has a marked edge flanked by two \(M\)-edges. Those two edges have different colors, since the endpoints of the marked edge have different matching labels.
* **One color in each palette:** there must be two \(A\)-edges of the same color separated by one \(B\)-edge. Two \(M\)-edges cannot do this, by properness on \(H\). Two marked edges cannot do it, since they belong to different components of \(F\). Finally, if one is the marked edge of color \(t\), the separating \(B\)-edge leads to \(v_1\) or \(v_4\), whose matching label is not \(t\).

This exhausts the possibilities, including when matching edges join different pentagons. \(\square\)

### 2. Why the contraction works in the uniform cubic graph

We need one detail about the random 4-regular graph theorem: **the contraction can have parallel edges even when \(G\) is simple.** For a uniform 4-regular configuration \(Q_N\) on \(N\) vertices, the needed assertion is
\[
\Pr\bigl(Q_N\text{ is loopless and not 3-colorable}\bigr)=o(1). \tag{1}
\]

Here is how to obtain precisely (1) from Shi and Wormald, *Colouring Random 4-Regular Graphs*, DOI `10.1017/S0963548306007693`. Use their pairing-model estimate (10.5) in the proof of Theorem 10.1, with the priorities for \(d=4,k=3\) from Section 11. For fixed \(g\), their process starts with a specified set \(S\) of vertex-disjoint short cycles, properly precolors it, and conditions on there being no other cycle of length at most \(g\). Its conditional failure probability is at most \(2\epsilon_g+o(1)\), with \(\epsilon_g\to0\). A pair of parallel edges is a precolorable 2-cycle in this process; a loop is not. ([users.monash.edu.au](https://users.monash.edu.au/~nwormald/papers/col4reg.pdf))

For fixed \(g\), the short-cycle counts in the pairing model are tight, and the short cycles are vertex-disjoint with probability \(1-o(1)\). The latter also follows by counting overlapping pairs: their union has more edges than vertices. These facts persist conditional on looplessness, an event of probability bounded away from zero. Truncate the number of short cycles at a fixed large constant; there are then only finitely many types of \(S\), including types with digons. Averaging the conditional estimate over these types, removing the truncation, and then letting \(g\to\infty\) gives (1). This is the same averaging as in Shi–Wormald's (10.6), retaining digons rather than excluding them. ([citeseerx.ist.psu.edu](https://citeseerx.ist.psu.edu/document?doi=c569b67930b7e4bab7f3ef42d000fbffd0f99bb1&repid=rep1&type=pdf))

Now choose a uniform perfect matching \(M\) on \([n]\). Independently give each vertex two labelled half-edges, pair all \(2n\) half-edges uniformly to make \(F\), and put \(G=M\cup F\). **Before conditioning**, \(H=G/M\) is exactly a uniform 4-regular configuration on \(n/2\) vertices: the two endpoints of each matching edge contribute four half-edges to its contracted vertex.

If \(G\) is simple, \(H\) is loopless. Conversely, simplicity of \(H\) is sufficient for simplicity of \(G\). In particular, \(\Pr(G\text{ simple})\) is bounded away from zero by the fixed-degree configuration-model simplicity bound. Hence (1) gives
\[
\Pr\bigl(H\text{ not 3-colorable}\mid G\text{ simple}\bigr)=o(1). \tag{2}
\]
([arxiv.org](https://arxiv.org/abs/math/0609802))

It remains to remove the bias from having **planted** \(M\). Conditional on simplicity, the model is a uniform simple 2-factor plus an independent uniform perfect matching, conditioned to be edge-disjoint: each simple 2-factor has exactly \(2^n\) half-edge realizations. After forgetting the distinguished matching, this law is mutually contiguous to the uniform simple cubic graph law. This is the perfect-matching contiguity theorem of Janson, equivalently Theorem 4.15(ii) in Wormald's formulation with \(d=3\). Thus an event concerning the unmarked graph whose probability tends to zero under the planted law also has probability tending to zero under the uniform law. ([citeseerx.ist.psu.edu](https://citeseerx.ist.psu.edu/document?doi=c569b67930b7e4bab7f3ef42d000fbffd0f99bb1&repid=rep1&type=pdf))

Specifically, let \(b(G)\) be the fraction of perfect matchings with non-3-colorable contraction, setting \(b(G)=1\) if there is no perfect matching. Given the unmarked simple \(G\) in the planted model, its distinguished matching is uniform among its perfect matchings. Thus (2) says \(\mathbb E_{\mathrm{planted}} b(G)=o(1)\). Markov's inequality and contiguity give
\[
\Pr_{\mathrm{uniform}}\bigl(b(G_n)>\varepsilon\bigr)=o(1)
\]
for every fixed \(\varepsilon>0\). The deterministic lemma proves the theorem. \(\square\)

**Limit of the argument.** The sufficient condition is genuinely not universal. In the Petersen graph, contracting *any* perfect matching gives a simple 4-regular graph on five vertices, hence \(K_5\): simplicity of the contraction follows from girth five. Yet the Petersen graph has a star five-edge-coloring. Thus the probabilistic result does not dispose of the exceptional graphs, and failure of the contraction test is not evidence of a counterexample. ([arxiv.org](https://arxiv.org/pdf/1011.3376))