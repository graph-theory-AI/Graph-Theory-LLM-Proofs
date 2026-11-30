Attack the following open graph-theory problem.

Catalog id: the_berge_fulkerson_conjecture
Title: The Berge-Fulkerson conjecture
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/the_berge_fulkerson_conjecture); importance: Outstanding
Attributed to: Berge, Claude, Fulkerson, Delbert R. (2007)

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
Conjecture If $ G $ is a bridgeless cubic graph, then there exist 6 perfect matchings $ M_1,\ldots,M_6 $ of $ G $ with the property that every edge of $ G $ is contained in exactly two of $ M_1,\ldots,M_6 $ .

=== Context ===
This conjecture is due to Berge and Fulkerson, and appears first in [F] (see [S79b]). If $ G $ is 3- edge-colorable , then we may choose three perfect matchings $ M_1,M_2,M_3 $ so that every edge is in exactly one. Taking each of these twice gives us 6 perfect matchings with the properties described above. Thus, the above conjecture holds trivially for 3-edge-colorable graphs. There do exist bridgeless cubic graphs which are not 3-edge-colorable (for instance the Petersen graph ), but the above conjecture asserts that every such graph is close to being 3-edge-colorable. Definition: An $ r $ -graph is an $ r $ - regular graph $ G $ on an even number of vertices with the property that every edge-cut which separates $ V(G) $ into two sets of odd cardinality has size at least $ r $ . Observe that a cubic graph is a 3-graph if and only if it has no bridge. If G is an $ r $ -regular graph which has an $ r $ -edge-coloring, then every color class is a perfect matching, so $ |V(G)| $ must be even, and every color must appear in every edge-cut which separates $ V(G) $ into two sets of odd size, so every edge-cut of this form must have size at least $ r $ . Thus, every $ r $ -edge-colorable $ r $ -regular graph is an $ r $ -graph. In a sense, we may view the $ r $ -graphs as the $ r $ -regular graphs which have the obvious necessary conditions to be $ r $ -edge-colorable. Seymour [S79b] defined $ r $ -graphs and offered the following generalization of the Berge-Fulkerson conjecture. Conjecture (The generalized Berge-Fulkerson conjecture (Seymour)) Let $ G $ be an $ r $ -graph. Then there exist $ 2r $ perfect matchings $ M_1,\ldots,M_{2r} $ of $ G $ with the property that every edge of $ G $ is contained in exactly two of $ M_1,\ldots,M_{2r} $ . More generally, for a graph $ G=(V,E) $ , one may consider the vector space of real numbers indexed by $ E $ . We associate every perfect matching $ M $ with its characteristic vector. In this context, the Berge-Fulkerson conjecture asserts that for every 3-graph, the vector which is identically 1 may be written as a half-integer combination of perfect matchings. Edmonds matching polytope theorem [E] gives a complete characterization of what vectors in $ {\mathbb R}^E $ which can be written as a nonnegative real combination of perfect matchings. A particular consequence of this theorem is that the vector which is identically 1 can be written as a nonnegative rational combination of perfect matchings if G is an $ r $ -graph. It follows from this that for every $ r $ -graph $ G $ , there is a list of perfect matchings $ M_1,\ldots,M_{kr} $ so that every edge is contained in exactly $ k $ of them. Unfortunately, the particular $ k $ depends on the graph. The following weak version of the Berge-Fulkerson conjecture asserts that this dependence is inessential. Conjecture (the weak Berge-Fulkerson conjecture) There exists a positive integer $ k $ with the following property. Every 3-graph $ G $ has a list of $ 3k $ perfect matchings such that every edge of $ G $ is contained in exactly $ k $ of them. There is a fascinating theorem of Lovasz [L] that characterizes which vectors in $ {\mathbb Z}^E $ can be written as an integer combination of perfect matchings. However, very little is known about nonnegative integer combinations of perfect matchings. In particular, if the Berge-Fulkerson conjecture is true, then for every 3-graph $ G=(V,E) $ , there is a list of 5 perfect matchings with union $ E $ (take any 5 of the 6 perfect matchings given by the conjecture). The following weakening of this (suggested by Berge) is still open. Conjecture There exists a fixed integer $ k $ such that the edge set of every 3-graph can be written as a union of $ k $ perfect matchings. Another consequence of the Berge-Fulkerson conjecture would be that every 3-graph has 3 perfect matchings with empty intersection (take any 3 of the 6 perfect matchings given by the conjecture). The following weakening of this (also suggested by Berge) is still open. Conjecture There exists a fixed integer $ k $ such that every 3-graph has a list of $ k $ perfect matchings with empty intersection.

=== Literature review (status `partial`, as of 2026-09-06) ===
The Berge-Fulkerson conjecture remains open in full generality. Notable post-posting progress includes the proof of Mazzuoccolo's conjecture (any finite collection of disjoint odd circuits in a bridgeless cubic graph is hit by a single perfect matching), the verification of Berge's covering conjecture for cubic graphs with colouring defect at most 3, and the introduction and partial verification of an oriented variant for Isaacs flower snarks. Repeated attempts to verify the conjecture for various families of snarks have succeeded for those families but left the general conjecture untouched.
- František Kardoš, Edita Máčajová, Jean Paul Zerafa (2023), Disjoint odd circuits in a bridgeless cubic graph can be quelled by a single perfect matching [arXiv:2204.10021] (partial): Proves Mazzuoccolo's conjecture: for any collection of disjoint odd circuits in a bridgeless cubic graph G, there exists a perfect matching of G containing at least one edge from each circuit — a consequence that would follow from the Berge-Fulkerson conjecture.
- Ján Karabáš, Edita Máčajová, Roman Nedela, Martin Škoviera (2022), Berge's conjecture for cubic graphs with small colouring defect [arXiv:2210.13234] (partial): Proves Berge's conjecture (the edge set of every bridgeless cubic graph is coverable by 5 perfect matchings) for graphs with colouring defect at most 3, and shows that cyclically 4-edge-connected such graphs need only 4 matchings (Petersen graph excepted).
- Nikolay Ulyanov (2025), Graph Puzzles I.1: Oriented Berge-Fulkerson Conjecture [arXiv:2501.05348] (partial): Proposes an oriented variant of the Berge-Fulkerson conjecture and proves it for the family of Isaacs flower snarks, establishing connections to ribbon graphs and oriented cycle double covers.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): An exact rounding argument handles fractional covers with at most seven terms, and eight terms when every coefficient is at most one half. Caveats: No novelty claim; the general conjecture and the exceptional eight-term case are not settled here.
