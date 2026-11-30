Attack the following open graph-theory problem.

Catalog id: antidirected_trees_in_digraphs
Title: Antidirected trees in digraphs
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/antidirected_trees_in_digraphs); importance: Medium
Attributed to: Addario-Berry, Louigi, Havet, Frédéric, Linhares Sales, Claudia, Reed, Bruce A., Thomassé, Stéphan (2013)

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
An antidirected tree is an orientation of a tree in which every vertex has either indegree 0 or outdergree 0. Conjecture Let $ D $ be a digraph. If $ |A(D)| > (k-2) |V(D)| $ , then $ D $ contains every antidirected tree of order $ k $ .

=== Context ===
The value $ k-2 $ would be best possible, since the oriented tree consisting of a vertex dominating $ k-1 $ other vertices is not contained in any digraph in which every vertex has outdegree $ k-2 $ . The condition on the trees be antidirected cannot be suppressed. In a bipartite digraph $ D $ with bipartition $ (A,B) $ such that all arcs are directed from $ A $ to $ B $ , all the trees contained in $ D $ are antidirected. This conjecture for symmetric digraphs is equivalent to the celebrated Erdös-Sos conjecture for undirected graphs. (see [E]). Conjecture Let $ G $ be a graph. If $ |E(G)| > \frac{1}{2} (k-2) |V(G)| $ , then $ G $ contains every tree of order $ k $ . Addario-Berry et al. Conjecture also implies Burr's conjecture (see Oriented trees in n-chromatic digraphs ) for antidirected trees, since every digraph with chromatic number $ 2k-2 $ contains a colour-critical digraph has minimum degree at least $ 2k-3 $ , and so whose number of vertices is at least $ \frac{2k-3}{2}|V(D)| $ , which exceeds $ (k-2) |V(D)| $ . This conjecture has only been proved [AHL+] for antidirected trees of diameter at most $ 3 $ .

=== Literature review (status `partial`, as of 2026-05-08) ===
The conjecture remains open in general. The most significant post-2013 advances are: Stein and Trujillo-Negrete (2024) proved the conjecture for all antidirected caterpillars (achieving $|A(D)|>(k-1)|V(D)|$ implies every antidirected $k$-arc caterpillar is present) and for $K_{2,s}$-free digraphs with $s=\lceil k/12\rceil$; Stein and Zárate-Guerén (2022) showed the conjecture is asymptotically true in oriented graphs for all balanced antidirected trees of bounded maximum degree and of size linear in $n$. The full conjecture for arbitrary antidirected trees under pure arc-density conditions is still open.
- Maya Stein, Camila Zárate-Guerén (2022), Antidirected subgraphs of oriented graphs [arXiv:2212.00769] (partial): Proves the Addario-Berry et al. conjecture is asymptotically true in $n$-vertex oriented graphs for all balanced antidirected trees of bounded maximum degree and of size linear in $n$, using minimum semidegree $>(1+\eta)(k-1)$ as density surrogate.
- Maya Stein, Camila Zárate-Guerén (2023), Semidegree, edge density and antidirected subgraphs [https://journals.muni.cz/eurocomb/article/view/35647] (partial): Conference version presenting asymptotic results for balanced antidirected trees of bounded degree in oriented graphs with high minimum semidegree, addressing the Addario-Berry et al. arc-density conjecture.
- Maya Stein (2024), Oriented trees and paths in digraphs [arXiv:2310.18719] (survey): Comprehensive survey covering all known results on oriented tree containment in digraphs; confirms the Addario-Berry et al. conjecture remains open, with the caterpillar case and diameter-$\leq 3$ case as the main resolved classes.
- Maya Stein, Ana Trujillo-Negrete (2024), Antidirected trees in dense digraphs [arXiv:2404.10750] (partial): Proves the conjecture fully for antidirected caterpillars (every digraph with $>\!(k-1)n$ arcs contains every antidirected $k$-arc caterpillar), and for $K_{2,\lceil k/12\rceil}$-free digraphs under the same arc-density threshold.
- George Kontogeorgiou, Giovanne Santos, Maya Stein (2025), Antidirected trees in directed graphs [arXiv:2501.11726] (partial): Establishes minimum semidegree and maximum degree conditions (replacing arc-density conditions) that guarantee containment of balanced antidirected trees of bounded maximum degree, extending prior asymptotic results.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): I prove the conjectured threshold under a short almost-antidirected odd-cycle exclusion, and obtain an asymptotically sharp density bound for highly unbalanced trees. Caveats: The unrestricted conjecture is not resolved; novelty of these elementary partial results is not claimed.
- gpt-6-astra (2026-09-16): verdict partial (high): The conjectured threshold holds for every antidirected spider whose legs have length at most two, with an exact extremal classification in the non-star cases. Caveats: The general conjecture remains unresolved; the novelty of this independently proved special case has not been checked.
