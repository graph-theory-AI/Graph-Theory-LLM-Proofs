Attack the following open graph-theory problem.

Catalog id: double_critical_graph_conjecture
Title: Double-critical graph conjecture
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/double_critical_graph_conjecture); importance: Medium
Attributed to: Erdos, Paul, Lovasz, Laszlo (2009)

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
A connected simple graph $ G $ is called double-critical, if removing any pair of adjacent vertexes lowers the chromatic number by two. Conjecture $ K_n $ is the only $ n $ -chromatic double-critical graph

=== Context ===
This conjecture is a special case of a more general problem by Erdos and Lovasz proposed in 1966. It has been independently proven for the case where $ \chi(G) = 5 $ by Mozhan [3] and Stiebitz [4].

=== Literature review (status `partial`, as of 2026-05-08) ===
The conjecture that $K_n$ is the only $n$-chromatic double-critical graph remains open for $n \geq 6$ in general. Substantial partial progress has been made since the OPG posting: the conjecture is now verified for claw-free graphs with chromatic number $t \leq 8$, and every double-critical $t$-chromatic graph is known to contain a $K_t$ minor for all $t \leq 9$.
- Ken-ichi Kawarabayashi, Anders Sune Pedersen, Bjarne Toft (2010), Double-Critical Graphs and Complete Minors [arXiv:0810.3133] (partial): Proves that for $k=6$ and $k=7$, any non-complete double-critical $k$-chromatic graph is 6-connected and contains $K_k$ as a minor.
- Anders Sune Pedersen (2010), Complete and almost complete minors in double-critical 8-chromatic graphs [arXiv:1007.5400] (partial): Proves every double-critical 8-chromatic graph contains a $K_8^-$ minor, and a full $K_8$ minor when the minimum degree is not 10 or 11.
- Hao Huang, Alexander Yu (2016), A note on the double-critical graph conjecture [arXiv:1604.05262] (partial): Proves the conjecture for claw-free double-critical graphs of chromatic number 6.
- Martin Rolek, Zi-Xia Song (2016), Clique Minors in Double-critical Graphs [arXiv:1603.06964] (partial): Proves every double-critical $t$-chromatic graph contains a $K_t$ minor for all $t \leq 9$.
- Martin Rolek, Zi-Xia Song (2016), Double-critical graph conjecture for claw-free graphs [arXiv:1610.00636] (partial): Proves the Erdős–Lovász conjecture for claw-free double-critical graphs of chromatic number $t \leq 8$.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): The conjecture holds if deleting the endpoints of some edge leaves independence number at most two; consequently, any noncomplete counterexample has at least χ(G)+6 vertices. Caveats: The general conjecture remains unresolved; novelty is not claimed for these restricted results.
- gpt-6-astra (2026-09-16): verdict partial (high): Every noncomplete double-critical t-chromatic graph has at least t+7 vertices, one more than the bound in the supplied attempt. Caveats: The general conjecture is not resolved, and novelty of this partial result has not been checked.
