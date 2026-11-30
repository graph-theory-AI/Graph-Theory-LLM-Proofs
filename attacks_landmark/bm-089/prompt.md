Attack the following open graph-theory problem.

Catalog id: bm-089
Title: Chvátal's toughness conjecture
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: V. Chvátal (1973)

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
There exists a positive integer $k$ such that every $k$-tough graph is Hamiltonian.

=== Context ===
A connected graph $G$ is $t$-tough if $c(G - S) \le |S|/t$ for every vertex cut $S$ of $G$, where $c(\cdot)$ denotes the number of components (complete graphs, having no vertex cut, are $t$-tough for all $t$). Every Hamiltonian graph is $1$-tough, but $1$-toughness does not suffice. The book presents a construction of Bauer, Broersma and Veldman of $2$-tough graphs that are not Hamiltonian, so the constant $k$ in Chvátal's conjecture, if it exists, is greater than $2$.

=== Literature review (status `partial`, as of 2026-09-10) ===
Chvátal's toughness conjecture remains open in full generality as of September 2026. If the conjecture is true, the constant k must satisfy k ≥ 9/4 (a lower bound from Bauer, Broersma, and Veldman via non-Hamiltonian (9/4−ε)-tough graphs). The conjecture has been verified for several special graph classes: chordal graphs (k=10 suffices, Kabela–Kaiser 2015), claw-free graphs, planar graphs, and various forbidden-subgraph-free families addressed in a sequence of recent papers through 2026. No counterexample to the general existential statement is known, and no proof for general graphs has been found.
- Kabela, Kaiser (2015), 10-tough chordal graphs are Hamiltonian [arXiv:1508.02568] (partial): Every 10-tough chordal graph is Hamiltonian (and Hamilton-connected), improving the prior bound of 18 (Chen et al.) and verifying Chvátal's conjecture for chordal graphs with explicit constant k=10.
- not extracted from fetch (2025), Hamiltonian cycles in tough (P₄∪P₁)-free graphs [arXiv:2504.08936] (partial): Every 23-tough (P₄∪P₁)-free graph on at least three vertices is Hamiltonian, verifying Chvátal's conjecture for this forbidden-subgraph class with k=23.
- not extracted from fetch (2026), Toughness Bounds for Fractional Hamiltonicity and Resistance Positivity [arXiv:2609.03412] (partial): Every 10-tough graph is fractionally Hamiltonian; this verifies an analog of Chvátal's conjecture for the fractional relaxation (a weaker property than Hamiltonicity), but does not resolve the original conjecture.
