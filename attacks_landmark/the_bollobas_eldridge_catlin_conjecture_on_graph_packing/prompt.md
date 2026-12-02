Attack the following open graph-theory problem.

Catalog id: the_bollobas_eldridge_catlin_conjecture_on_graph_packing
Title: The Bollobás-Eldridge-Catlin Conjecture on graph packing
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/the_bollobas_eldridge_catlin_conjecture_on_graph_packing); importance: High
Attributed to: ? (2013)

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
Conjecture (BEC-conjecture) If $ G_1 $ and $ G_2 $ are $ n $ -vertex graphs and $ (\Delta(G_1) + 1) (\Delta(G_2) + 1) < n + 1 $ , then $ G_1 $ and $ G_2 $ pack.

=== Context ===
A pair of $ n $ -vertex graphs $ G_1 $ and $ G_2 $ are said to $ {\it pack} $ if they are edge-disjoint subgraphs of the complete graph on $ n $ vertices. The main conjecture in the area of graph packing is the abovementioned conjecture by Bollobás, Eldridge [BE] and Catlin [C]. In support of the BEC-conjecture, Sauer and Spencer [SS] proved that if $ G_1 $ and $ G_2 $ are $ n $ -vertex graphs and $ 2 \Delta(G_1) \Delta(G_2) < n $ then $ G_1 $ and $ G_2 $ pack. Given a graph $ G $ , $ L(G) $ denotes the line graph of $ G $ and $ \Theta(G) $ denotes the number $ \Delta(L(G)) + 2 $ . Kostochka and Yu [KY1] proved that if $ G_1 $ and $ G_2 $ are two $ n $ -vertex graphs with $ \Theta(G_1) \Delta(G_2) \leq n $ , then $ G_1 $ and $ G_2 $ pack with the following exceptions: (1) $ G_1 $ is a perfect matching and $ G_2 $ is either $ K_{n/2,n/2} $ with $ n/2 $ odd or contains $ K_{n/2 + 1} $ or (2) $ G_2 $ is a perfect matching and $ G_1 $ is $ K_{r,n-r} $ with $ r $ odd or contains $ K_{n/2 + 1} $ . Kostachka and Yu [KY2] conjectured that if $ G_1 $ and $ G_2 $ are $ n $ -vertex graphs with $ \Theta(G_1) \Theta(G_2) < 2n $ then $ G_1 $ and $ G_2 $ pack.

=== Literature review (status `partial`, as of 2026-05-08) ===
The BEC conjecture remains open in general. Since the problem was posted, Cames van Batenburg and Kang proved it for $K_{2,t}$-free graphs satisfying $\Delta(G_1) > 17t \cdot \Delta(G_2)$, and also for pairs of graphs with even girth at least 10 when at least one graph has $\Delta \geq 940060$.
- Wouter Cames van Batenburg, Ross J. Kang (2018), Packing Graphs of Bounded Codegree [10.1017/S0963548318000032] (partial): Proves the BEC conjecture under the additional hypothesis that $G_1$ contains no $K_{2,t}$ and $\Delta(G_1) > 17t \cdot \Delta(G_2)$.
- Wouter Cames van Batenburg, Ross J. Kang (2017), The Bollobás-Eldridge-Catlin conjecture for even girth at least 10 [arXiv:1703.05149] (partial): Proves the BEC conjecture when neither $G_1$ nor $G_2$ contains a 4-, 6-, or 8-cycle (even girth $\geq 10$) and at least one has maximum degree $\geq 940060$.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): A switching argument proves BEC when G1 is k-degenerate and (k−1)Δ(G2)≤Δ(G1), and yields a stronger degree-sequence criterion. Caveats: The unrestricted conjecture is not resolved, and no novelty claim is made for these elementary sufficient conditions.
