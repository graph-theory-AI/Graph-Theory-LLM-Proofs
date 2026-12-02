Attack the following open graph-theory problem.

Catalog id: arc_disjoint_out_branching_and_in_branching
Title: Arc-disjoint out-branching and in-branching
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/arc_disjoint_out_branching_and_in_branching); importance: Medium
Attributed to: Thomassen, Carsten (2013)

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
Conjecture There exists an integer $ k $ such that every $ k $ -arc-strong digraph $ D $ with specified vertices $ u $ and $ v $ contains an out-branching rooted at $ u $ and an in-branching rooted at $ v $ which are arc-disjoint.

=== Context ===
Thomassen [T] showed that, given a digraph $ D $ and two vertices $ u $ and $ v $ , deciding whether there are an out-branching rooted at $ u $ and an in-branching rooted at $ v $ which are arc-disjoint is NP-complete. In contrast, one can decide in polynomial time whether there are $ k $ arc-disjoint out-branchings with specified roots $ s_1, \dots , s_k $ (some of which may be identical). This is a consequence of Edmonds’ well known branching theorem [E] states that a digraph $ D $ has $ k $ arc-disjoint out-branchings rooted at some fixed vertex $ s $ if and only if there are $ k $ arc-disjoint paths from $ s $ to every other vertex of $ D $ . Bang-Jensen [B] proved this conjecture for tournaments. A similar question can be asked about arc-disjoint strongly connected spanning subdigraphs . Several related problems are mentioned in the survey of Bang-Jensen and Kriesell [BK].

=== Literature review (status `partial`, as of 2026-05-08) ===
The general Thomassen conjecture — that some universal $k$ suffices for all digraphs — remains open. Since 2013, the conjecture has been verified for digraphs of independence number at most 2 (where $k=2$ suffices), for semicomplete digraphs (complete classification of which pairs of roots admit a good pair), and for semicomplete compositions; separately, extremal work showed the smallest 2-arc-strong digraph without a good pair has at least 10 vertices.
- Joergen Bang-Jensen, Stephane Bessy, Frederic Havet, Anders Yeo (2022), Arc-disjoint in- and out-branchings in digraphs of independence number at most 2 [arXiv:2003.02107] (partial): Every digraph with independence number at most 2 and arc-connectivity at least 2 has an arc-disjoint out-branching and in-branching (i.e., $k=2$ suffices for this class), settling Thomassen's conjecture for digraphs of independence number 2.
- Ran Gu, Gregory Gutin, Shasha Li, Yongtang Shi, Zhenyu Taoqiu (2022), The smallest number of vertices in a 2-arc-strong digraph which has no good pair [arXiv:2012.03742] (partial): Every 2-arc-strong digraph on at most 9 vertices has a good pair (arc-disjoint out- and in-branching), so any 2-arc-strong counterexample to the conjecture with $k=2$ requires at least 10 vertices.
- Joergen Bang-Jensen, Yun Wang (2024), Arc-disjoint out-branchings and in-branchings in semicomplete digraphs [arXiv:2302.06177] (partial): Provides a complete polynomial-time decidable characterisation of which semicomplete digraphs contain a good $(u,v)$-pair for prescribed roots, generalising the 1991 tournament result of Bang-Jensen and confirming a conjecture of Bang-Jensen for semicomplete digraphs.
- Joergen Bang-Jensen, Yun Wang (2024), Arc-disjoint out- and in-branchings in compositions of digraphs [arXiv:2302.08283] (partial): Completely solves (in polynomial time) the good-pair problem for semicomplete compositions, extending the semicomplete-digraph classification to a broader class.
- Joergen Bang-Jensen, Yun Wang (2025), Strong arc decompositions of split digraphs [arXiv:2309.06904] (partial): Proves that every 3-arc-strong split digraph has a strong arc decomposition (partition of arcs into two strong spanning subdigraphs), which implies good pairs exist in this class; also shows 2-arc-strong is insufficient in general for split digraphs.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): For complete independent blow-ups with every part of size at least two, k=3 suffices and is sharp for prescribed roots. Caveats: This is a structural special case, not a resolution for arbitrary digraphs; novelty is not claimed.
- gpt-6-astra (2026-09-16): verdict partial (high): I prove a sharp k=3 special case for line digraphs of Eulerian digraphs, via a stronger constructive strong-decomposition theorem. Caveats: The unrestricted conjecture remains unresolved here; novelty of the special-case construction has not been checked.
