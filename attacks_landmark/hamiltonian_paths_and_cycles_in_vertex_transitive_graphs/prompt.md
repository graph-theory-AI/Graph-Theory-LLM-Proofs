Attack the following open graph-theory problem.

Catalog id: hamiltonian_paths_and_cycles_in_vertex_transitive_graphs
Title: Hamiltonian paths and cycles in vertex transitive graphs
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/hamiltonian_paths_and_cycles_in_vertex_transitive_graphs); importance: High
Attributed to: Lovasz, Laszlo (2007)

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
Problem Does every connected vertex-transitive graph have a Hamiltonian path ?

=== Context ===
The question posed here is due to Lovasz [L], but the general problem of finding Hamiltonian paths and cycles in highly symmetric graphs is much older. Knuth has traced it back to bell ringing , and it appears again in gray codes and in the knight's tour of a chessboard. Vertex-transitive graphs are, of course, very special, very well-behaved graphs, and it seems unsurprising that many of them have Hamiltonian cycles. What is surprising is that there are only five connected ones known which do not have Hamiltonian cycles. This list consists of the complete graph on 2 vertices, the Petersen graph , Coxeter's graph , and the graphs obtained from Petersen and Coxeter by truncating every vertex (inflate each vertex to a triangle). In particular, we do not know of a vertex transitive graph without a Hamiltonian path. Interestingly, there seems to be considerable disagreement among experts as to what the answer will be. On one hand, there does not appear to be any particular reason why vertex-transitive graphs should almost always have Hamiltonian cycles. On the other hand, such graphs have been studied and searched for at great length, and so far every one investigated with the exception of the five listed above has proved to have a Hamiltonian cycle. Babai formulated the following conjecture which is in quite sharp contrast to the problem above. Conjecture (Babai [B96]) There exists $ \epsilon > 0 $ so that there are infinitely many connected vertex-transitive graphs $ G $ with longest cycle of length $ <(1-\epsilon)|V(G)| $ . For general vertex-transitive graphs, very little is known. Babai [B79] has shown that a vertex-transitive graph on $ n $ vertices has a cycle of length $ \ge \sqrt{3n} $ , but (though a very clever arguement) this is obviously quite far from the conjecture. Considerable attention has been given to the special case of Cayley graphs . Here we have the following conjecture. Conjecture Every connected Cayley graph (apart from $ K_2 $ ) has a Hamiltonian cycle. The above conjecture is not difficult to prove for abelian groups. Witte [W] proved it for $ p $ -groups, and it has also been established for certain special types of generating sets. Two other results of note are a theorem of Pak-Radocic [PR] showing that every group $ G $ has a generating set of size $ \le \log_2(|G|) $ for which the corresponding Cayley graph is Hamiltonian, and a theorem of Krivelevich-Sudakov [KS] showing that almost surely taking a random set of $ \log^5(|G|) $ elements of $ G $ as generators yields a Hamiltonian graph.

=== Literature review (status `partial`, as of 2026-05-08) ===
The Lovász problem remains open in general. Since 2007, significant partial results have been established: all Kneser graphs (except the Petersen graph) are Hamiltonian (Merino–Mütze–Namrata, STOC 2023), and the best-known lower bound on cycle length in connected vertex-transitive graphs has been improved to $\Omega(n^{13/21})$ (Groenland et al., 2024). A 2024 preprint claims a proof for the odd-order case, but it has not appeared in a peer-reviewed venue. The full conjecture—does every connected vertex-transitive graph have a Hamiltonian path?—remains open.
- Arturo Merino, Torsten Mütze, Namrata (2023), Kneser graphs are Hamiltonian [arXiv:2212.03918] (partial): Proves that all Kneser graphs $K(n,k)$ admit a Hamilton cycle, with the sole exception of the Petersen graph $K(5,2)$, resolving a special case of the Lovász conjecture for this infinite family of vertex-transitive graphs.
- Misa Nakanishi (2024), Proof of Lovász conjecture for odd order [arXiv:2407.00646] (partial): Claims to prove that every connected vertex-transitive graph with an odd number of vertices is Hamiltonian (i.e., has a Hamilton cycle), by showing such graphs possess a 2-factor consisting of an odd number of odd cycles of equal length; not yet peer-reviewed.
- Carla Groenland, Sean Longbrake, Raphael Steiner, Jérémie Turcotte, Liana Yepremyan (2025), Longest cycles in vertex-transitive and highly connected graphs [arXiv:2408.04618] (partial): Proves every connected vertex-transitive graph on $n \geq 3$ vertices contains a cycle of length at least $\Omega(n^{13/21})$, improving the longstanding $\Omega(n^{3/5})$ bound due to DeVos.
- Benjamin Bedert, Nemanja Draganić, Alp Müyesser, Matías Pavez-Signé (2026), The Lovász conjecture holds for moderately dense Cayley graphs [arXiv:2603.08675] (partial): Proves that every large connected $n$-vertex Cayley graph with degree $d \geq n^{1-c}$ (for an absolute constant $c > 0$) has a Hamilton cycle, extending the previously known linear-degree threshold without using Szemerédi's regularity lemma.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): A self-contained argument proves the Hamiltonian-path assertion for every connected vertex-transitive graph of order p, 2p, or 3p, where p is prime. Caveats: This is a restricted-order result with no novelty claim; the unrestricted conjecture is not resolved.
