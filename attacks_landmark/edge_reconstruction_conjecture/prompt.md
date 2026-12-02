Attack the following open graph-theory problem.

Catalog id: edge_reconstruction_conjecture
Title: Edge Reconstruction Conjecture
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/edge_reconstruction_conjecture); importance: High
Attributed to: Harary, Frank (2008)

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
Conjecture Every simple graph with at least 4 edges is reconstructible from it's edge deleted subgraphs

=== Context ===
It is known that if a graph is vertex reconstructible then it is edge reconstructible.

=== Literature review (status `open`, as of 2026-05-08) ===
Harary's Edge Reconstruction Conjecture (1964) — that every simple graph with at least 4 edges is determined up to isomorphism by its multiset of edge-deleted subgraphs — remains open. Recent work since 2008 has produced reformulations (e.g., a combinatorial $K$-theory framework) and partial results for restricted graph classes (e.g., unicyclic graphs with three non-isomorphic subtrees) and for reconstructing graph polynomials from the edge-deck, but no proof or counterexample to the original conjecture has appeared.
- Maxine E. Calle, Julian J. Gould (2024), A combinatorial $K$-theory perspective on the Edge Reconstruction Conjecture in graph theory [arXiv:2402.14986] (reduction): Reformulates the edge reconstruction conjecture using the $K$-theory of categories with covering families, providing an abstract algebraic framework for the problem rather than a resolution.
- Anthony E. Pizzimenti, Umarkhon Rakhimov (2024), Reconstructing edge-deleted unicyclic graphs [arXiv:2411.03133] (partial): Proves that the edge reconstruction conjecture holds for unicyclic graphs (graphs with exactly one cycle) that have three non-isomorphic subtrees attached to the cycle.
- Jingyuan Zhang, Xian'an Jin, Weigen Yan, Qinghai Liu (2023), On the edge reconstruction of the characteristic and permanental polynomials of a simple graph [arXiv:2310.07104] (partial): Shows that for a simple graph $G$ with $|V|\neq|E|$, the characteristic, permanental, and Laplacian polynomials of $G$ can be reconstructed from polynomial information of edge-deleted and vertex-pair-deleted subgraphs.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): A parity-counting argument gives rigorous density, symmetry, and local-completion criteria for edge reconstruction, but does not resolve the general conjecture. Caveats: No general proof or counterexample is obtained, and no novelty is claimed for these partial results.
