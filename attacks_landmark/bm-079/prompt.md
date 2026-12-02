Attack the following open graph-theory problem.

Catalog id: bm-079
Title: Matthews–Sumner conjecture
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: M.M. Matthews and D.P. Sumner (1984)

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
Every 4-connected claw-free graph is Hamiltonian.

=== Context ===
The claw is the complete bipartite graph $K_{1,3}$, and a graph is claw-free if it has no induced subgraph isomorphic to the claw; every line graph is claw-free. The book outlines Ryjáček's closure: repeatedly adding an edge between two non-adjacent neighbours of a vertex whose neighbourhood induces a connected non-complete graph preserves Hamiltonicity and ends with the line graph of a triangle-free graph. Via this closure the conjecture is equivalent to Thomassen's conjecture that every 4-connected line graph is Hamiltonian.

=== Literature review (status `partial`, as of 2026-09-10) ===
The Matthews–Sumner conjecture (every 4-connected claw-free graph is Hamiltonian, 1984) remains open as of September 2026. Via Ryjáček's 1997 closure theorem it is equivalent to Thomassen's conjecture that every 4-connected line graph is Hamiltonian, also open. The strongest known partial result is Kaiser and Vrána (2012), who proved that every 5-connected line graph of minimum degree at least 6 is Hamiltonian, improving the previous threshold from 7-connected. A 2026 paper by Ozeki and Zhang addresses Hamiltonicity in 3-connected claw-free graphs with small domination number, motivated by Thomassen's conjecture, but does not resolve the 4-connected case.
- Kaiser, Tomáš; Vrána, Petr (2012), Hamilton cycles in 5-connected line graphs [arXiv:1009.3754] (partial): Proves that every 5-connected line graph of minimum degree at least 6 is Hamiltonian (and the result extends to claw-free graphs and Hamilton-connectedness), improving the previously known threshold of 7-connectivity but falling short of the conjectured 4-connectivity.
- Ozeki, Kenta; Zhang, Leilei (2026), Hamiltonian Properties of 3-Connected Claw-Free Graphs and Line Graphs of 3-Hypergraphs [arXiv:2603.03361] (partial): Proves that every 3-connected claw-free graph with domination number at most 5 is Hamiltonian (with limited exceptions), motivated by Thomassen's line graph conjecture; does not address the Matthews–Sumner conjecture for 4-connected graphs.
