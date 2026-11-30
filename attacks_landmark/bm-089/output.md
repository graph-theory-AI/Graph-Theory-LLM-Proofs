```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For every fixed r ≥ 3, every 86R(4,r)-tough graph on at least three vertices with no induced K_{1,r} is Hamiltonian, where R is the ordinary Ramsey number.",
  "would_publish": true,
  "caveats": "The threshold depends on the excluded star. The proof uses Lemma 2.6 of Shan's November 2026 preprint; it does not establish a universal toughness threshold.",
  "status_check": "partially_advanced",
  "status_sources": [
    "D. Bauer, H. J. Broersma and H. J. Veldman, Not every 2-tough graph is Hamiltonian, DOI:10.1016/S0166-218X(99)00141-9",
    "Levi Segal and Jacques Verstraete, Polynomial Length Cycles In Tough Graphs, arXiv:2609.16398v2",
    "Micha Christoph, Zach Hunter and Benny Sudakov, Thinning and sprinkling: from robust sampling to almost Hamiltonicity, arXiv:2609.30165",
    "Songling Shan, Chvátal's Toughness Conjecture for Dense Almost Regular Graphs, arXiv:2611.12519",
    "Xiaoyao Huang, A Necessary and Sufficient Hall Condition for Hypergraphs, arXiv:2608.10193",
    "Zhiyu Wang, Toughness Bounds for Fractional Hamiltonicity and Resistance Positivity, arXiv:2609.03412",
    "Yong Lu, Qi Wu and Qiannan Zhou, Hamiltonian cycles in 7-tough (P_4 ∪ P_1)-free graphs, arXiv:2607.19862",
    "Qiuyu Chen, Hamilton cycles in 1-tough graphs with no induced P_4 ∪ P_1, Euler project manuscript, October 3, 2026; accompanying Lean revision 69f3a96, no arXiv ID or DOI located",
    "Tomáš Kaiser and Petr Vrána, Hamilton cycles in line graphs of 3-hypergraphs, arXiv:2201.13115",
    "Xiaofeng Gu, Hong-Jian Lai and Sulin Song, On Hamiltonian line graphs of hypergraphs, DOI:10.1002/jgt.22791"
  ],
  "new_relative_to": "Shan's Lemma 2.6 connects large parts of a partition. A clique-cover extension and a Ramsey–matching argument give the excluded-star result without density or regularity assumptions. A second application gives a connectivity bound for line graphs of every fixed hypergraph rank, improving Kaiser–Vrána's stated rank-three bound from 52 to 31."
}
```

## Phase 1 — Status as of November 30, 2026

