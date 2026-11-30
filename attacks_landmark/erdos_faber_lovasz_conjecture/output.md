```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For every k, the conjecture holds if some vertex belongs to r of the defining cliques with 3r ≥ 2k − 3; a related precoloring extension bound is sharp.",
  "would_publish": false,
  "caveats": "This excludes a structural class of counterexamples, not an entire new value of k. I did not find this criterion in the literature searched, but do not claim exhaustive priority.",
  "status_check": "open",
  "status_sources": [
    "Dong Yeap Kang, Tom Kelly, Daniela Kühn, Abhishek Methuku, Deryk Osthus, A proof of the Erdős–Faber–Lovász conjecture, arXiv:2101.04698, DOI 10.4007/annals.2023.198.2.2, Theorem 1.1",
    "David Romero, Federico Alonso-Pecina, The Erdős–Faber–Lovász conjecture is true for n ≤ 12, DOI 10.1142/S1793830914500396",
    "Markus Kirchweger, Tomáš Peitl, Stefan Szeider, A SAT Solver’s Opinion on the Erdős-Faber-Lovász Conjecture, DOI 10.4230/LIPIcs.SAT.2023.13, Proposition 9 and Theorem 14",
    "Bill Jackson, G. Sethuraman, Carol Whitehead, A note on the Erdős–Farber–Lovász conjecture, DOI 10.1016/j.disc.2005.11.053, Corollary 3.2",
    "Charles Edou Nze, Erdős-Faber-Lovász Conjecture, DOI 10.5281/zenodo.22132855"
  ],
  "new_relative_to": "Kang et al. require sufficiently large order; Kirchweger–Peitl–Szeider leave reduced 13-point spaces with 33–54 lines outside their verified ranges. The large-line criterion below applies at every order and excludes all such 13-point spaces having a line of size at least 8, without assuming the other long lines are disjoint or have bipartite intersection graph."
}
```

## Phase 1 — Status as of November 30, 2026

