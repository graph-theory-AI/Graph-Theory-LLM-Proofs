Attack the following open graph-theory problem.

Catalog id: 3_decomposition_conjecture
Title: 3-Decomposition Conjecture
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/3_decomposition_conjecture); importance: High
Attributed to: Arthur, Hoffmann-Ostenhof (2017)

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
Conjecture (3-Decomposition Conjecture) Every connected cubic graph $ G $ has a decomposition into a spanning tree, a family of cycles and a matching.

=== Context ===
We state the conjecture in a more precise manner: Let $ G $ be a connected cubic graph. Then $ G $ contains a spanning tree $ H_1 $ , a $ 2 $ -regular subgraph $ H_2 $ and a matching $ H_3 $ (where only $ H_3 $ and not $ H_1 $ or $ H_2 $ may be empty) such that $ E(H_1) \cup E(H_2) \cup E(H_3) = E(G) $ and $ E(H_i) \cap E(H_j) =\emptyset $ for every $ \{i,j\} \subseteq \{1,2,3\} $ with $ i\not=j $ . The conjecture holds for all hamiltionian cubic graphs and for all connected planar cubic graphs, see [1] and see also [7]. Every cubic graph G which has a spanning tree T such that every vertex of T has degree three or one (such spanning tree T is called a HIST) obviously satisfies this conjecture. But not every connected cubic graph has a HIST, see [2]. The 3-Decomposition Conjecture has been shown to be equivalent to the following conjecture: Conjecture (2-Decomposition Conjecture) Let $ G $ be connected graph where every vertex has degree two or three. Suppose that for every cycle $ C $ of $ G $ , $ G-E(C) $ is disconnected, then $ G $ has a decomposition into a spanning tree $ T $ and a matching $ M $ , i.e $ G-M=T $ . Note that every cycle $ C $ which passes through a vertex of degree two satisfies the condition that G-E(C) is disconnected. Remark: The 3-Decomposition Conjecture has also been shown to hold for other classes of cubic graphs, see for instance [3,4]. A survey on the 3-Decompostion conjecture has been given by the author 2015 in Pilsen (at that time the planar case was still open) see iti.zcu.cz/plzen15/talks/1-2a-Arthur-Survey_decomposition.ppt (and press play if you find the play button). Note that there are several papers on the problem whether a planar graph $ G $ has a matching $ M $ such that $ G-M $ is acyclic, see for instance [6].

=== Literature review (status `partial`, as of 2026-05-07) ===
The 3-Decomposition Conjecture remains open for general connected cubic graphs. Since the 2017 posting, the conjecture has been verified for claw-free cubic graphs, claw-free and 4-chordal subcubic graphs, 3-connected star-like graphs, and 3-connected graphs of tree-width at most 3 or path-width at most 4; computational verification has been extended to all cubic graphs on at most 28 vertices. All evidence indicates the full conjecture is still unproved.
- Elham Aboomahigir, Milad Ahanjideh, Saieed Akbari (2018), Decomposing Claw-free Subcubic Graphs and 4-Chordal Subcubic Graphs [arXiv:1806.11009] (partial): Proves Hoffmann-Ostenhof's conjecture for connected claw-free subcubic graphs and for connected 4-chordal subcubic graphs.
- Milad Ahanjideh, Elham Aboomahigir (2018), Hoffmann-Ostenhof's conjecture for claw-free cubic graphs [arXiv:1810.00074] (partial): Establishes the 3-decomposition conjecture for the class of connected claw-free cubic graphs.
- Oliver Bachtler, Irene Heinrich (2021), Reductions for the 3-Decomposition Conjecture [arXiv:2104.15113] (partial): Proves the conjecture for all 3-connected cubic graphs of tree-width at most 3 or path-width at most 4, identifies several reducible configurations (triangle, $K_{2,3}$, etc.), and computationally verifies the conjecture for all cubic graphs on at most 20 vertices.
- Oliver Bachtler, Sven O. Krumke (2022), Towards Obtaining a 3-Decomposition From a Perfect Matching [arXiv:2008.09549] (partial): Proves the conjecture for 3-connected star-like cubic graphs (those whose 2-factor, when contracted, yields a star graph), generalising the previously known Hamiltonian case.
- Tianwei Zhang, Stefan Szeider (2025), The 3-Decomposition Conjecture: A SAT-Based Approach with Specialized Propagators [10.4230/LIPIcs.CP.2025.39] (partial): Using a SAT / Satisfiability Modulo Symmetries framework augmented with specialised propagators exploiting properties of minimal counterexamples, computationally verifies the conjecture for all connected cubic graphs on at most 28 vertices.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): A connected cubic graph has a 3-decomposition if it has an induced cycle family with connected complement and a cactus forest outside its closed neighborhood. Caveats: The required cycle family is not shown to exist in general; novelty of this sufficient condition is unverified.
