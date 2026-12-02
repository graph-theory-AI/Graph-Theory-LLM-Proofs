Attack the following open graph-theory problem.

Catalog id: hoand_reed_conjecture
Title: Hoàng-Reed Conjecture
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/hoand_reed_conjecture); importance: High
Attributed to: Hoang, Chinh T., Reed, Bruce A. (2013)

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
Conjecture Every digraph in which each vertex has outdegree at least $ k $ contains $ k $ directed cycles $ C_1, \ldots, C_k $ such that $ C_j $ meets $ \cup_{i=1}^{j-1}C_i $ in at most one vertex, $ 2 \leq j \leq k $ .

=== Context ===
This conjecture is not even known to be true for $ k=3 $ . In the case $ k=2 $ , Thomassen proved [T] that every digraph with minimum outdegree 2 has two directed cycles intersecting on a vertex. This conjecture would imply the Caccetta-Häggkvist Conjecture .

=== Literature review (status `open`, as of 2026-05-08) ===
The Hoàng–Reed conjecture remains open for general $k \geq 4$. All known partial results predate the 2013 OPG posting: the $k=2$ case (Thomassen, 1985), tournaments (Havet, Thomassé, and Yeo, ~2007), and the $k=3$ case (proved using the notion of nearest separators, ~2010), making the OPG's note that '$k=3$ is not known' likely an oversight. No post-2013 paper resolving further cases of the conjecture was identified.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): The conjecture holds for finite vertex-transitive digraphs in a stronger rooted form, and a reciprocal-edge criterion gives another unconditional special case. Caveats: No general resolution or novelty claim; the catalog's conflicting claims about the k=3 literature were not independently verified.
