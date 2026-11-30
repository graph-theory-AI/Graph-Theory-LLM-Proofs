```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I obtain the unrestricted sufficient condition χ(G) ≥ ((19 + √3)/6)t + 2 for a weak K_t immersion, lowering the coefficient from 3.54 to 3.455342.",
  "would_publish": true,
  "caveats": "This is a forcing bound, not a proof at the conjectured threshold χ(G) = t; the argument is for weak immersions.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Jonathan C. Dahlke, The Abu-Khzam–Langston Conjecture for Graphs with α(G) = 2, arXiv:2605.28159, Theorem 1.4",
    "Zijian Deng and Chuanshu Wu, Strong complete immersions in graphs with independence number two, arXiv:2611.00956, Theorem 1.2",
    "Sebastián Bustamante, Totally odd clique immersions in graphs with bounded independence number, arXiv:2611.28470, Theorems 1.3–1.4",
    "Gregory Gauthier, Tien-Nam Le and Paul Wollan, Forcing clique immersions through chromatic number, DOI 10.1016/j.ejc.2019.04.003, Theorems 1.4 and 1.6",
    "Jacob Fox, János Pach and Andrew Suk, Immersions and Albertson's conjecture, arXiv:2510.05893, Theorem 1.2",
    "Matt DeVos, Ken-ichi Kawarabayashi, Bojan Mohar and Haruko Okamura, Immersing small complete graphs, DOI 10.26493/1855-3974.112.b74"
  ],
  "new_relative_to": "Gauthier–Le–Wollan, published Theorem 1.6: χ(G) ≥ 3.54t + 4 suffices. I use their Kempe-chain and signed-triangle setup, but route to selected doubletons using edge-disjoint paths between the two vertices of each selected doubleton."
}
```

## Phase 1 — Status as of November 30, 2026

