```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "In ZFC, every K4-free graph whose complete first-order theory is simple is a countable union of triangle-free graphs, with no restriction on its cardinality.",
  "would_publish": true,
  "caveats": "Simplicity is a model-theoretic hypothesis, not the convention that a graph has no loops or multiple edges. The unrestricted existence question remains open.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Saharon Shelah, Consistency of positive partition theorems for graphs and models, DOI 10.1007/BFb0097339, §5, Lemma 5.1.",
    "Péter Komjáth and Saharon Shelah, A consistent edge partition theorem for infinite graphs, DOI 10.1007/BF01872104, Theorem 2.",
    "Yatir Halevi, Itay Kaplan and Saharon Shelah, Infinite cliques in simple and stable graphs, arXiv:2408.05605, DOI 10.2140/mt.2025.4.231, Lemma 3.1 and Proposition 3.2.",
    "Sarosh Adenwalla, Samuel Braunfeld, Tomáš Hons, John Sylvester and Viktor Zamaraev, Set-defined graph classes: χ-boundedness meets tropical algebra, arXiv:2607.23754v2, Theorem 1.2."
  ],
  "new_relative_to": "For graphs with simple theory omitting a fixed finite clique, Halevi–Kaplan–Shelah Proposition 3.2 implies countable triangle-coverability up to size 2^(2^aleph_0). The argument below removes that size restriction and gives a countable vertex partition into parts with finite triangle-cover number. It requires neither a fixed equality-labeling rule nor the tripartite omission in the earlier attempt."
}
```

## Phase 1 — Status

