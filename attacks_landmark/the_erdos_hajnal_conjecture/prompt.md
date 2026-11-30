Attack the following open graph-theory problem.

Catalog id: the_erdos_hajnal_conjecture
Title: The Erdös-Hajnal Conjecture
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/the_erdos_hajnal_conjecture); importance: High
Attributed to: Erdos, Paul, Hajnal, Andras (2007)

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
Conjecture For every fixed graph $ H $ , there exists a constant $ \delta(H) $ , so that every graph $ G $ without an induced subgraph isomorphic to $ H $ contains either a clique or an independent set of size $ |V(G)|^{\delta(H)} $ .

=== Context ===
There are numerous interesting classes of graphs which are based upon forbidding one or more induced subgraphs. For instance: chordal graphs , split graphs , and claw-free graphs. Numerous other natural classes of graphs have been proved to have such characterizations, most famously perfect graphs , but also line graphs and comparability graphs . All of these classes are very well structured (far from random) and their members all either have large cliques or independent sets. On the flip side of this are random graphs . It is well known that a random graph on $ n $ vertices has both clique and independence number highly concentrated around $ 2 \log_2 n $ . The Erdos-Hajnal conjecture suggests a fundamental separation between these two worlds in terms of independence/clique sizes. Erdös and Hajnal proved that this conjecture is true for the recursive class of graphs $ {\mathcal C} $ defined as follows. The one vertex graph is in $ {\mathcal C} $ , and if $ G_1 $ and $ G_2 $ lie in $ {\mathcal C} $ , then the disjoint union of $ G_1 $ and $ G_2 $ lies in $ {\mathcal C} $ , as does the graph obtained from the disjoint union by adding an edge between $ v_1 $ and $ v_2 $ for every $ v_1 \in V(G_1) $ and $ v_2 \in V(G_2) $ . More generally, Alon, Pach, and Solymosi proved that if $ F $ is a graph with $ V(F) = \{v_1,v_2,\ldots,v_n\} $ for which the Erdös-Hajnal conjecture holds, and $ H_1,\ldots,H_n $ are graphs for which the Erdos-Hajnal conjecture holds, then the graph obtained from $ F $ by blowing up each vertex $ v_i $ with a copy of $ H_i $ (more precisely, starting from the disjoint union of $ H_1,H_2,\ldots,H_n $ , we add all possible edges between the vertices of $ V(H_i) $ and $ V(H_j) $ if $ ij \in E(F) $ ) also satisfies the Erdos-Hajnal conjecture. The Erdös-Hajnal property is known to hold for a number of small graphs (and using the above result this may be easily bootstrapped). For instance, the conjecture is known to hold when $ H $ is a path of three edges, and recently M. Chudnovsky and S. Safra have announced a proof when $ H $ is a bull (a triangle plus two pendant edges). However, our knowledge here is still quite limited. In particular, Lovasz has suggested the following very special case which remains open. Question Is the Erdös-Hajnal conjecture true when $ H \cong C_5 $ ?

=== Literature review (status `partial`, as of 2026-05-08) ===
The full Erdős–Hajnal conjecture remains open for a general graph $H$, but remarkable progress has been made since 2021. Chudnovsky, Scott, Seymour, and Spirkl proved the conjecture for $H = C_5$, the specific case raised by Lovász; Nguyen, Scott, and Seymour subsequently proved it for $H = P_5$ and for infinitely many previously unknown prime graphs; and the first improvement to the general lower bound in nearly five decades was established, raising it from $2^{c\sqrt{\log n}}$ to $2^{c\sqrt{\log n\,\log\log n}}$.
- Maria Chudnovsky, Alex Scott, Paul Seymour, Sophie Spirkl (2021), Erdos-Hajnal for graphs with no 5-hole [arXiv:2102.04994] (proof): Proves the Erdős–Hajnal conjecture for $H = C_5$ (the five-cycle), settling the specific case highlighted by Lovász in the OPG discussion.
- Pablo Blanco, Matija Bucić (2022), Towards the Erdős-Hajnal conjecture for $P_5$-free graphs [arXiv:2210.10755] (partial): Improves the best known lower bound for $P_5$-free $n$-vertex graphs from $2^{\Omega(\sqrt{\log n})}$ to $2^{\Omega((\log n)^{2/3})}$, the strongest bound known before the full $P_5$ case was proved.
- Matija Bucić, Tung Nguyen, Alex Scott, Paul Seymour (2023), Induced subgraph density. I. A loglog step towards Erdos-Hajnal [arXiv:2301.10147] (partial): Improves the universal lower bound (for all forbidden $H$) from $2^{c\sqrt{\log n}}$ to $2^{c\sqrt{\log n\,\log\log n}}$, the first improvement to the general bound in nearly 45 years.
- Tung Nguyen, Alex Scott, Paul Seymour (2023), Induced subgraphs density. IV. New graphs with the Erdős-Hajnal property [arXiv:2307.06455] (partial): Proves that infinitely many prime graphs satisfy the Erdős–Hajnal property, vastly expanding the known list beyond the three prime graphs previously confirmed.
- Tung Nguyen, Alex Scott, Paul Seymour (2023), Induced subgraph density. VII. The five-vertex path [arXiv:2312.15333] (proof): Proves the Erdős–Hajnal conjecture for $H = P_5$ (the five-vertex path), which was the smallest open case prior to this work.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): A substitution-based attack gives a sharp polynomial bound for graphs assembled from templates of at most five vertices and explicit upper bounds on possible exponents for prime forbidden graphs. Caveats: The general conjecture is not resolved; no new unrestricted forbidden-graph case or novelty for these restricted results is claimed.
