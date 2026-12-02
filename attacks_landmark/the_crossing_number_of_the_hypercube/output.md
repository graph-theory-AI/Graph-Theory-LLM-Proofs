```json
{
  "verdict": "already_resolved",
  "confidence": "high",
  "one_line": "Yang, Wang, Wang, and Zhou proved that the limsup of cr(Q_d)/4^d is at most 26695/172032, strictly below 5/32.",
  "would_publish": false,
  "caveats": "Their upper bound rules out the proposed limit without determining the true asymptotic constant.",
  "status_check": "disproved",
  "status_sources": [
    "Yuansheng Yang, Guoqing Wang, Haoli Wang, and Yan Zhou, Disproof of a conjecture by Erdős and Guy on the crossing number of hypercubes, Journal of Graph Theory 100 (2022), 389–434, DOI: 10.1002/jgt.22787; arXiv:1201.4700v5, Theorem 1.1 and Section 4."
  ],
  "new_relative_to": ""
}
```

The May 8, 2026 review missed that **the improvement is in the coefficient of \(4^d\)**. In Theorem 1.1 and the comparison on page 38 of arXiv:1201.4700v5, Yang, Wang, Wang, and Zhou show that for every \(d\ge 13\), the Erdős–Guy count \(\frac{5}{32}4^d-\lfloor(d^2+1)/2\rfloor 2^{d-2}\) exceeds the number of crossings in their drawing by more than \(\frac{185}{172032}4^d\). ([onlinelibrary.wiley.com](https://onlinelibrary.wiley.com/doi/abs/10.1002/jgt.22787))

Since \(\operatorname{cr}(Q_d)\) is at most the number of crossings in that drawing, it follows that
\[
\limsup_{d\to\infty}\frac{\operatorname{cr}(Q_d)}{4^d}
\le \frac{5}{32}-\frac{185}{172032}
=\frac{26695}{172032}<\frac{5}{32}.
\]
Thus the published construction disproves the **limit conjecture itself**, not only the exact formula. ([arxiv.org](https://arxiv.org/pdf/1201.4700))