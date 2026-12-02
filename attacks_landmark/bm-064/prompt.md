Attack the following open graph-theory problem.

Catalog id: bm-064
Title: Smith's conjecture on longest cycles
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: S. Smith (?)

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
In a $k$-connected graph, $k \ge 2$, any two longest cycles have at least $k$ vertices in common.

=== Context ===
A longest cycle is a cycle of maximum length in the graph. The book proves the case $k = 2$: any two longest cycles in a connected loopless graph without cut vertex have at least two vertices in common. The conjecture asks for $k$ common vertices under $k$-connectivity. Attributed to S. Smith; see Grötschel (1984).

=== Literature review (status `partial`, as of 2026-09-10) ===
Smith's conjecture that any two longest cycles in a k-connected graph (k ≥ 2) share at least k vertices remains open. Gutiérrez and Valqui (2023) proved that any two longest cycles in a k-connected graph on n vertices intersect in at least min{n, 8k−n−16} vertices, confirming the conjecture when k ≥ (n+16)/7. Ma and Zhao (2025) established an Ω(k^{2/3}) lower bound on the intersection size for general k-connected graphs, and Chen (2026) further improved this to Ω(k^{8/11}) via a forbidden-subdivision approach.
- Juan Gutiérrez, Christian Valqui (2023), On two conjectures about the intersection of longest paths and cycles [arXiv:2310.03849] (partial): Proves that any two longest cycles in a k-connected graph on n vertices intersect in at least min{n, 8k−n−16} vertices, confirming Smith's conjecture for the regime k ≥ (n+16)/7; also addresses the analogous Hippchen conjecture for longest paths.
- Jie Ma, Ziyuan Zhao (2025), Intersections of longest cycles in vertex-transitive and highly connected graphs [arXiv:2508.17438] (partial): Proves that any two longest cycles in a k-connected graph intersect in at least Ω(k^{2/3}) vertices, improving all prior lower bounds; also resolves a 1979 problem of Babai for vertex-transitive graphs.
- Douglas M. Chen (2026), An Improved Bound for Smith's Longest Cycles Conjecture via a Forbidden Subdivision [arXiv:2608.30353] (partial): Improves the best known lower bound on the intersection size of any two longest cycles in a k-connected graph to Ω(k^{8/11}), surpassing the Ω(k^{2/3}) bound of Ma–Zhao, using a Ramsey-theoretic refinement of Turán-type methods.
