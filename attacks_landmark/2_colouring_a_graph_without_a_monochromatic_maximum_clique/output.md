```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Every odd-hole-free graph in which a stable set meets all induced banners, or all induced darts, is 2-divisible.",
  "would_publish": false,
  "caveats": "The general conjecture remains unresolved. As in the original formulation, a 2-division is required only for induced subgraphs with at least one edge.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Chính T. Hoàng and Colin McDiarmid, On the divisibility of graphs, DOI:10.1016/S0012-365X(01)00054-1",
    "Maria Chudnovsky, Neil Robertson, Paul Seymour and Robin Thomas, K4-free graphs with no odd holes, DOI:10.1016/j.jctb.2009.10.001",
    "Chính T. Hoàng, On the structure of (banner, odd hole)-free graphs, arXiv:1510.02324",
    "Wei Dong, Jia-lei Song and Bao-gang Xu, 2-divisibility of Some Odd Hole Free Graphs, DOI:10.1007/s10255-022-1110-8",
    "Chính T. Hoàng, On the structure of (dart, odd hole)-free graphs, arXiv:2504.20422; DOI:10.1007/s00373-026-03056-2",
    "Zijian Deng and Caibing Chang, On the structure of some classes of (P2 ∪ P3)-free graphs, DOI:10.1007/s00373-025-02926-5",
    "Zijian Deng and Chuanshu Wu, On the structure of some classes of hammer-free graphs, DOI:10.2139/ssrn.6788821",
    "Shuang Sun and Yan Wang, $\\overline{2P_3}$-free graphs with no odd holes, DOI:10.13140/RG.2.2.14000.72967",
    "Feng Liu, Shuang Sun, Yan Wang, Qi Wu and Jiasheng Zeng, Every fork-free graph is perfectly weight divisible, arXiv:2608.13519"
  ],
  "new_relative_to": "The banner-free and dart-free theorems require the configuration to be absent. I allow it to be present, provided deleting a set of clique number less than ω(G)/3 destroys all its copies. The proof gives a sharp 2/3 bound for the clique number of a perfect transversal of the maximum cliques in the remaining graph."
}
```

## Phase 1 — Status as of November 30, 2026

