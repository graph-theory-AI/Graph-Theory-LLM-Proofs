Attack the following open graph-theory problem.

Catalog id: approximation_ratio_for_k_outerplanar_graphs
Title: Approximation ratio for k-outerplanar graphs
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/approximation_ratio_for_k_outerplanar_graphs); importance: Medium
Attributed to: Bentz, Cedric (2010)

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
Conjecture Is the approximation ratio for the Maximum Edge Disjoint Paths (MaxEDP) or the Maximum Integer Multiflow problem (MaxIMF) bounded by a constant in $ k $ -outerplanar graphs or tree-width graphs?

=== Context ===
Assume a flow graph $ G = (V, E) $ with $ n $ vertices and $ m $ edges ( Flow network ). Each edge has a capacity function $ c: E \rightarrow \mathbb{Z}^+ $ . The graph contains a list $ \mathcal{N} $ of terminal vertices called sources ( $ s_i $ ) and sinks ( $ s_i' $ ). Each pair ( $ s_i, s_i' $ ) defines a net or commodity. A Multiflow is a way of routing commodities from their sources to the respective sinks while ensuring that the flow of each commodity is conserved at each non-terminal vertex and that the sum of the flows of all commodities through an edge does not exceed the capacity of the edge. The Maximum Integer Multiflow problem (MaxIMF) seeks to maximize the number of flow units routed between the nets in the graph. The Maximum Edge Disjoint Paths (MaxEDP) problem seeks to find the maximum number of disjoint paths between the sources and sinks. When the capacities for all edges are set to one, MaxIMF simplifies into the MaxEDP problem. Is the approximation ratio ( Approximation and integrality gap ) for MaxEDP or MaxIMF bounded by a constant in $ k $ -outerplanar graphs ( Outerplanar graphs ) or tree-width graphs?

=== Literature review (status `partial`, as of 2026-05-08) ===
Significant partial progress exists. Chekuri, Naves, and Shepherd (ICALP 2013) showed that the integrality gap of the natural multicommodity LP for MaxEDP is bounded by a constant in $k$-sums of bounded-genus graphs (a class that includes bounded-treewidth graphs and in particular $k$-outerplanar graphs for fixed $k$), giving a constant-factor approximation without congestion in these settings. Ene, Mnich, Pilipczuk, and Risteski (SWAT 2016) gave an $O(r^3)$-approximation for MaxEDP on graphs of treewidth at most $r$, which is constant for any fixed treewidth (and hence for fixed $k$ in $k$-outerplanar graphs, since they have treewidth $O(k)$). Naves, Shepherd, and Xia (IPCO 2021 / Math. Programming 2022) further obtained a constant-factor approximation for the weighted edge-disjoint paths problem on outerplanar graphs ($k=1$). However, whether the approximation ratio is bounded by an absolute constant independent of $k$ (or of the treewidth) remains open.
- Chandra Chekuri, Guyslain Naves, F. Bruce Shepherd (2013), Maximum Edge-Disjoint Paths in k-sums of Graphs [arXiv:1303.4897] (partial): Provides a polynomial-time algorithm that rounds any fractional MaxEDP solution in a bounded-treewidth (more generally $k$-sum of bounded-genus) graph to an integral routing of a constant fraction of the LP value, with no edge congestion, implying a constant integrality gap and a constant-factor approximation in these classes (including $k$-outerplanar graphs for fixed $k$).
- Alina Ene, Matthias Mnich, Marcin Pilipczuk, Andrej Risteski (2016), On Routing Disjoint Paths in Bounded Treewidth Graphs [10.4230/LIPIcs.SWAT.2016.15] (partial): Gives an $O(r^3)$-approximation for MaxEDP on graphs of treewidth at most $r$, improving over the previous $O(r \cdot 3^r)$ bound and yielding a constant-factor approximation for any fixed treewidth (and thus for $k$-outerplanar graphs with $k$ fixed).
- Guyslain Naves, F. Bruce Shepherd, Henry Xia (2020), Maximum Weight Disjoint Paths in Outerplanar Graphs via Single-Tree Cut Approximators [arXiv:2007.10537] (partial): Constructs a single-tree $O(1)$ cut approximator for outerplanar graphs and uses it to give a constant-factor approximation for the maximum-weight (capacitated) edge-disjoint paths / all-or-nothing flow problem in outerplanar graphs, settling the case $k=1$.
- Krzysztof Fleszar, Matthias Mnich, Joachim Spoerhase (2018), New algorithms for maximum disjoint paths based on tree-likeness [10.1007/s10107-017-1199-3] (partial): Gives an $O(\sqrt{r}\,\mathrm{polylog}(kr))$-approximation for MaxEDP parametrized by the feedback vertex set number $r$ (a parameter stronger than treewidth), and shows how to route $\Omega(\mathrm{OPT}^*)$ pairs with $O(\log(kr)/\log\log(kr))$ congestion.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): For every k, an explicit k-outerplanar subcubic instance of treewidth at most 2k has natural MaxEDP/MaxIMF LP integrality gap exactly k. Caveats: This refutes a parameter-independent natural-LP bound, not constant-factor approximation relative to the integer optimum; no novelty is claimed.
- gpt-6-astra (2026-09-16): verdict partial (high): A verified k-outerplanar construction has natural path-LP gap k, and the gap remains unbounded after any fixed number of Sherali–Adams rounds. Caveats: This concerns relaxation gaps, not approximation hardness; it does not settle the algorithmic question or verify the current literature status.
