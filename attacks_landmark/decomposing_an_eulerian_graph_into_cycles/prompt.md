Attack the following open graph-theory problem.

Catalog id: decomposing_an_eulerian_graph_into_cycles
Title: Decomposing an eulerian graph into cycles.
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/decomposing_an_eulerian_graph_into_cycles); importance: Medium
Attributed to: Hajós, G. (2013)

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
Conjecture Every simple eulerian graph on $ n $ vertices can be decomposed into at most $ \frac{1}{2}(n-1) $ cycles.

=== Context ===
This conjecture is tight because a complete graph on $ 2k+1 $ vertices cannot be covered by less than $ k $ cycles. There is a similar conjecture about decomposition of a connected graph into paths .

=== Literature review (status `partial`, as of 2026-05-08) ===
Hajós' 1968 conjecture — that every simple Eulerian graph on $n$ vertices decomposes into at most $\lfloor (n-1)/2 \rfloor$ cycles — is still open in general. Since the OPG posting date (2013), it has been verified for several restricted classes: graphs of treewidth at most 3 (Botler–Sambinelli–Coelho–Lee, 2017), Eulerian graphs of pathwidth at most 6 (Fuchs–Gellert–Heinrich, 2017), and computationally for all Eulerian graphs of order at most 12 (Heinrich–Natale–Streicher, 2017). Approximate versions in dense graphs and progress on the closely related Erdős–Gallai cycle decomposition problem (Bucić–Montgomery, 2022) have also appeared.
- Fábio Botler, Maycon Sambinelli, Rafael S. Coelho, Orlando Lee (2017), On Gallai's and Hajós' Conjectures for graphs with treewidth at most 3 [arXiv:1706.04334] (partial): Verifies both Gallai's path decomposition conjecture and Hajós' cycle decomposition conjecture for graphs of treewidth at most 3.
- Elke Fuchs, Laura Gellert, Irene Heinrich (2017), Cycle decompositions of pathwidth-6 graphs [arXiv:1705.07066] (partial): Verifies Hajós' conjecture for Eulerian graphs of pathwidth at most 6 and shows these graphs satisfy the small cycle double cover conjecture.
- Irene Heinrich, Marco V. Natale, Manuel Streicher (2017), Hajós' cycle conjecture for small graphs [arXiv:1705.08724] (partial): Computationally verifies Hajós' conjecture for all simple Eulerian graphs on at most 12 vertices using preprocessing, heuristics, and integer programming.

=== Related result in github.com/openai/math ===
OpenAI's manuscript proves the Erdős–Gallai conjecture that every $n$-vertex graph splits into $O(n)$ cycles and edges, and deduces that every Eulerian graph splits into at most $Cn$ cycles. Hajós's bound $\frac12(n-1)$ is not reached: $C$ is not determined.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): Hajós' bound is proved here for graphs of maximum degree four admitting a triangle decomposition, with the stronger bound n/3 in the 4-regular case. Caveats: This is a restricted-class result, not a resolution of the conjecture; novelty is not claimed.
- gpt-6-astra (2026-09-16): verdict partial (high): Hajós' bound is proved here for L(H) whenever H is simple, connected and Eulerian with |E(H)| <= 2|V(H)| + 5, including all line graphs of connected simple 4-regular graphs. Caveats: This is a restricted-class result; novelty has not been checked, and the general conjecture is not resolved.
