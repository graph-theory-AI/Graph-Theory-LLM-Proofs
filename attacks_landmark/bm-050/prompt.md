Attack the following open graph-theory problem.

Catalog id: bm-050
Title: Gyárfás's tree conjecture for triangle-free graphs
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: A. Gyárfás (1975)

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
Every triangle-free graph of infinite chromatic number contains every finite tree as an induced subgraph.

=== Context ===
It would follow from the Gyárfás–Sumner conjecture, which asserts that for every tree $T$ there is a function $f_T$ such that $\chi(G) \le f_T(\omega(G))$ for every graph $G$ with no induced subgraph isomorphic to $T$: a triangle-free graph ($\omega \le 2$) without an induced copy of $T$ would then have all its finite subgraphs of chromatic number at most $f_T(2)$, hence, by the de Bruijn–Erdős compactness theorem, finite chromatic number. The infinite formulation is equivalent to saying that triangle-free graphs of sufficiently large finite chromatic number contain any given tree as an induced subgraph.

=== Literature review (status `partial`, as of 2026-09-10) ===
The conjecture that every triangle-free graph of infinite chromatic number contains every finite tree as an induced subgraph remains open in general. It follows from the Gyárfás–Sumner conjecture (item 49), which is itself open. Partial results are known: Martin (2016) proved that certain radius-three trees appear as induced subgraphs in radius-two triangle-free graphs of sufficiently large chromatic number, establishing the conjecture for this restricted class of graphs and trees. No full resolution has been found in the literature.
- Ryan R. Martin (2016), A note on a conjecture of Gyárfás [arXiv:1605.06638] (partial): Proves that, given one member T of a particular family of radius-three trees, every radius-two triangle-free graph G with large enough chromatic number contains an induced copy of T — a special case of item 50 restricted to specific trees and radius-two triangle-free host graphs.
