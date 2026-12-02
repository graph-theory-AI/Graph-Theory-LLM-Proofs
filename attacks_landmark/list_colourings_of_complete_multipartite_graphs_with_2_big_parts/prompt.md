Attack the following open graph-theory problem.

Catalog id: list_colourings_of_complete_multipartite_graphs_with_2_big_parts
Title: List Colourings of Complete Multipartite Graphs with 2 Big Parts
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/list_colourings_of_complete_multipartite_graphs_with_2_big_parts); importance: Medium
Attributed to: Allagan, Julian (2014)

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
Question Given $ a,b\geq2 $ , what is the smallest integer $ t\geq0 $ such that $ \chi_\ell(K_{a,b}+K_t)= \chi(K_{a,b}+K_t) $ ?

=== Context ===
The list chromatic number of a graph $ G $ , denoted $ \chi_\ell(G) $ , is the minimum $ k $ such that for every assignment of lists of size $ k $ to the vertices of $ G $ there is a proper colouring in which every vertex is mapped to a colour in its own list. For more background on the list chromatic number, see [3]. Given graphs $ G $ and $ H $ , the join of $ G $ and $ H $ , denoted $ G+H $ , is obtained by taking disjoint copies of $ G $ and $ H $ and adding all edges between them. Ohba [1] proved that for every graph $ G $ there exists $ t\geq0 $ such that $ \chi_\ell(G+K_t)= \chi(G+K_t) $ . The question above asks to determine the minimum value of $ t $ in the case that $ G $ is a complete bipartite graph. It seems that it was first studied in [4], although this is unclear; for the time being, we have chosen to attribute this problem to J. Allagan. Define $ \phi(a,b) $ to be the minimum $ t $ such that $ \chi_\ell(K_{a,b}+K_t)= \chi(K_{a,b}+K_t) $ . Note that, if $ G $ is a complete multipartite graph with at most one non-singleton part, then we see that $ \chi_\ell(G)=\chi(G) $ by colouring the vertices of the non-singleton part last. Thus, if $ a $ or $ b $ is equal to 1, then $ \phi(a,b)=0 $ . As it turns out, $ \phi(2,2)=\phi(2,3)=0 $ and $ \phi(3,3)=\phi(2,4)=1 $ . This can be deduced from the following result of [2] and the fact that $ \chi_\ell(K_{3,3})=\chi_\ell(K_{4,2})=3 $ : Theorem (Noel, Reed, Wu (2012)) If $ |V(G)|\leq 2\chi(G)+1 $ , then $ \chi_\ell(G)=\chi(G) $ . The above result of [2] implies that if $ a+b\geq 5 $ , then $ \phi(a,b)\leq a+b-5 $ . However it seems that, for most values of $ a,b $ , this bound is far from tight. A simple observation is that, since $ \chi_\ell(K_{a,b}+K_t)\geq \chi_\ell(K_{a,b}) $ for all $ t $ , we must have \[\phi(a,b)\geq \chi_\ell(K_{a,b}) - \chi(K_{a,b}) = \chi_\ell(K_{a,b}) -2.\] The following is a result of Allagan [4]: Theorem (Allagan (2009)) If $ a\geq5 $ , then \[\lfloor \sqrt{a}\rfloor - 1 \leq \phi(a,2)\leq \left\lceil\frac{-7+\sqrt{8a+17}}{2}\right\rceil.\] This implies that $ \phi(a,2)=1 $ for $ 4\leq a\leq 8 $ and that $ \phi(a,2)=2 $ for $ 9\leq a\leq 13 $ .

=== Literature review (status `partial`, as of 2026-05-08) ===
The case $a = 2$ (equivalently $b = 2$) of the problem has been fully resolved: Cano, Gutknecht, Kappaganthula, Miller, Mudrock, and Thornburgh (2024) proved that $\tau_0(2,b) = \lfloor\sqrt{b}\rfloor - 1$ for all $b \geq 2$, improving Allagan's 2009 bounds and confirming his conjectured lower bound as exact. For general $a, b \geq 2$ the exact value of $\phi(a,b)$ remains open, with only the asymptotic lower bound $\tau_0(a,b) = \Omega(\sqrt{b})$ as $b\to\infty$ established.
- Kennedy Cano, Emily Gutknecht, Gautham Kappaganthula, George Miller, Jeffrey A. Mudrock, Ezekiel Thornburgh (2024), On the Ohba Number and Generalized Ohba Numbers of Complete Bipartite Graphs [arXiv:2403.06291] (partial): Proves $\tau_0(2,b) = \lfloor\sqrt{b}\rfloor - 1$ for all $b\geq 2$ (settling the $K_{2,b}$ case of the problem exactly) and shows $\tau_0(a,b)=\Omega(\sqrt{b})$ for general $a\geq 2$.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): I characterize all pairs with phi(a,b) at most 1 and give an explicit general square-root lower bound, but do not determine phi for general pairs. Caveats: Novelty relative to existing work is unverified; no matching general upper bound is established.
- gpt-6-astra (2026-09-16): verdict partial (high): I determine phi(3,b) for 2 <= b <= 9, including phi(3,7)=phi(3,8)=2 and phi(3,9)=3, but do not obtain a general formula. Caveats: Novelty relative to the cited preprint is unverified; the general problem, and even phi(3,10), remain unresolved here.
