Attack the following open graph-theory problem.

Catalog id: coloring_random_subgraphs
Title: Coloring random subgraphs
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/coloring_random_subgraphs); importance: Medium
Attributed to: Bukh, Boris (2008)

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
If $ G $ is a graph and $ p \in [0,1] $ , we let $ G_p $ denote a subgraph of $ G $ where each edge of $ G $ appears in $ G_p $ with independently with probability $ p $ . Problem Does there exist a constant $ c $ so that $ {\mathbb E}(\chi(G_{1/2})) > c \frac{\chi(G)}{\log \chi(G)} $ ?

=== Context ===
It is a classical result that the above problem has a positive answer when $ G $ is the complete graph. More generally, the lower bound $ {\mathbb E}(\chi(G_{1/2})) \ge c \frac{\chi(G)}{\log |V(G)|} $ is known. It is easy to obtain the bound $ {\mathbb E}(\chi(G_{1/2})) \ge (\chi(G))^{1/2} $ , since we may imagine forming two random subgraphs $ H,H' $ of $ G $ by putting each edge of $ G $ in either $ H $ or $ H' $ independently with probability $ 1/2 $ . Then $ \chi(H) \chi(H') \ge \chi(G) $ and this gives the desired bound. A similar argument with three subgraphs shows that $ {\mathbb E}(\chi(G_{1/3})) \ge (\chi(G))^{1/3} $ , however these arguments all seem to require integer multiples, so the best known lower bound on $ {\mathbb E}(\chi(G_{49/100})) $ of this form is $ (\chi(G))^{1/3} $ .

=== Literature review (status `partial`, as of 2026-05-08) ===
Bukh's 2008 conjecture that $\mathbb{E}(\chi(G_{1/2})) \geq c\,\chi(G)/\log\chi(G)$ for all graphs $G$ remains open. Partial results confirm it for graphs with small independence number $\alpha(G) \leq O(n/k)$ (Shinkar 2016) and for the fractional chromatic number analogue (Mohar–Wu 2018), and a 2023 paper by the original proposer with collaborators establishes tail-probability bounds for $\chi(G_{1/2})$ and studies the degeneracy of $G_{1/2}$, but the conjecture in its original integral form is unresolved.
- Igor Shinkar (2016), On Coloring Random Subgraphs of a Fixed Graph [arXiv:1612.04319] (partial): Proves Bukh's conjecture for the special case of graphs with $\chi(G)=k$ and independence number $\alpha(G) \leq O(n/k)$, and gives exponential tail bounds showing $\Pr[\chi(G_{1/2}) \leq d] \leq \exp(-\Omega(k(k-d^3)/d^3))$ for all $d \leq k^{1/3}$.
- Bojan Mohar, Hehui Wu (2018), Fractional chromatic number of a random subgraph [arXiv:1807.06285] (partial): Proves the fractional-chromatic-number analogue of Bukh's conjecture: for every graph with fractional chromatic number $\geq n$, a random subgraph $G_{1/2}$ has fractional chromatic number $\geq n/(8\log_2(4n))$ with probability $> 1 - 1/(2n)$.
- Ross Berkowitz, Pat Devlin, Catherine Lee, Henry Reichard, David Townley (2018), Expected Chromatic Number of Random Subgraphs [arXiv:1811.02018] (partial): Establishes a new spectral lower bound on $\mathbb{E}[\chi(G_p)]$ as progress toward Bukh's conjecture, and confirms the conjecture for planar graphs and graphs with chromatic number less than 4.
- Boris Bukh, Michael Krivelevich, Bhargav Narayanan (2025), Colouring random subgraphs [arXiv:2312.08340] (partial): Proves tail bounds for $\chi(G_{1/2})$ across several regimes, and shows there exist infinitely many $k$-regular graphs whose degeneracy (colouring number) of $G_{1/2}$ is at most $k/3+o(k)$ w.h.p.; explicitly lists the conjecture $\mathbb{E}[\chi(G_{1/2})] = \Omega(k/\log k)$ as an open problem (Problem 1.1).

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): For every fixed-order shift-graph family, I prove the stronger estimate E[chi(G_{1/2})] >= chi(G) - O(log chi(G)), but the general conjecture remains unresolved. Caveats: The constants depend on the fixed order; novelty of this special-family estimate has not been verified.
- gpt-6-astra (2026-09-16): verdict partial (high): I prove a uniform additive-two high-probability bound for shift graphs of order at least three, but do not resolve the conjecture for arbitrary graphs. Caveats: Special family only; novelty of the resulting bounds has not been checked.
