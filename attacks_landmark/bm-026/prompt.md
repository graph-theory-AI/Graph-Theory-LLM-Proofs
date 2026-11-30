Attack the following open graph-theory problem.

Catalog id: bm-026
Title: Orientable five cycle double cover conjecture
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: D. Archdeacon (1984); F. Jaeger (1988) (1984)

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
Every 2-edge-connected graph has an orientable double cover by five even subgraphs.

=== Context ===
A cycle double cover of a graph is orientable if its cycles can be oriented as directed cycles that together traverse every edge once in each direction; a double cover by even subgraphs (spanning subgraphs with all degrees even) is orientable if its members can be decomposed into cycles forming an orientable cycle double cover. This conjecture strengthens both the five cycle double cover conjecture (every 2-edge-connected graph has a double cover by at most five even subgraphs) and the orientable cycle double cover conjecture. By a theorem of Jaeger proved in the book, a graph with an orientable double cover by $k$ even subgraphs has a $k$-flow, so the conjecture also implies Tutte's 5-Flow Conjecture.

=== Literature review (status `open`, as of 2026-09-10) ===
The orientable five cycle double cover conjecture (every 2-edge-connected graph has an orientable double cover by five even subgraphs, attributed to Archdeacon 1984 and Jaeger 1988) remains open as of September 2026. It is strictly stronger than both the ordinary cycle double cover conjecture and the five-cycle double cover conjecture. The July 2026 proof of the cycle double cover conjecture (by OpenAI/GPT 5.6, expounded by Oum) does not resolve it; Oum's exposition explicitly labels the orientable 5-CDC as Conjecture 21 and leaves it open. The Open Problem Garden page for (m,n)-cycle covers likewise records it as open with limited progress.
- Sang-il Oum (2026), A Proof of the Cycle Double Cover Conjecture by OpenAI: An Exposition [arXiv:2607.16356] (survey): Proves the general cycle double cover conjecture (Theorem 1) via an exposition of the OpenAI/GPT-5.6 proof, but explicitly lists the orientable 5-cycle double cover conjecture as Conjecture 21 and leaves it open; notes it would imply Tutte's 5-flow conjecture.
