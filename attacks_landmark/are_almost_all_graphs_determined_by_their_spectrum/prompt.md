Attack the following open graph-theory problem.

Catalog id: are_almost_all_graphs_determined_by_their_spectrum
Title: Are almost all graphs determined by their spectrum?
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/are_almost_all_graphs_determined_by_their_spectrum); importance: High
Attributed to: ? (2013)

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
Problem Are almost all graphs uniquely determined by the spectrum of their adjacency matrix?

=== Context ===
We say that two non-isomorphic graphs are cospectral if their adjacency matrices have the same spectrum (counted with multiplicity). A graph is spectrally determined if no other graphs are cospectral to it. It is unclear to me (M. DeVos) how to attribute this problem, but it was considered already in the 1950's and resonates with the famous problem "Can you hear the shape of a drum?" ([vDH]). A priori, it might seem plausible for all graphs to be spectrally determined.. but this is false. The smallest counterexample is the cospectral pair given by $ K_{1,4} $ and the graph obtained from $ C_4 $ by adding an isolated vertex. Some rich families of cospectral graphs are provided by strongly regular graphs, since any two strongly regular graphs with the same parameters will be cospectral. For the special case of trees, Schwenk proved almost all trees are not spectrally determined. This was sharpened by Godsil and Mckay who showed that almost every tree $ T $ has a cospectral graph $ T' $ so that in addition the complements of $ T $ and $ T' $ are cospectral. Furthermore, an operation called Godsil-Mckay Switching defined by these authors gives a powerful tool to produce general graphs which are cospectral. On the flip side, we seem to have a lack of good tools to prove that a given graph is spectrally determined.

=== Literature review (status `partial`, as of 2026-05-08) ===
The van Dam–Haemers conjecture that almost all graphs are determined by their adjacency spectrum remains open. The most significant post-posting advance is Koval and Kwan (2024), who proved that at least $e^{cn}$ unlabeled $n$-vertex graphs are determined by their spectrum, breaking the longstanding $e^{c\sqrt{n}}$ barrier but still far short of the conjectured density $\sim 2^{n(n-1)/2}/n!$. A 2026 preprint by Xiang constructs a 'natural' graph matrix (derived from the adjacency matrix) whose spectrum determines random graphs up to isomorphism, resolving a related 2003 question of van Dam and Haemers for a different matrix; and a separate 2026 preprint shows sparse (Erdős–Rényi) graphs are typically NOT determined by their adjacency spectrum, due to pendant-tree obstructions.
- Illya Koval, Matthew Kwan (2024), Exponentially Many Graphs Are Determined By Their Spectrum [arXiv:2309.09788] (partial): Proves that the number of DS $n$-vertex graphs is at least $e^{cn}$ for an absolute constant $c>0$, improving the prior sub-exponential ($e^{c\sqrt{n}}$) bound and answering a question of van Dam and Haemers about exponential lower bounds.
- Ziqing Xiang (2026), Natural graph spectra [arXiv:2602.00936] (partial): Constructs a natural graph matrix (derived from the adjacency matrix via a double-algebra framework) whose spectrum determines random graphs up to isomorphism, affirmatively answering a 2003 question of van Dam and Haemers — but for a different matrix, not the adjacency matrix itself.
- Nils Van de Berg, Alexander Van Werde (2026), Are sparse graphs typically determined by their spectrum? [arXiv:2602.22757] (partial): Shows that the giant component of Erdős–Rényi graphs with small average degree is typically cospectral (due to pendant trees), so sparse graphs are generally NOT determined by their adjacency spectrum, while providing evidence that removing pendant trees (passing to the 2-core) restores spectral determination.
- Igal Sason, Noam Krupnik, Suleiman Hamud, Abraham Berman (2025), On Spectral Graph Determination [arXiv:2412.20775] (survey): Comprehensive survey of classical and recent advances on spectral characterization of graphs, covering cospectral constructions, DS graph families, and Haemers' conjecture.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): With high probability, any orthogonal conjugation supported on at most n/2 - 3n/log n vertices that produces another graph is just a relabelling. Caveats: Only localized similarities are excluded; globally supported cospectral mates remain uncontrolled, and novelty is not claimed.
