Attack the following open graph-theory problem.

Catalog id: choice_number_of_k_chromatic_graphs_of_bounded_order
Title: Choice Number of k-Chromatic Graphs of Bounded Order
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/choice_number_of_k_chromatic_graphs_of_bounded_order); importance: Medium
Attributed to: Noel, Jonathan A. (2013)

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
Conjecture If $ G $ is a $ k $ -chromatic graph on at most $ mk $ vertices, then $ \text{ch}(G)\leq \text{ch}(K_{m*k}) $ .

=== Context ===
For integers $ m,k\geq1 $ , let $ K_{m*k} $ denote the complete $ k $ -partite graph in which every part has size $ m $ . In one of the original papers on choosability, Erdos, Rubin and Taylor [ERT] proved that $ \text{ch}(K_{2*k})=k $ . Later, Ohba [Ohba] conjectured the following generalization: if $ |V(G)|\leq 2\chi(G)+1 $ , then TeX Embedding failed! .} This was proved by Noel, Reed and Wu [NRW12]. Theorem (Noel, Reed and Wu 2012) If $ |V(G)|\leq 2\chi(G)+1 $ , then $ \text{ch}(G)=\chi(G) $ . The above theorem implies that the above conjecture holds for $ m=2 $ . That is, if $ G $ is a $ k $ -chromatic graph on at most $ 2k $ vertices (in fact, at most $ 2k+1 $ vertices), then $ \text{ch}(G)=k=\text{ch}(K_{2*k}) $ . Kierstead [Kie00] proved that $ \text{ch}(K_{3*k})=\left\lceil\frac{4k-1}{3}\right\rceil $ . This was generalized by Noel, West, Wu and Zhu [NWWZ13] to the following: Theorem (Noel, West, Wu and Zhu 2013) For every graph $ G $ , \[\text{ch}(G)\leq\max\left\{\chi(G),\left\lceil\frac{|V(G)|+\chi(G)-1}{3}\right\rceil\right\}.\] Therefore, if $ G $ is a $ k $ -chromatic graph on at most $ 3k $ vertices, then $ \text{ch}(G)\leq \left\lceil\frac{4k-1}{3}\right\rceil=\text{ch}(K_{3*k}) $ . This shows that the conjecture is true for $ m=3 $ . Recently, Kierstead, Salmon and Wang [KSW14] proved the following: Theorem (Kierstead, Salmon and Wang 2014) $ \text{ch}(K_{4*k})=\left\lceil\frac{3k-1}{2}\right\rceil $ . However, it is not known whether the upper bound of $ \left\lceil\frac{3k-1}{2}\right\rceil $ holds for all $ k $ -chromatic graphs on at most $ 4k $ vertices. If true, it would verify the conjecture for $ m=4 $ . The following is a refinement of the conjecture. Conjecture (Noel 2013) For $ n\geq k\geq 1 $ there is a graph $ G_{n,k} $ such that \item $ G_{n,k} $ is a complete $ k $ -partite graph on $ n $ vertices, \item the stability number of $ G_{n,k} $ is $ \left\lceil n/k\right\rceil $ , and \item every $ k $ -chromatic graph $ G $ on at most $ n $ vertices satisfies $ \text{ch}(G)\leq \text{ch}(G_{n,k}) $ .

=== Literature review (status `partial`, as of 2026-05-08) ===
The conjecture has been verified for $m = 2$ (before posting) and $m = 3$ (proved by Noel, West, Wu, and Zhu in 2013, published 2015). Kierstead, Salmon, and Wang determined $\text{ch}(K_{4*k}) = \lceil(3k-1)/2\rceil$ in 2014, establishing what the bound should be for $m = 4$, but the general upper bound $\text{ch}(G) \leq \lceil(3k-1)/2\rceil$ for all $k$-chromatic graphs on at most $4k$ vertices (and the full conjecture for $m \geq 4$) remains open.
- Jonathan A. Noel, Douglas B. West, Hehui Wu, Xuding Zhu (2015), Beyond Ohba's Conjecture: A bound on the choice number of k-chromatic graphs with n vertices [arXiv:1308.6739] (partial): Proves that ch(G) ≤ max{χ(G), ⌈(|V(G)|+χ(G)-1)/3⌉} for every graph G, which implies the conjecture for m=3: every k-chromatic graph on at most 3k vertices satisfies ch(G) ≤ ⌈(4k-1)/3⌉ = ch(K_{3*k}).
- H. A. Kierstead, Andrew Salmon, Ran Wang (2014), On the choice number of complete multipartite graphs with part size four [arXiv:1407.3817] (partial): Proves that ch(K_{4*k}) = ⌈(3k-1)/2⌉, determining the target bound for the m=4 case of the conjecture, but does not establish this upper bound for all k-chromatic graphs on at most 4k vertices.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): A self-contained argument establishes the conjecture up to a factor 1+O(log log m/log m), uniformly in k, but does not prove the exact inequality. Caveats: No resolution for fixed m≥4; no novelty claim is made for the asymptotic result.
- gpt-6-astra (2026-09-16): verdict partial (high): The exact m=4 bound holds when the total shortfall of color classes smaller than four is sufficiently large compared with both the number of oversized classes and log k. Caveats: This is a sufficient condition on color-class sizes, not a resolution of m=4 or the full conjecture; no novelty claim is made.
