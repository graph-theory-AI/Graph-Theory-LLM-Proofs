Attack the following open graph-theory problem.

Catalog id: bm-057
Title: 1-factorization conjecture
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: A.J.W. Hilton (1989)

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
Every simple $d$-regular graph on $n$ vertices with $n$ even and $d \ge n/2$ is $d$-edge-colourable.

=== Context ===
Equivalently, such graphs have a 1-factorization. Usually stated (Chetwynd and Hilton 1985) with the sharper threshold $d \ge 2\lceil n/4 \rceil - 1$.

=== Literature review (status `partial`, as of 2026-09-10) ===
The 1-factorization conjecture has been proved for all sufficiently large n by Csaba, Kühn, Lo, Osthus, and Treglown in a landmark paper published in Memoirs of the American Mathematical Society 244 (2016). Their result establishes that every simple d-regular graph on n even vertices with d ≥ n/2 is d-edge-colourable, provided n exceeds an unspecified absolute constant. The conjecture in full generality—covering all even n with no lower bound on n—remains open.
- Csaba, B., Kühn, D., Lo, A., Osthus, D., Treglown, A. (2016), Proof of the 1-factorization and Hamilton decomposition conjectures [10.1090/memo/1154] (partial): Proves the conjecture (every simple d-regular graph on n even vertices with d ≥ n/2 is d-edge-colourable) for all sufficiently large n; the full statement for all n remains open.
- Kühn, D., Lo, A., Osthus, D. (2014), Proof of the 1-factorization and Hamilton decomposition conjectures IV: exceptional systems for the two cliques case [arXiv:1401.4183] (partial): Part IV of the four-paper series culminating in the Memoirs proof; handles the case when the graph is close to the union of two disjoint cliques, contributing to the proof for sufficiently large n.
