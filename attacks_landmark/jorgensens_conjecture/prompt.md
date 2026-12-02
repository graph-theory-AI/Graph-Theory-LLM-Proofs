Attack the following open graph-theory problem.

Catalog id: jorgensens_conjecture
Title: Jorgensen's Conjecture
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/jorgensens_conjecture); importance: High
Attributed to: Jorgensen, Leif K. (2007)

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
Conjecture Every 6- connected graph without a $ K_6 $ minor is apex (planar plus one vertex).

=== Context ===
For $ n \le 5 $ , the class of graphs with no $ K_n $ minor is very well understood. Simple graphs without $ K_3 $ minors are forests. Graphs without $ K_4 $ minors are called series-parallel graphs , and have a simple construction. Finally, Wagner [W] obtained a construction for all graphs without $ K_5 $ minors. For $ n \ge 6 $ , an explicit characterization of those graphs without $ K_n $ minors appears hopeless. The graph minors project of Robertson and Seymour give a rough structure theorem for such classes, but much remains unknown. In particular, this conjecture and Thomas' conjecture highly connected graphs with no $ K_n $ -minor suggest interesting properties of highly connected graphs without $ K_n $ minors which appear quite difficult to resolve. Part of the interest in graphs without $ K_n $ minors stems from Hadwiger's conjecture (every loopless graph without a $ K_{n+1} $ minor is $ n $ -colorable). Indeed, Wagner's work on graphs with no $ K_5 $ minor was done while studying the $ n=4 $ case of Hadwiger. More recently, Robertson, Seymour, and Thomas [RST] proved Hadwiger's conjecture for $ n=5 $ , and in doing so came somewhat close to proving Jorgensoen's conjecture. The thrust of their argument is to prove that any minimal counterexample to Hadwiger for $ n=5 $ is apex. However, in doing so, they exploit both connectivity and coloring properties of a minimal counterexample. It would appear to be difficult to modify their argument to prove Jorgensen's conjecture. DeVos, Hegde, Kawarabayashi, Norine, Thomas, and Wollan proved this conjecture true for all sufficiently large graphs [KNTWa,KNTWb].

=== Literature review (status `partial`, as of 2026-05-08) ===
Jørgensen's conjecture has been proved for all *sufficiently large* 6-connected graphs by Kawarabayashi, Norine, Thomas, and Wollan (2019), with a companion paper handling the bounded tree-width case, but the full conjecture for all 6-connected graphs (including small ones) remains open. A 2020 paper by Odeneal and Pavelescu verified the conjecture for the specific case of graphs of order 12.
- Ken-ichi Kawarabayashi, Serguei Norine, Robin Thomas, Paul Wollan (2019), K6 minors in 6-connected graphs of bounded tree-width [arXiv:1203.2171] (partial): Proves Jørgensen's conjecture for all sufficiently large 6-connected graphs of bounded tree-width, a key step toward the full result.
- Ken-ichi Kawarabayashi, Serguei Norine, Robin Thomas, Paul Wollan (2019), K6 minors in large 6-connected graphs [arXiv:1203.2192] (partial): Proves Jørgensen's conjecture for all sufficiently large 6-connected graphs, establishing that every such graph with no K6 minor is apex.
- Ryan Odeneal, Andrei Pavelescu (2020), Simple graphs of order 12 and minimum degree 6 contain K6 minors [10.2140/involve.2020.13.829] (partial): Proves that every simple graph of order 12 with minimum degree 6 contains a K6 minor, verifying Jørgensen's conjecture for graphs of order 12.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): I prove a neighborhood criterion that settles the conjecture whenever a vertex has at most one nonneighbor. Caveats: The general conjecture is not resolved; novelty of the special case and criterion is not claimed.
