Attack the following open graph-theory problem.

Catalog id: bm-088
Title: Thomassen's conjecture on Hamiltonian vertex-transitive graphs
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: C. Thomassen (1976)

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
All but finitely many connected vertex-transitive graphs are Hamiltonian.

=== Context ===
Only five connected vertex-transitive graphs without a Hamilton cycle are known: $K_2$, the Petersen graph, the Coxeter graph, and the truncations of the last two.

=== Literature review (status `partial`, as of 2026-09-10) ===
Thomassen's 1976 conjecture that all but finitely many connected vertex-transitive graphs are Hamiltonian remains open. A series of recent papers has substantially improved the best-known lower bound on the length of longest cycles in connected vertex-transitive graphs on n vertices: from Babai's 1979 bound of Ω(√n) to Ω(n^{13/21}) (2024), then Ω(n^{9/14}) (2025), and most recently n^{2/3−o(1)} (2026). These results make partial progress toward the conjecture but fall far short of establishing Hamiltonicity.
- Groenland, Carla; Longbrake, Sean; Steiner, Raphael; Turcotte, Jérémie; Yepremyan, Liana (2024), Longest cycles in vertex-transitive and highly connected graphs [arXiv:2408.04618] (partial): Proves every connected vertex-transitive graph on n vertices contains a cycle of length Ω(n^{13/21}), improving the previous bound of Ω(n^{3/5}).
- Norin, Sergey; Steiner, Raphael; Thomassé, Stephan; Wollan, Paul (2025), Small hitting sets for longest paths and cycles [arXiv:2505.08634] (partial): Proves every connected vertex-transitive graph of order n contains a cycle (and path) of length Ω(n^{9/14}), improving the Ω(n^{13/21}) bound of Groenland et al.
- Bucić, Matija; Christoph, Micha; Pokrovskiy, Alexey; Steiner, Raphael (2026), Towards the Lovász conjecture via sublinear expanders [arXiv:2606.09742] (partial): Proves every connected vertex-transitive graph of order n contains a cycle of length at least n^{2/3−o(1)}, improving the previous best bound of Ω(n^{9/14}); the authors note this hits a natural barrier for current approaches.
