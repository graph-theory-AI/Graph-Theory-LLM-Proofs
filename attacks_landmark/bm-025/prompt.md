Attack the following open graph-theory problem.

Catalog id: bm-025
Title: Thomassen's spanning k-connected bipartite subgraph conjecture
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: C. Thomassen (1989)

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
Every $2k$-connected digraph contains a spanning $k$-connected oriented subgraph.

=== Context ===
A digraph $D$ is $k$-connected if it has more than $k$ vertices and $D - S$ is strongly connected for every set $S$ of fewer than $k$ vertices. An oriented graph is a digraph without loops, multiple arcs or pairs of opposite arcs (an orientation of a simple graph); a spanning oriented subgraph of $D$ keeps all vertices of $D$ and, of each pair of opposite arcs, at most one. The conjecture thus asks that one can delete arcs from a $2k$-connected digraph so as to destroy all pairs of opposite arcs while keeping all vertices and $k$-connectivity. Applied to the symmetric digraph of a $2k$-connected graph it would give a $k$-connected orientation of that graph; it is a vertex-connectivity analogue of Nash-Williams' theorem, proved in the book, that every $2k$-edge-connected graph has a $k$-arc-connected orientation.

=== Literature review (status `partial`, as of 2026-09-10) ===
The full conjecture — that every 2k-connected graph contains a spanning k-connected bipartite subgraph — remains open, as does Thomassen's more general question of whether any function f(k) independent of n suffices. Delcourt and Ferber (2015) proved f(k,n) ≤ 10^10 k^3 log n (true up to a log n factor), and Yuster (2024) improved this to f(k,n) ≤ 22k^2 log n, reducing the degree in k from cubic to quadratic while the n-dependence remains logarithmic.
- Delcourt, Michelle; Ferber, Asaf (2015), On a Conjecture of Thomassen [arXiv:1410.4902] (partial): Proves Thomassen's conjecture up to a log n factor, establishing f(k,n) ≤ 10^10 k^3 log n, giving the first quantitative bound on the connectivity needed to guarantee a spanning k-connected bipartite subgraph.
- Yuster, Raphael (2024), Highly Connected Graphs Have Highly Connected Spanning Bipartite Subgraphs [arXiv:2403.15599] (partial): Improves Delcourt–Ferber's bound to f(k,n) ≤ 22k^2 log n (and ≤ 30√(n(k+1)) in the linear regime), reducing the degree in k from cubic to quadratic; the specific conjecture f(k) = 2k and even the existence of any f(k) independent of n remain open.
