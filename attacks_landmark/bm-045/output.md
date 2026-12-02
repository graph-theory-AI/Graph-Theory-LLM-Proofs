```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I prove the prescribed split when every independent triple meets a fixed edge, and, if both target chromatic numbers are at least three, when every independent triple meets any fixed set of two vertices.",
  "would_publish": false,
  "caveats": "The general conjecture remains open; the novelty comparison is limited to the sources located.",
  "status_check": "open",
  "status_sources": [
    "Zi-Xia Song, The Erdős-Lovász Tihany Conjecture holds for all even-hole-free graphs, arXiv:2607.20376",
    "Sean Longbrake and Juvaria Tariq, Some Cases of the Erdős-Lovász Tihany Conjecture for Claw-free Graphs, arXiv:2406.15164",
    "Maria Chudnovsky, Alexandra Fradkin and Matthieu Plumettaz, On the Erdős-Lovász Tihany Conjecture for Claw-Free Graphs, arXiv:1309.1020",
    "József Balogh, Alexandr V. Kostochka, Noah Prince and Michael Stiebitz, The Erdős-Lovász Tihany conjecture for quasi-line graphs, DOI:10.1016/j.disc.2008.11.016"
  ],
  "new_relative_to": "Balogh–Kostochka–Prince–Stiebitz, Theorem 1.3, proves all splits when there are no independent triples. Theorem 1 below allows a two-vertex transversal of those triples. Chudnovsky–Fradkin–Plumettaz, Lemma 5.4, treats a related clique-transversal hypothesis under claw-freeness and gives a clique of bounded rather than prescribed order."
}
```

## Phase 1 — Status as of November 30, 2026

I found **no general proof or counterexample, and no post–September 10 paper establishing a new family of splits**. I searched for the conjecture by name, for “double-critical graph” and “\((s,t)\)-splittable” with September–November 2026 date restrictions, and for papers citing Song or Longbrake–Tariq by title and identifier. I also checked the OpenAI mathematics result index for “Tihany” and “double-critical,” and searched AI work on Erdős problem 628. A September 29 agent report gives finite checks on named and sampled graphs, not a proof for a new parameter pair. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

