Attack the following open graph-theory problem.

Catalog id: graceful_tree_conjecture
Title: Graceful Tree Conjecture
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/graceful_tree_conjecture); importance: High
Attributed to: ? (2007)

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
Conjecture All trees are graceful

=== Context ===
Label the vertices of a simple undirected graph $ G(V,E) $ (where $ |V| = n $ and $ |E| = m $ ) with integers from $ 0 $ to $ m $ . Now label each edge with absolute difference of the labels of its incident vertices. The labeling is said to be graceful if the edges are labelled $ 1 $ through $ m $ inclusive (with no number repeated). A graph is called graceful if it has at least one such labeling. This labeling was originally introduced in 1967 by Rosa. The name graceful labeling was coined later by Golomb. Gracefully labeled graphs serve as models in a wide range of applications including coding theory and communication network addressing. The graceful labeling problem is to determine which graphs are graceful. It is conjectured (by Kotzig, Ringel and Rosa) that all trees are graceful. Despite numerous (more than 200) publications on graceful labeling for over three decades, only a very restricted classes of trees (and also of some other graphs) have been shown to be graceful. These restricted classes include paths, stars, complete bipartite graphs, prism graphs, wheel graphs, caterpillar graphs, olive trees, and symmetrical trees.

=== Literature review (status `partial`, as of 2026-05-08) ===
The Graceful Tree Conjecture remains open. The strongest progress since the OPG posting (2007) is asymptotic: Adamaszek, Allen, Grosu and Hladky (2016, arXiv:1608.01577) proved that almost all trees admit an 'almost graceful' labelling using vertex labels in $\{1,\dots,(1+c)n\}$, and Letzter, Pokrovskiy and Williams (2025, arXiv:2511.11331) showed that every sufficiently large tree on $n$ vertices has gracesize $\ge (1-\varepsilon)n$, i.e. an asymptotic version of the conjecture. A claimed full proof by Gnang (arXiv:2202.03178, 2022) is an unpublished preprint flagged by arXiv for text overlap and has not been verified by the community.
- Anna Adamaszek, Peter Allen, Codrut Grosu, Jan Hladky (2016), Almost all trees are almost graceful [arXiv:1608.01577] (partial): Proves a relaxation of the conjecture: for any $c>0$, asymptotically almost all $n$-vertex trees admit an injective labelling into $\{1,\dots,(1+c)n\}$ with pairwise distinct edge differences (and all bounded-degree trees do).
- Shoham Letzter, Alexey Pokrovskiy, Ella Williams (2025), On the gracesize of trees [arXiv:2511.11331] (partial): Proves an asymptotic version of the Graceful Tree Conjecture: for every $\varepsilon>0$, every sufficiently large tree on $n$ vertices admits a labelling whose gracesize is at least $(1-\varepsilon)n$, i.e. all but $\varepsilon n$ edge differences are distinct.
- Edinah K. Gnang (2022), A proof of the Kotzig-Ringel-Rosa Conjecture [arXiv:2202.03178] (proof): Claims a complete proof of the Graceful Tree Conjecture via a functional reformulation and a composition lemma; remains an unpublished preprint, has been flagged by arXiv for text overlap with arXiv:2111.12812, and is not accepted by the community as a verified proof.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): Graceful-labeling search has a one-sided randomized n^{O(k)} algorithm for trees with k non-leaf vertices, via an exact leaf-completion criterion. Caveats: This is an algorithmic partial result, not a general existence proof; novelty is not established.
