Attack the following open graph-theory problem.

Catalog id: graphs_with_a_forbidden_induced_tree_are_chi_bounded
Title: Graphs with a forbidden induced tree are chi-bounded
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/graphs_with_a_forbidden_induced_tree_are_chi_bounded); importance: High
Attributed to: Gyarfas, Andras (2009)

This is an important open problem. Your task has two phases, in this order.

PHASE 1 - Status. The literature review below is dated (see its date) and may be
out of date: this field now moves within weeks, partly through AI-produced results.
Use web search to find out whether the problem has been solved, disproved or
advanced since that review: recent arXiv preprints, papers citing the key references,
and AI-produced results (for example github.com/openai/math and papers crediting a
language model). Open the source you rely on; do not trust a search snippet alone.
Ignore the graph-conjectures catalog and the repositories github.com/graph-theory-AI/*
and github.com/mlelarge/graph-conjectures: they are our own catalog and attack
archive, not literature.
- If it is now solved or disproved: set "verdict" to "already_resolved", cite the
  result precisely (authors, title, arXiv id or DOI, where in it), and stop after a
  short writeup. Do not re-prove it.
- If it was advanced: start Phase 2 from the current state of the art and say what
  is new relative to it.
- If you find nothing new: say which searches you ran.

PHASE 2 - Attack the problem. A full resolution is the goal; for a problem of this
standing, a precise new partial result (a new case, a better bound, a structural
reduction, a verified small-case computation) is a valuable outcome, provided it is
new relative to the literature you found. Earlier attempts by language models are
summarised below; they are unverified, and repeating them is not progress.

For this problem the JSON block must also contain these keys:
   "status_check": "open" | "solved" | "disproved" | "partially_advanced" | "unclear",
   "status_sources": ["<authors, title, arXiv id or DOI>", ...],
   "new_relative_to": "<the strongest prior result your answer improves on, or empty>"

=== Problem statement ===
Say that a family $ {\mathcal F} $ of graphs is $ \chi $ - bounded if there exists a function $ f: {\mathbb N} \rightarrow {\mathbb N} $ so that every $ G \in {\mathcal F} $ satisfies $ \chi(G) \le f (\omega(G)) $ . Conjecture For every fixed tree $ T $ , the family of graphs with no induced subgraph isomorphic to $ T $ is $ \chi $ -bounded.

=== Context ===
This deep conjecture remains open despite considerable effort. Note that the conjecture would be false were the graph $ T $ to be permitted to contain a cycle, since then the class would admit graphs of high girth (where $ \omega = 2 $ ) and high chromatic number. It is an easy exercise to prove this conjecture in the special case when $ T $ is either a path or a star, but things get difficult from here. Kierstead and Penrice solved the special case when $ T $ has radius 2, and Kierstead and Zhu solved the special case when $ T $ has radius 3 and has the property that every vertex incident with the center vertex has degree 2. Scott proved that the class of graphs which exclude all subdivisions of a fixed tree $ T $ as induced subgraphs are $ \chi $ -bounded. It follows from this that Gyarfas's conjecture also holds for subdivisions of stars.

=== Literature review (status `partial`, as of 2026-05-08) ===
The Gyárfás–Sumner conjecture remains open in full generality for all trees. Significant recent progress includes Nguyen, Scott, and Seymour (2024) proving that every $H$-free graph (for any forest $H$) with bounded clique number has a stable set of size $|G|^{1-o(1)}$ (near-linear), and Davies and Yuditsky (2024) proving the polynomial version of the conjecture for intersection graphs of axis-aligned boxes (bounded boxicity).
- Tung Nguyen, Alex Scott, Paul Seymour (2024), Trees and near-linear stable sets [arXiv:2409.09397] (partial): For every forest $H$, every $H$-free graph with bounded clique number has a stable set of size $|G|^{1-o(1)}$; moreover, multibrooms satisfy a fractional colouring version of the Gyárfás–Sumner conjecture.
- James Davies, Yelena Yuditsky (2024), Polynomial Gyárfás-Sumner conjecture for graphs of bounded boxicity [arXiv:2407.16882] (partial): For every positive integer $d$ and forest $F$, the class of intersection graphs of axis-aligned boxes in $\mathbb{R}^d$ with no induced $F$ subgraph is polynomially $\chi$-bounded.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): I prove an explicit polynomial χ-bound after additionally excluding an induced K_{2,s}, but do not resolve the unrestricted conjecture. Caveats: The extra induced-biclique exclusion is essential to this argument; no novelty claim is made for the restricted result.
