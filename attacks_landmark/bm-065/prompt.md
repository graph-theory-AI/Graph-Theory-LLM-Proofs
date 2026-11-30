Attack the following open graph-theory problem.

Catalog id: bm-065
Title: Bondy's linear-length cycle conjecture for cyclically 4-edge-connected cubic graphs
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: J.A. Bondy (?)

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
There is a positive constant $c$ such that every 3-connected, cyclically 4-edge-connected cubic graph on $n$ vertices contains a cycle of length at least $cn$.

=== Context ===
A graph is cyclically $k$-edge-connected if it has no edge cut with fewer than $k$ edges whose deletion leaves two components that each contain a cycle. The conjecture asserts that 3-connected cubic graphs that are moreover cyclically 4-edge-connected have cycles of length linear in the number of vertices. Attributed to J.A. Bondy; see Fleischner and Jackson (1989).

=== Literature review (status `open`, as of 2026-09-10) ===
No proof or disproof of the full conjecture has been found. The Dominating Cycle Conjecture, if true, would imply a circumference of at least 0.75n for cyclically 4-edge-connected cubic graphs, giving Bondy's conjecture with c = 0.75; but the Dominating Cycle Conjecture itself remains open. The 2025 French edition of the textbook retains this problem. Recent work (Máčajová–Mazák 2013) constructs cyclically 4-edge-connected cubic graphs with circumference ratio at most 0.876, illustrating the gap between known upper and lower bounds, while Lo (2026) gives cycle-length structure results in the planar subcase.
- Edita Máčajová, Ján Mazák (2013), Cubic graphs with large circumference deficit [arXiv:1310.1042] (partial): Constructs infinite classes of cyclically 4-edge-connected cubic graphs whose circumference ratio c(G)/|V(G)| is bounded above by 0.876; also notes that the Dominating Cycle Conjecture would imply a linear lower bound of 0.75n for the circumference of cyclically 4-edge-connected cubic graphs.
- On-Hei Solomon Lo (2026), A note on cycles in cyclically 4-edge-connected cubic planar graphs [arXiv:2605.03786] (partial): Proves cycle-length structure results for graphs derived from cyclically 4-edge-connected cubic planar graphs (excluding K_4): if such a derived graph has circumference at least k (even, ≥ 4) then it contains a cycle of length between k and 3k/2; does not establish a linear circumference lower bound for the full class.
