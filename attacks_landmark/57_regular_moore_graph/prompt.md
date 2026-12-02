Attack the following open graph-theory problem.

Catalog id: 57_regular_moore_graph
Title: 57-regular Moore graph?
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/57_regular_moore_graph); importance: High
Attributed to: Hoffman, Alan J., Singleton, Robert R. (2007)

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
Question Does there exist a 57- regular graph with diameter 2 and girth 5?

=== Context ===
A Moore graph is a graph with diameter $ d $ and girth $ 2d+1 $ . It is known that every Moore graph is regular [S] (even distance-regular), and two (rather trivial) families of such graphs are provided by complete graphs and odd cycles. In one of the founding papers in the subject of algebraic graph theory, Hoffman and Singleton [HS] proved that every $ r $ -regular Moore graph with diameter 2 must have $ r \in \{2,3,7,57\} $ . For $ r=2 $ and $ r=3 $ such graphs exist, are unique, and are familiar: the pentagon, and the Petersen graph . For $ r=7 $ Hoffman and Singleton constructed such a graph - now known as the Hoffman-Singleton graph , but for $ r=57 $ we are still uncertain whether such a graph exists. The pentagon, the Petersen graph, and the Hoffman-Singleton graph are all very highly symmetric graphs, and much of the interest in these objects is related to exceptional phenomena in small finite groups. In contrast to this, Higman proved that a 57-regular Moore graph cannot be vertex transitive (see [C]). In some sense, this is indication that even if a 57-regular Moore graph exists, it will be of less interest than its younger siblings. Nevertheless, as a lingering problem left by one of the first papers in algebraic graph theory, this is viewed as an important question. There are some easily established properties of a 57-regular Moore graph. For instance it must have 3250 vertices and independence number at most 400. However it seems not nearly enough is known to narrow the search sufficiently.

=== Literature review (status `open`, as of 2026-05-08) ===
The existence of a 57-regular Moore graph (equivalently, a strongly regular graph with parameters $(3250,57,0,1)$) remains an open problem. A 2020 arXiv preprint by Makhnev claimed to prove non-existence via a case analysis on distance-regular graphs, but Faber and Keegan (2022) identified a critical flaw: the system of equations involved factors into small diagonal blocks, each of which admits solutions. The problem is widely regarded as still open as of 2023.
- A. A. Makhnev (2020), Moore graph with parameters (3250,57,0,1) does not exist [arXiv:2010.13443] (partial): Claims to prove non-existence of the Moore graph of degree 57 via a case analysis on distance-regular graphs with intersection array {55,54,2;1,1,54}; subsequently shown to contain a critical error.
- Vance Faber, Jonathan Keegan (2022), Existence of a Moore graph of degree 57 is still open [arXiv:2210.09577] (partial): Identifies a critical flaw in Makhnev's 2020 claimed non-existence proof (the constraint equations factor into solvable diagonal blocks), and proposes a reformulation in terms of permutation systems, confirming the existence question is still open.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): Any putative graph forces a primitive, nonsolvable permutation group on 56 labels in its rooted matching model, excluding all constructions whose matching maps lie in a common solvable group. Caveats: A conditional structural obstruction only; existence remains unresolved, and no novelty claim is made.
