```json
{
  "verdict": "already_resolved",
  "confidence": "high",
  "one_line": "Santos, Stein and Williams proved the full arc-density conjecture in Theorem 6.1 of arXiv:2609.09142v2.",
  "would_publish": false,
  "caveats": "The standard digraph convention allows opposite arcs but excludes loops and repeated arcs in the same direction.",
  "status_check": "solved",
  "status_sources": [
    "Giovanne Santos, Maya Stein and Ella Williams, Are trees really just butterflies in disguise?, arXiv:2609.09142v2, §6, Theorem 6.1.",
    "Oliver Riordan and Alex Scott, A short proof of the Erdős–Sós Conjecture, arXiv:2609.15893v3, §2, deduction of Conjecture 3 after Theorem 8.",
    "Bryce Frederickson, Erdős-Sós via random cyclic orderings, arXiv:2609.21159v2, Theorem 1.2, proved in §2."
  ],
  "new_relative_to": ""
}
```

**The conjecture was proved in September 2026.** Although the abstract of Santos, Stein and Williams describes an approximate result, §6 of their September 9 version adapts GPT‑6 Astra’s counting argument to prove the exact bound. Theorem 6.1 states that an \(n\)-vertex digraph with more than \((m-1)n\) arcs contains every antidirected tree with \(m\) arcs. A tree of order \(k\) has \(m=k-1\) arcs, so the threshold is precisely \(|A(D)|>(k-2)|V(D)|\), with no balance or degree restriction. ([arxiv.org](https://arxiv.org/pdf/2609.09142))

Riordan and Scott derive the same bound directly in vertex notation immediately after Theorem 8. Frederickson gives another proof using random cyclic orderings; his Theorem 1.2 explicitly allows the host to contain both directions of an edge. ([arxiv.org](https://arxiv.org/pdf/2609.15893))