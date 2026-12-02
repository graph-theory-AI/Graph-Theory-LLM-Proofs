Attack the following open graph-theory problem.

Catalog id: bm-034
Title: Even-cycle Turán number
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: P. Erdős (1971)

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
For every $k \ge 2$ there is a positive constant $c$ such that $\mathrm{ex}(n, C_{2k}) \ge c\, n^{1+1/k}$.

=== Context ===
$\mathrm{ex}(n, C_{2k})$ is the maximum number of edges of a simple graph on $n$ vertices with no cycle of length $2k$; the Bondy–Simonovits theorem gives the matching upper bound $O(n^{1+1/k})$. Known for $k = 2, 3, 5$.

=== Literature review (status `partial`, as of 2026-09-10) ===
The conjecture that ex(n, C_{2k}) >= c * n^{1+1/k} for all k >= 2 remains open in general. The lower bound is established only for k = 2 (via polarity graphs giving Theta(n^{3/2})), k = 3 (incidence graphs of projective planes giving Theta(n^{4/3})), and k = 5 (related to generalized hexagons, giving Theta(n^{6/5})). For all other k, the best known general lower bound is the Lazebnik–Ustimenko–Woldar construction (1995) yielding ex(n, C_{2k}) >= c * n^{1 + 2/(3k-3)}, which falls short of the conjectured n^{1+1/k}. No recent breakthrough resolving the conjecture for all k was found in a thorough search through 2026.