I found **no verified resolution for every \(k\)**. The quantifier in Kang–Kelly–Kühn–Methuku–Osthus, Theorem 1.1, is *for every sufficiently large* \(n\). Romero–Alonso-Pecina verified all \(n\le 12\). At \(n=13\), Kirchweger–Peitl–Szeider, Theorem 14, covers reduced linear spaces with \(13\le m\le32\) or \(55\le m\le78\) lines. Their Proposition 9 shows that it suffices to search reduced spaces, so the interval that matters is \(33\le m\le54\). ([pure-oai.bham.ac.uk](https://pure-oai.bham.ac.uk/ws/portalfiles/portal/185312739/EFL_arxiv20230125.pdf))

I searched for post-May 7 arXiv results under both the conjecture’s name and “chromatic index of linear hypergraphs,” for papers citing the Annals and SAT results, and for \(n=13\), Lean, and language-model-assisted verifications. I also checked the `openai/math` research overview, which had no match for “Faber.” A July 26 working report gives colorable examples in each of the 22 remaining \(n=13\) line counts, explicitly distinguishing this from verifying every space at any one count. Edou Nze’s August 27 preprint describes formal checks for base cases and special configurations, not a proof across the finite gap. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

The earlier model’s bipartite case is already implied by Jackson–Sethuraman–Whitehead, Corollary 3.2: bipartiteness gives a two-coloring of the indicated vertices and permits at most two of them in any defining clique. The result below uses a different hypothesis. ([webspace.maths.qmul.ac.uk](https://webspace.maths.qmul.ac.uk/b.jackson/hypSUBMITTED.pdf))

## Phase 2 — A large-line criterion

**Theorem.** Let \(H\) be a linear hypergraph on \(n\) points with all edges of size at least two. Suppose \(H\) has an edge \(B\) of size \(r\), and put \(t=n-r\). If
\[
r\ge 2t-3,
\]
then \(H\) has a proper \(n\)-edge-coloring.

In the original graph, the points of \(H\) are the \(k\) defining cliques, and a shared vertex gives the hyperedge consisting of the cliques containing it. Edge-disjointness makes \(H\) linear. Once the shared vertices are colored, each clique can assign its unused colors to its private vertices independently. Thus the theorem gives \(\chi(G)=k\) whenever a shared vertex belongs to \(r\) cliques with \(3r\ge 2k-3\). The lower bound comes from any defining \(K_k\); if there are no shared vertices, the conclusion is immediate. ([openproblemgarden.org](https://www.openproblemgarden.org/op/erdos_faber_lovasz_conjecture))

### Proof

Write \(U=V(H)\setminus B\). The cases \(t=0,1\) are immediate: besides \(B\) there are then at most \(r\) edges, all pairs. Assume \(t\ge2\). By linearity, every edge other than \(B\) meets \(B\) at most once. Partition these edges into
\[
\mathcal F=\{e:|e\cap U|\ge2\}
\quad\text{and}\quad
\{\{u,b\}:u\in U,\ b\in B,\ \{u,b\}\in H\}.
\]
Call the pairs in the second family incident with \(u\) the **row of \(u\)**. The key is that, after coloring \(\mathcal F\), a whole row can be colored by one matching.

**Row extension.** Suppose \(B,\mathcal F\), and some complete rows have been properly colored from a palette of \(n\) colors. Let \(u\) be an uncolored row, \(D=\{b:\{u,b\}\in H\}\), and let \(A\) consist of the colors other than the color of \(B\) that are not used at \(u\). The traces on \(U\) of the \(\mathcal F\)-edges through \(u\) are disjoint outside \(u\), and each uses at least one other point. Consequently
\[
d_{\mathcal F}(u)\le t-1,\qquad
|A|\ge n-1-d_{\mathcal F}(u)\ge r\ge |D|. \tag{1}
\]

In the bipartite graph between \(D\) and \(A\), join \(b\) to \(c\) if color \(c\) is not used at \(b\). There are at most \(t-1\) forbidden partners **on either side**:

- At \(b\in D\), the colored edges other than \(B\) have disjoint nonempty traces in \(U\setminus\{u\}\). None contains \(u\), since the pair \(ub\) is itself an edge.
- For \(c\in A\), the edges of color \(c\) meeting \(B\) form a matching, avoid \(u\), and each meets \(B\) just once. Thus they forbid \(c\) at at most \(t-1\) points of \(D\).

Moreover, if at most \(t-2\) other rows have been colored, **both bounds improve to \(t-2\)**. Indeed, \(t-1\) disjoint nonempty traces on \(t-1\) points would all have to be singletons. Each would therefore come from a distinct already colored row, not from \(\mathcal F\).

If the forbidden-degree bound on both sides is \(d\), then \(|A|\ge2d\) suffices for a matching saturating \(D\). A nonempty subset \(S\subseteq D\) of size at most \(d\) sees at least \(|A|-d\ge |S|\) colors. A larger subset sees every color, and (1) applies. This is Hall’s condition. The matching colors the row without changing any existing color. ([londmathsoc.onlinelibrary.wiley.com](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/jlms/s1-10.37.26))

**Coloring \(\mathcal F\).** Give \(B\) color \(\star\). Color \(\mathcal F\) greedily from the other \(n-1\) colors, in nonincreasing order of \(a=|e\cap U|\). For the current edge \(e\), earlier neighbors through any one of its \(a\) outside points use disjoint sets of at least \(a-1\) points of \(U\setminus e\). Earlier neighbors through its possible point in \(B\) use disjoint sets of at least \(a\) points of \(U\setminus e\). Hence the number of earlier neighbors is at most
\[
(t-a)\left(\frac{a}{a-1}+\frac1a\right)
\le \frac52(t-2)
<3t-4\le n-1.
\]
The last inequality uses \(r\ge2t-3\). So the greedy coloring succeeds.

If \(r\ge2t-2\), (1) gives \(|A|\ge2(t-1)\) for every row, and row extension finishes the proof. In fact, in this range **any proper precoloring of \(B,\mathcal F\), and any collection of complete rows extends**.

It remains to handle \(r=2t-3\). The first \(t-1\) rows can be colored in any order: before each of them, the improved forbidden-degree bound is \(t-2\), and \(|A|\ge r\ge2(t-2)\). Choose the last row as follows.

1. If some \(u\) has \(d_{\mathcal F}(u)\le t-2\), leave it last. Its palette has size at least \(r+1=2(t-1)\), so it extends.
2. Otherwise every \(u\) has \(d_{\mathcal F}(u)=t-1\). Equality forces the traces of \(\mathcal F\) to be exactly the pairs of \(U\), each occurring once. If some such pair is an edge disjoint from \(B\), recolor it \(\star\) **before** coloring the rows, and leave one of its endpoints last. That endpoint again has at least \(r+1\) available colors, since one of its \(\mathcal F\)-colors is already the excluded color \(\star\).
3. In the remaining case every pair trace is extended by a point of \(B\). At each \(u\), the \(t-1\) resulting triples use distinct points of \(B\), by linearity. Thus its row has size at most \(r-(t-1)=t-2\). Even in the last row, each pair has at least \(|A|-(t-1)\ge t-2\) available colors, so distinct colors can be assigned greedily.

This proves the theorem. \(\square\)

### Why the precoloring threshold is sharp

The difference between \(2t-2\) and \(2t-3\) is genuine **for extension**, not necessarily for EFL. Let \(s=t-1\ge2\), \(r=2s-1\), and \(n=3s\). Take \(B\) of size \(r\), mark \(s\) of its points \(b_j\) for \(j\in\mathbb Z_s\), and let \(U=\{w\}\cup\{u_i:i\in\mathbb Z_s\}\). Besides \(B\), take the edges \(wu_i\), \(u_i b_j\), and \(wb_j\).

Use a palette consisting of \(\star\), colors \(x_i,z_i\) for \(i\in\mathbb Z_s\), and \(s-1\) further colors. Precolor
\[
B\mapsto\star,\qquad wu_i\mapsto z_i,\qquad u_i b_j\mapsto x_{i+j}.
\]
This is proper and colors \(\mathcal F\) and every row except \(w\). But \(w\) already sees every \(z_i\), and each \(b_j\) sees \(\star\) and every \(x_i\). The \(s\) pairs \(wb_j\) require distinct colors and have only \(s-1\) available. Thus at \(r=2t-3\) one cannot simply keep arbitrary earlier choices.

### Consequence at the finite frontier

At \(n=13\), the theorem excludes **every space with a line of size at least eight**, regardless of its number of lines. For example, take an eight-point line \(B\), five outside points \(x,y_1,\ldots,y_4\), and four triples \(\{x,y_i,b_i\}\) with distinct \(b_i\in B\). Complete all uncovered pairs by two-point lines. This gives
\[
m=\binom{13}{2}-\left(\binom82-1\right)-4\left(\binom32-1\right)=43.
\]
Its five lines of size at least three pairwise intersect, so their intersection graph is \(K_5\), not bipartite. The theorem colors it as part of a whole class, not by an instance-specific search.

Combining the theorem with the published SAT reduction, **if a 13-point counterexample exists, there is a reduced one with \(33\le m\le54\) and maximum line size at most seven**. The argument does not settle those remaining spaces or the unrestricted conjecture. ([drops.dagstuhl.de](https://drops.dagstuhl.de/storage/00lipics/lipics-vol271-sat2023/LIPIcs.SAT.2023.13/LIPIcs.SAT.2023.13.pdf))