I found **no proof or counterexample in full generality**. I searched for “2-divisible,” “2-divisibility,” “2-division,” and “monochromatic maximum clique” together with “odd hole” and the authors’ names; checked papers citing the divisibility results; and searched for language-model-assisted proofs. I also checked the manuscript and abstract index of `openai/math`, with no match for “odd-hole-free,” “odd hole,” “2-divisib,” or “McDiarmid.” ([researchgate.net](https://www.researchgate.net/publication/361721144_2-divisibility_of_Some_Odd_Hole_Free_Graphs))

There are additions to the supplied review:

- Deng and Wu report the **hammer-free** case in their 2026 preprint. An earlier hammer preprint by the same authors predates the review. Deng and Chang had also proved the \((C_5,P_2\cup P_3)\)-free case in 2025. ([researchgate.net](https://www.researchgate.net/publication/404980770_On_the_structure_of_some_classes_of_hammer-free_graphs))
- Sun and Wang, Theorem 1.3, prove \(\chi(G)\leq\omega(G)+1\) for \((\text{odd hole},\overline{2P_3})\)-free graphs. Their manuscript is dated March 13, 2025, but the author’s full-text upload is dated July 7, 2026. This gives 2-divisibility: for \(\omega\geq3\), the proper colours can be split into two groups of at most \(\omega-1\) colours. ([researchgate.net](https://www.researchgate.net/publication/408535726_overline2P_3_-free_graphs_with_no_odd_holes))
- Hoàng’s dart structure theorem appeared in journal form on July 20, 2026. The August 2026 fork-free result of Liu et al. concerns **perfect weight divisibility**. That conclusion alone does not give a 2-division: the perfect part is allowed to contain a maximum clique. ([link.springer.com](https://link.springer.com/article/10.1007/s00373-026-03056-2))

Two points fix the starting line for the attack. First, the entire \(K_4\)-free case—not just the seven-antihole cases in the earlier attempts—follows from the four-colour theorem of Chudnovsky, Robertson, Seymour and Thomas, who explicitly note the implication. Second, Hoàng–McDiarmid’s formulation requires an edge. If “non-empty” meant only that \(V(G)\ne\varnothing\), then \(K_1\) would be a literal but unintended counterexample. ([thomas.math.gatech.edu](https://thomas.math.gatech.edu/PAP/k4free.pdf))

## Phase 2 — A deletion theorem

**Theorem.** Let \(G\) be odd-hole-free with \(r=\omega(G)\geq2\). Suppose there is a set \(X\subseteq V(G)\) such that
\[
\omega(G[X])<r/3
\]
and \(G-X\) is banner-free or dart-free. Then \(G\) has a 2-division in which **all of \(X\) receives the same colour**.

Here a banner is a \(C_4\) with a pendant vertex, and a dart is a diamond with a pendant vertex attached at a degree-three vertex. The edges between \(X\) and \(G-X\) need not satisfy any additional hypothesis. ([arxiv.org](https://arxiv.org/abs/1510.02324))

The point is that an ordinary 2-division of \(G-X\) leaves too little room to put \(X\) back: either part might already contain an \((r-1)\)-clique. Instead, I find a set \(T\) that meets all maximum cliques of \(G-X\) and has clique number at most \(\lfloor 2r/3\rfloor\). Then \(T\cup X\) can be one colour class.

### 1. A neighbourhood bound on a shortest odd cycle

**Lemma.** Let \(F\) have shortest odd cycle of length \(g=2k+1\), where \(k\geq3\). Give its vertices positive weights \(w\), write \(w(U)=\sum_{u\in U}w(u)\), and let \(\alpha_w(F)\) be the maximum weight of a stable set. On every shortest odd cycle there is a vertex \(v\) such that
\[
w(N_F(v))\leq \frac{2}{k}\alpha_w(F).
\]

**Proof.** Write the cycle as \(v_0,\ldots,v_{g-1}\), with cyclic indices. Put \(A_i=N_F(v_i)\), \(p_i=w(A_i)\), and \(q_i=w(A_i\cap A_{i+2})\). Consider
\[
U_i=A_i\cup A_{i+2}\cup\cdots\cup A_{i+2(k-2)}.
\]
This is a stable set. Indeed, an edge between vertices of \(A_a\) and \(A_{a+2h}\), for \(0\leq h\leq k-2\), gives an odd closed walk of length \(2h+3<g\), which would contain a shorter odd cycle.

Also, \(A_a\cap A_{a+2h}=\varnothing\) for \(2\leq h\leq k\): a common neighbour, together with the complementary arc of the cycle, gives an odd closed walk of length \(g-2h+2<g\). Thus only consecutive sets in the displayed union can overlap. In particular, \(A_{i-2}\cap A_i\) and \(A_i\cap A_{i+2}\) are disjoint, so \(q_{i-2}+q_i\leq p_i\). Summing gives
\[
\begin{aligned}
g\alpha_w(F)
&\geq \sum_i w(U_i)\\
&=(k-1)\sum_i p_i-(k-2)\sum_i q_i\\
&\geq \frac{k}{2}\sum_i p_i.
\end{aligned}
\]
Some \(p_i\) is at most \(2\alpha_w(F)/k\), as claimed. \(\square\)

### 2. A small perfect transversal that survives substitution

A **homogeneous set** in \(H\) is a set \(M\) with \(2\leq |M|<|V(H)|\) such that every outside vertex is complete or anticomplete to \(M\). A graph is **prime** if it has no homogeneous set.

**Proposition.** Let \(H\) be odd-hole-free, and suppose every prime induced subgraph of \(H\) is perfect or has stability number at most two. For every positive integer vertex weighting \(w\), put \(R=\omega_w(H)\), the maximum weight of a clique. There is a set \(T\) such that:

1. \(T\) meets every clique of weight \(R\);
2. \(H[T]\) is perfect;
3. every clique \(D\subseteq T\) with \(|D|\geq2\) satisfies \(w(D)\leq 2R/3\).

More generally, if \(H\) has no odd antihole shorter than \(2s+1\), where \(s\geq3\), the bound in (3) is \(2R/s\). Taking \(s=3\) imposes no extra restriction, since \(\overline{C_5}=C_5\).

**Proof.** Induct on \(|V(H)|\).

If \(H\) is perfect, replace each \(u\) by a clique of size \(w(u)\). The resulting graph is perfect by Lovász’s substitution lemma and has clique number \(R\). In a proper \(R\)-colouring choose one colour class and project it back to \(H\). Its projection is stable and meets every maximum-weight clique, because each such clique expands to an \(R\)-clique using every colour. ([arxiv.org](https://arxiv.org/pdf/2603.01967v1))

Suppose next that \(\alpha(H)\leq2\). Then \(F=\overline H\) is triangle-free. If \(F\) is bipartite, \(H\) is perfect. Otherwise a shortest odd cycle of \(F\) is induced, so its length is \(2k+1\) with \(k\geq s\). Since \(\alpha_w(F)=R\), the lemma gives \(v\) with \(w(N_F(v))\leq 2R/s\). Take
\[
T=N_F[v].
\]
Every maximum-weight stable set of \(F\) meets \(T\), since otherwise \(v\) could be added to it. And \(H[T]\) consists of a clique on \(N_F(v)\) and the isolated vertex \(v\). This proves all three assertions. ([annals.math.princeton.edu](https://annals.math.princeton.edu/2006/164-1/p02))

In the remaining case \(H\) is not prime. Choose a homogeneous set \(M\), replace it by a representative \(m\), and give \(m\) weight \(R_M=\omega_w(H[M])\). The quotient \(Q\) is isomorphic to a proper induced subgraph of \(H\), so the induction hypothesis applies both to \(Q\) and to \(H[M]\). Let \(T_Q,T_M\) be the resulting transversals.

Every maximum-weight clique of \(H\) meeting \(M\) uses weight exactly \(R_M\) inside \(M\): its outside vertices are complete to \(M\), so any lighter intersection could be replaced. Consequently \(\omega_w(Q)=R\), and maximum-weight cliques project to maximum-weight cliques. If \(m\notin T_Q\), use \(T=T_Q\). Otherwise use
\[
T=(T_Q\setminus\{m\})\cup T_M.
\]
The projection observation proves that \(T\) hits every required clique. Perfection is preserved by substitution. Finally, a non-singleton clique in \(T\) lying inside \(M\) has weight at most \(2R_M/s\leq2R/s\). Every other non-singleton clique projects to a non-singleton clique in \(T_Q\) of at least its weight, so it too satisfies the bound. This is why the induction uses weights and states (3) for non-singletons. \(\square\) ([arxiv.org](https://arxiv.org/pdf/2603.01967v1))

The constant \(2/s\) in the proposition is sharp. Take \(H=\overline{C_{2s+1}}\) with unit weights, so \(R=s\). No stable set of \(H\) meets all its maximum cliques: such a set is contained in two consecutive vertices of the underlying cycle, and deleting those two leaves a \(P_{2s-1}\) with a stable set of size \(s\). Thus any transversal in \(H\) must contain an edge, of weight \(2\).

### 3. Applying the transversal

Hoàng’s banner structure theorem, Theorem 3.4 of arXiv:1510.02324, implies that a prime odd-hole-free banner-free graph is perfect or has stability number at most two. The same conclusion follows for dart-free graphs from Theorem 3.1 of arXiv:2504.20422: its other outcomes are a join or a disjoint union, neither of which is prime on at least three vertices. These are hereditary exclusions, so the proposition applies to \(H=G-X\). ([arxiv.org](https://arxiv.org/abs/1510.02324))

If \(\omega(H)<r\), colour \(H\) blue and \(X\) red. Otherwise \(\omega(H)=r\). Apply the proposition with unit weights and \(s=3\), and colour \(T\cup X\) red and \(H-T\) blue. Blue contains no \(r\)-clique because \(T\) meets them all in \(H\). Red contains none because
\[
\omega(G[T\cup X])
\leq \omega(H[T])+\omega(G[X])
\leq \lfloor 2r/3\rfloor+\omega(G[X])<r.
\]
This proves the deletion theorem.

For the **hereditary stable-set case**, restrict the given stable set \(X\) to any induced subgraph \(J\) with an edge. If \(\omega(J)\geq4\), then \(1<\omega(J)/3\), so the theorem applies. If \(\omega(J)=3\), use the known proper four-colouring and group its colours in pairs. If \(\omega(J)=2\), then \(J\) is bipartite, since a shortest odd cycle would be an odd hole. ([thomas.math.gatech.edu](https://thomas.math.gatech.edu/PAP/k4free.pdf))

Thus any counterexample of clique number \(r\) must satisfy a concrete obstruction: **every vertex set meeting all its induced banners contains a clique of size at least \(\lceil r/3\rceil\), and the same is true separately for its induced darts.** The argument does not establish that either kind of transversal must have smaller clique number in an arbitrary odd-hole-free graph.