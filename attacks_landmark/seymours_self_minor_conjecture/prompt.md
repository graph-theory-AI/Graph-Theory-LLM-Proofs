Attack the following open graph-theory problem.

Catalog id: seymours_self_minor_conjecture
Title: Seymour's self-minor conjecture
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/seymours_self_minor_conjecture); importance: High
Attributed to: Seymour, Paul D. (2007)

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
Conjecture Every infinite graph is a proper minor of itself.

=== Context ===
Robertson and Seymour famously proved that the set of all finite graphs is well-quasi-ordered by the minor relation. More precisely, if we let $ G_1,G_2,\ldots $ be an infinite sequence of graphs, then there exist $ i < j $ so that $ G_i $ is a minor of $ G_j $ . Their theory also gives us a rough structure theorem for the family of graphs without a fixed minor - a powerful tool for studying minors in finite graphs. On the other hand, there are still large gaps in our understanding of minors of infinite graphs. For instance, while it is known that Wagner's conjecture does not hold in general for infinite graphs [T], it is possible that countably infinite graphs are well quasi-ordered. The conjecture highlighted above is especially interesting, because (if true) it would imply the well quasi-ordering of finite graphs. Indeed, the well quasi-ordering of finite graphs is equivalent to the statement that every infinite set $ \Omega $ of finite graphs contains two distinct members, one of which is a minor of the other. This latter statement follows from the above conjecture, since we may form a single infinite graph $ G $ from the disjoint union of the graphs in $ \Omega $ , and the proper self-minor of $ G $ gives us a pair of graphs in $ \Omega $ with one a minor of the other.

=== Literature review (status `partial`, as of 2026-05-08) ===
The conjecture as literally stated (every infinite graph is a proper minor of itself) was already disproved by Oporowski for uncountable graphs before the 2007 OPG posting; the interesting open case concerns countable infinite graphs. Georgakopoulos (2025) established a significant partial result, proving Seymour's self-minor conjecture for rayless graphs of any cardinality as a corollary of his work on better-quasi-ordering under graph minors. The case of countable graphs containing rays remains open.
- Agelos Georgakopoulos (2025), On better-quasi-ordering under graph minors [arXiv:2510.19285] (partial): Proves Seymour's self-minor conjecture for rayless graphs of any cardinality (i.e., for every infinite rayless graph $G$ there exists a proper minor embedding $g: G \prec G$), a result that was previously open even for countable graphs.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): A finite-terminal pumping argument establishes proper contraction self-minors for graphs with a one-ended, locally finite, thin component behind a finite separator. Caveats: Special case only; no novelty claim, and the catalog's literature-status assertions were not independently verified.