Two corrections to the supplied review matter for the attack. **The case \(k_1=2\) is not settled for arbitrary \(k_2\)**: it is the double-critical graph problem. The unrestricted pairs verified in the papers, up to interchanging the parts, are \((2,2),(2,3),(2,4),(3,3),(3,4),(3,5)\). Nor did Chudnovsky–Fradkin–Plumettaz settle all prescribed splits for claw-free graphs: their theorem gives a Tihany clique of order at most five. Longbrake–Tariq prove additional prescribed cases. Song’s July 22, 2026 preprint does establish the even-hole-free result, in Theorem 1.5, via the stronger Theorem 1.4. ([arxiv.org](https://arxiv.org/html/2607.20376v1))

## Phase 2 — An extension of the independence-number-two theorem

Write \(2\le s\le t\) and \(k=s+t-1\). It suffices to find disjoint vertex sets inducing chromatic numbers **at least** \(s,t\): deleting vertices one at a time then attains the exact targets, since one deletion lowers chromatic number by at most one.

**Theorem 1.** Suppose \(\omega(G)<\chi(G)=k\), and there is a set \(X\) of at most two vertices such that \(\alpha(G-X)\le2\).

1. If \(s\ge3\), then \(G\) is \((s,t)\)-splittable.
2. If \(X\) is a clique, then \(G\) is \((s,t)\)-splittable also for \(s=2\).

Thus deleting **one arbitrary vertex**, or **the endpoints of one edge**, may suffice to put the graph in the independence-number-two class; the conjecture still holds for the original graph. For comparison, the full-split result of Balogh–Kostochka–Prince–Stiebitz assumes \(\alpha(G)=2\). The related clique-deletion result in Lemma 5.4 of Chudnovsky–Fradkin–Plumettaz assumes claw-freeness. ([citeseerx.ist.psu.edu](https://citeseerx.ist.psu.edu/document?doi=2fe18c26e1e2f128a22a843d148b1381e78b4d9f&repid=rep1&type=pdf))

**Proof.** Take a counterexample of minimum order over the pairs and hypotheses of the theorem. It is vertex-critical: otherwise a proper induced subgraph with the same chromatic number is a smaller counterexample, using its intersection with \(X\). In particular \(\delta(G)\ge k-1\).

We first justify the order bound
\[
|V(G)|\ge 2k-1. \tag{1}
\]
By Gallai’s theorem, a vertex-critical graph violating (1) is a nontrivial complete join \(P\vee R\). Chromatic and clique numbers are additive across a complete join, so we may choose \(P\) with \(\chi(P)=r>\omega(P)\); in particular \(r\ge3\). ([pagesperso.g-scop.grenoble-inp.fr](https://pagesperso.g-scop.grenoble-inp.fr/~stehlikm/papers/Ste03.pdf))

Choose targets \(a\le s,\ b\le t\) for \(P\) with \(a+b=r+1\). If \(s=2\), use \(a=2,b=r-1\); the exceptional set in \(P\) is still a clique. If \(s\ge3\) and \(r\ge5\), choose \(a,b\ge3\), possible since \(6\le r+1\le s+t\). In these cases minimality gives the split in \(P\). For \(s\ge3\) and \(r=3,4\), use the known pairs \((2,2),(2,3)\), respectively. Finally group the color classes of an optimal coloring of \(R\) into bundles of \(s-a\) and \(t-b\) classes. Each bundle has exactly its indicated chromatic number, since otherwise the coloring of \(R\) could be improved. Adding the bundles to the respective sides of \(P\) gives the split in \(G\). This proves (1). ([arxiv.org](https://arxiv.org/html/2607.20376v1))

If \(s=2\), extend \(X\), if necessary, to the endpoints of an edge; this is possible by the minimum degree bound. The remaining graph has independence number at most two and at least \(2k-3=2t-1\) vertices, so needs at least \(t\) colors. This proves part 2.

Henceforth \(s\ge3\). Enlarge \(X\) to size two and put \(H=G-X\), so \(|H|\ge2k-3\). For \(s=3\), a vertex \(x\in X\) has at least \(k-2\ge3\) neighbors in \(H\). Two of them are adjacent, giving a triangle through \(x\). Its deletion leaves at least \(2k-5=2t-1\) vertices of \(H\), enough for the other side.

Now let \(s\ge4\). If \(H\) contains an \(s\)-clique, deleting it leaves at least
\[
2k-3-s=2t+s-5\ge2t-1
\]
vertices of \(H\), and again we are done. The point is to handle the case **with no \(s\)-clique**, where neither side has an immediate clique certificate.

Take exactly \(2k-3\) vertices of \(H\), and let \(F\) be the complement of the graph they induce. Then \(F\) is triangle-free and \(\alpha(F)\le s-1\). In particular \(\Delta(F)\le s-1\), since each neighborhood in \(F\) is independent. Some vertex \(x\) has two distinct neighbors \(y,z\): otherwise \(F\) is a matching plus isolated vertices and has an independent set of size at least \(\lceil(2k-3)/2\rceil\ge s\).

Partition \(V(F)\) into \(A,B\) of sizes \(2s-2,2t-3\), respectively, subject to
\[
N_F(y)\cup N_F(z)\subseteq A,\qquad N_F(x)\subseteq B .
\]
These requirements are compatible. The two prescribed sets are disjoint by triangle-freeness; the first has size at most \(2s-3\), since both neighborhoods contain \(x\), and the second has size at most \(s-1\). The required part sizes sum to \(|F|\), so the partition can be filled arbitrarily.

In the **original** graph, \(x\) is universal in \(G[A]\), and \(y,z\) are adjacent universal vertices in \(G[B]\). All other color classes have size at most two. Consequently
\[
\chi(G[A])\ge1+\left\lceil\frac{2s-3}{2}\right\rceil=s,\qquad
\chi(G[B])\ge2+\left\lceil\frac{2t-5}{2}\right\rceil=t.
\]
This contradicts nonsplittability and proves the theorem. \(\square\)

The boundary of this argument is precise. For \(s=2\) and **nonadjacent** exceptional vertices, \(X\) itself cannot serve as the edge. In the indecomposable critical case, if \(n\ge2k\), an edge from \(X\) to \(H\) still leaves at least \(2k-3\) vertices of \(H\). Thus the remaining two-exception case is concentrated at \(n=2k-1\), where this count is short by one vertex.

## A fractional obstruction for arbitrary graphs

There is also a restriction not requiring a small exceptional set. Write \(\chi_f\) for the fractional chromatic number.

**Theorem 2.** Suppose \(\omega(G)<\chi(G)=k\) and \(G\) contains an \(s\)-clique. If
\[
\chi_f(G)>k-\frac{s}{2},
\]
then some \(s\)-clique \(Q\) satisfies \(\chi(G-Q)\ge k-s+1\). In particular a noncomplete double-critical \(k\)-chromatic graph would have to satisfy \(\chi_f(G)\le k-1\).

**Proof.** Take optimal fractional-clique weights \(w(v)\ge0\): their sum is \(\chi_f(G)\), and every independent set has weight at most one. Choose a **minimum-weight \(s\)-clique** \(Q\). ([cambridge.org](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/78CBB88EC47B8F258F4B0F05B626552F/S2050509416000281a.pdf/div-class-title-dichromatic-number-and-fractional-chromatic-number-div.pdf))

Suppose \(\chi(G-Q)<k-s+1\); then \(\chi(G-Q)=k-s\). In any optimal coloring of \(G-Q\), each color class contains a vertex complete to \(Q\). Otherwise that class could be recolored using the \(s\) colors of \(Q\), giving a \((k-1)\)-coloring of \(G\). Since \(G\) has no \(K_k\), the common neighborhood of \(Q\) therefore contains two nonadjacent vertices \(u,v\). This is the common-neighborhood argument of Song’s Lemma 2.1. ([arxiv.org](https://arxiv.org/html/2607.20376v1))

For every \(z\in Q\), either \(u\) or \(v\) can replace \(z\) in the clique. Minimality gives \(w(z)\le\min(w(u),w(v))\le1/2\), the last inequality because \(\{u,v\}\) is independent. Thus \(w(Q)\le s/2\). The \(k-s\) color classes outside \(Q\) have total weight at most \(k-s\), proving \(\chi_f(G)\le k-s/2\), a contradiction. \(\square\)

A weaker bound holds **without any \(s\)-clique hypothesis**: every nonsplittable \(G\) under the problem’s assumptions satisfies
\[
\chi_f(G)\le k-\frac23 .
\]
Indeed, take an induced vertex-critical \(k\)-chromatic \(J\). For each \(v\in J\), group a \((k-1)\)-coloring of \(J-v\) into sets \(A,B\) using \(s-1,t-1\) colors. Then \(A\cup\{v\}\) needs \(s\) colors, or \(J\) would be \((k-1)\)-colorable. Nonsplittability implies \(G-(A\cup\{v\})\) is \((t-1)\)-colorable. Together with \(A\), this gives a \((k-1)\)-coloring of **all of \(G-v\)**. Hence \(w(v)\ge\chi_f(G)-(k-1)\) for every \(v\in J\). By the independence-number-two theorem, \(J\) must contain an independent triple, or \(J\) itself supplies the split. Summing the three weight inequalities gives the bound. ([citeseerx.ist.psu.edu](https://citeseerx.ist.psu.edu/document?doi=2fe18c26e1e2f128a22a843d148b1381e78b4d9f&repid=rep1&type=pdf))

## Two explicit families in the large-independence-number regime

**Mycielskians of arbitrary base graphs.** Let the base \(D\) have chromatic number \(r\ge2\). Its Mycielskian has chromatic number \(k=r+1\); each base vertex has a shadow adjacent to all of its original neighbors. In fact the two witnesses can both avoid the apex. ([drops.dagstuhl.de](https://drops.dagstuhl.de/storage/00lipics/lipics-vol379-cp2026/html/LIPIcs.CP.2026.21/LIPIcs.CP.2026.21.html))

Take an optimal coloring of \(D\) and distinguish two classes \(C_1,C_2\). Distribute the remaining \(r-2\) classes in bundles of \(s-2,t-2\), possible since \(s+t=r+2\). To the first bundle add the **originals** of \(C_1\) and the **shadows** of \(C_2\); to the second add the shadows of \(C_1\) and the originals of \(C_2\). These sets are disjoint. On each side just one independent class was replaced by shadows, preserving the graph induced by the corresponding original classes. The two chromatic numbers are therefore exactly \(s,t\). This covers every prescribed pair, not just the \((3,k-2)\) split discussed for iterated Mycielski graphs in the February 2026 manuscript of Santos. That latter split was already known more broadly for triangle-free graphs. ([ai.vixra.org](https://ai.vixra.org/pdf/2602.0026v1.pdf))

**Schrijver and Kneser graphs.** Let \(SG(n,r)\), \(r\ge2\), be the disjointness graph of cyclically stable \(r\)-subsets of \([n]\). Both it and \(KG(n,r)\) have chromatic number \(k=n-2r+2\). The witnesses can themselves be chosen to be induced Schrijver graphs. ([ir.cwi.nl](https://ir.cwi.nl/pub/9898/9898D.pdf))

Start with \(2r-1\) cyclically ordered ground points \(Z\). Insert a block \(P\) of \(s-1\) points into one gap and a block \(R\) of \(t-1\) points into a **different** gap. This gives exactly \(n\) points. Use the stable \(r\)-sets on the restricted cyclic order \(Z\cup P\) for one witness, and those on \(Z\cup R\) for the other. Stability in a restricted order implies stability in the full order. The two induced graphs have chromatic numbers \(s,t\) by Schrijver’s formula. They share no vertex: a common \(r\)-set would lie in \(Z\), and every consecutive pair of \(Z\) remains consecutive in at least one of the two restricted orders. Such a set would therefore be independent in \(C_{2r-1}\), whose independence number is only \(r-1\). The same witnesses work in the containing Kneser graph. ([ir.cwi.nl](https://ir.cwi.nl/pub/9898/9898D.pdf))

None of these results forces a general counterexample to have a small transversal of independent triples, a sufficiently high fractional chromatic number, or one of the explicit constructions. The unrestricted conjecture remains unresolved.