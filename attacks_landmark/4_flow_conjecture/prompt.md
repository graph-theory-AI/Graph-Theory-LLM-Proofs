Attack the following open graph-theory problem.

Catalog id: 4_flow_conjecture
Title: 4-flow conjecture
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/4_flow_conjecture); importance: High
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
Conjecture Every bridgeless graph with no Petersen minor has a nowhere-zero 4-flow.

=== Context ===
It is a consequence of a theorem of Tutte that a cubic graph has a nowhere-zero 4-flow if and only if it is 3- edge-colorable . Thus, the 4-flow conjecture implies that every bridgeless cubic graph with no Petersen minor is 3-edge-colorable (another conjecture of Tutte). Note that the Four Color Theorem is equivalent to the assertion that planar cubic graphs without bridges are 3-edge-colorable, so even this weaker conjecture is a strengthening of the Four Color Theorem. This weaker conjecture was recently proved by Robertson, Seymour, and Thomas [RST]. Their proof involves a reduction to the case of nearly planar graphs, and then an application of 4-color-theorem type techniques (computer assisted) to color these graphs. Most conjectures about flows can be easily reduced to the case of cubic graphs by splitting arguments. The idea is to take a vertex $ v $ incident with edges $ e_1,\ldots,e_k $ and "split" $ v $ , that is, replace $ v $ by two new vertices $ v_1 $ and $ v_2 $ , and for every edge $ e_i $ join it to either $ v_1 $ or $ v_2 $ (sometimes the edge $ v_1 v_2 $ is also added). For instance, this technique can be used to reduce the general 5-flow conjecture down to the special case of cubic graphs. Unfortunately, that technique does not apply here, since splitting a vertex may introduce a Petersen minor. Petersen's graph is not an apex graph (deleting any vertex still leaves a nonplanar graph). It follows that no apex graph can have a Petersen minor, so the above conjecture implies that every bridgeless apex graph has a nowhere-zero 4-flow. By splitting the vertices which lie in the plane this can be reduced to the special case where all vertices which lie in the plane have degree 3. This is then equivalent to the following old conjecture of Gr\"{o}tzsch. Conjecture (Gr\"{o}tzsch) If $ G $ is a 2-connected connected planar graph of maximum degree 3, then $ G $ is 3-edge-colorable unless it has exactly one vertex of degree 2.

=== Literature review (status `partial`, as of 2026-05-08) ===
Tutte's 4-flow conjecture remains open for general bridgeless graphs. For cubic graphs the equivalent snark conjecture was announced as proved by Robertson–Sanders–Seymour–Thomas in 1999, but the complete proof is still unpublished; two published steps (2016 and 2019) establish the doublecross and structural minor cases needed for the reduction. No breakthrough on the non-cubic general case has been reported.
- Katherine Edwards, Daniel P. Sanders, Paul Seymour, Robin Thomas (2016), Three-edge-colouring doublecross cubic graphs [arXiv:1411.4352] (partial): Proves every two-edge-connected doublecross cubic graph is 3-edge-colourable, completing the doublecross case in the reduction strategy for Tutte's snark conjecture (the cubic-graph case of the 4-flow conjecture); JCTB 119 (2016) 66–95.
- Neil Robertson, Paul Seymour, Robin Thomas (2019), Excluded minors in cubic graphs [arXiv:1403.2118] (partial): Establishes a structural characterisation of cubic graphs excluding Petersen minors, serving as a key building block in the announced but still-unpublished full proof of Tutte's snark conjecture; JCTB 138 (2019) 219–285.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): I prove the conjecture up to eleven vertices, using an eight-odd-vertex flow bound and a ten-odd-vertex special case. Caveats: Special cases only; no novelty is claimed, and the general conjecture is not resolved.
