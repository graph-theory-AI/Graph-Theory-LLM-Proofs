Attack the following open graph-theory problem.

Catalog id: bm-080
Title: Barnette's conjecture on 4-regular 4-polytopes
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: D.W. Barnette (?)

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
The graph of every 4-regular 4-polytope (every simple 4-dimensional convex polytope) is Hamiltonian.

=== Context ===
A $4$-polytope is the convex hull of a finite set of points of $\mathbb{R}^4$ not lying in a common hyperplane, and its graph has the vertices of the polytope as vertices and its $1$-dimensional faces (edges) as edges. The polytope is $4$-regular when its graph is $4$-regular, i.e. it is simple (every vertex lies in exactly four facets). The conjecture asserts that the graph of every such polytope has a Hamilton cycle. Attributed to D.W. Barnette; see Grünbaum (1970), p. 1145.

=== Literature review (status `open`, as of 2026-09-10) ===
Barnette's conjecture that every simple 4-dimensional convex polytope has a Hamiltonian graph remains open. It is attributed to D.W. Barnette and was referenced in Grünbaum (1970). Partial results have confirmed the conjecture for specific families of simple 4-polytopes, including Kalai's squeezed polytopes and their polars (Pfeifle 2001, citing also Hebble–Lee 2000). No complete proof or counterexample has been found.
- Julian Pfeifle (2001), Kalai's squeezed 3-spheres are polytopal [arXiv:math/0110240] (partial): Shows that the polars of Kalai's squeezed polytopes form a new family of simple 4-polytopes supporting Barnette's conjecture that all simple 4-polytopes admit a Hamiltonian circuit; also gives a shorter proof of Hebble–Lee's 2000 result that the dual graphs of these 4-polytopes are Hamiltonian.
