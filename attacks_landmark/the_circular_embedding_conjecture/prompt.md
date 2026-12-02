Attack the following open graph-theory problem.

Catalog id: the_circular_embedding_conjecture
Title: The circular embedding conjecture
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/the_circular_embedding_conjecture); importance: High
Attributed to: Haggard, Gary (2007)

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
Conjecture Every 2- connected graph may be embedded in a surface so that the boundary of each face is a cycle.

=== Context ===
This conjecture implies the cycle double cover conjecture , since the list of cycles which bound faces covers each edge exactly twice. Let $ G $ be a cubic graph, let $ L $ be a list of cycles covering every edge of $ G $ exactly two times, and form a topological space by gluing a disc to each circuit in $ L $ . This space is a surface, and every face is bounded by a cycle. Thus, the circular embedding conjecture and the cycle double cover conjecture are equivalent for cubic graphs. For general graphs, this construction may fail since the neighborhood of a vertex may not be a disc (it could be a pinchpoint). A stronger variant of this conjecture asserts that it is possible to find an embedding as above with the added condition that the dual graph is 5-colorable. This variant implies The five cycle double cover conjecture since the circuits bounding faces of a given color class may be grouped into a cycle. Next we state a different strengthening which asserts that we may find an embedding as above into an orientable surface. Conjecture (The oriented circular embedding conjecture) Every 2-connected graph may be embedded in an orientable surface so that the boundary of each face is a circuit. If this conjecture is true, then the oriented cycle double cover conjecture (see cycle double cover ) is also true, since the list of circuits bounding faces all traversed in the clockwise direction cover each edge exactly once in each direction (since the surface is orientable, we may specify a global clockwise orientation). As was the case above, the oriented circular embedding conjecture is equivalent to the oriented cycle double cover conjecture for cubic graphs. Also as above, there is a strengthening of this conjecture which asserts that the graph may be embedded so that the dual graph is 5-colorable. If true, this would imply The orientable five cycle double cover conjecture.

=== Literature review (status `partial`, as of 2026-09-06) ===
The circular embedding conjecture (equivalently, the strong embedding conjecture) is now settled for cubic graphs and remains open for general 2-connected graphs. The cubic case follows from the July 2026 proof of the cycle double cover conjecture (OpenAI/GPT-5.6; exposition arXiv:2607.16356, Section 1) via the classical reduction in Jaeger's survey: for cubic graphs a cycle double cover and a closed 2-cell embedding are interchangeable. Earlier progress: Ellingham and Zha (2011) proved the orientable variant for 2-connected projective-planar cubic graphs, and Ghanbari and Sámal (2026) develop facial-diagram tools bounding singular edges in circular 2-cell embeddings. The general (non-cubic) case, and the orientable strengthening, are untouched by the new proof.
- Sang-il Oum (2026), A proof of the cycle double cover conjecture by OpenAI: An exposition [arXiv:2607.16356] (partial): The cycle double cover conjecture is now a theorem (proof announced by OpenAI in July 2026; Theorem 1 of this exposition). Since a cycle double cover of a cubic graph yields a strong (closed 2-cell) embedding -- the reduction recorded in Jaeger's survey -- the circular embedding conjecture now holds for all 2-connected cubic graphs. Section 1 states it explicitly: "Theorem 1 proves Conjecture 2 for cubic graphs". The conjecture remains open for general 2-connected graphs, and the embedding it produces need not be orientable.
- M. N. Ellingham, Xiaoya Zha (2009), Orientable embeddings and orientable cycle double covers of projective-planar graphs [arXiv:0911.2713] (partial): Proves that every 2-connected projective-planar cubic graph has a closed 2-cell (circular) embedding in some orientable surface, and that every 2-edge-connected projective-planar graph has an orientable cycle double cover, establishing the oriented circular embedding conjecture for this graph class.
- Babak Ghanbari, Robert Šámal (2026), Facial diagrams and cycle double cover [arXiv:2605.01410] (partial): Introduces a facial-diagram framework for circular 2-cell embeddings of cubic graphs, studies an edge-twisting operation that transforms one 2-cell embedding into another, and derives bounds on the number of singular edges, providing new tools for attacking the circular embedding / cycle double cover conjecture.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): A vertex-replication construction proves the conjecture for vertex-cover number at most three and gives an explicit size bound for bounded-cover counterexamples. Caveats: Restricted, possibly known results; no general or orientable solution is claimed, and the proposed finite search was not executed.
