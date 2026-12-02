Attack the following open graph-theory problem.

Catalog id: domination_in_plane_triangulations
Title: Domination in plane triangulations
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/domination_in_plane_triangulations); importance: Medium
Attributed to: Matheson, Lesley R., Tarjan, Robert E. (2009)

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
Conjecture Every sufficiently large plane triangulation $ G $ has a dominating set of size $ \le \frac{1}{4} |V(G)| $ .

=== Context ===
Motivated by some problems in multigrid computations, Matheson and Tarjan [MT] considered the problem of finding small dominating sets in plane triangulations. They proved that every such graph $ G $ has a dominating set of size $ \le \frac{1}{3} |V(G)| $ and posed the above question. The Octahedron is a triangulation with 6 vertices for which every dominating set has size $ \ge 2 $ , so no constant better than $ \frac{1}{3} $ can be achieved in general. However, it appears that one can do better for larger graphs. The most extreme examples here (also from [MT]) are constructed as follows: Start with $ n $ disjoint copies of $ K_4 $ embedded in the plane, and then add edges to complete this graph to a triangulation (with $ 4n $ vertices). Now each of the original copies of $ K_4 $ has an inner vertex which has degree 3 in the final graph, and in order to cover it, one must take at least one vertex from this $ K_4 $ . It follows that every dominating set has size $ \ge n $ . Since the Matheson-Tarjan proof is short and instructive, we sketch it here. In fact, we shall prove (as they did) the stronger statement that every near-triangulation (a graph embedded in the plane with all finite faces of size three) has a (possibly improper) 3-coloring so that each color class is a dominating set and so that the subgraph induced by those vertices incident with the infinite face is properly colored. This stronger fact we prove by induction. If the infinite face is not bounded by a cycle or the infinite face is bounded by a cycle which has a chord, then the graph may be written as the union of two near-triangulations $ G_1,G_2 $ where $ G_1 $ and $ G_2 $ either share one vertex or two adjacent vertices and one edge. In either case, the result follows by applying induction to $ G_1 $ and $ G_2 $ . Otherwise, choose a vertex $ v $ on the infinite face, delete $ v $ and apply induction. Since the neighbors of $ v $ are all on the infinite face, and do not form an independent set, there are at least two colors, say $ 1 $ and $ 2 $ , which appear on the neighbors of $ v $ . Now giving $ v $ the color $ 3 $ gives a solution.

=== Literature review (status `partial`, as of 2026-05-08) ===
The Matheson–Tarjan conjecture that every sufficiently large plane triangulation has a dominating set of size at most $n/4$ remains open. The general upper bound has been steadily improved from $n/3$ to $17n/53$ (Špaçapan 2020) and then to $2n/7 \approx 0.286n$ (Christiansen–Rotenberg–Rutschmann 2023), while the full $n/4$ bound has been confirmed for the special case of plane triangulations with maximum degree at most 6 (King–Pelsmajer 2010).
- Erika L. C. King, Michael J. Pelsmajer (2010), Dominating sets in plane triangulations [arXiv:0806.2421] (partial): Proves the Matheson–Tarjan $n/4$ conjecture for the special case of plane triangulations with maximum degree at most 6.
- Michael D. Plummer, Dong Ye, Xiaoya Zha (2016), Dominating Plane Triangulations [arXiv:1408.4530] (partial): Proves that Hamiltonian plane triangulations with minimum degree at least 4 satisfy $\gamma(G) \le \lfloor 5n/16 \rfloor$ for $n \ge 26$, improving upon the $n/3$ bound for this class.
- Simon Špaçapan (2020), The domination number of plane triangulations [arXiv:1806.06932] (partial): Improves the general upper bound on the domination number of plane triangulations from $n/3$ to $17n/53 \approx 0.321n$ for all $n > 6$.
- Aleksander B. G. Christiansen, Eva Rotenberg, Daniel Rutschmann (2023), Triangulations Admit Dominating Sets of Size $2n/7$ [arXiv:2310.11254] (partial): Proves that every plane triangulation on $n > 10$ vertices has a dominating set of size at most $2n/7 \approx 0.286n$, the current best general upper bound, substantially improving upon $17n/53$.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): I prove gamma(G) <= floor(n/4+b/8), where b counts vertices with bipartite open neighborhoods, establishing the conjectured bound when b=0. Caveats: The general conjecture is not settled; novelty of this structural bound has not been checked.
- gpt-6-astra (2026-09-16): verdict partial (high): I establish a degree-sensitive domination bound and prove the n/4 inequality for triangulated augmentations of at least two vertex-disjoint octahedra. Caveats: The general conjecture is not settled; novelty and current literature status have not been independently checked.
