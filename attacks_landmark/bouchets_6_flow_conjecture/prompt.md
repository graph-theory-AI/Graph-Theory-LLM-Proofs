Attack the following open graph-theory problem.

Catalog id: bouchets_6_flow_conjecture
Title: Bouchet's 6-flow conjecture
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/bouchets_6_flow_conjecture); importance: High
Attributed to: Bouchet, Andre (2007)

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
Conjecture Every bidirected graph with a nowhere-zero $ k $ -flow for some $ k $ , has a nowhere-zero $ 6 $ -flow.

=== Context ===
Definition: A bidirected graph is a graph in which every edge has two arrowheads, one next to each endpoint. If the edge $ e $ has ends $ u $ and $ v $ , then the arrowheads nearest $ u $ and $ v $ may point either toward $ u $ or toward $ v $ (giving four possibilities in all). If $ G $ is a bidirected graph, a $ k $ -flow of G is a map $ \phi:E(G)\to \{-(k-1),...,-1,0,1,...,k-1\} $ with the property that at every vertex, the sum of $ \phi $ on the edges whose ends at $ v $ are directed into $ v $ is equal to the sum of $ \phi $ on the edges whose ends at $ v $ are directed out of $ v $ . We say that $ \phi $ is nowhere-zero if $ \phi(e) \neq 0 $ for every $ e \in E(G) $ (see nowhere-zero flows ). Flows on bidirected graphs arise naturally as duals of local-tensions on a non-orientable surface. For more on this relationship, see [B]. Bouchet proved that the above conjecture is true with 6 replaced by 216, and exhibited a bidirected Petersen graph as above which shows that 6 is the best value possible. Zyka [Z] and independently Fouquet improved upon this result proving that the above conjecture is true with 6 replaced by 30. Khelladi [K] proved that for 4-connected graphs, the above conjecture is true with 6 replaced by 18. DeVos [D] proved that the above conjecture holds with 6 replaced by 12, and showed that every 4-edge-connected bidirected graph with a nowhere-zero integer flow also has a nowhere-zero 4-flow.

=== Literature review (status `partial`, as of 2026-05-08) ===
Bouchet's 6-flow conjecture for bidirected (signed) graphs remains open in full generality. Since posting, the best known general bound has been improved from 12 (DeVos, preprint known at posting time) to 11 for all flow-admissible signed graphs (DeVos et al., 2019), and further to 8 for all 3-edge-connected flow-admissible signed graphs (DeVos, Nurse, Šámal, 2025). The conjecture has been fully verified for cyclically 5-edge-connected cubic signed graphs (Nurse, 2026).
- Matt DeVos, Jiaao Li, You Lu, Rong Luo, Cun-Quan Zhang, Zhang Zhang (2019), Flows on flow-admissible signed graphs [arXiv:1908.10853] (partial): Every flow-admissible signed graph admits a nowhere-zero 11-flow, improving the best previously known general bound from 12 to 11.
- Matt DeVos, Kathryn Nurse, Robert Sámal (2023), Nowhere-zero 8-flows in cyclically 5-edge-connected, flow-admissible signed graphs [arXiv:2309.00704] (partial): Every cyclically 5-edge-connected, flow-admissible signed graph has a nowhere-zero 8-flow.
- Rong Luo, Edita Máčajová, Martin Škoviera, Cun-Quan Zhang (2024), An 8-flow theorem for signed graphs [arXiv:2402.12883] (partial): Every flow-admissible signed graph whose underlying unsigned graph admits a nowhere-zero 4-flow also admits a nowhere-zero 8-flow.
- Matt DeVos, Kathryn Nurse, Robert Šámal (2025), Nowhere-zero 8-flows in 3-edge-connected signed graphs [arXiv:2512.18923] (partial): Every flow-admissible 3-edge-connected signed graph has a nowhere-zero 8-flow, substantially improving the best known bound for this connectivity class.
- Kathryn Nurse (2026), Bouchet's conjecture for cyclically 5-edge-connected, cubic signed graphs [arXiv:2601.05692] (partial): Bouchet's 6-flow conjecture is established in full for cyclically 5-edge-connected cubic signed graphs.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): For flow-admissible bidirected graphs whose underlying graph is a simple cactus, I prove a sharp 5-flow bound, improving to a sharp 4-flow bound when bridgeless. Caveats: Only the cactus case is covered; no claim of novelty or resolution of the general conjecture is made.
