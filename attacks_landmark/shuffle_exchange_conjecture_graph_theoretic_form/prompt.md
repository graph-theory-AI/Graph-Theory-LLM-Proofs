Attack the following open graph-theory problem.

Catalog id: shuffle_exchange_conjecture_graph_theoretic_form
Title: Shuffle-Exchange Conjecture (graph-theoretic form)
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/shuffle_exchange_conjecture_graph_theoretic_form); importance: High
Attributed to: Beneš, Václav E., Folklore, Stone, Harold S. (2009)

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
Given integers $ k,n \ge 2 $ , the 2-stage Shuffle-Exchange graph/network , denoted $ \text{SE}(k,n) $ , is the simple $ k $ -regular bipartite graph with the ordered pair $ (U,V) $ of linearly labeled parts $ U:=\{u_0,\dots,u_{t-1}\} $ and $ V:=\{v_0,\dots,v_{t-1}\} $ , where $ t:=k^{n-1} $ , such that vertices $ u_i $ and $ v_j $ are adjacent if and only if $ (j - ki) \text{ mod } t < k $ (see Fig.1). Given integers $ k,n,r \ge 2 $ , the $ r $ -stage Shuffle-Exchange graph/network , denoted $ (\text{SE}(k,n))^{r-1} $ , is the proper (i.e., respecting all the orders) concatenation of $ r-1 $ identical copies of $ \text{SE}(k,n) $ (see Fig.1). Let $ r(k,n) $ be the smallest integer $ r\ge 2 $ such that the graph $ (\text{SE}(k,n))^{r-1} $ is rearrangeable. Problem Find $ r(k,n) $ . Conjecture $ r(k,n)=2n-1 $ .

=== Context ===
A mask for the graph $ G:=(\text{SE}(k,n))^{r-1} $ is a $ k $ -regular bipartite multigraph with the bipartition $ \{U,V\} $ . The graph $ G $ is said to be rearrangeable if for every its mask there exists a collection, called routing , of corresponding mutually edge-disjoint paths in $ G $ connecting its end parts. (For simplicity, we do not provide here a more general definition for rearrangeability of graphs.) Note that $ G $ is a simple $ r $ -partite graph with $ r k^{n-1} $ vertices and $ (r-1)k^{n} $ edges, and any route for it consists exactly of $ k^{n} $ paths. Also, $ r(k,n)\le r $ is equivalent to rearrangeability of $ G $ . Figure 1. Examples of multistage Shuffle-Exchange graphs. For example, according to the conjecture, the graph $ (\text{SE}(2,3))^{4} $ (see Fig. 1) is rearrangeable, which is a well known result. The problem and conjecture are equivalent "graph-theoretic" forms of remarkable Shuffle-Exchange (SE) problem and conjecture due to the following identity (that is not hard to show by normal reasoning): Theorem $ r(k,n)=d(k,n) $ . The definition of $ d(k,n) $ and more on SE problem/conjecture including the other 2 main forms of them, combinatorial and group-theoretic, and a survey of results can be found here .

=== Literature review (status `open`, as of 2026-05-08) ===
The Shuffle-Exchange Conjecture ($r(k,n)=2n-1$) remains open in general. The case $k=2$, $n \le 4$ (i.e., networks up to $16 \times 16$) was established before the 2009 OPG posting, and the best known general upper bound remains approximately $3\log_2 N - 3$ stages — far from the conjectured $2\log_2 N - 1$. No verified post-2009 paper resolving or substantially advancing the general conjecture was found.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): The conjectured stage count is sharp for affine masks over finite fields, and the universal lower bound holds for all k and n. Caveats: The upper bound for arbitrary masks is not proved; novelty of the special cases below has not been checked.
