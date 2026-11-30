Attack the following open graph-theory problem.

Catalog id: high_connectivity_no_k_n
Title: Highly connected graphs with no K_n minor
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/high_connectivity_no_k_n); importance: High
Attributed to: Thomas, Robin (2007)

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
Problem Is it true for all $ n \ge 0 $ , that every sufficiently large $ n $ - connected graph without a $ K_n $ minor has a set of $ n-5 $ vertices whose deletion results in a planar graph ?

=== Context ===
A famous conjecture of Jorgensen asserts that every 6-connected graph without a $ K_6 $ -minor is apex (planar plus one vertex). If true, Jorgensen's conjecture does not generalize (naively) to higher connectivities, since for sufficiently large $ n $ , there do exist $ n $ -connected graphs which are not close to planar in the sense we are considering (many more than $ n-5 $ vertices must be deleted to leave a planar graph). This conjecture of Thomas asserts that all such graphs are small in size. For $ n \le 6 $ this conjecture is true. For $ n \le 4 $ this conjecture is trivial, since any graph without a $ K_4 $ -minor is planar. The $ n=5 $ case follows from a theorem of Wagner which gives a construction for all graphs without $ K_5 $ -minors (and from which it follows that every 4-connected graph with no $ K_5 $ minor is planar). The $ n=6 $ case was recently resolved by DeVos, Hegde, Kawarabayashi, Norine, Thomas, and Wollan. The difficulties associated with finding $ K_n $ minors in graphs make this conjecture appear daunting, but if true, it would yield powerful insight into the structure of graphs.

=== Literature review (status `partial`, as of 2026-05-08) ===
Thomas's question (whether every sufficiently large $n$-connected graph without a $K_n$ minor has $n-5$ vertices whose deletion leaves a planar graph) remains open for $n \ge 7$. The crucial $n=6$ case — Jorgensen's conjecture, that every 6-connected graph with no $K_6$ minor is apex — was verified for *sufficiently large* graphs by Kawarabayashi, Norine, Thomas, and Wollan (2012). It was also proved for graphs of order 12 (Albar–Gonçalves, 2020) and for graphs of girth at least 6, but the full Jorgensen conjecture for all 6-connected graphs is still unresolved.
- Ken-ichi Kawarabayashi, Serguei Norine, Robin Thomas, Paul Wollan (2012), K_6 minors in large 6-connected graphs [arXiv:1203.2192] (partial): Proves Jorgensen's conjecture (=$n=6$ case of Thomas's question) for all sufficiently large 6-connected graphs.
- Ken-ichi Kawarabayashi, Serguei Norine, Robin Thomas, Paul Wollan (2012), K_6 minors in 6-connected graphs of bounded tree-width [arXiv:1203.2171] (partial): Companion paper: verifies the apex conclusion for sufficiently large 6-connected graphs of bounded tree-width.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): The cograph case has a sharp order bound of 2n-4, while random graphs force any general threshold to be at least n log n - 2n log log n - O(n). Caveats: No general upper threshold is proved for n >= 7; the cograph case is vacuous beyond its order bound, and novelty is not asserted.
