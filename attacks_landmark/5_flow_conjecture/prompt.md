Attack the following open graph-theory problem.

Catalog id: 5_flow_conjecture
Title: 5-flow conjecture
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/5_flow_conjecture); importance: Outstanding
Attributed to: Tutte, William T. (2007)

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
Conjecture Every bridgeless graph has a nowhere-zero 5-flow.

=== Context ===
For planar graphs , this theorem follows from flow/coloring duality , and the Five color theorem (every loopless planar graph is 5-colorable). In light of this, we may view this conjecture as a widesweeping generalization of the 5-color-theorem. The Petersen graph does not have a nowhere-zero 4-flow, which shows that this conjecture (if true) is best possible. It is far from obvious that there should exist a fixed number $ k $ so that every bridgeless graph has a nowhere-zero $ k $ -flow. Indeed, this weaker conjecture was also made by Tutte, but was resolved by Kilpatrick [K] and independently Jaeger [J], who both proved that bridgeless graphs have nowhere-zero 8-flows. Seymour [S] improved upon this result by showing that bridgeless graphs have nowhere-zero 6-flows.

=== Literature review (status `partial`, as of 2026-05-08) ===
Tutte's 5-flow conjecture remains open; Seymour's 1981 result (every bridgeless graph has a nowhere-zero 6-flow) is still the best universal bound. Since the OPG posting, partial progress has been made extending the conjecture to special classes of cubic graphs: cyclically 6-edge-connected cubic graphs satisfying certain conditions on 1-factor intersections (Steffen 2015), and cyclically 6-edge-connected cubic graphs with oddness at most 4 (Mazzuoccolo–Steffen 2017).
- Eckhard Steffen (2015), Intersecting 1-factors and nowhere-zero 5-flows [arXiv:1306.5645] (partial): Proves that a cyclically $n$-edge-connected cubic graph has a nowhere-zero 5-flow if either ($n\ge 6$ and $\mu_2(G)\le 2$) or $n\ge 5\mu_2(G)-3$, where $\mu_2(G)$ is the minimum size of the intersection of two 1-factors.
- Giuseppe Mazzuoccolo, Eckhard Steffen (2017), Nowhere-zero 5-flows on cubic graphs with oddness 4 [arXiv:1412.5398] (partial): Proves that every cyclically 6-edge-connected cubic graph with oddness at most 4 has a nowhere-zero 5-flow, extending the conjecture's verification to a broader class of potential snarks.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): A two-matching construction gives a rigorous oddness/connectivity bound and an exact polynomial-time search within this construction when a prescribed 2-factor has four odd cycles. Caveats: The conjecture remains unresolved here; no novelty is claimed, and the polynomial-time search covers only a restricted family of flows.
