Attack the following open graph-theory problem.

Catalog id: frankls_union_closed_sets_conjecture
Title: Frankl's union-closed sets conjecture
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/frankls_union_closed_sets_conjecture); importance: Medium
Attributed to: Frankl, Peter (2008)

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
Conjecture Let $ F $ be a finite family of finite sets, not all empty, that is closed under taking unions. Then there exists $ x $ such that $ x $ is an element of at least half the members of $ F $ .

=== Context ===
This conjecture is notoriously difficult, even though (or should we say `because'?) it involves almost no mathematical structure whatsoever. It was posed by Frankl in the late 1970's. The recent paper of Morris [M] provides a good illustration of the kind of partial results known: Morris extends earlier work to show that the conjecture holds for families containing three 3-subsets of a 5-set, four 3-subsets of a 6-set, or eight 4-subsets of a 6-set. In a different direction, Czédli [C] has proved the conjecture in the case when $ |F| \ge 2^n - 2^{n/2} $ where $ n = |\bigcup F| \ge 3 $ .

=== Literature review (status `partial`, as of 2026-05-08) ===
Frankl's union-closed conjecture remains open, but the period 2022–2023 brought a landmark breakthrough: Gilmer established the first constant lower bound (≥ 0.01) using an entropy method, and within days Alweiss–Huang–Sellke and Sawin independently improved this to $(3-\sqrt{5})/2 \approx 0.382$. Further refinements by Cambie and Liu raised the bound to approximately $0.38271$, but the conjectured threshold of $1/2$ has not been reached.
- Justin Gilmer (2022), A constant lower bound for the union-closed sets conjecture [arXiv:2211.09055] (partial): Establishes the first constant lower bound for the union-closed conjecture, proving that some element appears in at least 0.01 fraction of the sets, via an information-theoretic entropy argument.
- Ryan Alweiss, Brice Huang, Mark Sellke (2024), Improved Lower Bound for Frankl's Union-Closed Sets Conjecture [arXiv:2211.11731] (partial): Proves that some element appears in at least $(3-\sqrt{5})/2 \approx 0.382$ fraction of the sets by verifying an explicit inequality conjectured by Gilmer.
- Will Sawin (2022), An improved lower bound for the union-closed set conjecture [arXiv:2211.11504] (partial): Independently proves the lower bound $(3-\sqrt{5})/2 \approx 0.382$ using a different coupling approach, and outlines a strategy for further improvement.
- Stijn Cambie (2022), Better bounds for the union-closed sets conjecture using the entropy approach [arXiv:2212.12500] (partial): Uses dependent samples (as suggested by Sawin) within the entropy framework to obtain bounds slightly exceeding $(3-\sqrt{5})/2$, and identifies limitations of the entropy method.
- Jingbo Liu (2023), Improving the Lower Bound for the Union-closed Sets Conjecture via Conditionally IID Coupling [arXiv:2306.08824] (partial): Further improves the lower bound to approximately $0.38271$ by introducing a conditionally i.i.d. coupling technique beyond the convex-combination approach of Sawin.
- Stijn Cambie (2023), Progress on the union-closed conjecture and offsprings in winter 2022-2023 [arXiv:2306.12351] (survey): Surveys the Gilmer breakthrough and all subsequent improvements to the union-closed conjecture from winter 2022–2023, including extensions, limitations, and related open questions.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): A local fractional-cover parameter at most 2 guarantees an abundant element in a specified member, and an explicit construction shows this threshold is sharp. Caveats: This does not resolve Frankl's conjecture or improve the general abundance bound; novelty of these partial results is not claimed.
- gpt-6-astra (2026-09-16): verdict partial (high): I prove sharp local frequency bounds for members of size at most six, including that 19 is the minimum family size permitting a three-element member with no abundant element. Caveats: The unrestricted conjecture is unresolved here; these local results do not improve the general abundance bound, and novelty is not claimed.
