Attack the following open graph-theory problem.

Catalog id: bm-021
Title: Finding a second Hamilton cycle in a cubic graph
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: M. Chrobak and S. Poljak (1988)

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
Is the following problem in $\mathsf{P}$? Given a cubic graph $G$ and a Hamilton cycle in $G$, find a second Hamilton cycle in $G$.

=== Context ===
By Smith's theorem every edge of a cubic graph lies in an even number of Hamilton cycles, so a second Hamilton cycle always exists; the question is whether one can be found in polynomial time.

=== Literature review (status `open`, as of 2026-09-10) ===
The problem of finding a second Hamilton cycle in a cubic graph (given one Hamilton cycle) in polynomial time remains open as of 2026. The best known exact algorithm, due to Deligkas, Mertzios, Spirakis, and Zamaraev (2020), runs in time O(n · 2^((0.3−ε)n)) with polynomial space, which is an exponential-time improvement over prior work but far from polynomial. The same paper also gives a linear-time approximation algorithm that finds a second cycle of length at least n − 4α(√n + 2α) + 8, but this does not answer the membership-in-P question. No polynomial-time algorithm is known, and the problem has not been placed in P.
- Argyrios Deligkas, George B. Mertzios, Paul G. Spirakis, Viktor Zamaraev (2020), Exact and Approximate Algorithms for Computing a Second Hamiltonian Cycle [arXiv:2004.06036] (partial): Provides an exact algorithm in time O(n · 2^((0.3−ε)n)) with polynomial space for finding a second Hamilton cycle in cubic graphs, and a linear-time approximation algorithm guaranteeing a second cycle of length at least n − 4α(√n+2α)+8; the problem in P remains open.
