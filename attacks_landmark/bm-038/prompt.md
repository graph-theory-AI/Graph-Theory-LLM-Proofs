Attack the following open graph-theory problem.

Catalog id: bm-038
Title: Limit of $r(k,k)^{1/k}$
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: P. Erdős (1947)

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
Does $\lim_{k\to\infty} r(k,k)^{1/k}$ exist? If so, determine its value.

=== Context ===
The Ramsey number $r(k,k)$ is the least integer $n$ such that every graph on $n$ vertices contains a clique of $k$ vertices or a stable set of $k$ vertices. The book proves $r(k,\ell) \le \binom{k+\ell-2}{k-1}$, hence $r(k,k) \le 4^{k-1}$, and Erdős's probabilistic lower bound $r(k,k) \ge 2^{k/2}$, so $\sqrt{2} \le \liminf_k r(k,k)^{1/k} \le \limsup_k r(k,k)^{1/k} \le 4$; the question is whether these two coincide and what the common value is.

=== Literature review (status `partial`, as of 2026-09-10) ===
The existence of the limit $\lim_{k\to\infty} r(k,k)^{1/k}$ remains open. The lower bound gives $\liminf_{k\to\infty} r(k,k)^{1/k} \ge \sqrt{2}$ (Erd\u0151s 1947, sharpened by Spencer). In 2023, Campos, Griffiths, Morris, and Sahasrabudhe proved $r(k,k) \le (4-\varepsilon)^k$ for $\varepsilon = 2^{-7}$, the first exponential improvement over the 1935 Erd\u0151s\u2013Szekeres upper bound of $4^k$; a 2024 preprint reportedly pushed the upper bound further to approximately $3.799^k$. Neither result resolves whether the limit exists or determines its value.
- Campos, M., Griffiths, S., Morris, R., Sahasrabudhe, J. (2023), An exponential improvement for diagonal Ramsey [arXiv:2303.09521] (partial): Proves $r(k,k) \le (4 - 2^{-7})^k$, the first exponential improvement over the 1935 Erd\u0151s\u2013Szekeres bound of $4^k$; strictly shows $\limsup_{k\to\infty} r(k,k)^{1/k} < 4$, but does not settle the existence of the limit.
