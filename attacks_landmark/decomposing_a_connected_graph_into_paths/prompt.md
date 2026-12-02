Attack the following open graph-theory problem.

Catalog id: decomposing_a_connected_graph_into_paths
Title: Decomposing a connected graph into paths.
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/decomposing_a_connected_graph_into_paths); importance: High
Attributed to: Gallai, Tibor (2013)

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
Conjecture Every simple connected graph on $ n $ vertices can be decomposed into at most $ \frac{1}{2}(n+1) $ paths.

=== Context ===
This conjecture is tight because a complete graph on $ n $ vertices cannot be covered by less than $ (n+1)/2 $ cycles. There is a similar conjecture about decomposition of an eulerian graph into cycles .

=== Literature review (status `partial`, as of 2026-05-08) ===
Gallai's 1968 conjecture — that every connected graph on $n$ vertices decomposes into at most $\lceil n/2 \rceil$ paths — remains open in general. Since the OPG posting date (2013) it has been verified for large families: graphs of maximum degree at most 5 (Bonamy–Perrett, 2016), graphs whose E-subgraph lies in a specific block family (Botler–Sambinelli, 2019), connected planar graphs except $K_3$ and $K_5^-$ (Blanché–Bonamy–Bonichon, 2021), and 2-degenerate graphs (Anto–Basavaraju, 2022). The full conjecture for all connected graphs is still unresolved.
- Marthe Bonamy, Thomas Perrett (2016), Gallai's path decomposition conjecture for graphs of small maximum degree [arXiv:1609.06257] (partial): Verifies Gallai's conjecture for every connected graph of maximum degree at most 5.
- Fabio Botler, Maycon Sambinelli (2019), Towards Gallai's path decomposition conjecture [arXiv:1911.04546] (partial): Verifies the conjecture for the family of graphs whose E-subgraph is a subgraph of a specific block family $\mathcal{G}$, generalising Fan's 2005 result.
- Alexandre Blanché, Marthe Bonamy, Nicolas Bonichon (2021), Gallai's path decomposition in planar graphs [arXiv:2110.08870] (partial): Proves that every connected planar graph except $K_3$ and $K_5^-$ decomposes into at most $\lfloor n/2 \rfloor$ paths.
- Nevil Anto, Manu Basavaraju (2023), Gallai's Path Decomposition for 2-degenerate Graphs [arXiv:2211.07159] (partial): Shows that any connected 2-degenerate graph on $n$ vertices, other than the triangle, decomposes into at most $\lfloor n/2 \rfloor$ paths.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): I prove Gallai's bound, with additional endpoint control, for connected graphs whose blocks are cliques or cycles. Caveats: This does not settle arbitrary connected graphs; no novelty is claimed for the special case.
