Attack the following open graph-theory problem.

Catalog id: the_crossing_number_of_the_hypercube
Title: The Crossing Number of the Hypercube
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/the_crossing_number_of_the_hypercube); importance: Medium
Attributed to: Erdos, Paul, Guy, Richard K. (2007)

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
The crossing number $ cr(G) $ of $ G $ is the minimum number of crossings in all drawings of $ G $ in the plane. The $ d $ -dimensional (hyper)cube $ Q_d $ is the graph whose vertices are all binary sequences of length $ d $ , and two of the sequences are adjacent in $ Q_d $ if they differ in precisely one coordinate. Conjecture $ \displaystyle \lim \frac{cr(Q_d)}{4^d} = \frac{5}{32} $

=== Context ===
It is known that $ cr(Q_d) = 0 $ for $ d = 1,2,3 $ and that $ cr(Q_4) = 8 $ . No other exact values are known. Madej [M] proved that $ cr(Q_d) \le 4^d/6 + o(4^d/6) $ . Faria and de Figueiredo [FF] improved the upper bound to $ (165/1024) 4^d $ . Sykora and Vrto [SV] proved that $ 4^d/20 + o(4^d/20) $ is a lower bound on $ cr(Q_d) $ .

=== Literature review (status `partial`, as of 2026-05-08) ===
Yang, Wang, Wang, and Zhou (arXiv 2012, published J. Graph Theory 2022) disproved the exact Erdős-Guy formula $\mathrm{cr}(Q_n) = \frac{5}{32}4^n - \lfloor\frac{n^2+1}{2}\rfloor 2^{n-2}$ by constructing drawings of $Q_n$ with strictly fewer crossings for $n > 6$. The OPG limit conjecture $\lim \mathrm{cr}(Q_d)/4^d = 5/32$ is not directly resolved by this disproof, and the asymptotic question remains open with bounds roughly in $[1/20,\, 5/32]$. Separately, Faria, de Figueiredo, Sýkora, and Vrťo (J. Graph Theory 2008) improved the upper bound beyond the 2000 result cited at OPG, matching the EG formula's leading term before Yang et al. showed even that was not tight.
- Yuansheng Yang, Guoqing Wang, Haoli Wang, Yan Zhou (2012), Disproof of a conjecture by Erdős and Guy on the crossing number of hypercubes [arXiv:1201.4700] (counterexample): Constructs drawings of $Q_n$ with strictly fewer crossings than the Erdős-Guy formula predicts for $n > 6$, disproving the exact equality $\mathrm{cr}(Q_n) = \frac{5}{32}4^n - \lfloor\frac{n^2+1}{2}\rfloor 2^{n-2}$.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): The normalized crossing numbers converge and admit an explicit finite-dimensional upper envelope, but their limit is not determined here. Caveats: No numerical improvement to the quoted asymptotic interval; the convergence observation may be standard, and no novelty claim is made.
- gpt-6-astra (2026-09-17): verdict partial (high): A strengthened doubling inequality proves convergence and makes a drawing of Q_7 with at most 1687 crossings a finite certificate against the proposed limit, but no qualifying drawing is constructed. Caveats: No improvement to the quoted asymptotic interval; novelty and the full formulas in the later literature have not been checked.
