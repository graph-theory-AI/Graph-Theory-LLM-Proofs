Attack the following open graph-theory problem.

Catalog id: decomposing_an_even_tournament_in_directed_paths
Title: Decomposing an even tournament in directed paths.
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/decomposing_an_even_tournament_in_directed_paths); importance: High
Attributed to: Alspach, Brian, Mason, David W., Pullman, Norman J. (2013)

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
Conjecture Every tournament $ D $ on an even number of vertices can be decomposed into $ \sum_{v\in V}\max\{0,d^+(v)-d^-(v)\} $ directed paths.

=== Context ===
This conjecture is clearly tight, because in a decomposition of a directed graph in directed paths, at least $ \max \{0,d^+(v)-d^-(v)\} $ directed paths must start at vertex $ v $ . Observe that the analogue is trivially false for odd tournament: in regular tournament $ d^+(v)=d^-(v) $ for every vertex $ v $ , so $ \sum_{v\in V}\max\{0,d^+(v)-d^-(v)\}=0 $ . For a tournament of even order $ n $ , $ \sum_{v\in V}\max\{0,d^+(v)-d^-(v)\}\geq n/2 $ . Since a directed path may have up to $ n-1 $ arcs, it might be possible to cover the $ n(n-1)/2 $ arcs of the tournament if $ n $ is even. If the tournament is almost regular (i.e. $ |d^+(v)-d^-(v)|=1 $ for all vertex $ v $ ), the conjecture asserts that it can be decomposed into directed Hamilton paths. This conjecture for almost regular tournaments would imply the following one due to Kelly. Conjecture Every regular tournament of order $ n $ can be decomposed into $ (n-1)/2 $ Hamilton directed cycles. To see this, consider a regular tournament $ T $ and a vertex $ v $ of $ T $ . The tournament $ T-v $ has even order, and in $ T-v $ , $ \max \{0,d^+(v)-d^-(v)\}=0 $ unless $ v $ is an outneighbour of $ v $ in $ T $ in which case $ \max \{0,d^+(v)-d^-(v)\}=0 $ . Hence $ \sum_{v\in V}\max\{0,d^+(v)-d^-(v)\}=(n-1)/2 $ . Now if Alspach-Mason-Pulman conjecture holds, $ T-v $ can be decomposed into $ (n-1)/2 $ directed paths. These paths must start at distinct outneighbours of $ v $ in $ T $ and ends at distinct inneighbours of $ v $ in $ T $ . Hence, we can complete each directed path in a Hamilton directed cycle in $ T $ to obtain a decomposition of $ T $ into $ (n-1)/2 $ Hamilton cycles. Kelly's conjecture has been proved for tournaments of sufficiently large order by Kühn and Osthus [KO].

=== Literature review (status `partial`, as of 2026-05-08) ===
The Alspach–Mason–Pullman conjecture has been proved for all sufficiently large even tournaments by Girão, Granet, Kühn, Lo, and Osthus (2023), who showed any such tournament decomposes into exactly $\mathrm{ex}(T) = \frac{1}{2}\sum_{v}|d^+(v)-d^-(v)|$ directed paths; they also obtained an asymptotically optimal result for odd tournaments. An earlier paper of Lo, Patel, Skokan, and Talbot (2020) had proved many specific cases of the conjecture. The conjecture for all even tournaments (including small orders) remains open.
- Allan Lo, Viresh Patel, Jozef Skokan, John Talbot (2020), Decomposing tournaments into paths [arXiv:1902.10775] (partial): Proves many previously open cases of the Alspach–Mason–Pullman conjecture on decomposing tournaments of even order into a minimum number of directed paths.
- António Girão, Bertille Granet, Daniela Kühn, Allan Lo, Deryk Osthus (2023), Path decompositions of tournaments [arXiv:2010.14158] (partial): Proves the Alspach–Mason–Pullman conjecture for all sufficiently large even tournaments, and establishes an asymptotically optimal result for odd tournaments.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): A constructive two-vertex reduction proves the conjecture when deleting one vertex makes the tournament transitive, and a dominant-cut criterion gives another family. Caveats: No unrestricted proof or counterexample; novelty of these elementary special cases is not claimed.
