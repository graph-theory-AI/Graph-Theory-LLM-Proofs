```json
{
  "verdict": "already_resolved",
  "confidence": "high",
  "one_line": "Jonathan A. Noel’s 14-vertex counterexample disproves Iradmusa’s ratio inequality for r = 2 and s = 3.",
  "would_publish": false,
  "caveats": "",
  "status_check": "disproved",
  "status_sources": [
    "Jonathan A. Noel, The Partial List Colouring Conjecture is False, arXiv:2609.23291v1 (September 20, 2026), Theorem 1.1 and Section 2."
  ],
  "new_relative_to": ""
}
```

Theorem 1.1 of Jonathan A. Noel’s *The Partial List Colouring Conjecture is False* gives a 14-vertex graph \(G\) with \(\chi_\ell(G)=3\) and a 2-list assignment from which at most 9 vertices can be properly colored. Section 2 gives the construction and proof. Noel credits ChatGPT 6 Astra Ultra with finding the counterexample and states that he checked the argument. ([arxiv.org](https://arxiv.org/html/2609.23291v1))

That single assignment gives \(\lambda_2(G)\le 9\), whereas 3-choosability gives \(\lambda_3(G)=14\). Thus
\[
\frac{\lambda_2(G)}{2}\le \frac92 < \frac{14}{3}=\frac{\lambda_3(G)}{3}.
\]
This violates Iradmusa’s inequality in precisely its Albertson–Grossman–Haas special case, \(s=\chi_\ell(G)\). ([ajc.maths.uq.edu.au](https://ajc.maths.uq.edu.au/pdf/46/ajc_v46_p019.pdf))