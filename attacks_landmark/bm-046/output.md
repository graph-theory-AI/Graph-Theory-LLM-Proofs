```json
{
  "verdict": "already_resolved",
  "confidence": "high",
  "one_line": "Liu and Meng disproved the conjecture for r = 3 and k = 7.",
  "would_publish": false,
  "caveats": "The cited disproof is an arXiv preprint.",
  "status_check": "disproved",
  "status_sources": [
    "Chenghua Liu and Boning Meng, A disproof of the El-Zahar–Erdős conjecture, arXiv:2611.24735v1 (November 18, 2026), Theorem 1, p. 1."
  ],
  "new_relative_to": ""
}
```

Theorem 1 of Liu and Meng gives, for every \(d\ge 1\) and \(g\ge 4\), a graph \(G\) of girth at least \(g\) with \(\chi(G)\ge d\) such that in every anticomplete pair \(A,B\), at least one of \(G[A]\) and \(G[B]\) is 6-colorable. The authors credit GPT-6.2 Astra with assistance in constructing the counterexample and developing its proof. ([arxiv.org](https://arxiv.org/pdf/2611.24735))

Taking \(g=4\) rules out a triangle. The 6-color bound rules out an induced disjoint union of two 7-chromatic graphs, since their vertex sets would be an anticomplete pair. As \(d\) is arbitrary, **no finite threshold \(f(3,7)\) exists**. ([arxiv.org](https://arxiv.org/html/2611.24735v1))