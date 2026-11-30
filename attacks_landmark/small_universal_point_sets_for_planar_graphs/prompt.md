Attack the following open graph-theory problem.

Catalog id: small_universal_point_sets_for_planar_graphs
Title: Universal point sets for planar graphs
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/small_universal_point_sets_for_planar_graphs); importance: High
Attributed to: Mohar, Bojan (2007)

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
We say that a set $ P \subseteq {\mathbb R}^2 $ is $ n $ - universal if every $ n $ vertex planar graph can be drawn in the plane so that each vertex maps to a distinct point in $ P $ , and all edges are (non-intersecting) straight line segments. Question Does there exist an $ n $ -universal set of size $ O(n) $ ?

=== Context ===
More generally, if we let $ f(n) $ denote the size of the smallest $ n $ -universal set, we are interested in the behaviour of $ f $ . The best known upper bound is $ f(n) = O(n^2) $ . Indeed, every $ n $ -vertex planar graph can be drawn as required in the $ n \times n $ grid [dFPP], [S]. On the flip side, it is known that $ f(n) \ge 1.098n $ for sufficiently large $ n $ [CH].

=== Literature review (status `partial`, as of 2026-05-08) ===
The question of whether an $n$-universal set of size $O(n)$ exists for all $n$-vertex planar graphs remains open. The best general upper bound has been improved from $n^2/2 - O(n)$ to $n^2/4 - \Theta(n)$ (Bannister et al., 2014), and the lower bound has been raised from $1.098n$ to $(1.293-o(1))n$ (Scheucher et al., 2019). For restricted classes, linear-size universal point sets of size $2n-2$ have been achieved for bipartite planar graphs and planar graphs of maximum degree 3 (Felsner et al., 2023).
- Michael J. Bannister, Zhanpeng Cheng, William E. Devanny, David Eppstein (2014), Superpatterns and Universal Point Sets [arXiv:1308.0403] (partial): Improved the upper bound on universal point set size for all planar graphs from $n^2/2 - O(n)$ to $n^2/4 - \Theta(n)$ via superpatterns, and proved near-linear universal point sets suffice for planar graphs of bounded pathwidth.
- Jean Cardinal, Michael Hoffmann, Vincent Kusters (2012), On Universal Point Sets for Planar Graphs [arXiv:1209.3594] (partial): Proved there is no $n$-universal point set of size $n$ for any $n \geq 15$, and verified via exhaustive search that universal point sets exist for all planar graphs on $n \leq 10$ vertices.
- Manfred Scheucher, Hendrik Schrezenmaier, Raphael Steiner (2019), A Note On Universal Point Sets for Planar Graphs [arXiv:1811.06482] (partial): Improved the lower bound from $1.235n$ to $(1.293-o(1))n$, and showed by exhaustive computer search that no set of 11 points admits straight-line drawings of all planar graphs on 11 vertices.
- Stefan Felsner, Hendrik Schrezenmaier, Felix Schröder, Raphael Steiner (2023), Linear Size Universal Point Sets for Classes of Planar Graphs [arXiv:2303.00109] (partial): Constructed an 'exploding double chain' universal point set of size $2n-2$ for bipartite planar graphs and for planar graphs of maximum degree 3, the first linear-size universal point set for classes beyond outerplanar graphs.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): I construct explicit O(k^2 n)-point universal sets for planar n-vertex graphs with vertex-cover number at most k, but do not resolve the unrestricted problem. Caveats: No improvement to the unrestricted bounds; novelty of this restricted-class result is not asserted.
