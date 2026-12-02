```json
{
  "verdict": "already_resolved",
  "confidence": "high",
  "one_line": "For every tree on n ≥ 2 vertices, r(T,T) ≤ 2n−2 is the two-colour case of Theorem 2 in David R. Wood’s The Erdős–Sós Theorem.",
  "would_publish": false,
  "caveats": "The hypothesis n ≥ 2 is necessary: r(K₁,K₁) = 1, whereas 2n−2 = 0 for n = 1.",
  "status_check": "solved",
  "status_sources": [
    "David R. Wood, The Erdős–Sós Theorem, arXiv:2609.17877, §1, Theorem 2.",
    "Tom Adamczewski and Thomas F. Bloom, FrontierMath Erdős, arXiv:2609.25050, Appendix B.4, Theorem 4."
  ],
  "new_relative_to": ""
}
```

David R. Wood’s September 15, 2026 preprint *The Erdős–Sós Theorem* states the Ramsey bound explicitly: **Theorem 2** gives \(R(T;q)\le q(n-2)+2\) for every tree \(T\) on \(n\ge2\) vertices and every number of colours \(q\ge1\). Taking \(q=2\) gives exactly \(r(T,T)\le 2n-2\), with no restriction on the tree’s degree. ([arxiv.org](https://arxiv.org/html/2609.17877))

The underlying breakthrough already predated the September 10 review: Tom Adamczewski and Thomas F. Bloom’s *FrontierMath Erdős*, submitted September 6, 2026, records GPT-6 Astra’s proof of the Erdős–Sós conjecture in Appendix B.4, Theorem 4. ([arxiv.org](https://arxiv.org/abs/2609.25050))