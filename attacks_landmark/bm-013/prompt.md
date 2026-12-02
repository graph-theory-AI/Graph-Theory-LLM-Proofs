Attack the following open graph-theory problem.

Catalog id: bm-013
Title: Bondy's small cycle double cover conjecture
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: J.A. Bondy (1990)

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
Every simple graph on $n$ vertices without cut edges has a cycle double cover consisting of at most $n - 1$ cycles.

=== Context ===
A cycle double cover of a graph is a family of cycles such that every edge lies in exactly two of them; a cut edge is an edge whose deletion increases the number of components, and a graph with a cut edge has no cycle double cover. The Cycle Double Cover Conjecture asserts that every graph without cut edges has a cycle double cover; Bondy's conjecture strengthens it for simple graphs. Since the cycles of a double cover have total length $2m$ and each has length at most $n$, a cycle double cover has at least $2m/n$ cycles (the average degree), so the complete graph $K_n$ needs at least $n-1$ cycles; the book calls a cycle double cover with at most $n-1$ cycles a small cycle double cover, and the conjecture says every simple graph without cut edges has one.

=== Literature review (status `partial`, as of 2026-09-10) ===
Bondy's small cycle double cover conjecture (every bridgeless graph on n vertices has a cycle double cover of size at most n-1) remains open in full generality. Partial results have been established for planar graphs: Jooken, Seamone, and Zamfirescu (2025) prove the bound for planar 4-connected graphs and show every planar 2-connected cubic graph on n > 4 vertices has a CDC of size at most n/2. Notably, the parent CDC conjecture (every bridgeless graph has some cycle double cover) was apparently proved in 2026 via an OpenAI-announced proof with an exposition by Sang-il Oum, but his exposition explicitly notes that Bondy's n-1 bound does not follow immediately from those methods.
- Jorik Jooken, Ben Seamone, Carol T. Zamfirescu (2025), Counting Small Cycle Double Covers [arXiv:2506.10604] (partial): Proves Bondy's n-1 bound for planar 4-connected graphs and shows every planar 2-connected cubic graph on n > 4 vertices has a CDC of size at most n/2; does not resolve the full conjecture.
- Sang-il Oum (2026), A proof of the cycle double cover conjecture by OpenAI: An exposition [arXiv:2607.16356] (survey): Expounds a 2026 OpenAI-announced proof of the parent CDC conjecture (every bridgeless graph has a cycle double cover); Section 9 explicitly notes Bondy's small CDC conjecture (at most n-1 cycles) does not follow from these methods.
