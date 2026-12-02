Attack the following open graph-theory problem.

Catalog id: acyclic_edge_coloring
Title: Acyclic edge-colouring
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/acyclic_edge_coloring); importance: Medium
Attributed to: Fiamcik, Jozef (2007)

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
Conjecture Every simple graph with maximum degree $ \Delta $ has a proper $ (\Delta+2) $ - edge-colouring so that every cycle contains edges of at least three distinct colours.

=== Context ===
An edge-colouring with the property that every cycle contains edges of at least three distinct colours is called an acyclic edge-colouring. It is known (see [AMR]) that every graph of maximum degree $ \Delta $ has an acyclic edge-colouring of size $ O(\Delta ) $ . The best upper bound so far is $ 4\Delta -4 $ and is due to Esperet and Parreau [EP]. It is also known (see [ASZ]) that this conjecture is true for graphs with girth at least $ C \Delta \log(\Delta ) $ (for some fixed constant $ C $ ).

=== Literature review (status `partial`, as of 2026-05-08) ===
The conjecture that every simple graph with maximum degree $\Delta$ has a proper acyclic edge-colouring using at most $\Delta+2$ colours remains open. Since the problem was posted, the general upper bound has been reduced below $4\Delta-4$, reaching approximately $3.142(\Delta-1)+1$ as of 2026, and the conjecture has been confirmed for several special classes including 3-sparse graphs; moreover, Delcourt, Li, and Postle announced in 2023 that $(1+o(1))\Delta$ colours always suffice, though the exact Fiamčík bound is still unproved for general graphs.
- Nevil Anto, Manu Basavaraju, Shashanka Kulamarva (2026), Acyclic Edge Coloring of 3-sparse Graphs [arXiv:2501.11281] (partial): Proves Fiamčík's conjecture ($a'(G) \leq \Delta+2$) for all 3-sparse graphs, i.e., graphs in which every edge has at least one endpoint of degree at most 3.
- Lefteris Kirousis, John Livieratos, Alexandros Singh (2026), An improvement on the bound for the acyclic chromatic index [arXiv:2602.14859] (partial): Proves the general upper bound $a'(G) \leq 3.142(\Delta-1)+1$ for any graph with maximum degree $\Delta$, improving the previous best bound due to Fialho et al. (2020).
- Nevil Anto, Manu Basavaraju, Suresh Manjanath Hegde, Shashanka Kulamarva (2024), Upper Bounds on the Acyclic Chromatic Index of Degenerate Graphs [arXiv:2305.01948] (partial): Proves $a'(G) \leq \Delta+5$ for all 3-degenerate graphs, narrowing the gap to the conjectured $\Delta+2$ for this class.
- Qiaojun Shu, Guohui Lin (2023), Planar graphs are acyclically edge $(\Delta + 5)$-colorable [arXiv:2306.15813] (partial): Shows that every planar graph satisfies $a'(G) \leq \Delta+5$ via discharging, giving the current best bound for planar graphs while the conjecture ($\Delta+2$) remains open for this class.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): An explicit construction proves a'(K_{p,p}) = p+2 for every odd prime p, but does not resolve the conjecture for general graphs. Caveats: A sharp special-case verification only; no claim of novelty or reliance on the unverified recent literature.
- gpt-6-astra (2026-09-16): verdict partial (high): A self-contained list-colouring argument proves the Δ+2 bound when mad(G)<10/3 and Δ≥24, and more generally in a parameterized sparse range approaching mad(G)<11/3. Caveats: The general conjecture is not resolved; novelty of this sparse-graph result is not claimed.
