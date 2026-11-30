Attack the following open graph-theory problem.

Catalog id: multicolour_erdos_hajnal_conjecture
Title: Multicolour Erdős--Hajnal Conjecture
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/multicolour_erdos_hajnal_conjecture); importance: High
Attributed to: Erdos, Paul, Hajnal, Andras (2019)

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
Conjecture For every fixed $ k\geq2 $ and fixed colouring $ \chi $ of $ E(K_k) $ with $ m $ colours, there exists $ \varepsilon>0 $ such that every colouring of the edges of $ K_n $ contains either $ k $ vertices whose edges are coloured according to $ \chi $ or $ n^\varepsilon $ vertices whose edges are coloured with at most $ m-1 $ colours.

=== Context ===
See [FGP].

=== Literature review (status `partial`, as of 2026-05-08) ===
The multicolour Erdős–Hajnal conjecture remains open in general, even for two colours. Since the problem was posted (2019), Axenovich, Snyder, and Weber confirmed the conjecture for three-colour edge-colorings of $K_n$ that avoid any family of at most three coloured triangle patterns; separately, Axenovich and Weber reduced the full conjecture to the case where the host clique uses at most one more colour than the forbidden pattern, and exhibited surprising non-monotone behaviour in homogeneous-set sizes.
- Maria Axenovich, Richard Snyder, Lea Weber (2020), The Erdős-Hajnal conjecture for three colors and multiple forbidden patterns [arXiv:2005.09269] (partial): Confirms the multicolour Erdős–Hajnal conjecture for three-colour edge-colorings of $K_n$ that avoid any family of at most three coloured triangle patterns, providing asymptotically tight bounds.
- Maria Axenovich, Lea Weber (2023), A note on multicolour Erdős-Hajnal conjecture [arXiv:2311.03249] (reduction): Reduces the multicolour EH-conjecture to the case where the host-clique colour count is equal to or exactly one more than that of the forbidden pattern, and demonstrates that allowing an extra colour can non-monotonically decrease the size of the largest homogeneous set.
- Carolyn Chun, James Dylan Douthitt, Wayne Ge, Tony Huynh, Matthew E. Kroeker, Peter Nelson (2025), Rainbow triangles and the Erdős-Hajnal problem in projective geometries [arXiv:2505.13781] (partial): Formulates and partially resolves a geometric analogue of the multicolour EH-conjecture for finite projective geometries, proving a Gallai-type decomposition for rainbow-triangle-free three-colourings of PG(n-1,2).

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): For a fixed three-colour palette, I prove a polynomial two-colour-set bound for every forbidden pattern built from coloured edges and triangles by vertex substitution. Caveats: The full conjecture is not settled; the host palette is fixed, and no novelty is claimed.
