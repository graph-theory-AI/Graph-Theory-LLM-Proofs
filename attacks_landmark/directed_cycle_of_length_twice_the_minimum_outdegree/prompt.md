Attack the following open graph-theory problem.

Catalog id: directed_cycle_of_length_twice_the_minimum_outdegree
Title: Directed path of length twice the minimum outdegree
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/directed_cycle_of_length_twice_the_minimum_outdegree); importance: High
Attributed to: Thomassé, Stéphan (2013)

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
Conjecture Every oriented graph with minimum outdegree $ k $ contains a directed path of length $ 2k $ .

=== Context ===
In fact, Thomassé made the following stronger conjecture which implies the celebrated Cacetta-Häggkvist Conjecture . Conjecture Every digraph with minimum outdegree $ k $ and directed girth $ g $ , contains a directed path of length $ (g-1)k $ . This conjecture holds easily when $ g=2 $ . For $ g=3 $ it is the above conjecture which is still open.

=== Literature review (status `partial`, as of 2026-05-08) ===
Thomassé's conjecture — every oriented graph with minimum outdegree $k$ contains a directed path of length $2k$ — remains open. Cheng and Keevash (2024) proved the first non-trivial lower bound: every oriented graph with minimum outdegree $\delta$ contains a directed path of length $\frac{3}{2}\delta$, leaving a gap to the conjectured $2\delta$. The stronger generalisation to digraphs with girth $g \geq 4$ was disproved by counterexamples, but the $g=3$ (oriented-graph) case is still open.
- Yangyang Cheng, Peter Keevash (2024), On the length of directed paths in digraphs [arXiv:2402.16776] (partial): Proves that every oriented graph with minimum outdegree $\delta$ contains a directed path of length $\frac{3}{2}\delta$ (first non-trivial bound), while also disproving Thomassé's general conjecture for all girth $g \geq 4$.
- Maya Stein (2024), Oriented trees and paths in digraphs [arXiv:2310.18719] (survey): Survey noting that Thomassé's conjecture (directed path of length $2k$ in oriented graphs with minimum outdegree $k$) 'seems wide open' and reviewing related partial results.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): I prove the self-contained bound min(2k,k+4) for the length of a directed path, establishing the conjecture for k≤4. Caveats: The general case remains unresolved here; no novelty claim or independent verification of the supplied literature is made.
