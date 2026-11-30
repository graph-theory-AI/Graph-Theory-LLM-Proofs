Attack the following open graph-theory problem.

Catalog id: non_edges_vs_feedback_edge_sets_in_digraphs
Title: Non-edges vs. feedback edge sets in digraphs
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/non_edges_vs_feedback_edge_sets_in_digraphs); importance: High
Attributed to: Chudnovsky, Maria, Seymour, Paul D., Sullivan, Blair (2008)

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
For any simple digraph $ G $ , we let $ \gamma(G) $ be the number of unordered pairs of nonadjacent vertices (i.e. the number of non-edges), and $ \beta(G) $ be the size of the smallest feedback edge set . Conjecture If $ G $ is a simple digraph without directed cycles of length $ \le 3 $ , then $ \beta(G) \le \frac{1}{2} \gamma(G) $ .

=== Context ===
If $ G $ satisfies $ \gamma(G) = 0 $ , then $ G $ is a tournament, and it is easy to check that $ G $ will have a directed cycle of length three unless it is acyclic, in which case $ \beta(G) = 0 $ . So in this case, the conjecture holds. More generally, it is natural to suspect that a digraph with few non-edges and no directed triangles should be close to acyclic. Indeed, this conjecture asserts a precise relationship of this form. If true, the above conjecture is essentially tight for a number of examples. We noted above that it is tight for transitive tournaments. Here is another basic class: let $ G_k $ be the circulant digraph obtained by placing $ 3k+1 $ vertices in a circle, and adding an edge directed from $ u $ to $ v $ whenever $ v $ is distance $ \le k $ from $ u $ in the clockwise order. Such examples may be nested to obtain new ones. Chudnovsky, Seymour, and Sullivan [CSS] utilized a clever double counting argument to prove that $ \beta(G) \le \gamma(G) $ always holds. They also proved their conjecture in the case when $ V(G) $ is the union of two cliques, and when $ G $ is a circular interval digraph.

=== Literature review (status `partial`, as of 2026-05-08) ===
The conjecture $\beta(G) \le \frac{1}{2}\gamma(G)$ for simple digraphs with no directed cycles of length $\le 3$ remains open. The best known general bound is $\beta(G) \le 0.8616\,\gamma(G)$, proved by Chen, Karson, Liu, and Shen, improving an earlier bound of $0.88\gamma(G)$ due to Dunkum, Hamburger, and Pór. Fox, Keevash, and Sudakov proved the more general result that digraphs with directed girth $\ge r \ge 4$ satisfy $\beta(G) \le c\,\gamma(G)/r^2$ for an absolute constant $c$.
- Kevin Chen, Sean Karson, Dan Liu, Jian Shen (2015), On the Chudnovsky-Seymour-Sullivan conjecture on cycles in triangle-free digraphs [arXiv:0909.2468] (partial): Proves $\beta(G) \le 0.8616\,\gamma(G)$ for digraphs without directed triangles or digons, improving the prior best bound of $0.88\gamma(G)$ by Dunkum, Hamburger, and Pór.
- Jacob Fox, Peter Keevash, Benny Sudakov (2010), Directed Graphs Without Short Cycles [https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/abs/directed-graphs-without-short-cycles/BC5F404501397E97489DEE7C9E69A571] (partial): Proves that digraphs with directed girth $\ge r \ge 4$ satisfy $\beta(G) \le c\,\gamma(G)/r^2$ for an absolute constant $c$, tight up to the constant factor; for the CSS setting ($r=4$) this gives a weaker constant than 0.8616.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): If deleting one vertex makes G acyclic, then the sharp stronger bound gamma(G) >= 2 beta(G) + binom(beta(G),2) holds. Caveats: This does not resolve the unrestricted conjecture, and novelty of the special-case estimate is not claimed.
