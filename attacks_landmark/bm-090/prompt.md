Attack the following open graph-theory problem.

Catalog id: bm-090
Title: Hypohamiltonian graphs of minimum degree at least 4
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: C. Thomassen (1978)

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
Is there a hypohamiltonian graph of minimum degree at least $4$?

=== Context ===
A graph is hypohamiltonian if it is not Hamiltonian but every vertex-deleted subgraph $G - v$ is Hamiltonian. The book shows that the Petersen graph is the smallest hypohamiltonian graph and that the Coxeter graph is also hypohamiltonian; both are cubic. The question is whether a hypohamiltonian graph can have all degrees at least $4$.

=== Literature review (status `open`, as of 2026-09-10) ===
The question of whether there exists a hypohamiltonian graph with minimum degree at least 4 remains a longstanding open problem first posed by Thomassen (1978). The main structural constraint known is that every planar hypohamiltonian graph must contain a vertex of degree 3 (Thomassen), so any hypothetical example with minimum degree ≥ 4 must be non-planar. C. T. Zamfirescu later strengthened this by showing every planar hypohamiltonian graph contains at least four cubic vertices. Multiple papers from 2019–2025 continue to describe the general question as open.
