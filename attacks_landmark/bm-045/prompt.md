Attack the following open graph-theory problem.

Catalog id: bm-045
Title: Erdős–Lovász Tihany conjecture
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: L. Lovász (1968)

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
Let $G$ be a $k$-chromatic graph containing no $k$-clique, and let $k + 1 = k_1 + k_2$ with $k_1, k_2 \ge 2$. Then $G$ has vertex-disjoint subgraphs $G_1$ and $G_2$ such that $G_i$ is $k_i$-chromatic, $i = 1, 2$.

=== Context ===
A graph is $k$-chromatic if its chromatic number is $k$, and a $k$-clique is a set of $k$ pairwise adjacent vertices; the subgraphs $G_1$ and $G_2$ are required to be vertex-disjoint. The hypothesis excludes $K_k$, which has fewer than $k_1 + k_2 = k+1$ vertices and so cannot contain two such disjoint subgraphs; splitting a $k$-clique would only give $k_1 + k_2 = k$. The book proves the case where $G$ has no stable set of three vertices and $k \ge 3$ (Lovász and Seymour).

=== Literature review (status `partial`, as of 2026-09-10) ===
The Erdős–Lovász Tihany conjecture (Lovász 1968) remains open in full generality as of 2026. Substantial partial progress has been made: Stiebitz (1987, pre-2008) proved the case k₁=2 for all k₂; subsequent work has confirmed the conjecture for claw-free graphs (Chudnovsky–Fradkin–Plumettaz 2013), for graphs with forbidden holes (Song 2018), for line graphs of multigraphs and for graphs with independence number two (Wang–Yu 2020), and most recently for all even-hole-free graphs (Song 2026). The general statement for arbitrary k-chromatic triangle-free-in-clique graphs is still open.
- Chudnovsky, Maria; Fradkin, Alexandra; Plumettaz, Matthieu (2013), On the Erdős-Lovász Tihany Conjecture for Claw-Free Graphs [arXiv:1309.1020] (partial): Proves the Erdős–Lovász Tihany conjecture for the class of claw-free graphs.
- Song, Zi-Xia (2018), Erdős-Lovász Tihany Conjecture for graphs with forbidden holes [arXiv:1805.11437] (partial): Proves the conjecture for k-chromatic graphs whose forbidden induced subgraphs include specified odd or even holes.
- Wang, Yue; Yu, Gexin (2020), Enhancing the Erdős-Lovász Tihany Conjecture for line graphs of multigraphs [arXiv:2008.08015] (partial): Proves and strengthens the conjecture for line graphs of multigraphs.
- Wang, Yue; Yu, Gexin (2020), Enhancing the Erdős-Lovász Tihany Conjecture for graphs with independence number two [arXiv:2008.08017] (partial): Proves and strengthens the conjecture for graphs with independence number at most two.
- Song, Zi-Xia (2021), Some remarks on even-hole-free graphs [arXiv:2106.01136] (partial): Contains results on the conjecture for even-hole-free graphs (precursor to Song 2026).
- Longbrake, Sean; Tariq, Juvaria (2024), Some Cases of the Erdős-Lovász Tihany Conjecture for Claw-free Graphs [arXiv:2406.15164] (partial): Establishes additional cases of the conjecture for claw-free graphs beyond those in Chudnovsky–Fradkin–Plumettaz (2013).
- Song, Zi-Xia (2026), The Erdős-Lovász Tihany Conjecture holds for all even-hole-free graphs [arXiv:2607.20376] (partial): Proves the full conjecture for the class of all even-hole-free graphs (graphs containing no induced cycle of even length ≥ 4).
