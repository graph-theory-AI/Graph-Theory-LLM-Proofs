Attack the following open graph-theory problem.

Catalog id: woodalls_conjecture
Title: Woodall's Conjecture
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/woodalls_conjecture); importance: High
Attributed to: Woodall, Douglas R. (2007)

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
Conjecture If $ G $ is a directed graph with smallest directed cut of size $ k $ , then $ G $ has $ k $ disjoint dijoins.

=== Context ===
Definitions: Let $ G $ be a directed graph. A directed cut of $ G $ is an edge-cut in which all edges are directed the same way. A dijoin is a set of edges which intersect every directed cut. There is an important theorem of Lucchesi and Younger [LY] which asserts that the dual problem has an optimum integer packing. That is, for every digraph $ G $ in which the smallest dijoin has size $ k $ , there exist $ k $ pairwise disjoint directed cuts. This result implies more generally (in the terminology of Corneujols [C]) that the clutter of (minimal) directed cuts has the max-flow min-cut property (MFMC). It follows from this and Lehman's theorem [L] that the clutter of (minimal) dijoins is ideal. Therefore, if the smallest directed cut of $ G $ has size $ k $ , then there exist nonnegative rational numbers $ x_1,x_2,\ldots,x_m $ summing to $ k $ and dijoins $ J_1,J_2,\ldots,J_m $ so that if each dijoin $ J_i $ is taken with weight $ x_i $ , the total weight of the dijoins containing any edge is at most 1. The above conjecture asserts that such a combination exists with $ x_1,x_2,\ldots,x_m $ integral. Schrijver [Sc80] has found a digraph in which the clutter of (minimal) dijoins does not have the MFMC property. Thus, the weighted version of Woodall's conjecture is not true in general. However, this clutter does have the MFMC property in a number of interesting special cases. One such example (due to Schrijver [Sc82] and Feofiloff, Younger [FY]) is when the digraph is acyclic and every source is joined to every sink by a directed path. Since every such digraph has the MFMC property, every such digraph must satisfy Woodall's conjecture. There seem to be few positive results towards Woodall's conjecture for general digraphs. Although this was probably already known, Seymour and I (M. DeVos) observed that the conjecture is true for $ k=2 $ . To see this, note that the underlying graph is 2-edge-connected, so it may be oriented to give a strongly connected digraph, call it $ H $ . Now partition the edges into two sets $ \{X,Y\} $ where $ X $ consists of those edges which have the same orientation in both $ H $ and $ G $ , and $ Y $ consists of those edges with different orientations in the two graphs. It is immediate that both $ X $ and $ Y $ meet every directed cut, so each is a dijoin. Extending this to $ k=3 $ appears difficult. Indeed, I believe the following weak version of this is still open. Conjecture Prove that there exists a fixed integer $ k $ so that every digraph with all directed cuts of size $ \ge k $ contains three pairwise disjoint dijoins. The restriction of this conjecture to the special case of planar graphs is also open. Here we can use duality to restate the conjecture. Call a set of edges $ A $ a feedback arc-set if $ A $ intersects every directed cycle (or equivalently, $ G-A $ is acyclic). Conjecture If $ G $ is a planar digraph with all directed cycles of length $ \ge k $ , then $ G $ contains $ k $ pairwise disjoint feedback arc-sets. The above conjecture is known to fail when the assumption of planarity is removed. On the other hand, it does hold for digraphs which are orientations of series-parallel graphs [LW]. It is also still open for $ k=3 $ .

=== Literature review (status `partial`, as of 2026-05-08) ===
Woodall's conjecture remains open for general digraphs. The most significant recent advance (Cornuéjols–Liu–Ravi, 2023/2025) proves that every digraph with minimum dicut size $\tau$ contains at least $\lfloor\tau/6\rfloor$ pairwise disjoint dijoins, via nowhere-zero flow theory; the full conjecture would require $\tau$ disjoint dijoins. Partial results for special graph classes (3-trees, chordal underlying graphs) and restricted families of dicuts have also been established.
- Maria Chudnovsky, Katherine Edwards, Ringi Kim, Alex Scott, Paul Seymour (2014), Disjoint dijoins [arXiv:1412.1415] (partial): Proves a weakened form of Woodall's k=2 conjecture (with an extra connectivity constraint) for planar digraphs and for digraphs where the relevant subgraph is a subdivision of a caterpillar.
- J. Pascal Gollin, Karl Heuer, Konstantinos Stavropoulos (2021), Disjoint dijoins for classes of dicuts in finite and infinite digraphs [arXiv:2109.03518] (partial): Verifies a generalised version of Woodall's conjecture for restricted classes of dicuts, including nested finite dicuts, minimum-size dicuts, and infinite dibonds.
- Gérard Cornuéjols, Siyue Liu, R. Ravi (2023), Approximately Packing Dijoins via Nowhere-Zero Flows [arXiv:2311.04337] (partial): Proves that every digraph with minimum dicut size $\tau$ contains at least $\lfloor\tau/6\rfloor$ pairwise disjoint dijoins by reducing the problem to nowhere-zero circular flows; as a corollary any digraph with $\tau\ge3$ contains three disjoint dijoins.
- Juan Gutiérrez (2024), Towards a Dual Version of Woodall's Conjecture for Partial 3-Trees [arXiv:2408.05703] (partial): Proves the dual planar formulation of Woodall's conjecture (on feedback arc-set packing) for digraphs whose underlying graph is a 3-tree or a partial 3-tree with girth 3.
- Gérard Cornuéjols, Siyue Liu, R. Ravi (2025), Packing Dijoins in Weighted Chordal Digraphs [arXiv:2501.10918] (partial): Proves the weighted Edmonds–Giles conjecture (the capacitated analogue of Woodall's conjecture) for digraphs whose underlying undirected graph is chordal, with a strongly polynomial algorithm.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): I prove the conjecture when, in each weak component, at most five SCCs have external degree imbalance nonzero modulo k. Caveats: The general case is not resolved, and novelty of this arithmetic special case is not claimed.