**I found no unrestricted ZFC solution and no proof of independence as of November 30, 2026.** Shelah’s paper, published in 1989 in the proceedings of the 1987 Toronto meeting, addresses exactly this question in §5. Lemma 5.1, with \(k(*)=3\) and \(\mu=\aleph_0\), gives a forcing extension with the desired graph. Theorem 2 of Komjáth–Shelah gives a more general **consistency** result for edge partitions preserving omitted cliques. Neither is a ZFC construction of the graph. ([shelah.logic.at](https://shelah.logic.at/files/95854/289.pdf))

There is a relevant post-review advance for a restricted class. Adenwalla–Braunfeld–Hons–Sylvester–Zamaraev, arXiv:2607.23754v2, revised November 20, prove a decomposition theorem for graphs represented by fixed-length tuples with a fixed rule on coordinate equalities. At clique number at most three, their Theorem 1.2 gives a bounded number of vertex parts, each covered by a bounded number of shift-colorable, hence triangle-free, graphs. **It follows** that an infinite \(K_4\)-free graph whose finite induced subgraphs obey one such rule has a *finite* triangle-free edge cover: color the cross-part edges by binary cuts, then use compactness with the resulting fixed finite palette. The paper does not assume or establish such a representation for arbitrary \(K_4\)-free graphs. ([arxiv.org](https://arxiv.org/abs/2607.23754))

I searched under Erdős problems 595 and 1174, the countable-color edge-Ramsey formulation, citations of Shelah’s paper, and model-assisted results. I checked the November 24 OpenAI manuscript overview and the DeepMind formalization; I found no resolution in the former, and the latter still marks the main statement open. Jared Wilder’s 2026 repositories record structural results, including compression under vertex partitions into at most continuum-many parts, but explicitly leave the \(K_4\)-free existence question open. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

## Phase 2 — A hypothetical witness must have nonsimple theory

Write \(\operatorname{Th}(G)\) for the complete first-order theory of \(G\) in the language with just adjacency. Here *simple* means simple in the sense of model theory, equivalently without the tree property. In particular, every stable theory is simple. ([msp.org](https://msp.org/mt/2025/4-3/mt-v4-n3-p02-s.pdf))

**Theorem.** Let \(G\) be a graph of arbitrary cardinality with \(\operatorname{Th}(G)\) simple. Let \(F\) consist of the edges \(e\) of \(G\) for which there is some finite \(m=m(e)\) such that no \(K_m\) in \(G\) contains \(e\). Then \(F\) is a countable union of triangle-free edge sets.

In particular, if \(G\) omits any fixed finite clique, the conclusion holds for all of \(E(G)\). In that case there is also a countable partition of \(V(G)\) in which **each part induces a graph with a finite triangle-free edge cover**.

The comparison with Halevi–Kaplan–Shelah is precise. Their Proposition 3.2 implies that if \(G\) has simple theory, omits \(K_4\), and has \(|G|\le 2^{\mathfrak c}\), then \(\chi(G)\le\mathfrak c\), where \(\mathfrak c=2^{\aleph_0}\). Coding the vertex colors by binary sequences then covers the edges by countably many bipartite graphs. For arbitrary \(|G|\), the useful change is to **color an edge by a disagreement between the two endpoints’ Skolem hulls**, rather than trying to color the vertices. ([msp.org](https://msp.org/mt/2025/4-3/mt-v4-n3-p02-s.pdf))

### Proof

**1. The coloring observation.** Well-order a set \(V\), and let \(t_i:V\to V\), \(i<\omega\), be any functions. For each ordered pair of indices define an undirected edge set by specifying its pairs in increasing order:
\[
D_{ij}=\bigl\{\{a,b\}:a<b,\quad
t_i(a)=t_j(b),\quad t_i(a)\ne t_i(b)\bigr\}.
\]
Every \(D_{ij}\) is triangle-free. Indeed, if \(a<b<c\), membership of \(ac\) and \(bc\) in \(D_{ij}\) gives
\[
t_i(a)=t_j(c)=t_i(b),
\]
which rules out membership of \(ab\). The important point is that the palette consists of **indices**, not values of the functions; its size is independent of \(|V|\).

**2. Choosing the functions.** Assume \(V(G)\ne\varnothing\). Use the Skolem expansion from the proof of Halevi–Kaplan–Shelah Proposition 3.2, as follows. For each \(v\), write \(P_v=\{u:u<v\}\). By local character in a simple theory in a countable language, choose a countable \(B_v\subseteq P_v\) over which \(\operatorname{tp}(v/P_v)\) does not fork. Add countably many unary functions whose values at \(v\) include \(B_v\), name the order and one constant, and Skolemize in a countable language \(L^*\). All nonforking assertions are in the **original graph language**; the expansion \(G^*\) need not have simple theory. ([msp.org](https://msp.org/mt/2025/4-3/mt-v4-n3-p.pdf))

Enumerate the one-variable terms of \(L^*\) as \(t_i(x)\), including \(x\). Put
\[
A_v=\operatorname{Sk}(v)=\{t_i(v):i<\omega\}.
\]
These hulls are also definable closures in the expansion. Since \(B_v\subseteq A_v\cap P_v\subseteq P_v\), base monotonicity gives \(v\mathrel{\perp}_{A_v\cap P_v}P_v\), where \(\perp\) denotes nonforking independence. The order on each hull is a well-order. These are exactly the hypotheses of Halevi–Kaplan–Shelah Lemma 3.1, so for any \(a,b\),
\[
A_a\mathrel{\perp}_{A_a\cap A_b}A_b. \tag{1}
\]
Also, \(A_a\cap A_b\) is an elementary submodel: it contains the named constant and is closed under the Skolem functions. ([msp.org](https://msp.org/mt/2025/4-3/mt-v4-n3-p02-s.pdf))

**3. What an edge not yet covered must do.** For every parameter-free unary \(L^*\)-formula \(\varphi\), take the cut between \(\varphi(G^*)\) and its complement. This gives countably many bipartite edge sets. Add the countably many triangle-free sets \(D_{ij}\) from step 1, restricting all sets to edges of \(G\).

Suppose an edge \(ab\), with \(a<b\), is still uncovered. Not crossing a formula cut means \(a,b\) have the same complete \(L^*\)-type over \(\varnothing\). Thus
\[
\pi:A_a\longrightarrow A_b,\qquad t_i(a)\longmapsto t_i(b)
\]
is an elementary isomorphism. Moreover, it fixes \(C=A_a\cap A_b\) **pointwise**: if \(d=t_i(a)=t_j(b)\), the fact that \(ab\notin D_{ij}\) gives \(t_i(b)=d\). Consequently \(a\equiv_C b\) in the graph language, and (1) gives \(a\mathrel{\perp}_C b\).

By Kim–Pillay’s independence theorem over models, in its indiscernible-sequence form (Corollary 3.6 of *Simple theories*), this particular pair \(a,b\) starts a \(C\)-indiscernible sequence in an elementary extension. Since \(a,b\) are adjacent, every pair in that sequence is adjacent. For each finite \(m\ge 2\), the assertion that **\(a,b\) belong to a common \(K_m\)** is first-order with parameters \(a,b\). It therefore holds back in \(G\). This proves that every edge in \(F\) was covered. Restricting the covering sets to \(F\) proves the first assertion. ([researchgate.net](https://www.researchgate.net/publication/220395291_Simple_Theories))

**4. Finite covers inside countably many vertex parts.** Now suppose \(G\) omits \(K_r\) for some fixed finite \(r\). Fix a complete unary \(L^*\)-type \(p\) realized in \(G^*\). I claim that, relative to \(\operatorname{Th}(G^*)\), the following partial type is inconsistent:
\[
p(x)\ \cup\ p(y)\ \cup\ \{x<y,\ E(x,y)\}\
\cup\ \{\neg D_{ij}(x,y):i,j<\omega\}. \tag{2}
\]

There is a transfer issue here: the order need not be well-founded throughout an elementary extension. What matters is that \(p\) was **realized in the original expansion**. The term hull of any realization of \(p\) is therefore order-isomorphic to the original well-ordered hull. The nonforking hypothesis of Lemma 3.1 transfers on these hulls as well, by the argument of Halevi–Kaplan–Shelah Claim 3.2.3. Explicitly, let \(\gamma\) be a term value in such a hull, and put \(B=A_\gamma\cap P_\gamma\). If \(\gamma\not\perp_B P_\gamma\), symmetry and finite character give a finite tuple from \(P_\gamma\) satisfying a formula over \(B\gamma\) that forks over \(B\). The parameters from \(B\) are terms in \(\gamma\). The assertion that this formula has a witness below \(\gamma\) transfers to the corresponding original term value; the forking of the formula transfers too, since the enumerated base and \(\gamma\) have the same graph-language type as their originals. This contradicts the choice in step 2. ([msp.org](https://msp.org/mt/2025/4-3/mt-v4-n3-p02-s.pdf))

Thus a realization of (2) would satisfy all the hypotheses of step 3 and yield a \(K_r\) in an elementary extension of \(G\), which is impossible. By compactness there are a finite conjunction \(\theta_p\in p\) and a finite set \(I_p\subseteq\omega^2\) such that every edge inside \(\theta_p(G^*)\) belongs to some \(D_{ij}\) with \((i,j)\in I_p\). Here one takes the conjunction of the finitely many conditions used on **either** variable in (2).

There are only countably many possible formulas \(\theta_p\), and their sets of realizations cover \(V(G)\). Enumerate the distinct sets and assign each vertex to the first one containing it. Each resulting part retains its finite triangle-free cover. \(\square\)

**What remains open.** The theorem rules out an entire class of witnesses at every cardinality, without assuming the tripartite omission in the earlier attempt. But \(K_4\)-freeness does not imply simplicity. For example, take the bipartite incidence graph of finite sequences in \(\omega^{<\omega}\) and infinite branches in \(\omega^\omega\), joining a sequence to its extensions. Adjacency itself witnesses the tree property: the neighbor requirements along a branch are jointly realized, while two sibling nodes have no common neighbor. This graph is already triangle-free. Thus nonsimplicity is a necessary obstruction for a witness, not a construction of one.