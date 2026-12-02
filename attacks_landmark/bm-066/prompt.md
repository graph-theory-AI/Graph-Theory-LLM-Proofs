Attack the following open graph-theory problem.

Catalog id: bm-066
Title: Birmelé's conjecture on long cycles
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: E. Birmelé (2003)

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
If any two cycles of length at least $k$ in a graph intersect, then the graph has a set of $k$ vertices meeting every cycle of length at least $k$.

=== Context ===
Two cycles intersect if they have a common vertex, and the length of a cycle is its number of edges. The hypothesis is that the graph has no two vertex-disjoint cycles of length at least $k$; the conclusion is that some set of $k$ vertices meets (contains a vertex of) every cycle of length at least $k$. This is the case of packing number one of an Erdős–Pósa-type duality for long cycles.

=== Literature review (status `partial`, as of 2026-09-10) ===
The conjecture is known in the literature as the Birmelé–Bondy–Reed conjecture: every graph without two vertex-disjoint cycles of length at least ℓ has a set of at most ℓ vertices meeting all cycles of length at least ℓ. It remains open. A sequence of papers has improved the bound: Birmelé–Bondy–Reed proved 2ℓ+3 vertices suffice; Meierling–Rautenbach–Sasse improved this to 5ℓ/3+29/2; Ma and Zu (2021) further improved to 3ℓ/2+7/2. No resolution was found in papers from 2022–2026.
- Jie Ma, Chunlei Zu (2021), Towards a conjecture of Birmelé-Bondy-Reed on the Erdős-Pósa property of long cycles [arXiv:2112.14065] (partial): Proves that every graph without two vertex-disjoint cycles of length ≥ ℓ contains a set of at most 3ℓ/2+7/2 vertices meeting all such cycles, improving the previous best bound of 5ℓ/3+29/2 due to Meierling–Rautenbach–Sasse.
