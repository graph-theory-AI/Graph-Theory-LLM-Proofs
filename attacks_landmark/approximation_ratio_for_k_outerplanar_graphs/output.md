```json
{
  "verdict": "already_resolved",
  "confidence": "high",
  "one_line": "Both problems admit a constant-factor approximation for each fixed width, but a single polynomial-time constant-factor approximation independent of width would put NP in deterministic quasipolynomial time.",
  "would_publish": false,
  "caveats": "The negative status refers to the review's width-independent claim with uniform polynomial running time and no capacity violation; it does not rule out running times that are polynomial only after fixing the width.",
  "status_check": "disproved",
  "status_sources": [
    "Julia Chuzhoy, David Hong Kyun Kim, and Rachit Nimavat, Almost Polynomial Hardness of Node-Disjoint Paths in Grids, DOI 10.4086/toc.2021.v017a006, Theorem 1.2, p. 6.",
    "Cédric Bentz, Disjoint paths in sparse graphs, DOI 10.1016/j.dam.2009.03.009, Section 6.",
    "Chandra Chekuri, Guyslain Naves, and F. Bruce Shepherd, Maximum Edge-Disjoint Paths in k-sums of Graphs, arXiv:1303.4897, Theorem 1.1.",
    "Alina Ene, Matthias Mnich, Marcin Pilipczuk, and Andrej Risteski, On Routing Disjoint Paths in Bounded Treewidth Graphs, DOI 10.4230/LIPIcs.SWAT.2016.15, Theorem 2.",
    "Naveen Garg, Vijay V. Vazirani, and Mihalis Yannakakis, Primal-Dual Approximation Algorithms for Integral Flow and Multicut in Trees, DOI 10.1007/BF02523685, Proposition 6.1.",
    "Chandra Chekuri, Guyslain Naves, Joseph Poremba, and F. Bruce Shepherd, Uncrossed Multiflows and Applications to Disjoint Paths, DOI 10.4230/LIPIcs.APPROX/RANDOM.2026.12, Corollary 4 and Section 4.2."
  ],
  "new_relative_to": ""
}
```

**Width-independent factor: no, under the stated complexity assumption.** The result missing from the May 8, 2026 review is Chuzhoy–Kim–Nimavat’s Theorem 1.2. Despite the paper’s title, this theorem is explicitly about **edge-disjoint** paths. For every fixed \(0<\varepsilon<1\), it rules out a polynomial-time \(2^{O((\log n)^{1-\varepsilon})}\)-approximation for MaxEDP even on \(n\)-vertex wall graphs, unless \(\mathrm{NP}\subseteq\mathrm{DTIME}(n^{\mathrm{polylog}\,n})\). Every wall is planar, hence \(k\)-outerplanar for some \(k\), and has finite treewidth. A single polynomial-time algorithm with an absolute constant factor for either graph family would therefore work on all the hard instances. This is hardness relative to the **integer optimum**, not an LP-gap argument. ([theoryofcomputing.org](https://theoryofcomputing.org/articles/v017a006/v017a006.pdf))

The same walls rule out a constant factor for **MaxIMF**, even though it permits several units for one commodity. With unit capacities and maximum degree three, at most three units can leave a commodity’s source. Keeping one path per used commodity thus turns a \(C\)-approximation for MaxIMF into a \(3C\)-approximation for MaxEDP on the same wall. ([drops.dagstuhl.de](https://drops.dagstuhl.de/storage/00lipics/lipics-vol392-approx-random2026/html/LIPIcs.APPROX-RANDOM.2026.12/LIPIcs.APPROX-RANDOM.2026.12.html))

**Fixed width: yes, unconditionally.** Bentz’s original question in §6 concerns the integrality gap on bounded-width classes. Chekuri–Naves–Shepherd proved it bounded for each fixed treewidth \(r\); Ene–Mnich–Pilipczuk–Risteski improved the capacity-respecting rounding factor to \(O(r^3)\). Since a \(k\)-outerplanar graph has treewidth at most \(3k-1\), this gives \(O(k^3)\). For uncapped MaxIMF, take an optimal fractional path flow of polynomial support, reserve the integer part on each path, and create one unit request for each nonzero remainder. The remainders form a feasible MaxEDP fractional solution on the residual capacities, so the same rounding factor applies. In contrast, when the width varies, Garg–Vazirani–Yannakakis’s Proposition 6.1 already gives an unbounded natural-LP gap on planar graphs. ([cedric.cnam.fr](https://cedric.cnam.fr/~bentzc/Files/DAM_GO6.pdf))

I also checked post-review arXiv searches for MaxEDP and integer multiflow, papers citing the treewidth results, and the OpenAI mathematics manuscript index. The relevant 2026 result, Chekuri–Naves–Poremba–Shepherd’s Corollary 4, gives an absolute factor under an additional **pairwise-planarity condition on the demands**. Planarity of the supply graph alone is not that condition. ([drops.dagstuhl.de](https://drops.dagstuhl.de/storage/00lipics/lipics-vol392-approx-random2026/html/LIPIcs.APPROX-RANDOM.2026.12/LIPIcs.APPROX-RANDOM.2026.12.html))