**The unrestricted conjecture remains open in the literature I found.** There is a substantial advance since the May 8 review: the case of independence number two is no longer open. On May 27, Jonathan Dahlke posted a proof for weak immersions, Theorem 1.4 of arXiv:2605.28159. On October 31, Zijian Deng and Chuanshu Wu posted a proof for **strong** immersions, Theorem 1.2 of arXiv:2611.00956; their declaration credits GPT-6.1 for assistance with proof exploration and checking. On November 21, Sebastián Bustamante posted further bounds for bounded independence number with short, odd branch paths, rather than the exact chromatic threshold in general. ([arxiv.org](https://arxiv.org/html/2605.28159v1))

I searched under both the Abu-Khzam–Langston and Lescure–Meyniel names, for work citing Gauthier–Le–Wollan and Fox–Pach–Suk, and for AI-produced results. I checked the November 24 OpenAI manuscript overview. The recent Albertson work is not an unrestricted immersion proof: it uses immersion routing in a near-order range and crossing-number estimates elsewhere. The exact results for \(t\le 7\) and for \(k\)-chromatic graphs of order less than \((1.64-\varepsilon)k\) for sufficiently large \(k\) remain distinct from the unrestricted forcing bound below. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

## Phase 2 — A better unrestricted forcing bound

**Theorem.** For every positive integer \(t\), every loopless graph \(G\) satisfying
\[
\boxed{\displaystyle \chi(G)\ \ge\ \frac{19+\sqrt3}{6}\,t+2}
\]
weakly immerses \(K_t\).

The previous general bound I located is \(3.54t+4\), Gauthier–Le–Wollan's published Theorem 1.6. The improvement comes from changing how their local construction is used. Rather than first producing a dense graph and then looking for an immersion in it, we choose the branch colors first. A color occurring twice gives us two possible endpoints. We reserve paths between those endpoints so that a connection arriving at the wrong one can still be used. ([sciencedirect.com](https://www.sciencedirect.com/science/article/pii/S0195669819300435/pdf))

### 1. The local problem

It suffices to work with finite simple graphs: parallel edges can be discarded, and for a fixed finite chromatic threshold the infinite case follows by coloring compactness. We use weak immersion in its edge-disjoint-path sense; in particular, concatenated edge-disjoint trails may be shortened to paths. ([web.eecs.utk.edu](https://web.eecs.utk.edu/~mlangsto/projects/papers/conjecture.pdf))

Suppose \(G\) does not immerse \(K_t\), where \(t\ge3\), and write \(\ell=\chi(G)\). We may assume \(\ell\ge2\). Pass to a vertex-critical induced subgraph of chromatic number \(\ell\), still denoted \(G\). By the minimum-degree theorem of Gauthier–Le–Wollan, \(G\) has a vertex \(v\) of degree at most \(7t+6\). Put \(q=t-1\). There is no weak \(K_q\) immersion in \(G-v\) with all branch vertices in \(N(v)\): the unused edges from \(v\) to those vertices would extend it to \(K_t\). Call such a \(K_q\) immersion **rooted** in what follows. ([sciencedirect.com](https://www.sciencedirect.com/science/article/pii/S0195669819300435/pdf))

In an \((\ell-1)\)-coloring of \(G-v\), every color occurs in \(N(v)\). Choose a coloring maximizing the number of colors occurring there exactly once. Let \(X\) be the set of these singleton neighbors, with \(a=|X|\). Let \(I\) index the colors occurring exactly twice there, with \(b=|I|\), and denote their vertices by \(i^0,i^1\) for \(i\in I\). Counting the remaining colors at least three times gives
\[
3(\ell-1)\le d(v)+2a+b. \tag{1}
\]
We will prove the local estimate
\[
2a+b<cq,\qquad c=\frac{5+\sqrt3}{2}. \tag{2}
\]

### 2. The two triangle packings

We use the following Kempe-chain resources from Gauthier–Le–Wollan, Section 4, Claim 4.2. Each unordered pair of colors has its own two-color subgraph, so resources belonging to different color pairs are edge-disjoint. ([arxiv.org](https://arxiv.org/pdf/1703.08235))

- Two vertices of \(X\) can be linked.
- For \(x\in X\) and \(i\in I\), \(x\) can be linked to a designated one of \(i^0,i^1\).
- For \(i,j\in I\), either all four vertices belong to one two-color component, or we have two edge-disjoint links giving a perfect matching between the two pairs. Call the first type **flexible**: it supplies one path between any two of the four vertices, including a path from \(i^0\) to \(i^1\).

For the last assertion, every two-color component meeting the four vertices must meet both pairs. Otherwise swapping its colors either removes a color from \(N(v)\) or turns a doubleton into a singleton without destroying a singleton. Thus if the four vertices are not all connected, their components give the asserted matching. The singleton assertions follow by the same color-removal argument. We regard a link as an abstract edge, to be expanded back into its path at the end.

Form a graph on \(I\) from the matching pairs. An edge \(ij\) has a sign \(\sigma_{ij}\in\{0,1\}\): representatives \(i^u,j^w\) are matched exactly when \(u\mathbin{\oplus}w=\sigma_{ij}\). Pack an inclusion-maximal family \(\mathcal T\) of edge-disjoint triangles of sign sum one modulo two. Let \(F\) be the graph of remaining matching edges. The six links of each packed triangle form an abstract 6-cycle. It has two useful properties:

1. For any choice of one representative of each of its three indices, the cycle links the three representatives pairwise by edge-disjoint arcs.
2. For any one index \(i\) of the triangle, the cycle supplies two edge-disjoint \(i^0\)-\(i^1\) paths.

The first is the triangle operation of Gauthier–Le–Wollan. It implies
\[
a\le q-1,\qquad \Delta(F)\le q-1. \tag{3}
\]
Indeed \(X\) already gives a rooted clique. For a vertex \(i\) of \(F\), choose at each \(j\in N_F(i)\) the representative matched to \(i^0\). Every \(F\)-edge between two such neighbors matches their chosen representatives, since \(F\) has no triangle of odd sign sum. All other pairs of neighbors can be linked using flexible pairs or packed 6-cycles. These choices work simultaneously by property 1. Thus \(q\) such neighbors would give a rooted \(K_q\). ([sciencedirect.com](https://www.sciencedirect.com/science/article/pii/S0195669819300435/pdf))

For the second packing, call \(xij\), with \(x\in X\) and \(ij\in E(F)\), **inconsistent** if the designated representatives for \(xi\) and \(xj\) are not matched by \(ij\). The two singleton links and the two matching links then form an abstract four-edge path on all five vertices. Pack a maximal family \(\mathcal P\) of these triangles, edge-disjoint on the index set \(X\cup I\). Let \(s_i\) count the triangles of \(\mathcal P\) containing \(i\). Then
\[
\sum_{i\in I}(a-s_i)\le a(q-1). \tag{4}
\]

To see this, fix \(x\) and let \(L_x\) consist of the indices \(i\) for which \(xi\) is unused by \(\mathcal P\). Choose their representatives designated by \(x\). A remaining \(F\)-edge between two of them must match their representatives, by maximality. If their \(F\)-edge was packed in \(\mathcal P\), its four-edge path links the representatives regardless of their labels. Each such path is needed for only one doubleton pair. Flexible pairs and triangles of \(\mathcal T\) handle all other pairs as before. Hence \(|L_x|<q\). Summing over \(x\) gives (4), since \(a-s_i\) counts precisely the unused singleton links at index \(i\). This is the rooted form of the second-packing argument in Gauthier–Le–Wollan, Claim 4.4. ([sciencedirect.com](https://www.sciencedirect.com/science/article/pii/S0195669819300435/pdf))

### 3. Selecting branches and reserving transfers

Suppose, contrary to (2), that \(S:=2a+b\ge cq\). We will use all of \(X\) and one representative from each of
\[
r=q-a
\]
selected doubletons. Select the \(r\) indices with **smallest deficits** \(a-s_i\); denote this set by \(B\) and put \(R=I\setminus B\). This is possible since
\[
m:=b-r=S-q-a\ge(c-2)q>0.
\]
For every \(i\in B\), at least \(m+1\) deficits are at least \(a-s_i\). Thus (4) gives
\[
a-s_i\le\frac{a(q-1)}{m+1}. \tag{5}
\]

For \(i\in B\), write \(h_i=|N_F(i)\cap B|\). Reserve **transfer paths** between \(i^0\) and \(i^1\) as follows:

- Each flexible pair \(ij\) with \(j\in R\) supplies one transfer.
- Each triangle of \(\mathcal T\) in which \(i\) is the only selected index supplies two transfers, by property 2 of its 6-cycle.

These transfers are edge-disjoint, also across different selected indices. Their number \(p_i\) satisfies
\[
\begin{aligned}
p_i
&\ge m-(q-1-h_i)-(r-1-h_i)\\
&= S-3q+2+2h_i. \tag{6}
\end{aligned}
\]
In fact, each index \(j\in R\) contributes one to the count unless \(ij\in F\), or \(ij\) belongs to a packed triangle whose third index is also selected. The first exception accounts for at most \(q-1-h_i\) indices by (3). Each exception of the second kind uses a distinct pair from \(i\) to another selected index **outside** \(N_F(i)\), accounting for at most \(r-1-h_i\).

### 4. Paying for the incompatible endpoints

We have not yet chosen the representative of any \(i\in B\). Some required links work for every choice:

- Pairs in \(X\) are already linked.
- A pair within \(B\) not in \(F\) is handled by its flexible resource or its packed 6-cycle. A cycle used here has at least two selected indices, so it was not reserved for transfers.
- If \(xij\in\mathcal P\) with \(i\in B\) and \(j\in R\), use its four-edge path to link \(x\) to **either** representative of \(i\). This consumes no transfer: \(ij\in F\). We use a triangle of \(\mathcal P\) as a whole only in this one-selected-index case.

All other singleton–selected pairs prefer the designated representative, and each \(F\)-edge within \(B\) prefers the two representatives to be matched. These are the only constraints. At index \(i\), at least \(s_i-h_i\) of its packed mixed triangles have their other doubleton in \(R\), since the others use distinct edges from \(i\) to \(N_F(i)\cap B\). Consequently the number of constraints incident with \(i\) is at most
\[
\bigl(a-(s_i-h_i)\bigr)+h_i=a-s_i+2h_i.
\]

Choose the representatives to maximize the total number of satisfied constraints. Flipping the choice at \(i\) toggles every incident constraint and no other one. Hence at most
\[
\frac{a-s_i}{2}+h_i \tag{7}
\]
incident constraints are unsatisfied. An unsatisfied singleton link can be completed with one transfer at \(i\). An unsatisfied matching link can be completed with one transfer at **either** endpoint: take the matching edge from one chosen representative to the unchosen representative at the other end.

There are enough transfers at every index. Indeed, \((c-3)(c-2)=1/2\), so (5) and \(m\ge(c-2)q\) give
\[
\frac{a-s_i}{2}\le\frac{q}{2(c-2)}
=(c-3)q\le S-3q.
\]
Thus (6) dominates (7), even if every unsatisfied incidence at \(i\) is budgeted there.

Finally, the edge-disjointness is by construction. Every flexible color-pair resource is used for at most one path. A first-packing cycle serves either branch pairs or transfers, never both. A second-packing path used as a whole has only one selected index and serves only its singleton–selected pair; its constituent links are not otherwise used. For second-packing triangles with both indices selected, we use the constituent singleton and matching links separately. Assigning a different reserved transfer to each repair therefore gives edge-disjoint trails, which shorten to paths. This constructs a rooted \(K_q\), proving (2).

### 5. The global bound and the gap

Combining (1), (2), and the degree bound at \(v\),
\[
3(\ell-1)<7t+6+c(t-1).
\]
It follows that
\[
\ell<\frac{7+c}{3}t+3-\frac c3
<\frac{19+\sqrt3}{6}t+2.
\]
This proves the theorem by contraposition; \(t=1,2\) are immediate.

The result improves the general coefficient without an independence-number or order hypothesis. It does **not** reach \(\chi(G)=t\): the proof still uses the \(7t+7\) minimum-degree theorem to find \(v\), and colors appearing three or more times in \(N(v)\) contribute only to the count (1), not to the routing.