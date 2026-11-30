Attack the following open graph-theory problem.

Catalog id: subdivision_of_a_transitive_tournament_in_digraphs_with_large_outdegree
Title: Subdivision of a transitive tournament in digraphs with large outdegree.
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/subdivision_of_a_transitive_tournament_in_digraphs_with_large_outdegree); importance: Medium
Attributed to: Mader, W. (2013)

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
Conjecture For all $ k $ there is an integer  $ f(k) $ such that every digraph of minimum outdegree at least  $ f(k) $ contains a subdivision of a transitive tournament of order $ k $ .

=== Context ===
A fundamental result of Mader [M1] states that for every integer $ k $ there is a smallest $ g(k) $ so that every graph of average degree at least $ g(k) $ contains a subdivision of a complete graph on $ k $ vertices. Bollobás and Thomason [BT] as well as Komlós and Szemerédi [KS] showed that $ g $ is quadratic in $ k $ . The above conjecture is a digraph analogue of this result. However one cannot replace the minimum outdegree in this conjecture by the average degree as in Mader's analogue for graphs: consider the complete bipartite graph $ K_{n,n} $ and orient all edges from the first to the second class. The resulting digraph has average degree $ n $ but not even a transitive tournament on 3 vertices. One might be tempted to conjecture that large minimum outdegree would even force the existence of a subdivision of a large complete digraph. However, for all $ n $ Thomassen [T] constructed a digraph on $ n $ vertices whose minimum outdegree is at least $ \frac{1}{2} \log_2 n $ but which does not contain an even directed cycle (and thus no complete digraph on 3 vertices). A simpler construction was found by DeVos et al. [DMMS]. It is easy to see that  $ f(1)=0 $ and $ f(2)=1 $ . Mader [M3] showed that $ f(4) = 3 $ . Even the existence of  $ f(5) $ is not known.

=== Literature review (status `partial`, as of 2026-05-08) ===
Mader's conjecture remains open in full generality — even the existence of $f(5)$ is unknown as of the most recent sources found. Meaningful partial progress has been made: Lochet (2017) proved the immersion analogue of the conjecture (immersion being a weaker embedding notion than subdivision), and Aboulker et al. (2019) proved the conjecture for special sub-structures (oriented paths, in-arborescences) and connected it to the dichromatic number. Kim, Lee, and Seo (2022) established Ramsey-type bounds $O(k^2 \log\log k)$ for 1-subdivisions of transitive tournaments inside arbitrary tournaments.
- Pierre Aboulker, Nathann Cohen, Frédéric Havet, William Lochet, Phablo F. S. Moura, Stéphan Thomassé (2019), Subdivisions in Digraphs of Large Out-Degree or Large Dichromatic Number [arXiv:1610.00876] (partial): Proves Mader's conjecture for special cases including oriented paths and in-arborescences, and shows digraphs with dichromatic number greater than $4^m(n-1)$ contain every $n$-vertex $m$-arc digraph as a subdivision; the general conjecture remains open with $f(5)$ still unknown.
- William Lochet (2017), Immersion of transitive tournaments in digraphs with large minimum outdegree [arXiv:1710.11482] (partial): Proves the immersion analogue of Mader's conjecture: every simple digraph with minimum outdegree greater than $h(k)$ contains an immersion of the transitive tournament on $k$ vertices, resolving a conjecture of DeVos–McDonald–Mohar–Scheide.
- Jaehoon Kim, Hyunwoo Lee, Jaehyeon Seo (2022), On 1-subdivisions of transitive tournaments [arXiv:2110.05002] (partial): Proves the oriented Ramsey number for the 1-subdivision of the $k$-vertex transitive tournament is $O(k^2 \log\log k)$, tight up to the logarithmic factor, and gives structural results for tournaments with bounded outdegree variation; applies to tournaments, not general digraphs.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): An explicit oriented four-cycle blow-up has subdivision threshold (19/128)k^2 + O(k), giving a quadratic lower bound on any possible forcing function f(k). Caveats: This gives no universal upper bound and does not establish that f(5) exists; novelty of the obstruction-family calculation has not been checked.
- gpt-6-astra (2026-09-17): verdict partial (high): A randomly sparsified directed-triangle blow-up gives the necessary bound f(k) >= (68/441)k^2 - O(k^(3/2)sqrt(log k)), improving the supplied obstruction constant. Caveats: This is only a lower bound, not a proof that f(k) exists; the constant is not claimed optimal, and novelty has not been checked.
