Attack the following open graph-theory problem.

Catalog id: uniquely_hamiltonian_graphs
Title: r-regular graphs are not uniquely hamiltonian.
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/uniquely_hamiltonian_graphs); importance: High
Attributed to: Sheehan, John (2007)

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
Conjecture If $ G $ is a finite $ r $ -regular graph, where $ r > 2 $ , then $ G $ is not uniquely hamiltonian.

=== Context ===
(Reproduced from [M].) A graph $ G $ is said to be uniquely hamiltonian if it contains precisely one Hamiltonian cycle . This conjecture has been proved for all odd values of $ r $ [T] and for all even values of $ r > 23 $ [H]. By Petersen's theorem, it would suffice to prove it for $ r = 4 $ .

=== Literature review (status `partial`, as of 2026-05-08) ===
The conjecture has been proved for all odd $r$ (Thomason, 1978) and all even $r > 22$ (Haxell–Seamone–Verstraete, 2007), both results predating the OPG posting. Since posting, partial progress includes a proof for 4-regular graphs with sufficiently large automorphism groups (Šajna–Wagner, 2015), a classification of uniquely Hamiltonian vertex-transitive graphs (Miraftab–Morris, 2023/2025), and the structural reduction that 3-connected and 2-connected uniquely Hamiltonian 4-regular graphs are equivalent in existence (Brinkmann–De Pauw, 2024). The primary open case, $r = 4$, remains unresolved.
- Mateja Šajna, Andrew Wagner (2015), On Sheehan's Conjecture for Graphs with Symmetry [10.1002/jgt.21838] (partial): Proves Sheehan's conjecture for 4-regular graphs whose automorphism group has size at least 2n/5 under certain arithmetic conditions on n, a condition weaker than vertex-transitivity.
- Babak Miraftab, Dave Witte Morris (2025), On vertex-transitive graphs with a unique hamiltonian cycle [arXiv:2303.11124] (partial): Classifies all uniquely Hamiltonian vertex-transitive graphs with finitely many ends, confirming Sheehan's conjecture in the vertex-transitive setting and extending the study to infinite graphs.
- Gunnar Brinkmann, Matthias De Pauw (2024), Uniquely hamiltonian graphs for many sets of degrees [arXiv:2304.08946] (partial): Establishes that 3-connected and 2-connected uniquely Hamiltonian 4-regular graphs are equivalent in existence, and introduces 'seeds' as a structural tool potentially useful for resolving Sheehan's conjecture for r = 4.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): A parity argument settles the case where the complementary 2-factor has at most two components and gives a local matching criterion whose limitations can be demonstrated explicitly. Caveats: The unrestricted 4-regular case remains unresolved; these classical-parity consequences are not claimed to be novel.
