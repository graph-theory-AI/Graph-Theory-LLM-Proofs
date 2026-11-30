```json
{
  "verdict": "already_resolved",
  "confidence": "high",
  "one_line": "The Albertson–Berman conjecture is false: a simple planar triangulation on 31 vertices has no induced forest on more than 15 vertices.",
  "would_publish": false,
  "caveats": "These counterexamples do not refute the separate 5n/8 conjecture for bipartite planar graphs.",
  "status_check": "disproved",
  "status_sources": [
    "Heejae Jung, A 15/31 Counterexample Family to the Albertson-Berman Conjecture, arXiv:2608.17350, Proposition 5.1 and Theorem 1.1.",
    "Mikhail Makarov, A counterexample to the Albertson-Berman conjecture about induced forests in planar graphs, arXiv:2608.13964, Section 5, Theorem 1.",
    "Wouter Cames van Batenburg, Jan Goedgebeur and Jorik Jooken, Counterexamples to the Albertson-Berman conjecture: minimum order, connectivity and an improved ratio bound, arXiv:2608.23260, Section 2, Figure 3 and Theorem 2.5."
  ],
  "new_relative_to": ""
}
```

**The conjecture was disproved in August 2026.** Proposition 5.1 of Heejae Jung’s paper gives a simple plane triangulation whose largest induced forest has exactly 15 vertices. The conjecture requires at least \(\lceil 31/2\rceil=16\). Theorem 1.1 gives the same ratio for arbitrarily large triangulations: \(15k\) vertices in a largest induced forest out of \(31k\). Jung credits GPT-5.6 Sol with helping to find the construction and develop the proof (§8). ([arxiv.org](https://arxiv.org/pdf/2608.17350))

Mikhail Makarov independently constructed a 39-vertex planar graph whose largest induced forest has 19 vertices (§5, Figure 5 and Theorem 1). ([arxiv.org](https://arxiv.org/abs/2608.13964)) Cames van Batenburg, Goedgebeur and Jooken subsequently determined the **minimum counterexample order**: their Figure 3 exhibits a 29-vertex planar graph whose largest induced forest has 14 vertices, and Theorem 2.5 rules out every smaller order. ([arxiv.org](https://arxiv.org/html/2608.23260))