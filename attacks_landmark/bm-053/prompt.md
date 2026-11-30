Attack the following open graph-theory problem.

Catalog id: bm-053
Title: Albertson's toroidal colouring conjecture
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: M.O. Albertson (1981)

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
Every toroidal graph has three vertices whose deletion leaves a 4-colourable graph.

=== Context ===
A toroidal graph is one that can be embedded on the torus. The book reports that Albertson conjectured more generally that for every surface $\Sigma$ there is an integer $f(\Sigma)$ such that all but $f(\Sigma)$ vertices of any graph embeddable on $\Sigma$ can be $4$-coloured, the torus case being $f = 3$ (three is needed since $K_7$ embeds on the torus). Thomassen proved that there are exactly four $6$-critical graphs on the torus and deduced that all but two vertices of a toroidal graph can be $5$-coloured; Albertson and Hutchinson showed that a graph embeddable on the sphere with $k$ handles becomes planar after deleting at most $k\sqrt{2n}$ vertices.

=== Literature review (status `open`, as of 2026-09-10) ===
Albertson (1981) asked whether every toroidal graph can be made 4-colourable by deleting at most three vertices (M_1 = 3). An infinite family of toroidal graphs requires exactly three deletions, so the bound cannot be lowered. Thomassen proved the five-colour analogue without invoking the Four Colour Theorem, and Hutchinson–Miller showed that all but O(√(gn)) vertices of an n-vertex genus-g graph can be 4-coloured. As of 2018 both the original conjecture (M_1 = 3 for the torus) and the weaker question asking for any finite bound K remain open.
- Dan Král', Jon Noel (Problem 5) (2018), Open Problems for the Barbados Graph Theory Workshop 2018 [https://web.math.princeton.edu/~pds/barbados18/openproblems2018.html] (survey): Identifies Albertson's conjecture (every toroidal graph is 4-colourable after deleting at most 3 vertices) as open in 2018, notes an infinite family requiring exactly 3 deletions, and observes that even the weaker question of whether any finite bound K exists remains unresolved.
