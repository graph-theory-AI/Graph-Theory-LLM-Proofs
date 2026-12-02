Attack the following open graph-theory problem.

Catalog id: partial_list_coloring_0
Title: Partial List Coloring
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/partial_list_coloring_0); importance: High
Attributed to: Iradmusa, Moharram (2008)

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
Let $ G $ be a simple graph, and for every list assignment $ \mathcal{L} $ let $ \lambda_{\mathcal{L}} $ be the maximum number of vertices of $ G $ which are colorable with respect to $ \mathcal{L} $ . Define $ \lambda_t = \min{ \lambda_{\mathcal{L}} } $ , where the minimum is taken over all list assignments $ \mathcal{L} $ with $ |\mathcal{L}| = t $ for all $ v \in V(G) $ . Conjecture [2] Let $ G $ be a graph with list chromatic number $ \chi_\ell $ and $ 1\leq r\leq s\leq \chi_\ell $ . Then \[\frac{\lambda_r}{r}\geq\frac{\lambda_s}{s}.\]

=== Context ===
As you see this conjecture in the special case $ s=\chi_\ell $ , is the conjecture of Albertson, Grossman and Haas [1]: $ \lambda_t\geq\frac{tn}{\chi_\ell} $ for any $ 0\leq t\leq \chi_\ell $ .

=== Literature review (status `partial`, as of 2026-05-08) ===
The Iradmusa conjecture that $\lambda_r/r \geq \lambda_s/s$ for $1 \leq r \leq s \leq \chi_\ell$ (which generalizes the Albertson–Grossman–Haas conjecture $\lambda_t \geq tn/\chi_\ell$) remains open in full generality. The special case $s = \chi_\ell$ has been verified for claw-free, chordless, and series-parallel graphs. The DP-coloring analogue of the partial list coloring conjecture does not hold in general.
- Jeannette Janssen, Rogers Mathew, Deepak Rajendraprasad (2014), Partial list colouring of certain graphs [arXiv:1403.2587] (partial): Proves the Albertson–Grossman–Haas partial list coloring conjecture for claw-free graphs, chordless graphs, series-parallel graphs, and graphs with large chromatic number.
- Hemanshu Kaul, Jeffrey A. Mudrock, Michael J. Pelsmajer (2020), Partial DP-Coloring [arXiv:2003.02687] (partial): Shows that the DP-coloring analogue of the partial list coloring conjecture does not hold, while extending several positive partial list coloring results to the DP-coloring setting.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): The ratio inequality holds for every balanced complete tripartite graph and, for each fixed k, for all sufficiently large balanced complete k-partite graphs. Caveats: General graphs are not settled; novelty of these self-contained special-case results has not been checked.
