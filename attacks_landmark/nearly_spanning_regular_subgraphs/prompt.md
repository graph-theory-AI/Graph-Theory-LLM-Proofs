Attack the following open graph-theory problem.

Catalog id: nearly_spanning_regular_subgraphs
Title: Nearly spanning regular subgraphs
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/nearly_spanning_regular_subgraphs); importance: High
Attributed to: Alon, Noga, Mubayi, Dhruv (2008)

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
Conjecture For every $ \epsilon > 0 $ and every positive integer $ k $ , there exists $ r_0 = r_0(\epsilon,k) $ so that every simple $ r $ -regular graph $ G $ with $ r \ge r_0 $ has a $ k $ -regular subgraph $ H $ with $ |V(H)| \ge (1- \epsilon) |V(G)| $ .

=== Context ===
Petersen's theorem asserts that every regular graph of even degree contains a 2-factor (i.e. a spanning 2-regular subgraph). Iterating this easy result we find that for any pair of positive even integers $ k,r $ , every $ r $ -regular graph has a spanning $ k $ -regular subgraph. The cases when either $ k $ or $ r $ is odd are considerably more complicated. There are some nice general results (see [AFK]) which show that every regular graph of sufficiently high degree contains a $ k $ -regular subgraph. However these theorems give no bound on the size of this subgraph. For $ k=1 $ this conjecture is an easy consequence of Vizing's Theorem. Indeed, this theorem implies that every $ d $ -regular graph $ G $ has a 1-regular subgraph $ H $ with $ |V(H)| \ge (1 - \frac{1}{d+1}) |V(G)| $ (just choose a largest color class from a $ (d+1) $ -edge coloring). Alon [A] proved the conjecture for $ k=2 $ with the help of two famous results on permanents: the Minc Conjecture (proved by Bregman), and the van der Waerden conjecture (proved by Falikman and Egorichev). It is open for all $ k \ge 3 $ .

=== Literature review (status `open`, as of 2026-05-08) ===
The Alon–Mubayi conjecture remains open for all $k \geq 3$. The $k=1$ case follows from Vizing's theorem and $k=2$ was settled by Alon (using the Bregman and Falikman–Egorichev permanents results) before the problem was posted; no post-2008 paper verifiably proving or substantially advancing the conjecture for any $k \geq 3$ was found. Recent progress on closely related regular-subgraph problems (Erdős–Sauer threshold, chromatic-number/regularity relations) does not address the nearly-spanning requirement.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): For even k, I obtain a sharp spanning bridge-count criterion and an explicit nearly spanning bound when every bridge-block has o(r^2) vertices. Caveats: The general conjecture and odd k >= 3 remain unresolved; novelty of these factor-theoretic consequences has not been checked.
