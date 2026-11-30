```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I prove acyclic 5-choosability for planar graphs in which deleting an independent set of vertices of degree at most four leaves components with at most one cycle each, and every such cycle is odd.",
  "would_publish": false,
  "caveats": "The unrestricted conjecture remains open; the novelty claim is relative to the literature located.",
  "status_check": "partially_advanced",
  "status_sources": [
    "O. V. Borodin, D. G. Fon-Der-Flaass, A. V. Kostochka, A. Raspaud, E. Sopena, Acyclic list 7-coloring of planar graphs, DOI:10.1002/jgt.10035",
    "O. V. Borodin, A. O. Ivanova, Acyclic 5-choosability of planar graphs without 4-cycles, DOI:10.1134/S0037446611030049",
    "Min Chen, Yanfang He, Danjun Huang, Weifan Wang, On acyclic 4-choosability of planar graphs without cycles of length 4, 8 and 9, DOI:10.1016/j.disc.2026.115346",
    "Luke Postle, Evelyne Smith-Roberge, Massimo Vicenzo, Acyclic List Colouring Locally Planar Graphs, arXiv:2412.09410",
    "Mickaël Montassier, Pascal Ochem, André Raspaud, On the acyclic choosability of graphs, DOI:10.1002/jgt.20134",
    "Daniel Gonçalves, Mickaël Montassier, Acyclic Choosability of Graphs with Small Maximum Degree, DOI:10.1007/11604686_21"
  ],
  "new_relative_to": "Borodin et al. give 7 for unrestricted planar graphs. Gonçalves–Montassier give 5 for maximum degree at most four; for planar bipartite graphs the result here needs that degree bound on only one side. The more general partition theorem also allows adjacent 4-cycles and average degree tending to five."
}
```

## Phase 1 — Status as of November 30, 2026

