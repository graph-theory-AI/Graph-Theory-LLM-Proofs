Attack the following open graph-theory problem.

Catalog id: infinite_uniquely_hamiltonian_graphs
Title: Infinite uniquely hamiltonian graphs
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/infinite_uniquely_hamiltonian_graphs); importance: Medium
Attributed to: Mohar, Bojan (2007)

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
Problem Are there any uniquely hamiltonian locally finite 1-ended graphs which are regular of degree $ r > 2 $ ?

=== Context ===
(Originally appeared as [M].) Let $ G $ be a locally finite infinite graph and let $ I(G) $ be the set of ends of~ $ G $ . The Freudenthal compactification of $ G $ is the topological space $ |G| $ which is obtained from the usual topological space of the graph, when viewed as a 1-dimensional cell complex, by adding all points of $ I(G) $ and setting, for each end $ t \in I(G) $ , the basic set of neighborhoods of $ t $ to consist of sets of the form $ C(S, t) \cup I(S,t) \cup E'(S,t) $ , where $ S $ ranges over the finite subsets of $ V(G) $ , $ C(S, t) $ is the component of $ G - S $ containing all rays in $ t $ , the set $ I(S,t) $ contains all ends in $ I(G) $ having rays in $ C(S, t) $ , and $ E'(S,t) $ is the union of half-edges $ (z,y] $ , one for every edge $ xy $ joining $ S $ and $ C(S,t) $ . We define a hamilton circle in $ |G| $ as a homeomorphic image $ C $ of the unit circle $ S^1 $ into $ |G| $ such that every vertex (and hence every end) of $ G $ appears in $ C $ . More details about these notions can be found in [D]. A graph $ G $ (finite or infinite) is said to be uniquely hamiltonian if it contains precisely one hamilton circle. For finite graphs, the celebrated Sheehan's conjecture states that there are no $ r $ -regular uniquely hamiltonian graphs for $ r>2 $ ; this is known for all odd $ r $ and even $ r > 23 $ . For infinite graphs this is false even for odd $ r $ (e.g. for the two-way infinite ladder), but each of the known counterexamples has at least 2 ends, leading to the problem stated. Another way to extend Sheehan's conjecture to infinite graphs is to define degree of an end $ t \in I(G) $ to be the maximal number of disjoint rays in $ t $ and ask the following: Problem Are there any uniquely hamiltonian locally finite graphs where every vertex and every end has the same degree $ r > 2 $ ?

=== Literature review (status `partial`, as of 2026-05-08) ===
The problem remains open in general, but significant partial results have been obtained. Pitz (2018) proved that every one-ended Hamiltonian cubic graph with end degree 3 contains a second Hamilton circle, ruling out uniquely Hamiltonian 1-ended cubic regular graphs (with end degree 3). Miraftab and Morris (2023, JGT 2025) characterized all uniquely Hamiltonian vertex-transitive graphs with finitely many ends, finding that no one-ended vertex-transitive regular graph of degree $r > 2$ is uniquely Hamiltonian; meanwhile Heuer (2018) showed that regular infinite graphs with a unique Hamilton circle do exist, but only with infinitely many ends, leaving Mohar's original 1-ended question open for non-vertex-transitive regular graphs of degree $r > 2$.
- Karl Heuer (2018), Hamiltonicity in locally finite graphs: two extensions and a counterexample [arXiv:1701.06029] (partial): Constructs a regular locally finite infinite graph with a unique Hamilton circle (answering positively whether such graphs exist), but the construction has infinitely many ends, so it does not resolve the 1-ended variant of Mohar's problem.
- Max Pitz (2018), Hamilton cycles in infinite cubic graphs [arXiv:1705.07031] (partial): Proves that every one-ended Hamiltonian cubic graph with end degree 3 contains a second Hamilton circle, thereby showing no such graph is uniquely Hamiltonian, which resolves the $r = 3$ case of Mohar's problem under the matching end-degree condition.
- Babak Miraftab, Dave Witte Morris (2023), On vertex-transitive graphs with a unique hamiltonian cycle [arXiv:2303.11124] (partial): Characterizes all uniquely Hamiltonian vertex-transitive graphs with finitely many ends, establishing that no one-ended vertex-transitive regular graph of degree $r > 2$ admits a unique Hamilton circle, and that the only two-ended examples are specific known graphs.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): A one-ended cubic graph admitting a vertex enumeration whose sufficiently large initial segments have at most five outgoing edges cannot be uniquely Hamiltonian. Caveats: This is a restricted low-width obstruction, not a resolution of the general question; literature novelty is not claimed.
- gpt-6-astra (2026-09-16): verdict partial (high): For one-ended cubic graphs of end-degree four and eventual cutwidth at most five, the number of Hamilton circles is finite and even or continuum, and therefore is never one. Caveats: This strengthens a restricted case of the previous attempt, not the unrestricted existence problem; literature novelty is not claimed.
