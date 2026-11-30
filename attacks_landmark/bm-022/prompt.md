Attack the following open graph-theory problem.

Catalog id: bm-022
Title: Internally disjoint odd paths: is it in co-NP?
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: C. Thomassen (1980)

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
Is the following problem in $\mathsf{co\text{-}NP}$? Given a graph $G$ and two $k$-subsets $X$ and $Y$ of $V(G)$, decide whether there exist $k$ internally disjoint $(X,Y)$-paths of odd length in $G$.

=== Context ===
For subsets $X$ and $Y$ of $V(G)$, an $(X,Y)$-path is a path that starts at a vertex of $X$, ends at a vertex of $Y$, and whose internal vertices belong to neither $X$ nor $Y$; paths are internally disjoint if they have no internal vertex in common, a $k$-subset is a set of $k$ vertices, and the length of a path is its number of edges. Membership in $\mathsf{co\text{-}NP}$ means that whenever the answer is no there is a certificate of this fact checkable in polynomial time, i.e. a good characterisation of the graphs without such paths. Without the parity condition the problem is solvable in polynomial time by flow methods (Menger's theorem); the question is whether requiring all paths to have odd length still allows such a characterisation.

=== Literature review (status `open`, as of 2026-09-10) ===
Thomassen (1980) asked whether the problem of deciding, given a graph G and two k-subsets X and Y of V(G), whether there exist k internally disjoint (X,Y)-paths of odd length, is in co-NP (where k is part of the input). No resolution of this specific question has been found in the literature. For fixed k, the parity k-disjoint paths problem—deciding whether k vertex-disjoint paths exist each with a specified parity—is solvable in nearly linear time (Kawarabayashi, Reed, and Wollan, FOCS 2011), but this does not resolve the variable-k membership question. The co-NP question posed by Thomassen remains open.
