Attack the following open graph-theory problem.

Catalog id: bm-031
Title: Conway's thrackle conjecture
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: J.H. Conway (1968)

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
No graph with more edges than vertices has a thrackle drawing.

=== Context ===
A thrackle is a graph drawn in the plane in such a way that any two edges meet exactly once, either at a common end or at a crossing; such a drawing is called a thrackle embedding (or thrackle drawing). The book shows that every tree has a thrackle embedding, that the $4$-cycle has none, and that the triangle and all cycles of length $5$ or more have one. The conjecture says that a thrackleable graph has at most as many edges as vertices.

=== Literature review (status `partial`, as of 2026-09-10) ===
Conway's thrackle conjecture — that no thrackle drawing has more edges than vertices — remains open as of mid-2026. The best known upper bound is approximately 1.393n edges for an n-vertex thrackle, established by Fulek and Pach (journal version 2019). The conjecture has been verified for special classes: linear thrackles (Erdős) and monotone thrackles (Pach and Sterling, 2011). A minimal counterexample, if one exists, would necessarily consist of two even cycles sharing a vertex.
- Pach, J., Sterling, E. (2011), Conway's conjecture for monotone thrackles [10.4169/amer.math.monthly.118.06.544] (partial): Proves the thrackle conjecture for monotone thrackles, where every edge is an x-monotone curve crossed at most once by every vertical line.
- Fulek, R., Pach, J. (2011), A computational approach to Conway's thrackle conjecture [10.1007/978-3-642-18469-7_21] (partial): Develops a finite algorithm that can either improve upper bounds or disprove the conjecture, and shows a minimal counterexample would consist of two even cycles sharing a vertex.
- Fulek, R., Pach, J. (2019), Thrackles: An Improved Upper Bound [10.1016/j.dam.2018.12.025] (partial): Improves the upper bound on the number of edges in an n-vertex thrackle to approximately 1.393n (from 1.5n), the best known bound to date.
- Xu, Y. (2021), A New Upper Bound for Conway's Thrackles [10.1016/j.amc.2020.125573] (partial): Establishes an improved upper bound on the number of edges in a thrackle drawing.
