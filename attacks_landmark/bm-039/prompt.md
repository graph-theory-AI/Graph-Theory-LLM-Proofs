Attack the following open graph-theory problem.

Catalog id: bm-039
Title: Burr–Erdős tree Ramsey conjecture
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: S.A. Burr and P. Erdős (1976)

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
For every tree $T$ on $n$ vertices, $r(T,T) \le 2n - 2$.

=== Context ===
For a graph $T$, the Ramsey number $r(T,T)$ is the least integer $N$ such that in every colouring of the edges of $K_N$ with two colours there is a monochromatic copy of $T$ (equivalently, every graph on $N$ vertices or its complement contains $T$ as a subgraph). The bound $2n-2$ is attained, for instance, by the star $K_{1,n-1}$ when $n$ is even. The conjecture would follow from the Erdős–Sós conjecture (applied to the colour class with more edges in a colouring of $K_{2n-2}$).

=== Literature review (status `partial`, as of 2026-09-10) ===
The specific conjecture r(T,T) ≤ 2n−2 for all trees T on n vertices appears to remain open. The related general Burr–Erdős conjecture — that r(H,H) is linear in n for any fixed degeneracy d (trees are 1-degenerate) — was proven by Choongbum Lee (2017, Annals of Mathematics), establishing r(T,T) = O(n). However, Lee's theorem gives a constant c_1 that is not claimed to equal 2, so the specific upper bound 2n−2 is not settled by this proof. The bound is known to be tight: stars K_{1,n−1} achieve r(K_{1,n−1}, K_{1,n−1}) = 2n−2.
- Choongbum Lee (2017), Ramsey numbers of degenerate graphs [] (partial): Proves the general Burr–Erdős conjecture: for every p-degenerate graph H on n vertices, r(H,H) ≤ c_p n for a constant c_p depending only on p. Since trees are 1-degenerate this gives r(T,T) = O(n), but the specific constant 2 (and bound 2n−2) is not established.
