Attack the following open graph-theory problem.

Catalog id: bm-033
Title: Erdős–Sós conjecture
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: P. Erdős and V.T. Sós (1963)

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
If $G$ is a simple graph on $n$ vertices with $m > n(k-1)/2$ edges, then $G$ contains every tree with $k$ edges.

=== Context ===
Here $n$ and $m$ denote the numbers of vertices and edges of the simple graph $G$, so the hypothesis says that $G$ has average degree greater than $k-1$, and 'contains' means contains as a subgraph (not necessarily induced). The bound is best possible, since a disjoint union of copies of $K_k$ has exactly $n(k-1)/2$ edges and no tree with $k$ edges (which has $k+1$ vertices). The book shows that a simple graph of minimum degree $k$ contains every tree with $k$ edges, and deduces that average degree at least $2(k-1)$ suffices.

=== Literature review (status `partial`, as of 2026-09-10) ===
The Erdős–Sós conjecture (1963) remains open in full generality. Major partial results have appeared: Pokrovskiy (2024) proved the conjecture for all sufficiently large bounded-degree trees; Davoodi, Piguet, Řada, and Sanhueza-Matamala (2026) established an asymptotic version for dense host graphs without any degree restriction on the guest tree; Reed and Stein (2026) proved the conjecture exactly (without approximation) for dense host graphs when k ≥ γn for any fixed γ > 0, also resolving a 51-year-old problem of Erdős and Graham on multicolor Ramsey numbers for trees. The long-announced proof by Ajtai, Komlós, Simonovits, and Szemerédi for sufficiently large k remains unpublished.
- Alexey Pokrovskiy (2024), Hyperstability in the Erdős-Sós Conjecture [arXiv:2409.15191] (partial): Proves the Erdős–Sós conjecture for all sufficiently large bounded-degree trees, by establishing a structure theorem that converts sparse T-free graphs into dense T-free ones amenable to regularity methods.
- Akbar Davoodi, Diana Piguet, Hanka Řada, Nicolás Sanhueza-Matamala (2026), The asymptotic version of the Erdős-Sós conjecture and beyond [arXiv:2603.17755] (partial): Proves an asymptotic version of the Erdős–Sós conjecture for dense host graphs without any bounded-degree restriction on the guest tree, as a consequence of a more general tree-containment result.
- Bruce Reed, Maya Stein (2026), The Erdős-Sós conjecture in dense graphs [arXiv:2609.05417] (partial): Proves the Erdős–Sós conjecture exactly (without approximation) for all graphs on n vertices when k ≥ γn for any fixed γ > 0, and as a byproduct resolves a 51-year-old problem of Erdős and Graham on multicolor Ramsey numbers for trees.
