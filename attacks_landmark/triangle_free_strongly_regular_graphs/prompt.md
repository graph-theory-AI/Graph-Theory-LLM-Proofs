Attack the following open graph-theory problem.

Catalog id: triangle_free_strongly_regular_graphs
Title: Triangle free strongly regular graphs
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/triangle_free_strongly_regular_graphs); importance: High
Attributed to: ? (2007)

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
Problem Is there an eighth triangle free strongly regular graph?

=== Context ===
A regular graph $ G $ is strongly regular if there exist integers $ \lambda, \mu $ so that every pair of adjacent vertices have exactly $ \lambda $ common neighbors, and every pair of nonadjacent vertices have exactly $ \mu $ common neighbors. To eliminate degeneracies, we shall further assume that $ \mu \ge 1 $ . If $ G $ is $ k $ -regular and $ |V(G)| = n $ , then we say that $ G $ is a $ (n,k,\lambda,\mu) $ strongly regular graph. There are exactly seven triangle-free strongly regular graphs known: The five cycle, the Petersen Graph , The Clebsch Graph, the Hoffman-Singleton Graph , The Gewirtz Graph, the Higman-Sims Graph, and a $ (77,16,0,4) $ strongly regular subgraph of the Higman-Sims graph. Every Moore Graph of diameter 2 is a triangle-free strongly regular graph, so if there is a 57-regular Moore Graph of diameter 2, this would add another to the list. See Andries Brouwer's graph descriptions for more on these graphs.

=== Literature review (status `open`, as of 2026-05-08) ===
As of 2026, exactly seven triangle-free strongly regular graphs are known (the 5-cycle, Petersen, Clebsch, Hoffman-Singleton, Gewirtz, Higman-Sims, and the $(77,16,0,4)$ Higman-Sims subgraph), and the question of whether an eighth exists remains open. The most natural candidate is the hypothetical Moore graph of degree 57, which would give a strongly regular graph with parameters $(3250, 57, 0, 1)$; a 2020 claimed proof of its non-existence was shown to be flawed (Faber and Keegan, 2022), and the existence question remains one of the most famous open problems in algebraic graph theory.
- Vance Faber, Jonathan Keegan (2022), Existence of a Moore graph of degree 57 is still open [arXiv:2210.09577] (reduction): Refutes a 2020 claimed proof that no Moore graph of degree 57 exists, showing the underlying system of equations has solutions in each diagonal block, and reformulates the existence question as: the Moore graph exists if and only if a certain family of permutation systems with specific properties has no solutions.
- Andries E. Brouwer, Hendrik Van Maldeghem (2022), Strongly Regular Graphs [https://www.cambridge.org/core/books/strongly-regular-graphs/DDAB43256A32177837C0BE6AF647CC8B] (survey): Comprehensive monograph on strongly regular graphs covering all known triangle-free examples and the open problem of whether an eighth exists, including a complete table of feasible parameter sets with up to 1300 vertices.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): For the intended non-bipartite problem, I obtain a parameter sieve excluding new parameter sets below 162 vertices and rule out Cayley realizations of the degree-57 candidate. Caveats: No novelty or graph-uniqueness claim; these necessary conditions do not resolve existence, and the literal definition admits every K_{m,m}.
