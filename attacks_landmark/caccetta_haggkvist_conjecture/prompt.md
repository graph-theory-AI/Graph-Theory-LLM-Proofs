Attack the following open graph-theory problem.

Catalog id: caccetta_haggkvist_conjecture
Title: Caccetta-Häggkvist Conjecture
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/caccetta_haggkvist_conjecture); importance: Outstanding
Attributed to: Caccetta, L., Häggkvist, Roland (2013)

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
Conjecture Every simple digraph of order $ n $ with minimum outdegree at least $ r $ has a cycle with length at most $ \lceil n/r\rceil $

=== Context ===
It is one of the most famous conjectures in graph theory. It has many alternative formulations and lots of work have been done around it. Many interesting conjectures are related to it. See [Sul]. It is in particular implied by a conjecture of Thomassé and Hoàng-Reed Conjecture . The Caccetta-Häggkvist Conjecture is a generalization of an earlier conjecture of Behzad, Chartrand, and Wall, who conjectured it only for diregular digraphs. Caccetta-H äggkvist Conjecture has been proved for $ r\leq \sqrt{n/2} $ by Shen [She1]. For $ r\geq n/2 $ it is trivial. But already for $ r=n/3 $ , it is still open as well as Behzad-Chartrand-Wall Conjecture Conjecture Every simple $ n $ -vertex digraph with minimum outdegree at least $ r/3 $ and minimum indegree at least $ r/3 $ has a cycle with length at most $ 3 $ . This conjecture would be implied by Seymour's Second Neighbourhood Conjecure . Shen [She2] also proved the following approximate version. Theorem Every simple digraph of order $ n $ with minimum outdegree at least $ r $ has a cycle with length at most $ n/r + 73 $ . Bollobás and Scott [BS] proposed a weighted version of the Caccetta-Häggkvist Conjecture. Conjecture Let $ w:E(D) \rightarrow [0,1] $ be a weight function on the arcs of a digraph $ D $ . If $ \sum_{u\in N^-(v)} w(uv) \geq 1 $ and $ \sum_{u\in N^+(v)} w(vu) \geq 1 $ for all $ v\in V(D) $ , then there is a directed cycle in $ D $ of total weight at least 1. They gave a nice proof that there is a directed path of total weight at least 1.

=== Literature review (status `open`, as of 2026-05-08) ===
The Caccetta-Häggkvist conjecture remains open in its full generality, including the well-known case $r = n/3$ (existence of a directed triangle). Post-2013 work has produced only partial results: improvements on the digraph triangle bound, proofs for restricted classes (e.g., small independence number, forbidden subgraphs), counterexamples to a stronger conjecture of Thomassé, and progress on Aharoni's rainbow generalization (now resolved up to a constant factor and up to an additive constant).
- Yangyang Cheng, Peter Keevash (2024), On the length of directed paths in digraphs [arXiv:2402.16776] (partial): Disproves Thomassé's strengthening of the Caccetta-Häggkvist conjecture for all girth $g \geq 4$ and proves new lower bounds on directed path lengths in digraphs of given minimum out-degree and girth.
- Patrick Hompe, Zishen Qu, Sophie Spirkl (2022), Improved bounds for the triangle case of Aharoni's rainbow generalization of the Caccetta-Häggkvist conjecture [arXiv:2206.10733] (partial): Establishes improved triangle-existence bounds in Aharoni's rainbow generalization of the Caccetta-Häggkvist conjecture, e.g. that $(1.1077, 1/3)$ is triangular and $(1, 0.3988)$ is triangular.
- Patrick Hompe, Sophie Spirkl (2021), Further approximations for Aharoni's rainbow generalization of the Caccetta-Häggkvist conjecture [arXiv:2105.03373] (partial): Proves Aharoni's rainbow version of the Caccetta-Häggkvist conjecture holds when each color class has size $\Omega(k)$, improving the previous $\Omega(k \log k)$ requirement and bringing the result to within a constant factor of the conjecture.
- Patrick Hompe, Tony Huynh (2022), Aharoni's rainbow cycle conjecture holds up to an additive constant [arXiv:2212.05697] (partial): Shows that Aharoni's rainbow generalization of the Caccetta-Häggkvist conjecture holds up to an additive constant: edge-colored graphs with $n$ vertices and $n$ color classes of size at least $r$ contain a rainbow cycle of length at most $n/r + \alpha_r$.
- Xiaozheng Chen, Shanshan Guo, Fei Huang (2023), Short rainbow cycles in edge-colored graphs [arXiv:2311.12302] (partial): Proves that for edge-colored graphs on $n$ vertices with $n$ color classes (each a matching of size 2 or a triangle) of which at least $\alpha n$ have a given form for $\alpha > 1/2$, the graph contains a rainbow cycle of length $O(\log n)$, contributing to Aharoni's rainbow version of the Caccetta-Häggkvist conjecture.

=== Related result in github.com/openai/math ===
OpenAI's proof of Seymour's second-neighbourhood conjecture yields a statement this page lists as open: every $n$-vertex digraph with minimum outdegree and minimum indegree at least $n/3$ has a cycle of length at most 3. It also gives the girth-four case of the Behzad–Chartrand–Wall conjecture: an $r$-regular digraph with no cycle of length at most 3 has at least $3r+1$ vertices. The case $r = n/3$ of the conjecture itself, which bounds only the outdegree, remains open.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): A self-contained proof establishes the conjecture for vertex-transitive digraphs and their nonuniform independent blow-ups, with an optimal order bound for the blow-ups. Caveats: No novelty is claimed; arbitrary digraphs and the general triangle case remain unresolved by this argument.
