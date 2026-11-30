```json
{
  "verdict": "already_resolved",
  "confidence": "high",
  "one_line": "Jaeger's conjecture is false: two explicit bridgeless cubic graphs on 52 vertices admit no Petersen coloring.",
  "would_publish": false,
  "caveats": "The 52-vertex counterexamples are not proved to have minimum order.",
  "status_check": "disproved",
  "status_sources": [
    "Jan Goedgebeur, Jorik Jooken, Edita Máčajová, Davide Mattiolo, Giuseppe Mazzuoccolo, and Nikolay Ulyanov, Disproving the Petersen Coloring Conjecture: Theoretical Analysis and an Infinite Family of Counterexamples, arXiv:2608.10028v4, §3, Theorem 6 and Figures 6 and 8; §4, Theorem 8.",
    "Bryce Putman, A 112-Vertex Counterexample to the Petersen Coloring Conjecture, arXiv:2608.10012, Theorem 1.1 and §5."
  ],
  "new_relative_to": ""
}
```

**The conjecture had already been disproved before the September 6, 2026 review.** On August 8, 2026, Bryce Putman gave a simple connected bridgeless cubic graph on 112 vertices with neither a Petersen coloring nor a normal 5-edge-coloring. Theorem 1.1 states the result; §5 reports the checked unsatisfiability certificates for both formulations. Putman credits OpenAI language models for assistance with the discovery and search. ([arxiv.org](https://arxiv.org/pdf/2608.10012))

A disproof that does not depend on a SAT computation appears in the **September 30, 2026** version of Goedgebeur et al. In §3, **Theorem 6** proves that the 52-vertex graph in Figure 6 has no Petersen coloring. The paragraph following the proof shows that the same argument applies to the second graph in Figure 8. Theorem 8 also gives cyclically 4-edge-connected counterexamples of girth five for every even order \(n\ge 60\). Since Petersen colorability and the existence of a cycle-continuous map to the Petersen graph are equivalent for cubic graphs, either 52-vertex example refutes both formulations in the question. ([arxiv.org](https://arxiv.org/abs/2608.10028v4))