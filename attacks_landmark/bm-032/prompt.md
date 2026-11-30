Attack the following open graph-theory problem.

Catalog id: bm-032
Title: Harborth's conjecture (integral straight-line drawings)
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: A. Kemnitz and H. Harborth (2001)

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
Every simple planar graph admits a straight-line planar embedding in which every edge has integer length.

=== Context ===
A straight-line (rectilinear) planar embedding of a planar graph is a planar embedding in which every edge is drawn as a straight-line segment; by Fáry's theorem every simple planar graph has one. The conjecture asks that the vertices can moreover be placed so that the Euclidean length of every edge is an integer.

=== Literature review (status `partial`, as of 2026-09-10) ===
Harborth's conjecture — that every simple planar graph has a straight-line planar embedding with all edges of integer length — remains open as of early 2025. The conjecture has been established for several special classes: cubic (3-regular) planar graphs (Geelen, Guo & McKinnon 2008; the stronger integer-coordinate form), some 4-regular planar graphs (Sun 2013), planar 3-trees and maximum-degree-4 graphs (Benediktovich 2013), and additional classes via rigidity-theory constructions (Biedl 2011, Sun 2011). Wikipedia's article on the problem, last updated February 2025, explicitly confirms the general conjecture is unsolved.
- Geelen, J., Guo, A., McKinnon, D. (2008), Straight line embeddings of cubic planar graphs with integer edge lengths [] (partial): Proves Harborth's conjecture (as a consequence of the stronger integer-coordinate form) for all cubic (3-regular) planar graphs.
- Biedl, T. (2011), Drawing some planar graphs with integer edge-lengths [] (partial): Proves the conjecture for additional special classes of planar graphs using direct constructions.
- Sun, T. (2011), Rigidity-Theoretic Constructions of Integral Fary Embeddings [] (partial): Constructs integral Fáry embeddings for additional planar graph classes using rigidity theory.
- Sun, T. (2013), Drawing some 4-regular planar graphs with integer edge lengths [] (partial): Proves Harborth's conjecture for certain 4-regular planar graphs.
- Benediktovich, V. (2013), On rational approximation of a geometric graph [] (partial): Proves the conjecture for planar 3-trees and graphs of maximum degree 4.
