Attack the following open graph-theory problem.

Catalog id: long_directed_cycles_in_digraph_with_minimum_in_and_out_degree
Title: Long directed cycles in diregular digraphs
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/long_directed_cycles_in_digraph_with_minimum_in_and_out_degree); importance: High
Attributed to: Jackson, Bill (2013)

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
Conjecture Every strong oriented graph in which each vertex has indegree and outdegree at least $ d $ contains a directed cycle of length at least $ 2d+1 $ .

=== Context ===
The disjoint union of two regular tournaments on $ 2d+1 $ vertices shows that this would be best possible. If the oriented graph has order at most $ 4d+1 $ , Jackson conjecture the existence of a longer cycle, namely a Hamilton cycle

=== Literature review (status `open`, as of 2026-05-08) ===
Jackson's 1981 conjecture that every strong oriented graph with minimum indegree and outdegree at least $d$ contains a directed cycle of length at least $2d+1$ remains open. The 1981 paper established directed paths of length at least $2d$, but the cycle version for strongly connected graphs is unresolved. Related progress has been made on a distinct Jackson conjecture: Lo, Patel, and Yıldız (2023) proved for sufficiently large $n$ that every $d$-regular oriented graph on $n \leq 4d+1$ vertices contains a Hamilton cycle, but this does not settle the general minimum-semidegree conjecture.
- Allan Lo, Viresh Patel, Mehmet Akif Yıldız (2025), Cycle Partitions in Dense Regular Digraphs and Oriented Graphs [arXiv:2309.11677] (partial): Proves for sufficiently large $n$ that every $d$-regular oriented graph on $n \leq 4d+1$ vertices has a Hamilton cycle (a related but distinct Jackson conjecture from 1981), and that $d$-regular oriented graphs on $n$ vertices can be covered by at most $n/(2d+1)$ vertex-disjoint cycles; does not address the OPG conjecture for general strong oriented graphs with minimum semidegree $d$.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): The conjecture holds whenever one vertex meets every odd directed cycle, with the stronger bound 2d+2 for d>=2. Caveats: The unrestricted conjecture is not resolved; no novelty claim is made for this elementary special case.