**I found no proof or disproof of the unrestricted conjecture.** I use its standard formulation for finite simple graphs on at least three vertices. The Bauer–Broersma–Veldman examples still give the lower bound \(9/4\) on a real threshold, hence \(k\ge 3\) on an integer threshold. They do not give non-Hamiltonian graphs of unbounded toughness. ([ris.utwente.nl](https://ris.utwente.nl/ws/portalfiles/portal/6708998/Bauer00not.pdf))

Three advances since the September 10 review are especially relevant:

- **Fixed toughness, long cycle.** Segal and Verstraete obtain polynomial circumference; in particular, their November 20 revision gives \(\Omega(n^{9/176})\) at toughness \(15\). Their AI declaration credits GPT-5.6 with, among other things, work on the constants. ([arxiv.org](https://arxiv.org/abs/2609.16398))
- **Growing toughness, almost spanning cycle.** Christoph, Hunter and Sudakov, Theorem 1.7, obtain a cycle on \((1-o(1))n\) vertices when \(t=\omega(\log^3 n)\). Both qualifications matter: the toughness grows, and the cycle need not span. ([arxiv.org](https://arxiv.org/abs/2609.30165))
- **Fixed toughness, spanning cycle.** Shan, Theorem 1.3, proves that for every \(\alpha>0\) there are \(\varepsilon>0,n_0\) such that a \(4\)-tough graph of order \(n\ge n_0\) is Hamiltonian if \(\delta(G)\ge\alpha n\) and \(\Delta(G)-\delta(G)\le\varepsilon n\). It is a lemma from this paper, rather than the dense-graph theorem itself, that drives the argument below. ([arxiv.org](https://arxiv.org/html/2611.12519v1))

The review also missed Huang’s \(5\)-tough chordal result; Wang explicitly notes that it lowers the sufficient bound in his *fractional* result from \(10\) to \(5\). For \((P_4\cup P_1)\)-free graphs, Lu, Wu and Zhou had already lowered \(23\) to \(7\) in July. Qiuyu Chen’s October 3 Euler-project manuscript reports the bound \(1\); I checked the exported Lean theorem statement, not an independent rebuild. I also checked the OpenAI manuscript map and Tyler B. Hughes’s November 25 AI-agent draft. The latter reports results on bounded leafage, two-port constructions and small orders, not a general resolution. ([arxiv.org](https://arxiv.org/abs/2608.10193))

## Phase 2 — Excluding a fixed induced star

**Theorem.** Let \(r\ge3\), and let \(R=R(4,r)\), so every graph on \(R\) vertices has a \(4\)-clique or an independent \(r\)-set. Every \(86R\)-tough graph \(G\) on at least three vertices with no induced \(K_{1,r}\) is Hamiltonian.

The key is to **cover**, rather than partition, \(V(G)\) by cliques. This allows a vertex of an already packed clique to help cover a leftover vertex without destroying the original clique. The proof needs a quantitative bound on these overlaps.

### 1. Joining a cover of overlapping cliques

**Clique-cover lemma.** Let \(G\) be \(t\)-tough, with \(|V(G)|\ge3\). Suppose a family \(\mathcal C\) of cliques covers \(V(G)\), and for some real \(b>4\),
\[
\left|\bigcup_{C\in\mathcal A}C\right|\ge b|\mathcal A|
\quad\text{for every }\mathcal A\subseteq\mathcal C.
\]
If \(1/t+1/b\le1/4\), then \(G\) is Hamiltonian. In particular, **every \(20\)-tough graph admitting a partition into cliques of order at least five is Hamiltonian**, with no bound on the number of parts.

*Proof.* The input from Shan is the following consequence of Lemma 2.6 with \(k=2\). Suppose \(F\) has a partition into \(q\ge2\) parts of size at least \(2(q-1)\), and
\[
4c(F-X)\le |X|+5\qquad(X\subseteq V(F)).
\tag{1}
\]
Then one can choose a matching of edges between parts whose image after contracting the parts is the union of two edge-disjoint spanning trees. ([arxiv.org](https://arxiv.org/html/2611.12519v1))

If the parts are cliques, this gives a Hamilton cycle in \(F\). Indeed, take the first tree and add a subset of the second tree with the same odd-degree vertex set: pair the odd vertices and take the symmetric difference of their connecting paths in the second tree. The resulting connected even multigraph has an Euler tour. At each visit to a part, join the incoming and outgoing endpoints inside its clique. All these endpoints are distinct because the inter-part edges form a matching. At one visit to each part, insert all its remaining vertices. This lifts the single Euler tour to a single spanning cycle. ([arxiv.org](https://arxiv.org/html/2611.12519v1))

Now put \(q=|\mathcal C|\); if \(q=1\), \(G\) is complete. For every \(C\in\mathcal C\), add a disjoint clique \(D_C\) of \(2(q-1)\) new vertices, joined to all of \(C\) and to nothing outside \(C\cup D_C\). Call the resulting graph \(F\). Assign each original vertex to one covering clique. The vertices assigned to \(C\), together with \(D_C\), form one part of a clique partition of \(F\).

For \(X\subseteq V(F)\), write \(S=X\cap V(G)\) and \(z=|\{C\in\mathcal C:C\subseteq S\}|\). The cover hypothesis gives \(bz\le |S|\). Moreover,
\[
c(F-X)\le c(G-S)+z:
\]
a surviving \(D_C-X\) attaches to an original vertex unless all of \(C\) was deleted. If \(c(G-S)\ge2\), the right side is at most \(|S|(1/t+1/b)\le |X|/4\). Otherwise it is at most \(1+|S|/b\). Thus (1) holds in both cases.

Consequently \(F\) has a Hamilton cycle. Every added vertex has a clique as its neighborhood, so it can be removed from the cycle by joining its predecessor to its successor. This remains valid after earlier removals, and at least three original vertices remain. The final cycle is in \(G\). \(\square\)

### 2. Constructing the cover

We may assume \(G\) is not complete. Write \(t=86R\). For every nonempty independent set \(I\),
\[
|N(I)|\ge t|I|.
\tag{2}
\]
For \(|I|\ge2\), deleting its external neighborhood isolates all vertices of \(I\). For a singleton, use \(\delta(G)\ge2t\): a minimum-degree vertex in a noncomplete graph has a nonneighbor, so deleting its neighborhood leaves at least two components.

Choose an inclusion-maximal packing \(\mathcal P\) of vertex-disjoint \(5\)-cliques. Let \(U\) be the uncovered set. For \(u\in U\), the graph on \(N(u)\cap U\) has neither a \(4\)-clique, by maximality of the packing, nor an independent \(r\)-set, by the excluded star. Hence
\[
\Delta(G[U])\le R-1.
\tag{3}
\]

For each \(u\in U\), define a \(4\)-uniform hypergraph \(H_u\) **on the set of packed cliques** \(\mathcal P\). Four distinct members form a hyperedge if one can choose a neighbor of \(u\) from each so that the four chosen neighbors form a clique. We want one hyperedge from every \(H_u\), disjoint as sets of packed cliques. By Aharoni–Haxell, it suffices that for every nonempty \(X\subseteq U\), the union of the \(H_u\) for \(u\in X\) has a matching of size greater than \(4(|X|-1)\). ([onlinelibrary.wiley.com](https://onlinelibrary.wiley.com/doi/10.1002/1097-0118(200010)35:2%3C83::AID-JGT2%3E3.0.CO;2-V))

Suppose this fails. A maximum matching in that union meets a set \(\mathcal B\) of at most \(16(|X|-1)\) packed cliques. Each \(u\in X\) has neighbors in fewer than \(R\) packed cliques outside \(\mathcal B\): otherwise choose one neighbor from each of \(R\) such cliques. They contain a \(4\)-clique since they cannot contain an independent \(r\)-set. That gives a hyperedge disjoint from the maximum matching.

It follows that each \(u\in X\) has at most \(5(R-1)\) neighbors in packed cliques outside \(\mathcal B\), and at most \(R-1\) neighbors in \(U\). By (3), greedy selection gives an independent \(I\subseteq X\) with \(|X|\le R|I|\). Counting its neighbors yields
\[
|N(I)|
\le 5|\mathcal B|+6(R-1)|I|
\le 80(|X|-1)+6(R-1)|I|
<86R|I|,
\]
contrary to (2). This proves the required matching condition.

For each \(u\in U\), take its four representative neighbors and form a new \(5\)-clique with \(u\). Keep **all** the old \(5\)-cliques as well. The new cliques are mutually disjoint, and each old clique contributes at most one vertex to the entire family of new cliques. Thus any subfamily with \(a\) old and \(d\) new cliques covers at least
\[
5(a+d)-\min\{a,4d\}\ \ge\ \frac{21}{5}(a+d)
\]
vertices. This also covers the case \(U=\varnothing\). Apply the clique-cover lemma with \(b=21/5\): since \(1/4-5/21=1/84\), toughness \(84\) suffices once this cover is in hand. Our \(t=86R\) is larger. This proves the theorem. \(\square\)

### 3. A sharper consequence for line graphs of hypergraphs

The same construction gives a concrete comparison with prior work. **If \(L\) is the line graph of a hypergraph of rank at most \(d\ge2\), then**
\[
\kappa(L)\ge4d,\qquad \delta(L)\ge4d^2-2d+1
\quad\Longrightarrow\quad L\text{ is Hamiltonian}.
\tag{4}
\]
In particular, \(31\)-connectivity suffices at rank three, compared with \(52\) in Kaiser–Vrána, Theorem 1.5. For every rank, (4) gives the existence assertion in Gu–Lai–Song, Conjecture 5.2(i), **not** their proposed sharp bound \(2d\) in part (ii). ([arxiv.org](https://arxiv.org/abs/2201.13115))

*Proof.* Call a point of the hypergraph heavy if it belongs to at least \(4d\) hyperedges. Every hyperedge \(e\) contains a heavy point: otherwise its degree in \(L\) is at most
\[
\sum_{x\in e}(\deg(x)-1)\le d(4d-2).
\]
The hyperedges containing a given heavy point form a clique of \(L\), so these cliques cover \(V(L)\).

Pad this cover exactly as in the clique-cover lemma. Here there is a better way to check (1). The padded graph is still a rank-at-most-\(d\) line graph: the new vertices at point \(x\) represent labeled copies of the singleton hyperedge \(\{x\}\). It is still \(4d\)-connected: deleting fewer than \(4d\) vertices leaves the original graph connected, and each surviving new vertex has a surviving original neighbor.

In any rank-at-most-\(d\) line graph, a vertex meets at most \(d\) components of the complement of a cut containing that vertex. Indeed, hyperedges from distinct components are disjoint, and each neighbor must meet the hyperedge representing the cut vertex. Each component, on the other hand, has at least \(\kappa\) distinct neighbors in the cut. Counting incidences gives \(\kappa\,c(F-X)\le d|X|\) whenever \(c(F-X)\ge2\). The padded graph is therefore \(4\)-tough and satisfies (1). Its large clique partition gives a Hamilton cycle, and shortcutting the added vertices gives one in \(L\). If there was only one covering clique, \(L\) was complete to begin with. \(\square\)

**What remains.** The excluded-star theorem gives a restriction on any counterexample family: non-Hamiltonian graphs of unbounded toughness would have to contain induced stars of unbounded order. It does not rule out such a family. In particular, toughness alone cannot supply the cliques used in the proof: Alon constructed graphs of arbitrarily large toughness and arbitrarily large girth. The unrestricted conjecture remains open. ([web.math.princeton.edu](https://web.math.princeton.edu/~nalon/PDFS/tough.pdf))