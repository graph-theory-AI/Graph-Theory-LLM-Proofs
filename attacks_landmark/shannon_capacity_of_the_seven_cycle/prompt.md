Attack the following open graph-theory problem.

Catalog id: shannon_capacity_of_the_seven_cycle
Title: Shannon capacity of the seven-cycle
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/shannon_capacity_of_the_seven_cycle); importance: High
Attributed to: ? (2009)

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
Problem What is the Shannon capacity of $ C_7 $ ?

=== Context ===
Let $ \alpha(G) $ denote the independence number of the graph $ G $ , and let $ G*H $ denote the strong graph product of $ G $ and $ H $ (in which $ (g,h) $ is adjacent to $ (g',h') $ if $ g=g' $ and $ h $ is adjacent to $ h' $ , or if $ h=h' $ and $ g $ is adjacent to $ g' $ , or if $ g $ is adjacent to $ g' $ and $ h $ is adjacent to $ h' $ ). Then the Shannon capacity of $ G $ is defined by $$\theta(G) = \lim_{k\to\infty} \biggl({\alpha(G*G*\cdots*G) \over k}\biggr)^{1/k},$$ where the strong graph product is over $ k $ copies of $ G $ . The Shannon capacity is important because it represents the effective size of an alphabet in a communication model represented by $ G $ , but it is notoriously difficult to compute. Lovász [L] famously proved that the Shannon capacity of the five-cycle $ C_5 $ is $ \sqrt{5} $ , but even the Shannon capacity of $ C_7 $ remains unknown. However, Bohman [B] has shown that $$\lim_{k\to\infty}(k+(1/2)-\theta(C_{2k+1}))=0.$$

=== Literature review (status `partial`, as of 2026-05-08) ===
The Shannon capacity of $C_7$ remains unknown. Since the problem was posted in 2009, the best lower bound has been improved twice: first to $c(C_7) \geq 350^{1/5} > 3.2271$ by Mathew and Östergård (2016) using stochastic search, and then to $\Theta(C_7) \geq 367^{1/5} > 3.2578$ by Polak and Schrijver (2019) via circular graphs. The Lovász upper bound $\vartheta(C_7) = 7\cos(\pi/7)/(1+\cos(\pi/7)) \approx 3.3177$ remains unmatched, and the exact value is still open.
- K. Ashik Mathew, Patric R. J. Östergård (2016), New Lower Bounds for the Shannon Capacity of Odd Cycles [arXiv:1504.01472] (partial): Proved $c(C_7) \geq 350^{1/5} > 3.2271$ by computing $\alpha(C_7^5) \geq 350$ using stochastic search with prescribed stabilizers.
- Sven Polak, Alexander Schrijver (2019), New lower bound on the Shannon capacity of C7 from circular graphs [arXiv:1808.07438] (partial): Proved $\Theta(C_7) \geq 367^{1/5} > 3.2578$ by constructing an independent set of size 367 in $C_7^{\boxtimes 5}$ via a circulant structure in $\mathbb{Z}_{382}^5$; this is the current best lower bound.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): I determine the optimal affine-linear codes over F7 for block lengths at most 12, but do not determine the unrestricted Shannon capacity of C7. Caveats: Restricted-family result, not claimed new; it does not improve the general capacity bounds supplied in the question.