I found **no proof or disproof of the unrestricted conjecture**. It is Conjecture 2 of the 2002 paper of Borodin et al.; their Theorem 1 proves the bound of seven. March 7, 2013 was the date of the Open Problem Garden posting, not the date the conjecture first appeared. Postle, Smith-Roberge and Vicenzo also distinguish the planar bound of seven from their bound of nine for locally planar graphs. ([kostochk.web.illinois.edu](https://kostochk.web.illinois.edu/docs/2004/jgt02bfrs.pdf))

There is a restricted-class update to the May review. Chen, He, Huang and Wang, in *Discrete Mathematics* 349(12), article 115346, assigned to the December 2026 issue, prove acyclic **4**-choosability when cycles of lengths \(4,8,9\) are all absent. I checked the authors’ abstract: their corollary covers exclusion of lengths \(4,i,j\) for every two distinct \(i,j\in\{5,6,7,8,9\}\). This improves the number of colours on a subclass; it does not enlarge the class already known to admit five colours by Borodin–Ivanova’s no-\(4\)-cycle theorem. ([eurekamag.com](https://eurekamag.com/research/108/989/108989842.php))

I searched both spellings of *acyclic list colouring*, the exact phrase *acyclically 5-choosable* with a post-May-8 date filter, and citations to the 2002, 2011 and 2024 papers. I also checked the `openai/math` manuscript map and AI-credited arXiv hits. The September counterexamples by Noel concern **partial** list colouring and **total** list colouring, not this conjecture. The earlier model’s \(\operatorname{mad}(G)<10/3\) result is not a new baseline: Montassier–Ochem–Raspaud already proved five-list sufficiency for \(\operatorname{mad}(G)<24/7\). ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/CONTENTS.md))

## Phase 2 — A five-list theorem allowing adjacent 4-cycles

One immediate consequence of the 2026 result is that five lists suffice if **one vertex meets every cycle of length \(4,8\), or \(9\)**: colour that vertex, forbid its colour everywhere else, and apply the four-list theorem to the remainder. No bichromatic cycle can contain a vertex whose colour is used just once. The following result takes a different direction: the 4-cycles need not have a common vertex or be separated. ([eurekamag.com](https://eurekamag.com/research/108/989/108989842.php))

**Theorem.** Let \(G\) be a finite simple planar graph with a partition \(V(G)=X\sqcup Y\) such that

1. \(X\) is independent and \(d_G(x)\le 4\) for every \(x\in X\);
2. each component of \(G[Y]\) is a tree or has exactly one cycle, of odd length.

Then \(G\) is acyclically 5-choosable. In fact, it suffices that
\[
|L(y)|\ge 5\quad(y\in Y),\qquad |L(x)|\ge d_G(x)+1\quad(x\in X).
\]

In particular, **every planar bipartite graph with degrees at most four on one side is acyclically 5-choosable**, with no degree bound on the other side. More generally, it suffices that every cycle meets a vertex of degree at most four on the designated side: take all such vertices as \(X\), leaving a forest. This goes beyond applying the known maximum-degree-four theorem to the whole graph. ([link.springer.com](https://link.springer.com/chapter/10.1007/11604686_21))

### Proof

**1. Leave at most one possible equal-colour pair at each deleted vertex.** Fix a plane embedding. Delete \(X\), retaining \(G[Y]\). At each deleted vertex \(x\) of degree two, join its two neighbours. At each \(x\) of degree three or four, join its neighbours in their cyclic order to form a facial triangle or quadrangle. These operations can be drawn simultaneously: follow the arms of each deleted star in narrow strips, using separate sectors at their common endpoints in \(Y\). Keep parallel edges for now, so each designated quadrangle remains a distinct face with four distinct vertices.

By Proposition 2.1 of Eyal Ackerman’s *A note on 1-planar graphs*, one can choose one diagonal in each simple quadrangular face of a plane multigraph so that the chosen diagonals form a forest. Apply this componentwise and retain the choices for the designated faces. Write \(e_x\) for the chosen diagonal at \(x\). Crucially, **put the other diagonal**, not \(e_x\), into the graph to be coloured. The resulting graph \(P\) on \(Y\) is planar. By Thomassen’s five-list theorem, its underlying simple graph has a proper \(L\)-colouring \(\phi\). ([math.haifa.ac.il](https://math.haifa.ac.il/ackerman/publications/1planar.pdf))

For \(d_G(x)\le3\), the neighbours of \(x\) now have pairwise distinct colours. For \(d_G(x)=4\), the only pair that can have equal colours is the pair of endpoints of \(e_x\), since the other five pairs are edges of \(P\).

Call \(x\) **active** if this equality occurs. At an active \(x\), exactly three colours occur on \(N_G(x)\), so at least two colours in \(L(x)\) remain available. Also,
\[
F=\{e_x:x\text{ is active}\}
\]
is a forest. If \(G[Y]\) were edgeless, this would already finish the proof: any bichromatic cycle would project to a cycle in \(F\). The remaining issue is to prevent a cycle from using **both** edges of \(F\) and edges of \(G[Y]\).

**2. Choose the colours of active vertices using unordered colour pairs.** Write \(T=G[Y]\). Form a vector matroid over \(\mathbb R\) on the indexed edges \(E(T)\sqcup F\). With \(\mathbf e_u\) the coordinate vector of \(u\in Y\), assign the columns
\[
uv\in E(T):\quad \mathbf e_u+\mathbf e_v,
\qquad
uv\in F:\quad \mathbf e_u-\mathbf e_v,
\]
orienting each edge of \(F\) arbitrarily for the second formula.

Each of the two sets of columns is independently linearly independent. For \(F\), this follows by deleting leaves of the forest. For \(T\), in a linear dependence the coordinate at a leaf forces its incident coefficient to vanish. After stripping leaves, only vertex-disjoint odd cycles remain. On each such cycle consecutive coefficients must be negatives of each other; going around the odd cycle forces them all to vanish.

Use unordered colour pairs as **labels** for these columns:

- The column of \(uv\in E(T)\) has the single permitted label \(\{\phi(u),\phi(v)\}\).
- For \(e_x=uv\in F\), write \(\alpha=\phi(u)=\phi(v)\). Permit the labels
  \[
  \{\alpha,b\}\qquad\bigl(b\in L(x)\setminus\phi(N_G(x))\bigr).
  \]
  Retain any two of them.

We can choose a permitted label for every column so that each label class is linearly independent. Indeed, Lasoń’s variable-list matroid theorem says that colourability from the initial-segment lists \(\{1,\ldots,\ell(e)\}\) implies colourability from arbitrary lists of the same sizes. Here the initial-segment assignment is feasible: give label \(1\) to all \(T\)-columns and label \(2\) to all \(F\)-columns. The independence checks above are exactly what this application needs. ([arxiv.org](https://arxiv.org/abs/1412.3341))

If \(e_x\) receives label \(\{\alpha,b\}\), colour \(x\) with \(b\). Colour every inactive \(x\) arbitrarily from its list outside its neighbours’ colours. Such a choice exists by the \(d_G(x)+1\) bound. Since \(X\) is independent, the resulting colouring is proper.

**3. Exclude bichromatic cycles.** Fix a label \(\{a,b\}\). Negate all coordinates indexed by vertices of \(Y\) coloured \(b\). Every column with this label becomes, up to sign, an ordinary oriented incidence column \(\mathbf e_u-\mathbf e_v\): a \(T\)-edge has one endpoint of each colour, whereas an \(F\)-edge has two endpoints of the same colour. The coordinate change preserves independence. Hence the edges with this label form a forest, since incidence columns around any cycle are dependent. This also excludes a cycle of two parallel edges.

Now suppose \(G\) had an \(\{a,b\}\)-coloured cycle. At every \(x\in X\) on the cycle, its two cycle neighbours have equal colours. Thus \(x\) is active, and suppressing the segment \(u x v\) gives precisely \(e_x\), labelled \(\{a,b\}\). All surviving \(T\)-edges have this label too. The result is a nonempty closed trail of distinct edges in the forest for \(\{a,b\}\), a contradiction. \(\square\)

### Scope, sharpness, and gap

For a family outside the cited small-cycle and density hypotheses, take a plane quadrangulation \(Q\) on \(n\) vertices with simple facial boundaries. Put a vertex in every face and join it to the four corners; of the original edges of \(Q\), retain only a spanning tree. The face vertices give \(X\), and \(G[Y]\) is the retained tree. Each original edge with incident faces \(f,g\) gives a 4-cycle through the two face vertices. Since \(Q\) has \(n-2\) faces, the resulting graph has \(2n-2\) vertices and \(5n-9\) edges: its average degree tends to **five**, not merely \(24/7\).

The five-list conclusion is sharp even for the bipartite corollary. Montassier–Ochem–Raspaud’s construction replaces each edge of a non-4-choosable planar graph by four length-two paths. With their lists, equal colours at the old endpoints force a bichromatic 4-cycle, so an acyclic list colouring would properly colour the original graph. All vertices on the new side have degree just two. ([lirmm.fr](https://www.lirmm.fr/~ochem/MOR04.pdf))

The gap to the conjecture is structural: a planar triangulation of minimum degree five has no eligible vertex for \(X\), and the triangulation itself cannot satisfy the condition on \(G[Y]\). The argument therefore gives a sharp five-list result for the stated class, not an improved universal bound.