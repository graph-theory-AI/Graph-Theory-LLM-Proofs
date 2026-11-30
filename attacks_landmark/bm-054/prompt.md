Attack the following open graph-theory problem.

Catalog id: bm-054
Title: Chromatic number of the plane (Hadwiger–Nelson problem)
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: E. Nelson (1950)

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
Determine the chromatic number of the unit-distance graph of the plane, i.e. the least number of colours needed to colour the points of $\mathbb{R}^2$ so that no two points at distance $1$ receive the same colour.

=== Context ===
The unit-distance graph of the plane has all points of $\mathbb{R}^2$ as vertices, two points being adjacent if they are at distance exactly $1$. The book shows that the Hajós graph, which is $4$-chromatic, is a unit-distance graph, giving $\chi \ge 4$, and that a $7$-colouring of the faces of a suitable hexagonal tiling gives $\chi \le 7$; at the time of the English edition (2008) these were the best known bounds, $4 \le \chi(\mathbb{R}^2) \le 7$.

=== Literature review (status `partial`, as of 2026-09-10) ===
The exact chromatic number of the plane remains unknown. De Grey (2018) improved the lower bound from 4 to 5 by constructing a 1581-vertex unit-distance graph that is not 4-colourable, so the current range is 5 ≤ χ(ℝ²) ≤ 7. Subsequent work (Heule 2018, Polymath16 2021) reduced the smallest known witness to 509 vertices, but no progress on the upper bound has been made. For the map-type colouring variant (regions bounded by non-unit-circle arcs with trivalent vertices), Sokolov–Voronov (2025) proved a lower bound of 7, but this does not settle the point-colouring formulation.
- Aubrey D.N.J. de Grey (2018), The chromatic number of the plane is at least 5 [arXiv:1804.02385] (partial): Constructs a finite unit-distance graph in the plane with chromatic number 5, proving χ(ℝ²) ≥ 5 and raising the lower bound from 4 to 5.
- Marijn J.H. Heule (2018), Computing Small Unit-Distance Graphs with Chromatic Number 5 [arXiv:1805.12181] (partial): Uses SAT-solver methods to find 553-vertex unit-distance graphs with chromatic number 5, significantly reducing de Grey's original 1581-vertex construction.
- Georgy Sokolov, Vsevolod Voronov (2025), On the chromatic number of the plane for map-type colorings [arXiv:2502.01958] (partial): Proves that at least 7 colours are required for map-type colorings of the plane (regions bounded by non-unit-circle arcs, trivalent vertices), a variant stronger than the standard point-colouring formulation.

=== Related result in github.com/openai/math ===
OpenAI's manuscript proves that every 5-colouring of the plane, with no measurability assumption, has a monochromatic pair of points at distance 1, so the chromatic number of the plane is 6 or 7.
