Attack the following open graph-theory problem.

Catalog id: pentagon_problem
Title: Pentagon problem
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/pentagon_problem); importance: High
Attributed to: Nesetril, Jaroslav (2007)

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
Question Let $ G $ be a 3-regular graph that contains no cycle of length shorter than $ g $ . Is it true that for large enough~ $ g $ there is a homomorphism $ G \to C_5 $ ?

=== Context ===
This question was asked by Nesetril at numerous problem sessions (and also appears as [N]). By Brook's theorem any triangle-free cubic graph is 3-colorable. Does a stronger assumption on girth of the graph imply stronger coloring properties? This problem is motivated by complexity considerations [GHN] and also by exploration of density of the homomorphism order: We write $ G \prec H $ if there is a homomorphism $ G \to H $ but there is no homomorphism $ H \to G $ . It is known that whenever $ G \prec H $ holds and $ H $ ~is not bipartite, there is a graph~ $ K $ satisfying $ G \prec K \prec H $ . A negative solution to the Pentagon problem would have the following density consequence: for each cubic graph~ $ H $ for which~ $ C_5 \prec H $ holds, there exists a cubic graph~ $ K $ satisfying $ C_5 \prec K \prec H $ (see [N]). If we replaced $ C_5 $ in the statement of the problem by a longer odd cycle, we would get a stronger statement. It is known that no such strenghthening is true. This was proved by Kostochka, Nesetril, and Smolikova [KNS] for $ C_{11} $ (hence for all $ C_l $ with $ l \ge 11 $ ), by Wanless and Wormald [WW] for $ C_9 $ , and recently by Hatami [H] for $ C_7 $ . Each of these results uses probabilistic arguments (random regular graphs), no constructive proof is known. Haggkvist and Hell [HH] proved that for every integer~ $ g $ there is a graph~ $ U_g $ with odd girth at least~ $ g $ (that is, $ U_g $ does not contain odd cycle of length less than~ $ g $ ) such that every cubic graph of odd girth at least~ $ g $ maps homomorphically to~ $ U_g $ . Here, the graph~ $ U_g $ may have large degrees. This leads to a weaker version of the Pentagon problem: Question Is it true that for every $ k $ there exists a cubic graph $ H_k $ of girth~ $ k $ and an integer~ $ g $ such that every cubic graph of girth at least~ $ g $ maps homomorphically to~ $ H_k $ ? A particular question in this direction: does a high-girth cubic graph map to the Petersen graph? As an approach to this, we mention a result of DeVos and Samal [DS]: a cubic graph of girth at least~ $ 17 $ admits a homomorphism to the Clebsch graph. In context of the Pentagon problem, the following reformulation is particularly appealing: If $ G $ ~is a cubic graph of girth at least~ $ 17 $ , then there is a cut-continuous mapping from~ $ G $ to~ $ C_5 $ ; that is, there is a mapping $ f: E(G) \to E(C_5) $ such that for any cut $ X \subseteq E(C_5) $ the preimage $ f^{-1}(X) $ is a cut. (Here by cut we mean the edge-set of a spanning bipartite subgraph. A more thorough exposition of cut-continuous mappings can be found in~[DNR].)

=== Literature review (status `open`, as of 2026-05-08) ===
Nešetřil's Pentagon Problem — whether every 3-regular graph of sufficiently high girth admits a homomorphism to $C_5$ — remains open. The strongest known partial result, that cubic graphs of girth at least 17 admit a homomorphism to the Clebsch graph (DeVos–Šámal), was already recorded in the OPG problem statement. The analogous question for longer odd cycles $C_\ell$ with $\ell \geq 7$ has been answered negatively, but the $C_5$ case has not been resolved.
- Hossein Hajiabolhassan (2007), On Colorings of Graph Powers [arXiv:0708.0704] (partial): Considers Nešetřil's Pentagon problem and introduces several closely related problems with an analysis of their inter-relations, without resolving the original conjecture.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): I prove a bounded-odd-cycle-transversal case and give an explicit girth-seven obstruction, but do not establish a uniform girth threshold. Caveats: No claim of novelty or optimal constants; the unrestricted conjecture remains unresolved here.
