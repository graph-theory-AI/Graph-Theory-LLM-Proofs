Attack the following open graph-theory problem.

Catalog id: mapping_planar_graphs_to_odd_cycles
Title: Mapping planar graphs to odd cycles
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/mapping_planar_graphs_to_odd_cycles); importance: High
Attributed to: Jaeger, Francois (2007)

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
Conjecture Every planar graph of girth $ \ge 4k $ has a homomorphism to $ C_{2k+1} $ .

=== Context ===
This conjecture is Jaeger's modular orientation conjecture restricted to planar graphs and then dualized. To see this duality, first note that circular coloring and circular flows are dual for planar graphs, and then observe that $ (2k+1) $ -orientations are equivalent to $ 2 + \frac{1}{k} $ -flows and $ 2 + \frac{1}{k} $ -colorings are equivalent to homomorphisms to $ C_{2k+1} $ . So if $ G $ and $ G^* $ are dual planar graphs, then we have the following equivalences. \item $ G $ has a $ (2k+1) $ -orientation. \item $ G $ has a $ 2 + \frac{1}{k} $ -flow. \item $ G^* $ has a $ 2 + \frac{1}{k} $ -coloring. \item $ G^* $ has a homomorphism to $ C_{2k+1} $ . There is an easy family of graphs which show that the above conjecture (if true) is best possible. Let $ H_k $ be the graph obtained from an odd circuit of length $ 4k-1 $ by adding a new vertex $ u $ joined to every existing vertex by a path of length $ 2k-1 $ . Now, $ H_k $ is a planar graph of girth $ 4k-1 $ , but there is no homomorphism from $ H_k $ to $ C_{2k+1} $ . To see the latter claim, suppose (for a contradiction) that such a homomorphsim $ f $ exists, let $ C $ be the unique circuit of $ H_k \setminus u $ and let $ a=f(u) $ . Now, no vertex in $ C $ can map to $ a $ since every such vertex is distance $ 2k-1 $ from $ u $ . However we must then have a homomorphism from $ C $ to $ C_{2k+1} \setminus a $ , which is impossible since $ C $ is an odd circuit and $ C_{2k+1} \setminus u $ is bipartite. The k=1 case of the above conjecture asserts that every (loopless) triangle free planar graph has a homomorphism to the triangle. In other words, every (loopless) triangle free planar graph is 3-colorable. This is a well known theorem of Grotszch. For every k>1, the above conjecture is still open. Actually, I think this conjecture is already quite interesting for k=2. One reason is that this case of the conjecture implies the 5-color theorem for planar graphs. To see this implication, suppose that the above conjecture is true for k=2, let G be a simple loopless planar graph, and let G' be the graph obtained from G by subdividing each edge two times. Now, G' has girth at least 9, so by our assumption there is a homomorphism from G' to C_5. It is easy to see that adjacent vertices of G must map to different vertices of C_5 under this homomorphism. Thus, we have a proper 5-coloring of G as desired. Let us call a homomorphism to $ C_{2k+1} $ a $ C_{2k+1} $ - coloring . It is quite easy to show that every planar graph of girth > 10k has a $ C_{2k+1} $ -coloring. This follows from a simple degeneracy argument: Every such (nonempty) graph must have a either a vertex of degree $ \le 1 $ , or a path $ P $ of length $ 2k-1 $ all of whose internal vertices have degree two. Both of these configurations are reducible, in the sense that we may delete either a vertex of degree $ \le 1 $ or the interior vertices of $ P $ and then extend any $ C_{2k+1} $ -coloring of the resulting graph to a $ C_{2k+1} $ -coloring of the original. By more complicated, but similar degeneracy arguments, we can approach this conjecture. To my knowledge, the best result to date is as follows. Theorem (Borodin, Kim, Kostochka, West) Every planar graph of girth $ \ge \frac{20k-2}{3} $ has a homomorphism to $ C_{2k+1} $ . For the special case of the conjecture when $ k=2 $ , Matt DeVos and Adam Deckelbaum have an unpublished improvement showing that every planar graph with odd girth $ \ge 11 $ has a homomorphism to $ C_5 $ .

=== Literature review (status `partial`, as of 2026-05-08) ===
Jaeger's conjecture remains open for all $k \ge 2$. Significant partial progress has been made in specific cases: for $k=2$ the girth hypothesis for a $C_5$ homomorphism has been reduced to $\ge 10$ (Dvo\u0159\u00e1k\u2013Postle 2014); for $k=3$, girth $\ge 16$ suffices for a $C_7$ homomorphism (Postle\u2013Smith-Roberge 2019); and for $k=4$, odd-girth $\ge 23$ suffices for $C_9$ (Cranston\u2013Li\u2013Wang\u2013Wei 2024), all improving on the 2004 Borodin\u2013Kim\u2013Kostochka\u2013West bound.
- Zdeněk Dvořák, Riste Škrekovski, Tomáš Valla (2008), Planar Graphs of Odd-Girth at Least 9 are Homomorphic to the Petersen Graph [10.1137/060650507] (partial): Every planar graph of odd-girth at least 9 is $(5,2)$-colorable and admits a homomorphism to the Petersen graph (fractional chromatic number $\le 5/2$), relevant to the $k=2$ case.
- Zdeněk Dvořák, Luke Postle (2014), Density of 5/2-critical graphs [arXiv:1411.6668] (partial): Every planar or projective-planar graph of girth at least 10 admits a homomorphism to $C_5$, improving the BKKW bound of girth $\ge 13$ for $k=2$ (conjecture predicts girth $\ge 8$ suffices).
- Luke Postle, Evelyne Smith-Roberge (2019), On the Density of C7-Critical Graphs [arXiv:1903.04453] (partial): Every planar graph of girth at least 16 admits a homomorphism to $C_7$, improving the BKKW bound of girth $\ge 20$ for $k=3$ (conjecture predicts girth $\ge 12$ suffices).
- Daniel W. Cranston, Jiaao Li, Zhouningxin Wang, Chunyan Wei (2024), Planar Graphs with Homomorphisms to the 9-cycle [arXiv:2402.02689] (partial): Every planar graph of odd-girth at least 23 admits a homomorphism to $C_9$, improving the Lovász–Thomassen–Wu–Zhang general bound of odd-girth $\ge 6k+1=25$ for $k=4$ (conjecture predicts girth $\ge 16$ suffices).

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): The conjectured girth bound holds sharply for graphs that become bipartite after deleting at most two vertices, even without planarity. Caveats: The unrestricted planar conjecture is not resolved; no novelty claim is made for this special case.
