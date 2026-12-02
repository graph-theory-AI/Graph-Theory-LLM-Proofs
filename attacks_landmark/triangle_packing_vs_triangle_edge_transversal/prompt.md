Attack the following open graph-theory problem.

Catalog id: triangle_packing_vs_triangle_edge_transversal
Title: Triangle-packing vs triangle edge-transversal.
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/triangle_packing_vs_triangle_edge_transversal); importance: Medium
Attributed to: Tuza, Zsolt (2013)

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
Conjecture If $ G $ has at most $ k $ edge-disjoint triangles, then there is a set of $ 2k $ edges whose deletion destroys every triangle.

=== Context ===
This conjecture may be rephrased in terms of packing and edge-transversal. A triangle packing is a set of pairwise edge-disjoint triangles. A triangle edge-tranversal is a set of edges meeting all triangles. Denote the maximum size of a triangle packing in $ G $ by $ \nu(G) $ and the minimum size of a triangle edge-transversal of $ G $ by $ \tau(G) $ . Clearly $ \nu(G) \leq \tau(G) $ . The conjecture translates in $ \tau(G)\leq 2\nu(G) $ . This conjecture, if true, is best possible as can be seen by taking, say $ G=K_4 $ or $ G=K_5 $ . Trivially, $ \tau(G)\leq 3\nu(G) $ , since the set of edges of a maximum triangle packing is a triangle edge-transversal. Haxell [H] proved that $ \tau(G) \leq (3-\frac{3}{23})\nu(G) $ edges whose deletion destroys every triangle. As usual, one can define fractional packing and fractional transversal. Let $ {\cal T} $ be the set of triangles of $ G $ . A fractional triangle packing is a function $ f:{\cal T}\rightarrow \mathbb{R}^+ $ such that $ \sum_{T\ni e} \leq 1 $ for every edge $ e $ . A fractional triangle edge-transversal is a function $ g:E\rightarrow \mathbb{R}^+ $ such that $ \sum_{e\in T} g(e)\geq 1 $ for every triangle $ T\in {\cal T} $ . We denote by $ \nu^*(G) $ the maximum of $ \sum_{T\in {\cal T}} f(T) $ over all fractional triangle packing and by $ \tau^*(G) $ the minimum of $ \sum_{e\in E(G)} g(e) $ over all fractional edge-transversals. By duality of linear programming $ \tau^*(G) = \nu^*(G) $ . Krivelevich [K] proved two fractional versions of the conjecture: $ \tau(G) \leq 2\nu^*(G) $ and $ \tau^*(G)\leq 2\nu(G) $ .

=== Literature review (status `partial`, as of 2026-05-08) ===
Tuza's conjecture ($\tau(G)\leq 2\nu(G)$) remains open for general graphs. Since the OPG posting, the conjecture has been confirmed for several important graph classes (treewidth $\leq 6$, threshold graphs, random graphs, planar triangulations with the sharper bound $\tau(G)\leq \frac{3}{2}\nu(G)$), and Baron–Kahn showed the factor 2 is asymptotically tight for dense graphs. The best known general bound is still Haxell's $(3-\frac{3}{23})\nu(G)$ from 1999.
- Jacob D. Baron, Jeff Kahn (2014), Tuza's Conjecture is Asymptotically Tight for Dense Graphs [arXiv:1408.4870] (partial): Constructs arbitrarily large dense graphs where $\tau(G)/(\nu(G))\to 2$, showing the bound in Tuza's conjecture is asymptotically tight and disproving a conjecture by Yuster that it could be improved.
- Parinya Chalermsook, Samir Khuller, Pattara Sukprasert, Sumedha Uniyal (2020), Multi-transversals for Triangles and the Tuza's Conjecture [arXiv:2001.00257] (partial): Proves that for every $k\geq 2$ there exists a multiset $F\subseteq E(G)$ with $|F|\leq 2k\nu(G)$ such that every triangle meets $F$ at least $k$ times, strengthening Krivelevich's fractional results.
- Fábio Botler, Cristina G. Fernandes, Juan Gutiérrez (2020), On Tuza's conjecture for triangulations and graphs with small treewidth [arXiv:2002.07925] (partial): Verifies Tuza's conjecture for all graphs with treewidth at most 6, and proves the sharper bound $\tau(G)\leq\frac{3}{2}\nu(G)$ for planar triangulations other than $K_4$.
- Patrick Bennett, Ryan Cushman, Andrzej Dudek (2020), Closing the Random Graph Gap in Tuza's Conjecture Through the Online Triangle Packing Process [arXiv:2007.04478] (partial): Proves that Tuza's conjecture holds with high probability in the Erdős–Rényi random graph $G(n,m)$ for all ranges of $m$, closing a previously open gap.
- Marthe Bonamy, Łukasz Bożyk, Andrzej Grzesik, Meike Hatzel, Tomáš Masařík, Jana Novotná, Karolina Okrasa (2021), Tuza's Conjecture for Threshold Graphs [arXiv:2105.09871] (partial): Confirms Tuza's conjecture for threshold graphs (simultaneously split graphs and cographs) and for co-chain graphs satisfying certain divisibility conditions.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): A sharp special-case bound establishes Tuza's inequality whenever each edge lies in at most two triangles. Caveats: The general conjecture is not resolved, and novelty of this special case is not claimed.
- gpt-6-astra (2026-09-17): verdict partial (high): Tuza's inequality holds whenever no triangle contains two edges that each lie in at least three triangles. Caveats: The general conjecture is unresolved here; novelty of the special case and the stronger defect bound below is not claimed.
