Attack the following open graph-theory problem.

Catalog id: linial_berge_path_partition_duality
Title: Linial-Berge path partition duality
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/linial_berge_path_partition_duality); importance: High
Attributed to: Berge, Claude, Linial, Nathan (2007)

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
Conjecture The minimum $ k $ -norm of a path partition on a directed graph $ D $ is no more than the maximal size of an induced $ k $ -colorable subgraph.

=== Context ===
Definitions: Let $ D $ be a directed graph. A path partition of $ D $ is a set of vertex disjoint paths in it (some might be singletons), covering all vertices. Let $ k $ be a positive integer. The $ k $ norm of a path partition is the sum of $ \min\{|V(P)|,k\} $ for all paths $ P $ in it. This conjecture is known for acyclic graphs and for $ k =1,2 $ .

=== Literature review (status `partial`, as of 2026-05-08) ===
The Linial-Berge path partition duality conjecture remains open for general directed graphs. After the problem was posted, the conjecture was proved for $k=2$ (Berger and Hartman, 2008) and for locally in/out-semicomplete digraphs (Sambinelli et al., 2019). A 2026 arXiv paper (de Paula Silva, da Silva, and Lee) establishes relaxations of both Linial conjectures by replacing stable sets with induced acyclic subdigraphs, but the original conjecture for arbitrary $k$ and general digraphs remains open.
- Eli Berger, Irith Ben-Arroyo Hartman (2008), Proof of Berge's strong path partition conjecture for k=2 [https://www.academia.edu/3155395/Proof_of_Berges_strong_path_partition_conjecture_for_k_2_With_Irith_Ben-Arroyo_Hartman_ps_published_in_European] (partial): Proves Berge's stronger path partition conjecture (which implies Linial's conjecture) for all digraphs when k=2, settling the first non-trivial open case after k=1.
- Maycon Sambinelli, Carla Negri Lintzmayer, Cândida Nunes da Silva, Orlando Lee (2019), Berge's Conjecture and Aharoni-Hartman-Hoffman's Conjecture for locally in-semicomplete digraphs [arXiv:1708.06691] (partial): Proves Berge's path partition conjecture (and the related Aharoni-Hartman-Hoffman conjecture) for the class of locally in/out-semicomplete digraphs.
- Caroline A. de Paula Silva, Cândida Nunes da Silva, Orlando Lee (2026), Orthogonality between acyclic subdigraphs and paths in digraphs [arXiv:2603.17115] (partial): Proves relaxations of both of Linial's 1981 conjectures (including the path partition duality conjecture) by replacing stable sets with induced acyclic subdigraphs, establishing new orthogonality theorems that generalize the Gallai-Milgram and Gallai-Hasse-Roy-Vitaver theorems.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): A sharp stable-module lifting theorem gives explicit positive cases for every k≥3 and a gap-preserving parameter reduction, but does not settle the general conjecture. Caveats: The positive cases use the established k=2 theorem supplied in the question; no novelty claim is made for these restricted results.
