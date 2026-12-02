Attack the following open graph-theory problem.

Catalog id: cycle_double_covers_containing_predefined_2_regular_subgraphs
Title: Cycle Double Covers Containing Predefined 2-Regular Subgraphs
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/cycle_double_covers_containing_predefined_2_regular_subgraphs); importance: High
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
Conjecture Let $ G $ be a $ 2 $ -connected cubic graph and let $ S $ be a $ 2 $ -regular subgraph such that $ G-E(S) $ is connected. Then $ G $ has a cycle double cover which contains $ S $ (i.e all cycles of $ S $ ).

=== Context ===
Used definitions in the above conjecture: a "cycle" is a connected 2-regular subgraph, a "cycle double cover" of a graph $ G $ is a set of cycles of $ G $ such that every edge of $ G $ is contained in precisely two cycles of the set. This conjecture has been motivated by Theorem 3, respectively, Theorem 4 in www.arxiv.org/abs/1711.10614. A weaker conjecture (Conjecture 14) has been stated in "Snarks with special spanning trees" (see www.arxiv.org/abs/1706.05595).

=== Literature review (status `partial`, as of 2026-09-06) ===
The conjecture of Arthur and Hoffmann-Ostenhof asks whether every 2-connected cubic graph $G$ with a 2-regular subgraph $S$ such that $G-E(S)$ is connected has a cycle double cover containing all cycles of $S$. The motivating paper of Hoffmann-Ostenhof, Zhang, and Zhang (Eur. J. Combin., 2019) established the special case where $S$ has at most 3 circuits and $G-E(S)$ is a spanning tree, and Li, Hao, Luo, and Zhang (Discrete Math., 2025) extended the single-cycle ($S=C$ non-separating) case by producing a 5-CDC or 6-CDC containing $C$ depending on Petersen-contractibility. The full conjecture as stated for arbitrary 2-regular $S$ appears to remain open.
- Arthur Hoffmann-Ostenhof, Cun-Quan Zhang, Zhang Zhang (2019), Cycle double covers and non-separating cycles [arXiv:1711.10614] (partial): Proves that every 2-connected cubic graph that decomposes into a spanning tree and a 2-regular subgraph $C$ consisting of at most 3 circuits has a cycle double cover containing $C$, addressing the motivating special case of the conjecture.
- Xiaoyu Li, Rong-Xia Hao, Rong Luo, Cun-Quan Zhang (2025), Non-separating cycles and 5-cycle double covers [https://www.sciencedirect.com/science/article/abs/pii/S0012365X25001232] (partial): Strengthens the single non-separating cycle case: if a 2-edge-connected graph $G$ has a non-separating cycle $C$ satisfying certain conditions, then $G$ admits a 5-CDC containing $C$ (or a 6-CDC if $G$ is contractible to the Petersen graph).

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): The conjecture holds for graphs assembled from 3-edge-colourable cubic graphs and Petersen graphs by 2- and 3-edge sums, and its fractional relaxation holds for every bridgeless cubic graph. Caveats: No novelty is claimed; the general integral case remains unresolved, and the fractional result uses the standard perfect-matching polytope theorem.
