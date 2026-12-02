```json
{
  "verdict": "already_resolved",
  "confidence": "high",
  "one_line": "Oporowski disproved the conjecture as stated in 1990, and Krill later gave a counterexample at every uncountable cardinality.",
  "would_publish": false,
  "caveats": "These counterexamples do not settle the conjecture for countably infinite graphs.",
  "status_check": "disproved",
  "status_sources": [
    "Bogdan Oporowski, A counterexample to Seymour's self-minor conjecture, Journal of Graph Theory 14 (1990), 521–524, DOI: 10.1002/jgt.3190140502.",
    "Thilo Krill, The Erdős-Pósa property for infinite graphs, arXiv:2411.02561, Theorem 1.12.",
    "Agelos Georgakopoulos, On better-quasi-ordering under graph minors, arXiv:2510.19285, Corollary 4.7."
  ],
  "new_relative_to": ""
}
```

**The conjecture as stated is false.** Oporowski constructed a graph on \(2^{\aleph_0}\) vertices that is not isomorphic to any proper minor of itself. His paper identifies the disproved assertion in §1, p. 521, first paragraph. The result appeared in November 1990, before the Open Problem Garden posting of May 22, 2007. ([onlinelibrary.wiley.com](https://onlinelibrary.wiley.com/cms/asset/95617ade-f44a-4704-82d2-8c06c08ff8ff/jgt.3190140502.fp.png))

A strengthening omitted from the supplied review also predates it: Krill’s Theorem 1.12 gives a counterexample for **every** uncountable cardinal \(\kappa\). In fact, for his graph, every self-minor model has branch set \(B_v=\{v\}\) at every vertex \(v\); even a model using a nontrivial contraction is impossible. See §4, pp. 9–10. ([arxiv.org](https://arxiv.org/pdf/2411.02561))

The **countably infinite** version is a separate question. Georgakopoulos proves the rayless case in §4.1, Corollary 4.7. I searched for post–May 8, 2026 arXiv work using “self-minor” and “proper minor of itself,” for papers citing Oporowski or arXiv:2510.19285, and in the `openai/math` research index. As of November 30, 2026, I found no subsequent result settling the general countable case. ([arxiv.org](https://arxiv.org/pdf/2510.19285))