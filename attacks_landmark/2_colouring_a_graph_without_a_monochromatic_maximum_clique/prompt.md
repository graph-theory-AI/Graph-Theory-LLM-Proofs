Attack the following open graph-theory problem.

Catalog id: 2_colouring_a_graph_without_a_monochromatic_maximum_clique
Title: 2-colouring a graph without a monochromatic maximum clique
Source: OpenProblemGarden (http://www.openproblemgarden.org/op/2_colouring_a_graph_without_a_monochromatic_maximum_clique); importance: Medium
Attributed to: Hoang, Chinh T., McDiarmid, Colin (2013)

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
Conjecture If $ G $ is a non-empty graph containing no induced odd cycle of length at least $ 5 $ , then there is a $ 2 $ -vertex colouring of $ G $ in which no maximum clique is monochromatic.

=== Context ===
A $ 2 $ -division of a graph $ G $ is a partitioning of $ G $ into two subgraphs, neither of which contains a maximum clique. It is known that every perfect graph admits a $ 2 $ -division. Thus, by the Strong Perfect Graph Theorem [CRS], a graph which does not contain an induced copy of an odd cycle of length at least $ 5 $ or its complement has a $ 2 $ -division. Hoàng and McDiarmid [HMcD] also prove that a claw-free graph admits a 2-division if and only if it does not contain an induced odd cycle of length at least $ 5 $ . The conjecture says that this holds for all graphs. This problem was featured as unsolved problem #49 in Bondy and Murty's book "Graph Theory" [BM]. See also a posting on the American Institute of Mathematics website, contributed by Bruce Reed.

=== Literature review (status `partial`, as of 2026-05-07) ===
The Hoàng–McDiarmid conjecture that every odd-hole-free graph admits a 2-division (a vertex partition into two parts each missing a maximum clique) remains open in full generality. Since 2013, several restricted classes of odd-hole-free graphs have been proved to be 2-divisible (the hereditary strengthening): notably (banner, odd hole)-free graphs (Hoàng, 2018), (P₅, C₅)-free graphs (Chudnovsky–Sivaraman, 2019), and graphs forbidding an odd hole together with a dart, racket, or bull (Dong–Song–Xu, 2022). All of these are partial results; no proof covering all odd-hole-free graphs has appeared.
- Chính T. Hoàng (2018), On the structure of (banner, odd hole)-free graphs [arXiv:1510.02324] (partial): Proves that (banner, odd hole)-free graphs are perfectly divisible (a property stronger than 2-divisibility), verifying the conjecture for this class.
- Maria Chudnovsky, Vaidy Sivaraman (2019), Perfect divisibility and 2-divisibility [arXiv:1704.06667] (partial): Proves that (P₅, C₅)-free graphs are 2-divisible, and that bull-free graphs that are also odd-hole-free or P₅-free are perfectly divisible, advancing the conjecture for these classes.
- Wei Dong, Jia-lei Song, Bao-gang Xu (2022), 2-divisibility of Some Odd Hole Free Graphs [10.1007/s10255-022-1110-8] (partial): Proves that {odd hole, H}-free graphs are 2-divisible where H is a dart, a racket, or a bull, verifying the conjecture for three new families of odd-hole-free graphs.
- Chính T. Hoàng (2025), On the structure of (dart, odd hole)-free graphs [arXiv:2504.20422] (partial): Gives a structural decomposition of (dart, odd hole)-free graphs and a new proof that they are 2-divisible, and further proves they are perfectly divisible.

=== Earlier attempts by language models (unverified) ===
- gpt-6-astra (2026-09-16): verdict partial (high): The conjecture holds for odd-hole-free K4-free graphs whose deletion of some induced complement of C7 leaves a disjoint union of cliques. Caveats: The general conjecture is not resolved; novelty of this special case has not been checked. Graphs with no edges are excluded.
- gpt-6-astra (2026-09-16): verdict partial (high): I prove that every four-colouring of an induced seven-antihole extends over a 2-choosable remainder in a (K4,C5)-free graph, giving a restricted case that includes arbitrary forest remainders. Caveats: The full conjecture remains unresolved here; novelty of the extension theorem has not been checked, and the substantive statement excludes edgeless graphs.
