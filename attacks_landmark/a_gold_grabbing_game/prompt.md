Attack the following open graph-theory problem.

Catalog id: a_gold_grabbing_game
Title: A gold-grabbing game
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/a_gold_grabbing_game); importance: Medium
Attributed to: Rosenfeld, Moshe (2009)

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
Setup Fix a tree $ T $ and for every vertex $ v \in V(T) $ a non-negative integer $ g(v) $ which we think of as the amount of gold at $ v $ . 2-Player game Players alternate turns. On each turn, a player chooses a leaf vertex $ v $ of the tree, takes the gold at this vertex, and then deletes $ v $ . The game ends when the tree is empty, and the winner is the player who has accumulated the most gold. Problem Find optimal strategies for the players.

=== Context ===
In the special case when $ T $ is a path of even length, the first player can ensure that she chooses either all of the even vertices, or all of the odd vertices. Thus, player 1 should never finish with less than player 2, and whenever the total gold on the odd vertices and the total gold on the even vertices are not equal, there is a winning strategy for player 1.

=== Literature review (status `partial`, as of 2026-05-08) ===
The gold-grabbing game on trees attracted significant attention after 2009. Micek and Walczak (2011) formalised a graph version, proved that the first player can guarantee at least $1/4$ of the total weight on even trees, and conjectured the threshold is $1/2$; Seacrest and Seacrest (2012) proved this conjecture for trees (first player can always secure at least half the gold on any tree with an even number of vertices), resolving the main case of Rosenfeld's problem. Subsequent work extended the half-guarantee to larger graph families (even blow-ups of trees and cycles), while the full bipartite-graph generalisation and exact optimal-strategy characterisation for odd trees remain open.
- Piotr Micek, Bartosz Walczak (2011), A Graph-Grabbing Game [10.1017/S0963548311000071] (partial): Proved the first player can guarantee at least 1/4 of the total weight on any even-vertex tree, conjectured the true threshold is 1/2, and verified the conjecture for subdivided stars.
- Sopon Boriboon, Teeradej Kittipassorn (2020), The graph grabbing game on blow-ups of trees and cycles [arXiv:2007.11805] (partial): Extended the first-player half-guarantee to even blow-ups of trees and cycles, expanding the class of graphs for which the Seacrest–Seacrest conjecture is known to hold.
- Lawrence Hollom (2023), On conjectures concerning the graph grabbing game [arXiv:2311.02109] (partial): Provided a family of counterexamples to the stronger Eoh–Choi conjecture, proposed a weaker replacement, and showed the Seacrest–Seacrest bipartite conjecture and the revised conjecture are equivalent when vertex weights are restricted to {0,1}.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): I obtain an exact all-gold capture criterion for arbitrary support and complete optimal strategies when at most two vertices carry gold. Caveats: General intermediate optimal scores are not characterized; novelty and current literature status have not been verified.
- gpt-6-astra (2026-09-16): verdict partial (high): Optimal play is polynomial-time computable for every fixed number k of gold-bearing vertices, using an exact n^{O(k)}-state compression on arbitrary trees. Caveats: This does not give a polynomial-time algorithm for unrestricted k; novelty and the current literature status of this parameterized result have not been verified.
