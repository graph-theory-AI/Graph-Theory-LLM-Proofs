Attack the following open graph-theory problem.

Catalog id: bm-037
Title: Constructive exponential lower bound for diagonal Ramsey numbers
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: P. Erdős (1969)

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
Give a constructive proof that $r(k,k) \ge c^k$ for some constant $c > 1$ and all $k \ge 1$.

=== Context ===
Erdős's 1947 probabilistic argument gives $r(k,k) \ge 2^{k/2}$ non-constructively.

=== Literature review (status `open`, as of 2026-09-10) ===
The problem of giving a constructive (explicit) proof that r(k,k) ≥ c^k for some constant c > 1 remains open as of September 2026. Erdős's 1947 probabilistic argument establishing r(k,k) ≥ 2^{k/2} still represents the best-known lower bound method; no explicit construction is known to achieve exponential growth in the diagonal case. Major recent breakthroughs in Ramsey theory have improved the upper bound (Campos et al., 2023: r(k,k) ≤ (4-ε)^k) and constructive lower bounds for off-diagonal cases such as R(3,t), but the constructive exponential lower bound for the diagonal case remains one of the central unsolved problems in combinatorics.
- Marcelo Campos, Simon Griffiths, Robert Morris, Julian Sahasrabudhe (2023), An exponential improvement for diagonal Ramsey [arXiv:2303.09521] (partial): Proves r(k,k) ≤ (4-ε)^k for some ε > 0, the first exponential improvement to the upper bound since 1935; this is not constructive and concerns the upper bound, not the constructive lower bound, confirming the constructive lower bound problem remains open.
- Unknown (survey, arXiv 2601.05221) (2026), Some recent results in Ramsey theory [arXiv:2601.05221] (survey): Survey of recent breakthroughs in graph Ramsey theory confirms that modern lower bounds on r(k,k) still rely on probabilistic (non-constructive) methods; no constructive exponential lower bound is discussed.
- Unknown (arXiv 2507.09235) (2025), Explicit geometric construction of Ramsey graphs [arXiv:2507.09235] (partial): Provides an explicit geometric construction achieving a constructive lower bound of Ω(t^{3/2}) for the off-diagonal Ramsey number R(3,t), but does not address the diagonal case r(k,k).
