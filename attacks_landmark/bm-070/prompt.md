Attack the following open graph-theory problem.

Catalog id: bm-070
Title: Weighted Caccetta–Häggkvist conjecture
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: B. Bollobás and A.D. Scott (1996)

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
Let $D$ be a strongly connected digraph with a positive weight function $w$ on its arcs such that $w^-(v) \ge 1$ and $w^+(v) \ge 1$ for every vertex $v$. Then $D$ contains a directed cycle of weight at least $1$.

=== Context ===
In this section of the book digraphs are strict, that is, without loops or multiple arcs. The arcs of $D$ carry positive real weights $w(a)$; $w^-(v)$ and $w^+(v)$ denote the total weight of the arcs entering and leaving $v$, and the weight of a directed cycle is the sum of the weights of its arcs. With all weights equal to $1/k$ the hypothesis says that every in- and out-degree is at least $k$. The book proves (Bollobás and Scott) the analogous statement for directed paths: if $w^+(v) \ge 1$ for all vertices $v$ but one, then $D$ has a directed path of weight at least $1$.

=== Literature review (status `open`, as of 2026-09-10) ===
The weighted Caccetta–Häggkvist conjecture, proposed by Bollobás and Scott, remains open as of 2026. Bollobás and Scott themselves proved the analogous statement for directed paths (that a strongly connected digraph with w^-(v) ≥ 1 and w^+(v) ≥ 1 for all v contains a directed path of total weight at least 1), but the extension to directed cycles has not been settled. No paper on arXiv or in the surveyed literature claims a proof or counterexample for the full cycle statement.
