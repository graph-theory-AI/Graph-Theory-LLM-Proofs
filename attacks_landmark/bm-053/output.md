```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "One deletion suffices for every toroidal graph with an independent set meeting every triangle, and this bound is sharp.",
  "would_publish": false,
  "caveats": "The unrestricted conjecture remains open in the literature I found; the one-deletion result is a deduction from published critical-graph theorems, not a claim of publication priority.",
  "status_check": "open",
  "status_sources": [
    "Dan Král’ and Jon Noel, Problem 5, Open Problems for the Barbados Graph Theory Workshop 2018 (workshop problem list; no DOI)",
    "Marcin Briański, Daniel Král’, Ander Lamaison and Xichao Shu, Four-coloring Eulerian triangulations of the torus, arXiv:2409.19165",
    "Alexandra Kolačkovská, Mária Maceková, Roman Soták and Diana Švecová, Improper coloring of toroidal graphs, arXiv:2509.15870",
    "Zdeněk Dvořák, Daniel Král’ and Robin Thomas, Three-coloring triangle-free graphs on surfaces IV. Bounding face sizes of 4-critical graphs, arXiv:1404.6356",
    "Zdeněk Dvořák and Jakub Pekárek, Irreducible 4-critical triangle-free toroidal graphs, arXiv:1801.10457"
  ],
  "new_relative_to": "Dvořák–Král’–Thomas give an O(g) vertex-deletion bound for three-colouring triangle-free graphs of Euler genus g. Using the Dvořák–Pekárek torus face census, I obtain the sharp torus bound of one, and transfer it to Albertson's problem for graphs with an independent triangle transversal."
}
```

## Phase 1 — Status as of November 30, 2026

