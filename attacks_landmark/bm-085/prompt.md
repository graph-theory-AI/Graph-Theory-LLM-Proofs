Attack the following open graph-theory problem.

Catalog id: bm-085
Title: Cantoni's conjecture
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: R. Cantoni (1950)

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
Every planar cubic graph with exactly three Hamilton cycles contains a triangle.

=== Context ===
By Smith's theorem every edge of a cubic graph lies in an even number of Hamilton cycles, so a Hamiltonian cubic graph has at least three Hamilton cycles; the book shows that $K_4$ and the generalised Petersen graph $P_{2,9}$ have exactly three, and that for every $n \ge 2$ there is a simple cubic graph on $2n$ vertices with exactly three. The conjecture says that a planar cubic graph attaining this minimum must contain a triangle. Graphs are presumably simple here (the book's wording does not say so; the multigraph with two vertices and three parallel edges is a trivial exception). See also Ninčák (1974) and Tutte (1976).

=== Literature review (status `partial`, as of 2026-09-10) ===
Cantoni's conjecture (that every planar cubic graph with exactly three Hamilton cycles contains a triangle) remains open in full generality. Goedgebeur, Meersman, and Zamfirescu (2020, Mathematics of Computation) computationally verified the conjecture for all planar cubic 3H graphs up to 48 vertices, providing strong but finite evidence. No proof for the general case has been published as of September 2026.
- Goedgebeur, Jan; Meersman, Barbara; Zamfirescu, Carol T. (2020), Graphs with few Hamiltonian Cycles [arXiv:1812.05650] (partial): Computationally verifies Cantoni's conjecture for all planar cubic graphs with exactly three Hamilton cycles (3H graphs) up to 48 vertices.
