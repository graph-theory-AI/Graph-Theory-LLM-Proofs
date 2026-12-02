Attack the following open graph-theory problem.

Catalog id: jones_conjecture
Title: Jones' conjecture
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/jones_conjecture); importance: Medium
Attributed to: Kloks, Ton, Lee, Chuan-Min, Liu, Jiping (2007)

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
For a graph $ G $ , let $ cp(G) $ denote the cardinality of a maximum cycle packing (collection of vertex disjoint cycles) and let $ cc(G) $ denote the cardinality of a minimum feedback vertex set (set of vertices $ X $ so that $ G-X $ is acyclic). Conjecture For every planar graph $ G $ , $ cc(G)\leq 2cp(G) $ .

=== Context ===
In [KLL], the authors mention that there exists a family of nonplanar graphs for which $ cc(G) = \Theta( cp(G) \log cp(G) ) $ , so no such result could hold for general graphs. They also point out that the conjecture is tight for wheels, and they prove it for the special case of outerplanar graphs.

=== Literature review (status `partial`, as of 2026-05-08) ===
Jones' conjecture — that $cc(G) \leq 2\,cp(G)$ for every planar graph $G$ — remains open for general planar graphs, but has seen substantial partial progress since 2007. The bound for all planar graphs was tightened from $5\,cp(G)$ to $3\,cp(G)$ by Chappell, Gimbel, and Hartman (2014), the conjecture was proved for subcubic planar graphs by Bonamy et al. (2021), and further confirmed for Halin graphs and 'based' planar graphs (those containing a face adjacent to every other face) by Bärnkopf and Győri (2024).
- Glenn G. Chappell, John Gimbel, Chris Hartman (2014), On cycle packings and feedback vertex sets [10.55016/ojs/cdm.v9i2.62105] (partial): Proves $cc(G) \leq 3\,cp(G)$ for every planar graph (improving the previously known factor-5 bound from Kloks–Lee–Liu), and extends the factor-3 bound to all graphs embedded in surfaces of non-negative Euler characteristic.
- Marthe Bonamy, François Dross, Tomáš Masařík, Andrea Munaro, Wojciech Nadara, Marcin Pilipczuk, Michał Pilipczuk (2021), Jones' Conjecture in subcubic graphs [arXiv:1912.01570] (partial): Proves Jones' conjecture in full for subcubic planar graphs: if such a graph has no $k+1$ vertex-disjoint cycles, then $2k$ vertices suffice to destroy all cycles.
- Pál Bärnkopf, Ervin Győri (2024), Jones' conjecture for Halin graphs and a bit more [arXiv:2401.07376] (partial): Proves Jones' conjecture for Halin graphs and, more generally, for 'based planar graphs' — planar graphs that contain a face adjacent to every other face.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): A self-contained reduction argument proves cc(G) ≤ 2cp(G) for every graph of treewidth at most 3, without assuming planarity. Caveats: The general planar case is not resolved, and novelty of this special case has not been checked.
- gpt-6-astra (2026-09-16): verdict partial (high): A matching-based extension of the treewidth-three argument proves Jones’ inequality for an additional unbounded-treewidth class, including radial completions of plane triangulations. Caveats: The unrestricted planar case is not resolved; novelty of these special-case results has not been checked.
