Attack the following open graph-theory problem.

Catalog id: complexity_of_the_h_factor_problem
Title: Complexity of the H-factor problem.
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/complexity_of_the_h_factor_problem); importance: Medium
Attributed to: Kühn, Daniella, Osthus, Deryk (2013)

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
An $ H $ -factor in a graph $ G $ is a set of vertex-disjoint copies of $ H $ covering all vertices of $ G $ . Problem Let $ c $ be a fixed positive real number and $ H $ a fixed graph. Is it NP-hard to determine whether a graph $ G $ on $ n $ vertices and minimum degree $ cn $ contains and $ H $ -factor?

=== Context ===
The answer is positive for cliques and a few other graphs [KO06]. If we remove the minimum degree condition, the problem is NP-complete if and only if $ H $ has a component which contains at least 3 vertices, as shown by Hell and Kirkpatrick [HK].

=== Literature review (status `partial`, as of 2026-05-08) ===
Han and Treglown (JCTB 2020) provide a general tool that resolves much of the question: for any graph $H$ and any $\gamma>0$, deciding whether an $n$-vertex graph $G$ with $\delta(G)\ge(1-1/\chi_{cr}(H)+\gamma)n$ contains a perfect $H$-packing is polynomial-time solvable, while a complementary hardness result of Kühn and Osthus (TAMC 2017) shows that for many $H$ (including all complete multipartite $H$ whose second smallest color class has size at least 2) the problem becomes NP-complete just below this critical threshold, so that a sharp $P$/NP-hard dichotomy in the parameter $c$ holds for those $H$. A complete dichotomy at the critical threshold for all graphs $H$ is, however, still not fully established.
- Jie Han, Andrew Treglown (2020), The complexity of perfect matchings and packings in dense hypergraphs [arXiv:1609.06147] (partial): Gives, for every graph $F$, a minimum degree condition under which deciding existence of a perfect $F$-packing is polynomial-time solvable, and shows the threshold is best possible in many cases (lowering it makes the decision problem NP-complete), thereby largely answering the Kühn–Osthus question.
- Daniela Kühn, Deryk Osthus (2017), The Complexity of Perfect Packings in Dense Graphs [10.1007/978-3-319-55911-7_21] (partial): Provides the matching NP-hardness side, closing a long-standing hardness gap for all complete multipartite graphs $H$ whose second smallest color class has size at least 2, so that the polynomial/NP-hard transition at the critical chromatic threshold is sharp for these $H$.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): A uniform padding reduction preserves the unrestricted complexity dichotomy for 0 < c < 1/|H|, and an explicit expansion condition gives sharper hardness bounds. Caveats: The general higher-density regime and equality cases are not resolved here; literature novelty is not claimed.
- gpt-6-astra (2026-09-16): verdict partial (high): Weighted padding proves NP-hardness for P_(2k) at every c < 1/2 - 1/(2k), for k >= 2, and extends to connected trees and linear forests. Caveats: The general classification and most boundary cases remain unresolved; literature novelty has not been established.
