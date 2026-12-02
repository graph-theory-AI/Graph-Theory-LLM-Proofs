Attack the following open graph-theory problem.

Catalog id: large_induced_forest_in_a_planar_graph
Title: Large induced forest in a planar graph.
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/large_induced_forest_in_a_planar_graph); importance: Medium
Attributed to: Abertson, Michael O., Berman, David M. (2013)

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
Conjecture Every planar graph on $ n $ verices has an induced forest with at least $ n/2 $ vertices.

=== Context ===
This conjecture is best possible. (See [AW]). It follows from Borodin's theorem stating that every planar graph has an acyclic $ 5 $ -colouring that every planar graph on $ n $ verices has an induced forest with at least $ 2n/5 $ vertices. The conjecture holds for planar graph with girth at least $ 5 $ , because they can be partitionned into a stable set and a forest [BG] (see also [KT]). Akiyama-Watanabe [AW] conjectured an even larger induced forest for bipartite planar graphs. Conjecture Every bipartite planar graph on $ n $ verices has an induced forest with at least $ 5n/8 $ vertices. This conjecture is also best possible. (See [AW]).

=== Literature review (status `partial`, as of 2026-05-08) ===
The Albertson–Berman conjecture that every planar graph on $n$ vertices has an induced forest on at least $n/2$ vertices remains open; the best known lower bound for general planar graphs is still $2n/5$ from Borodin's acyclic 5-coloring theorem (proved before the problem was posted). Since 2013, meaningful partial progress has been made for special graph classes: improved bounds for triangle-free planar graphs (up to $(6n+7)/11$), for bipartite planar graphs (up to $\lceil(4n+3)/7\rceil$, toward the Akiyama–Watanabe conjecture of $5n/8$), and an extension of the problem to multigraphs.
- François Dross, Mickael Montassier, Alexandre Pinlou (2014), Large induced forests in planar graphs with girth 4 or 5 [arXiv:1409.1348] (partial): Proves that every triangle-free planar graph on $n$ vertices has an induced forest on at least $(6n+7)/11$ vertices, and every planar graph of girth $\geq 5$ has one on at least $(44n+50)/69$ vertices, improving on Salavatipour's bounds.
- François Dross, Mickael Montassier, Alexandre Pinlou (2015), A lower bound on the order of the largest induced forest in planar graphs with high girth [arXiv:1504.01949] (partial): Shows that a planar graph with girth $g$ and $m$ edges has a feedback vertex set of size at most $4m/(3g)$, improving on the trivial bound $2m/g$ and giving stronger induced-forest lower bounds for high-girth planar graphs.
- Yan Wang, Qiqin Xie, Xingxing Yu (2016), Induced Forests in Bipartite Planar Graphs [arXiv:1605.00047] (partial): Proves via the discharging method that every simple bipartite planar graph on $n$ vertices contains an induced forest on at least $\lceil(4n+3)/7\rceil \approx 4n/7$ vertices, making progress toward the Akiyama–Watanabe conjecture of $5n/8$.
- Kengo Enami, Naoki Matsumoto, Takamasa Yashima (2025), Contributions to conjectures on planar graphs: Induced Subgraphs, Treewidth, and Dominating Sets [arXiv:2506.10471] (partial): Establishes that if a planar graph has a $K_4$-minor-free induced subgraph of order at least $2n/3$, then it contains an induced forest of order at least $4n/9$, conditionally improving Borodin's $2n/5$ bound; also clarifies relations between induced outerplanar subgraphs and the Albertson–Berman conjecture.
- Mikhail Makarov (2026), Large induced forests in planar multigraphs [arXiv:2601.04637] (partial): Extends the Albertson–Berman problem to multigraphs, proving $a(M) \geq n/4$ for any planar multigraph and the stronger bound $a(M) \geq 2n/5 - k/10$ when exactly $k$ vertex pairs carry parallel edges.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): The conjecture holds in the stronger two-forest partition form when each component of the 4-core has at most two vertices of degree at least five within that core. Caveats: The general conjecture remains unresolved by this argument; novelty of the structural special case is not claimed.
- gpt-6-astra (2026-09-16): verdict partial (high): I prove that deleting at most half of the degree-at-least-five vertices of the 4-core makes a planar graph partitionable into two induced forests, improving the previous core-sensitive bound. Caveats: This is not a uniform improvement on 2n/5 and does not resolve the conjecture; novelty of the partial result is not claimed.
