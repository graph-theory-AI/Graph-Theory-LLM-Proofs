Attack the following open graph-theory problem.

Catalog id: bm-016
Title: Linear arboricity conjecture
Source: Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems; importance: Bondy–Murty Appendix A
Attributed to: J. Akiyama, G. Exoo and F. Harary (1981); A.J.W. Hilton (1982) (1981)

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
Every simple $k$-regular graph has linear arboricity $\lceil (k+1)/2 \rceil$.

=== Context ===
A linear forest is a graph each of whose components is a path, and the linear arboricity $\mathrm{la}(G)$ is the least number of linear forests into which the edge set of $G$ can be decomposed. For a $k$-regular graph the lower bound $\mathrm{la}(G) \ge \lceil (k+1)/2 \rceil$ follows by counting edges (a linear forest has at most $n-1$ edges), so the conjecture asks for the matching upper bound. Equivalently, every simple graph of maximum degree $\Delta$ satisfies $\mathrm{la}(G) \le \lceil (\Delta+1)/2 \rceil$. Using the Local Lemma, the book proves Alon's result that $\mathrm{la}(G) = r+1$ for every simple $2r$-regular graph of girth at least $2e(4r-2)$.

=== Literature review (status `partial`, as of 2026-09-10) ===
The linear arboricity conjecture (la(G) = ⌈(k+1)/2⌉ for every k-regular graph G) remains open in full generality. The conjecture is confirmed for k ≤ 3 (cubic graphs, classical). Best known general upper bound as of 2025 is la(G) ≤ Δ/2 + O(log n) (Christoph et al., 2025), an exponential improvement over the O(Δ^{2/3}) error of Ferber–Fox–Jain (2018). The conjecture is also verified for 2k-regular graphs with girth ≥ 2k (Mishra, 2025).
- Ferber, A., Fox, J., Jain, V. (2018), Towards the linear arboricity conjecture [arXiv:1809.04716] (partial): Proves la(G) ≤ Δ/2 + O(Δ^{2/3−α}) for some α > 0 and gives probabilistic poly-time algorithms; improves the 1992 Alon–Spencer bound but does not settle the conjecture.
- Christoph, M., Draganıć, N., Girão, A., Hurley, E., Michel, L., Müyesser, A. (2025), New bounds for linear arboricity and related problems [arXiv:2507.20500] (partial): Proves every graph of maximum degree Δ decomposes into at most Δ/2 + O(log n) linear forests, an exponential improvement over prior error terms when Δ = Ω(n^ε); full conjecture (Δ/2 + O(1)) remains open.
- Tapas Kumar Mishra (2025), The Linear Arboricity Conjecture for Graphs with Large Girth [arXiv:2512.11240] (partial): Proves the linear arboricity conjecture for 2k-regular graphs with girth g(G) ≥ 2k using a network-flow construction; also gives weaker bounds for smaller girth (la ≤ k+2 if g ≥ k, etc.).
