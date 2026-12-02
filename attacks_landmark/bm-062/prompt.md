Attack the following open graph-theory problem.

Catalog id: bm-062
Title: Kotzig's unique $k$-path conjecture
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: A. Kotzig (1979)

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
For $k \ge 3$ there is no graph in which every pair of vertices is connected by a unique path of length $k$.

=== Context ===
The length of a path is its number of edges. For $k = 2$ the property says that any two vertices have exactly one common neighbour, and the Friendship Theorem, proved in the book, shows that the graphs with this property are exactly the windmills (triangles sharing a common vertex); Kotzig's conjecture asserts that for every $k \ge 3$ no graph has the property that each pair of distinct vertices is joined by exactly one path of length $k$.

=== Literature review (status `partial`, as of 2026-09-10) ===
Kotzig's conjecture asserts that for k ≥ 3 no finite graph (called a P_k-graph or k-graph) exists in which every pair of vertices is connected by exactly one path of length k. The conjecture has been verified for all k ≤ 20 by Kostochka (1988), who also claimed—without publishing a proof—that his techniques extend to k ≤ 33. An earlier claimed proof for k ≥ 12 by Xing and Hu (1994) was identified as fatally flawed by Häggkvist in 2000. As of July 2026 the conjecture remains open in the general case.
- Kostochka, A.V. (1988), The nonexistence of certain generalized friendship graphs [] (partial): Proves that no P_k-graph with at least two vertices exists for all k ≤ 20, and claims (without a published proof) an extension to k ≤ 33.
- Xing, K.; Hu, B. (1994), On Kotzig's conjecture for graphs with a regular path-connectedness [10.1016/0012-365X(93)E0106-E] (partial): Claimed to prove the conjecture for k ≥ 12, but the proof was subsequently found to be flawed (error identified by Häggkvist in 2000).
