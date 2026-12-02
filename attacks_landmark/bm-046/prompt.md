Attack the following open graph-theory problem.

Catalog id: bm-046
Title: El-Zahar–Erdős conjecture
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: M. El-Zahar and P. Erdős (1985)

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
Does there exist a function $f$ such that every graph of chromatic number at least $f(r,k)$ contains either an $r$-clique or an induced subgraph which is the disjoint union of two $k$-chromatic graphs?

=== Context ===
An $r$-clique is a set of $r$ pairwise adjacent vertices and a graph is $k$-chromatic if its chromatic number is $k$. The second alternative asks for two vertex-disjoint subgraphs $G_1$, $G_2$ of chromatic number $k$ with no edge of $G$ between them, such that $G[V(G_1) \cup V(G_2)]$ is exactly their disjoint union. The question is whether large chromatic number forces, in the absence of a large clique, two 'independent' highly chromatic induced pieces.

=== Literature review (status `partial`, as of 2026-09-10) ===
The El-Zahar–Erdős conjecture (1985/1986) asks whether every graph with chromatic number at least f(r,k) must contain either an r-clique or an induced subgraph that is the disjoint union of two k-chromatic graphs (equivalently, two anticomplete subgraphs each with chromatic number at least k). The full conjecture remains open. Nguyen, Scott, and Seymour (2023) proved a weaker variant: for all t, c ≥ 1 there exists d such that if χ(G) ≥ d and ω(G) < t, then G has anticomplete subgraphs A, B where one has minimum degree at least c and the other has chromatic number at least c—but not both chromatic number at least c as the conjecture requires. The problem was still listed as open at the Barbados 2025 Graph Theory Workshop.
- Tung Nguyen, Alex Scott, Paul Seymour (2023), On a problem of El-Zahar and Erdős [arXiv:2303.13449] (partial): Proves that if χ(G) ≥ d and ω(G) < t, then G contains anticomplete subgraphs A, B where A has minimum degree at least c and B has chromatic number at least c; this is strictly weaker than the conjecture which requires both A and B to have chromatic number at least c.
