Attack the following open graph-theory problem.

Catalog id: 3_flow_conjecture
Title: 3-flow conjecture
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/3_flow_conjecture); importance: High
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
Conjecture Every 4- edge-connected graph has a nowhere-zero 3-flow.

=== Context ===
Grotzsch proved that every triangle free (and loopless) planar graph is 3- colorable . By flow/coloring duality , this is equivalent to the statement that every 4-edge-connected planar graph has a nowhere-zero 3-flow. The 3-flow conjecture asserts that this is still true without the assumption of planarity. Jaeger proved that 4-edge-connected graphs have nowhere-zero 4-flows, but very little is known about nowhere-zero 3-flows. In particular, the following weak version of the 3-flow conjecture is still wide open. Conjecture (The weak 3-flow conjecture (Jaeger)) There exists a fixed integer $ k $ so that every $ k $ -edge-connected graph has a nowhere-zero 3-flow. Lai and Zhang [LZ] have proved that if $ G $ has $ n $ vertices and edge-connectivity at least $ 4 \log_2(n) $ then $ G $ has a nowhere-zero 3-flow. A similar result (edge connectivity at least $ 4 \log(n) + 2 $ ) also follows from a theorem of Alon, Linial, and Meshulam [ALM] on additive bases of vector spaces.

=== Literature review (status `partial`, as of 2026-05-07) ===
Tutte's 3-flow conjecture (every 4-edge-connected graph has a nowhere-zero 3-flow) remains open. Thomassen (2012) resolved the long-standing weak 3-flow conjecture of Jaeger by proving every 8-edge-connected graph admits a nowhere-zero 3-flow; Lovász, Thomassen, Wu, and Zhang (2013) subsequently sharpened this to every 6-edge-connected graph being $\mathbb{Z}_3$-connected. The gap from 4-edge-connected to 6-edge-connected remains unresolved, though the conjecture has also been confirmed for several restricted graph classes including toroidal graphs (Li et al., 2022) and projective planar graphs.
- Carsten Thomassen (2012), The weak 3-flow conjecture and the weak circular flow conjecture [10.1016/j.jctb.2011.09.003] (partial): Proves Jaeger's weak 3-flow conjecture by showing every 8-edge-connected graph is $\mathbb{Z}_3$-connected and hence admits a nowhere-zero 3-flow.
- László Miklós Lovász, Carsten Thomassen, Yezhou Wu, Cun-Quan Zhang (2013), Nowhere-zero 3-flows and modulo k-orientations [10.1016/j.jctb.2013.06.003] (partial): Improves Thomassen's bound: every 6-edge-connected graph is $\mathbb{Z}_3$-connected and thus admits a nowhere-zero 3-flow, as the special case $k=3$ of a result on modulo $k$-orientations.
- Fuyuan Chen, Bo Ning (2014), A note on nowhere-zero 3-flow and Z_3-connectivity [arXiv:1406.1554] (partial): Proves Tutte's 3-flow conjecture holds for every 4-edge-connected graph with at most seven 5-edge-cuts, contributing partial results toward the conjecture.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): Every 4-edge-connected graph with at most ten odd-degree vertices has a nowhere-zero 3-flow, but the unrestricted conjecture is not resolved. Caveats: Uses the classical splitting-off theorem; no novelty or improvement over previously known special cases is claimed.
