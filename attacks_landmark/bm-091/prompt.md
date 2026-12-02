Attack the following open graph-theory problem.

Catalog id: bm-091
Title: Grötschel's conjecture on bipartite hypotraceable graphs
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: M. Grötschel (1978)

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
There is no bipartite hypotraceable graph.

=== Context ===
A graph is hypotraceable if it has no Hamilton path but every vertex-deleted subgraph has one.

=== Literature review (status `open`, as of 2026-09-10) ===
Grötschel's 1978 conjecture that no bipartite hypotraceable graph exists remains open as of 2026. While the analogous statement for hypohamiltonian graphs is known to be true (no hypohamiltonian graph is bipartite), the hypotraceable case is harder. An arXiv search for 'hypotraceable bipartite' returns no results, and no paper in the literature retrieved through multiple searches claims to settle this conjecture. The question of whether a bipartite graph can fail to have a Hamilton path while every one of its vertex-deleted subgraphs does have one remains unresolved.
