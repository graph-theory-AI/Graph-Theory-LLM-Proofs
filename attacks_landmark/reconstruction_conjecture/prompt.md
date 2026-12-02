Attack the following open graph-theory problem.

Catalog id: reconstruction_conjecture
Title: Reconstruction conjecture
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/reconstruction_conjecture); importance: Outstanding
Attributed to: Kelly, Paul J., Ulam, Stanislaw M. (2007)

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
The deck of a graph $ G $ is the multiset consisting of all unlabelled subgraphs obtained from $ G $ by deleting a vertex in all possible ways (counted according to multiplicity). Conjecture If two graphs on $ \ge 3 $ vertices have the same deck, then they are isomorphic.

=== Context ===
See Wikipedia's Reconstruction Conjecture for more on this problem.

=== Literature review (status `partial`, as of 2026-05-08) ===
The Reconstruction Conjecture remains open for general graphs. Since the problem was posted in 2007, notable partial progress includes: computational verification for all graphs up to 13 vertices (McKay 2021), improved reconstruction-from-smaller-decks results for trees (Groenland–Johnston–Scott–Tan 2021), and a proof that every interval graph on at least 3 vertices is reconstructible (Heinrich–Kiyomi–Otachi–Schweitzer 2025). No counterexample or general proof has been established.
- Brendan D. McKay (2021), Reconstruction of small graphs and digraphs [arXiv:2102.01942] (partial): Computationally verifies the graph reconstruction conjecture for all graphs up to 13 vertices (and tournaments up to 13, digraphs up to 9), extending the previously established verification bound.
- Carla Groenland, Tom Johnston, Alex Scott, Jane Tan (2021), Reconstruction from smaller cards [arXiv:2103.13359] (partial): Shows trees can be reconstructed from their $(n-r)$-deck for $r \le n/9 + o(n)$, and proves connectivity and degree-sequence can be recovered from much smaller partial decks.
- Irene Heinrich, Masashi Kiyomi, Yota Otachi, Pascal Schweitzer (2025), Interval Graphs are Reconstructible [arXiv:2504.02353] (partial): Proves that every interval graph on at least 3 vertices is reconstructible (and reconstructible in polynomial time), resolving a longstanding open case via new structural techniques for graph separations.
- Emilie Dufresne, Gabriela Jeronimo, Jenny Kenkel, Haydee Lindo, Nelly Villamizar (2026), Shuffling the Deck: Invariant Theory and the Graph Reconstruction Conjecture [arXiv:2604.16567] (survey): Surveys the reconstruction conjecture and develops an invariant-theoretic algebraic reformulation, aiming to show that polynomials distinguishing decks also distinguish the original graphs.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): I prove reconstructibility when some card has a nonsingular walk matrix and an odd-sized degree class. Caveats: This is a sufficient condition only; novelty is not claimed, and the general conjecture is not settled.