I found **no post–September 10 resolution, counterexample, or improved unrestricted deletion bound**. I searched for “Albertson’s four-color problem,” “all but three vertices,” and “4-colorable after deleting,” paired with *torus* and *toroidal*. I also searched for papers citing Albertson–Stromquist and Thomassen, ran date-restricted arXiv and AI-assisted-proof searches, and checked the `openai/math` manuscript index. One plausible-looking hit, Ankan Sadhu’s *A Proof of Albertson’s Conjecture*, concerns **crossing numbers**, not toroidal vertex deletion. The Barbados problem list explicitly distinguishes the three-vertex conjecture from the still weaker question of any constant bound. ([web.math.princeton.edu](https://web.math.princeton.edu/~pds/barbados18/openproblems2018.html))

Two relevant results predating the review are worth distinguishing. Briański–Král’–Lamaison–Shu prove that Eulerian toroidal triangulations of representativity at least \(10\) need **no** deletions. Kolačkovská–Maceková–Soták–Švecová prove that every toroidal graph has a four-colouring in which three colour classes are independent and the fourth induces maximum degree at most four. The latter bounds a degree, not the number of vertices needed to cover the monochromatic edges. Neither result gives a constant deletion bound for arbitrary toroidal graphs. ([arxiv.org](https://arxiv.org/html/2409.19165v1))

## Phase 2 — A sharp one-deletion case

Write
\[
d_k(G)=\min\{|X|:\chi(G-X)\le k\}.
\]
An **independent triangle transversal** is an independent set meeting every triangle, not just every facial triangle.

**Theorem.** If \(G\) is toroidal and \(G-Z\) has an independent triangle transversal, then
\[
d_4(G)\le |Z|+1.
\]
In particular, Albertson’s conjecture holds whenever deleting at most two vertices produces a graph with an independent triangle transversal.

The key is the following three-colour result. Dvořák, Král’ and Thomas proved the corresponding \(O(g)\) deletion bound on surfaces of Euler genus \(g\); the exact torus bound below uses the more precise toroidal face census. ([arxiv.org](https://arxiv.org/abs/1404.6356))

### Lemma: every triangle-free toroidal graph \(T\) satisfies \(d_3(T)\le 1\)

We use two published facts.

1. If \(H\) is a triangle-free 4-critical graph drawn on the torus, its faces are disks bounded by cycles. **At most one face has length greater than five**, and that face, if present, has length six or seven. This is Theorem 2 and Corollary 16 of Dvořák–Pekárek, *Irreducible 4-critical triangle-free toroidal graphs*. ([arxiv.org](https://arxiv.org/abs/1801.10457))
2. In a triangle-free graph drawn in a disk with boundary cycle \(C\), every proper 3-colouring of \(C\) extends if \(|C|\le5\). If \(|C|\in\{6,7\}\) and a fixed colouring fails to extend, then an inclusion-minimal subgraph containing \(C\) witnessing that failure has **all internal faces of length at most five**. Such a witness is \(C\)-critical; the stated face bounds are the length-six and length-seven cases of the disk census. ([arxiv.org](https://arxiv.org/abs/1305.2467))

**Proof.** Fix a torus drawing of \(T\). Whenever a contractible 4- or 5-cycle bounds a disk containing vertices or edges in its open interior, erase that interior, retaining the cycle. This reduction preserves the implication we need: a 3-colouring after at most one deletion in the reduced graph lifts with the **same** deletion. Indeed, if the deleted vertex lies on the boundary cycle, temporarily colour it differently from its two cycle neighbours, extend across the disk by Fact 2, and discard its temporary colour. Thus it suffices to work in the resulting graph \(R\), in which every such open disk is empty.

If \(R\) is not 3-colourable, choose a 4-critical subgraph \(H\subseteq R\). By Fact 1 and the reduction, no face of \(H\) of length at most five contains anything else from \(R\). If \(R=H\), deleting any vertex works by criticality. Otherwise, all additional material lies in a single face with boundary \(C\) of length six or seven. Let \(P\) be the part of \(R\) in this closed disk, including \(C\). If the material inside is disjoint from \(C\), it is separately 3-colourable by Grötzsch’s theorem, and again any vertex of \(H\) can be deleted. ([arxiv.org](https://arxiv.org/abs/2009.00864))

It remains to consider an edge \(e\) drawn inside this face with an endpoint \(v\in V(C)\); \(e\) may be a chord. The decisive observation is that **every proper 3-colouring of \(C\) extends to \(P-e\)**. Otherwise, take a minimal witness \(K\subseteq P-e\) containing \(C\) for a failed extension. Its internal face boundaries are cycles: \(K\) is 2-connected, since any piece attached at only one vertex could be 3-coloured separately and its colours permuted to agree there. By Fact 2, each of these cycles has length at most five. But the open edge \(e\) lies inside one of these bounded faces of \(K\). Its boundary is therefore a contractible 4- or 5-cycle with nonempty interior in \(R\), contrary to the reduction.

Now 3-colour \(H-v\). Temporarily give \(v\) a colour avoiding its two neighbours **on \(C\)**. The resulting boundary colouring extends to \(P-e\) by the observation. Discard \(v\): the two colourings now agree on \(C-v\), and the omitted edge \(e\) is incident with the deleted vertex. This colours \(R-v\), and reversing the disk reductions colours \(T-v\). \(\square\)

**Proof of the theorem.** Let \(A\) be an independent triangle transversal in \(G-Z\). Then \(T=G-(Z\cup A)\) is triangle-free and toroidal. Apply the lemma to 3-colour \(T\) after at most one deletion, and give every vertex of \(A\) colour four. \(\square\)

### Why one deletion, rather than zero, is necessary

Let \(Q\) be a triangle-free quadrangulation of the torus with facial 4-cycles. Form \(S(Q)\) by placing one new vertex in each face and joining it to the four corners. The new vertices are an independent triangle transversal. In fact,
\[
S(Q)\text{ is 4-colourable}\quad\Longleftrightarrow\quad Q\text{ is 3-colourable}.
\]

The reverse implication uses colour four for the face centres. For the forward implication, a 4-colouring of \(S(Q)\) leaves at most three colours on each quadrilateral. Draw one diagonal joining equally coloured opposite corners in each face. Let \(L\) be the simple graph whose vertices are the connected components of the chosen diagonals, including isolated vertices, with adjacency inherited from \(Q\). There are no loops because each component is monochromatic.

There is a continuous map from the torus to \(L\): collapse each chosen diagonal to a point and map each of the resulting triangular regions into its corresponding edge of \(L\). The induced map on fundamental groups is surjective. Indeed, any closed walk in \(L\) can be realized by choosing representative edges of \(Q\) and connecting their successive endpoints by paths of chosen diagonals. Thus \(\pi_1(L)\) is abelian, being a quotient of \(\mathbb Z^2\). A connected graph has free fundamental group on its non-tree edges, so \(L\) has at most one cycle. It is therefore 3-colourable, and its colouring pulls back to \(Q\). ([math.uchicago.edu](https://math.uchicago.edu/~farb/algtop2023/Hatcher.pdf))

Take \(Q=Q_{13,5,1}\), the non-3-colourable toroidal quadrangulation in Král’ and Thomas, *Coloring even-faced graphs in the torus and the Klein bottle*, Theorem 2 and Figure 5. Then \(d_4(S(Q))=1\). More generally, their characterization gives the exact answer for this family: \(d_4(S(Q))=1\) precisely when \(Q\) contains \(Q_{13,5,1}\) as a subdrawing, and is zero otherwise. ([thomas.math.gatech.edu](https://thomas.math.gatech.edu/PAP/colquad.pdf))

For the unrestricted problem, the conclusion is a necessary condition on a counterexample: **after deleting any set of at most two vertices, every independent set must still miss some triangle**. The argument does not rule out toroidal graphs with this property.