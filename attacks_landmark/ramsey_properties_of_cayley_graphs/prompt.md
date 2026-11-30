Attack the following open graph-theory problem.

Catalog id: ramsey_properties_of_cayley_graphs
Title: Ramsey properties of Cayley graphs
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/ramsey_properties_of_cayley_graphs); importance: High
Attributed to: Alon, Noga (2007)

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
Conjecture There exists a fixed constant $ c $ so that every abelian group $ G $ has a subset $ S \subseteq G $ with $ -S = S $ so that the Cayley graph $ {\mathit Cayley}(G,S) $ has no clique or independent set of size $ > c \log |G| $ .

=== Context ===
The classic bounds from Ramsey theory show that every $ n $ vertex graph must have either a clique or an independent set of size $ c \log n $ and further random graphs almost surely have this property (using different values of $ c $ ). The above conjecture asserts that every group has a Cayley graph with similar behavior. Improving upon some earlier results of Agarwal et. al. [AAAS], Green [G] proved that there exists a constant $ c $ so that whenever a set $ S \subseteq {\mathbb Z}_n $ is chosen at random, and we form the graph with vertex set $ {\mathbb Z}_n $ and two vertices $ i $ , $ j $ joined if $ i+j \in S $ , then this graph almost surely has both maximum clique size and maximum independent size $ O(\log n) $ . The reader should note that such graphs are not generally Cayley graphs - although the definition is similar. As a word of caution, Green [G] also shows that a randomly chosen subset of the group $ {\mathbb Z}_2^n $ almost surely has both max. clique and max. independent set of size $ \Theta( \log N \log \log N ) $ where $ N = 2^n $ .

=== Literature review (status `partial`, as of 2026-05-08) ===
Alon's conjecture — that every abelian group $G$ has a Cayley graph with no clique or independent set of size $> c\log|G|$ — remains open in full generality, but major progress was made in December 2024. Conlon, Fox, Pham, and Yepremyan proved the conjecture for all abelian groups of order $N$ for almost all $N$, and also constructed self-complementary Ramsey Cayley graphs on finite vector spaces of characteristic $\equiv 1\pmod{4}$ with clique and independence numbers $\leq (2+o(1))\log N$.
- David Conlon, Jacob Fox, Huy Tuan Pham, Liana Yepremyan (2024), On the clique number of random Cayley graphs and related topics [arXiv:2412.21194] (partial): Proves Alon's conjecture for all abelian groups of order N for almost all N; for vector spaces with characteristic ≡ 1 (mod 4) constructs self-complementary Cayley graphs with clique and independence number ≤ (2+o(1)) log N; also improves the random Cayley clique-number upper bound from O(log² N) to O(log N log log N).

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): For G = F_2^n, I prove that, with high probability, an independently random connection set needs Omega(2^n/n) generator changes to achieve any prescribed Cn Ramsey bound. Caveats: This is a quantitative obstruction to a random-plus-small-alteration strategy, not a proof or counterexample to the existence conjecture; novelty is not claimed.
