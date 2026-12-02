Attack the following open graph-theory problem.

Catalog id: chords_of_longest_cycles
Title: Chords of longest cycles
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/chords_of_longest_cycles); importance: High
Attributed to: Thomassen, Carsten (2007)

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
Conjecture If $ G $ is a 3-connected graph, every longest cycle in $ G $ has a chord.

=== Context ===
A chord of a cycle $ C $ is an edge $ e $ so that $ e \not\in E(C) $ , but both ends of $ e $ are in $ V(C) $ . Longest cycles are of great interest in basic graph theory, and this appealing conjecture suggests a very simple property they should share - at least in 3-connected graphs. In dense graphs, this conjecture is easy to verify - for instance, if $ G $ is Hamiltonian, it is trivially true. More interestingly, Thomassen [T] proved that his conjecture is true for cubic graphs using a clever sufficient condition for Hamiltonicity (based on Thomason's lollipop method) combined with a pretty theorem of Fleischner and Steibitz (cycle plus triangles graphs are 3-colorable). Other work on this conjecture has focused on graphs embedded in surfaces. Zhang [Z] has proved the conjecture for planar graphs of minimum degree four, Li and Zhang have proved the conjecture for graphs in the projective plane of minimum degree four [LZ1] and for 4-connected graphs in the klein bottle or torus [LZ2]. Finally, Kawarabayashi, Niu, and Zhang [KNZ] have shown the conjecture for 4-connected graphs on a fixed surface with sufficiently high face-width.

=== Literature review (status `partial`, as of 2026-05-08) ===
Thomassen's 1976 conjecture that every longest cycle in a 3-connected graph has a chord remains open in full generality. Post-2007 partial results include: Harvey's 2017 proof for graphs with sufficiently high minimum degree (without requiring 3-connectivity); Wu and Zhang's 2025 proof of both Thomassen's and Harvey's conjectures for graphs whose circumference is at least $n - O(\sqrt{n})$; and additional work on chords passing through specified small vertex/edge sets. Significant results by Birmelé (2008, for $K_{3,3}$-minor-free 3-connected graphs) and Thomassen himself (2018, for 2-connected cubic graphs and the existence of at least one chorded longest cycle when $\delta\ge 4$) were found via search but could not be directly verified through web fetches due to paywalls.
- Daniel J. Harvey (2017), A Cycle of Maximum Order in a Graph of High Minimum Degree has a Chord [https://www.combinatorics.org/ojs/index.php/eljc/article/view/v24i4p33] (partial): Proves that every longest cycle in a graph with sufficiently high minimum degree contains a chord (no 3-connectivity hypothesis needed), and introduces the stronger Harvey conjecture for 2-connected graphs with $\delta(G)\ge 3$.
- Yanan Hu, Chengli Li, Feng Liu (2024), Longest cycles and longest chordless cycles in 2-connected graphs [arXiv:2410.19005] (partial): Proves Harvey's conjecture (which implies Thomassen's) for $\ell$-holed graphs and graphs with small induced circumference, thereby establishing Thomassen's conjecture for these classes.
- Haidong Wu, Shunzhe Zhang (2025), Chords of longest cycles passing through a specified small set [arXiv:2502.10657] (partial): Proves that in 3-connected planar graphs with $\delta\ge 4$, every longest cycle containing a specified set of three vertices or an edge plus a vertex has a chord; analogous results for 2-connected cubic graphs.
- Haidong Wu, Shunzhe Zhang (2025), Chords of longest cycles in graphs with large circumferences [arXiv:2511.03422] (partial): Proves both Thomassen's and Harvey's conjectures for graphs whose circumference is at least $n - \frac{1+\sqrt{4n-3}}{2}$ (i.e., close to $n$), without needing the connectivity assumption.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): A switching argument gives |C| <= floor((3k^2-2k)/4) and k >= 5 for any counterexample, where k counts the components outside C. Caveats: The full conjecture is not resolved; the novelty of this self-contained bound has not been checked.
