```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Every finite bridgeless Petersen-minor-free graph with at most 16 odd-degree vertices per component has a nowhere-zero 4-flow, with no bound on the number or degrees of its even-degree vertices.",
  "would_publish": true,
  "caveats": "The proof is for the bounded-odd-vertex case only; the unrestricted conjecture remains open. I did not find this precise bound in the literature searched.",
  "status_check": "partially_advanced",
  "status_sources": [
    "József Pintér, Nowhere-zero 4-flows in graphs excluding a proper minor of the Petersen graph, arXiv:2607.22267v2",
    "Yuta Inoue, Ken-ichi Kawarabayashi, Rintaro Matsuo, Atsuyuki Miyashita, Bojan Mohar, Tomohiro Sonobe, Three-edge-coloring apex cubic graphs, arXiv:2608.22870",
    "Le Chen, Songling Shan, A characterization of edge-chromatic 3-critical graphs, arXiv:2606.27131v2",
    "Yuta Inoue, Ken-ichi Kawarabayashi, Atsuyuki Miyashita, Bojan Mohar, Tomohiro Sonobe, Three-edge-coloring projective planar cubic graphs: A generalization of the Four Color Theorem, arXiv:2405.16586",
    "Yuta Inoue, Ken-ichi Kawarabayashi, Atsuyuki Miyashita, Bojan Mohar, Tomohiro Sonobe, Three-edge-coloring (Tait coloring) cubic graphs and nowhere-zero 4-flow for graphs on the torus, DOI:10.1137/1.9781611978971.218"
  ],
  "new_relative_to": "For the Petersen-minor-free flow conclusion, this replaces Hong-Jian Lai's bound of 17 on total order (DOI:10.1002/jgt.3190190311) by a bound of 16 on odd-degree vertices alone. It also extends the 12-odd-vertex flow corollary of Chen–Lai–Li–Li–Mao (DOI:10.1002/jgt.10094), not their stronger closed-trail conclusion."
}
```

## Phase 1 — Status as of November 30, 2026

**I found advances, but no proof or disproof of the unrestricted conjecture.** Two post-review results change the starting point:

- **General, not necessarily cubic graphs.** Pintér’s July 24 preprint, revised August 9, proves the conjecture under exclusion of \(P/e\), where \(P\) is the Petersen graph. Combined with Thomas and Thomson’s theorem for \(P-e\), this says that a bridgeless graph without a nowhere-zero 4-flow contains **every proper minor of \(P\)**. These are Theorem 1.1 and Corollary 1.2 of the revised paper. It does not follow that the graph contains \(P\): the models of the different proper minors need not be compatible. ([arxiv.org](https://arxiv.org/abs/2607.22267v2))
- **Cubic graphs.** The August 24 preprint of Inoue, Kawarabayashi, Matsuo, Miyashita, Mohar and Sonobe supplies a written computer-assisted proof of the apex cubic case, Theorem 1.4. Together with the reduction in their Theorem 1.3 and the published doublecross case, this completes the cubic argument. The authors explicitly distinguish it from the still-open general conjecture. They also document the use of language models for software assistance and independent reproduction of computations; I have not independently rerun those checks. ([arxiv.org](https://arxiv.org/abs/2608.22870v1))

Two other distinctions matter. The projective-plane and torus results already covered **noncubic** graphs on those surfaces before the May review. And the October 30 revision of Chen and Shan verifies, for the related Grötzsch problem, that every nontrivial edge-chromatic 3-critical graph of order at most 24 contains \(P-v\) as a minor; they state the unrestricted version as a conjecture. I also searched the OpenAI mathematics manuscript index for “Petersen” and “4-flow” and found no matching entry. ([ieee-focs.org](https://ieee-focs.org/FOCS-2024-Papers/pdfs/FOCS2024-1oojWxXs5YAKfs3z3lBRMF/167400a086/167400a086.pdf))

## Phase 2 — A bound on odd-degree vertices, not on order

**Theorem.** Let \(G\) be a finite bridgeless multigraph. If \(G\) has no nowhere-zero 4-flow and each component has at most \(16\) odd-degree vertices, then \(G\) has a Petersen minor.

The issue is not how to split off the even-degree vertices. That produces a small graph, but it might also introduce a Petersen minor. The point of the proof is to recover **disjoint branch sets in the original graph**. We do this by retaining one or two meeting points of the split-off paths at a time.

For comparison, Lai proved that a bridgeless connected graph on at most \(17\) vertices without a 4-flow **contracts** onto \(P\). Also, the twelve-prescribed-vertex theorem of Chen, Lai, Li, Li and Mao gives the flow conclusion for at most \(12\) odd vertices after reduction to 3-edge-connectivity: if a connected even subgraph \(C\) contains the set \(T\) of odd vertices, take a \(T\)-join \(J\) in \(C\). Then \(C\) and \(E(G)\setminus J\) are two even edge sets covering \(G\), hence give a 4-flow. The theorem above does not assert that there is such a connected \(C\) through sixteen prescribed vertices. ([math.wvu.edu](https://math.wvu.edu/~hlai2/Pdf/Hong-Jian_Lai_Pdf/034-JGT_1995.pdf))

### 1. Split off the even vertices and retain the routes

Work over \(\Gamma=\mathbb F_2^2\). A flow is a nonzero label on every edge such that the incident labels sum to zero at each vertex, counting a loop twice. Existence is equivalent to existence of an integer nowhere-zero 4-flow. ([arxiv.org](https://arxiv.org/html/2607.22267v2))

Suppose there is a counterexample and take a connected component without a flow. We may delete loops. If \(\{e,f\}\) is a two-edge cut, contract \(e\). Any flow of the contraction lifts: assign \(e\) the value on \(f\). Indeed, after undoing the contraction, the imbalance at the endpoint of \(e\) on either shore is exactly the value on \(f\), by summing the vertex equations on that shore. Contraction preserves bridgelessness, cannot introduce a Petersen minor, and cannot increase the number of odd vertices. Thus we may assume \(G\) is 3-edge-connected. Its odd-vertex set \(T\) is nonempty, since otherwise one constant nonzero label is a flow.

Put \(t=|T|\le16\). Completely split off each vertex outside \(T\), preserving 3-edge-connectivity among the remaining vertices. This is Lovász’s even-degree splitting-off theorem: while processing \(s\), one can split a pair at \(s\) preserving connectivity between all vertices other than \(s\), and repeat because the remaining degree of \(s\) is even. Discard loops as they arise. The result is a 3-edge-connected multigraph \(H\) on \(T\). ([chekuri.cs.illinois.edu](https://chekuri.cs.illinois.edu/papers/element-forest-packing-sidma.pdf))

Each edge \(a\) of \(H\) has a route \(R_a\) in \(G\) joining its ends, with no internal vertex in \(T\). The routes are edge-disjoint. Take them to be simple paths by removing closed subtrails. The unused edges of \(G\) form an even subgraph: at each terminal the parity used is its degree parity in \(H\), unchanged by splitting, and every internal passage uses two incidences.

Here is the operation we will use to test intersections. For a set \(Z\) of vertices internal to the routes, form \(H_Z\) from \(H\) by subdividing each edge at its occurrences of members of \(Z\), in route order, and identifying occurrences of the same \(z\). All other meetings are ignored. Then
\[
 |V(H_Z)|=t+|Z|,\qquad
 H_Z\text{ is bridgeless and has no nowhere-zero 4-flow}. \tag{1}
\]
Bridgelessness holds because identifying vertices of a bridgeless subdivision leaves each edge on a closed trail. For the flow assertion, a flow of \(H_Z\) could be copied along the corresponding route segments. Ignored meetings cause no imbalance: each passage contributes its label twice. Assigning a fixed nonzero label to the unused even subgraph would then give a flow of \(G\).

### 2. The small graph has a unique Petersen partition

An **exact Petersen partition** is a partition into ten nonempty connected sets whose contraction, discarding loops but **not** deleting surplus edges between parts, gives \(P\). It is important here that Lai’s result gives an exact contraction, not merely a minor. We use it in the following form:
\[
 \text{A connected bridgeless multigraph of order at most \(17\) without a
 4-flow has an exact Petersen partition.} \tag{2}
\]
Even starting with the simple-graph statement, the multigraph extension follows: contract the ends of any bundle of \(m\ge2\) parallel edges. A flow of the contraction lifts because every element of \(\Gamma\) is a sum of \(m\) nonzero elements. This holds for \(m=2\) and then by induction. Thus one can contract bundles until the simple-graph theorem applies. ([onlinelibrary.wiley.com](https://onlinelibrary.wiley.com/doi/abs/10.1002/jgt.3190190311))

By (1) and (2), \(H\) has an exact Petersen partition \((B_i:i\in V(P))\). In particular \(t\ge10\).

**Uniqueness claim.** This partition of \(V(H)\) is unique up to relabeling.

To see this, first recall why two 3-edge cuts of a 3-edge-connected graph cannot cross. If they cross, all four regions of the two bipartitions are nonempty. Applying cut submodularity to the two shores, and then to one shore and the complement of the other, shows that each region has boundary three and there are no edges between diagonally opposite regions. The quotient on the four regions is therefore a four-cycle with edge multiplicities and all degrees three. Opposite multiplicities are equal; each original cut counts two opposite multiplicities and hence is even, a contradiction.

Every part of either exact partition has boundary three and size at most \(t-9\). A part from each partition cannot together cover \(V(H)\), since \(2(t-9)<t\). Thus intersecting parts from the two partitions are nested. If a part of the second partition meets two or more parts of the first, it must consequently be a union of whole parts of the first. Its boundary gives a 3-edge cut in \(P\). Every such cut isolates one vertex: a smaller shore has odd size at most five, and a shore of size three or five would need respectively three or six internal edges, impossible by girth five. Our union would therefore contain at least nine parts. But its size is at most \(t-9\le7\). This proves the claim.

We also need the following **pullback observation**. Suppose a subdivision \(S\) of a bridgeless graph \(K\) has some subdivision vertices identified, and the resulting graph has an exact Petersen partition. Pull its labels back to \(S\). Each label class still has boundary three. It is connected, since two components of a class would each have boundary at least two. It contains an original vertex of \(K\), since a set consisting entirely of degree-two vertices has even boundary. Consequently, on the path replacing an edge \(u v\) of \(K\), the labels consist of a prefix with the label of \(u\) and a suffix with the label of \(v\). Any other run would be disconnected from the original vertices of its own class. In particular the partition restricts to an exact Petersen partition on \(K\).

### 3. One meeting point determines which branch sets can touch a route

For an edge \(a\) of \(H\), let \(L(a)\) be the set of labels of its ends in the unique partition. It is a singleton for an internal edge of \(B_i\), and is \(\{i,j\}\) for the unique edge between \(B_i\) and \(B_j\).

If several routes meet at an internal vertex \(z\), then
\[
                 \bigcap_{a:\,z\in R_a} L(a)\ne\varnothing. \tag{3}
\]
Indeed, \(H_{\{z\}}\) has at most \(17\) vertices. By (1) and (2) it has an exact Petersen partition. Pull it back to the subdivision of \(H\). By uniqueness its restriction to \(H\) is the partition already fixed, and the label at \(z\) belongs to every indicated \(L(a)\).

Let \(D_i\) be the subgraph of \(G\) consisting of \(B_i\) and all routes of edges internal to \(B_i\). These ten subgraphs are connected and, by (3), pairwise vertex-disjoint. The route of the edge corresponding to \(ij\in E(P)\) meets no \(D_k\) with \(k\notin\{i,j\}\). Trim it to a subpath \(Q_{ij}\) from \(D_i\) to \(D_j\) with interior outside both: use its first visit to \(D_j\) and its last visit to \(D_i\) before that.

At any vertex \(z\) shared by the interiors of two or more trimmed paths, (3) now gives a **forced label** \(\ell(z)\): their Petersen edges have a common end, and this end is unique since \(P\) is simple. It remains to check the order of the forced labels. Without that check, the paths need not give a minor model.

### 4. Two meeting points determine the order

Orient \(Q_{ij}\) from \(D_i\) to \(D_j\). Suppose it encounters shared vertices \(x,y\), in that order, with
\[
                         \ell(x)=j,\qquad \ell(y)=i.
\]
The two-point test graph \(H_{\{x,y\}}\) might have **18** vertices, one too many for (2). But neither point lies in any \(D_h\). Thus only edges *between* the abstract parts \(B_h\) were subdivided in this test. Contract all ten parts \(B_h\) in the test graph to obtain \(W\). Equivalently, \(W\) is formed from a subdivision of \(P\) by identifying the occurrences of \(x\) and the occurrences of \(y\). It is bridgeless and has just \(12\) vertices.

**\(W\) has no 4-flow.** For each \(h\), cap \(H[B_h]\) by contracting its complement in \(H\) to one vertex; this complement is connected since \(P-h\) is connected. The capped graph is bridgeless and has
\[
                       |B_h|+1\le t-8\le8
\]
vertices, so by (2) it has a 4-flow. At the cap its three incident labels are the three different nonzero elements of \(\Gamma\). If \(W\) had a 4-flow, the same would hold at its vertex \(h\). Every permutation of the three nonzero elements is an automorphism of \(\Gamma\), so the flow inside each capped part could be relabeled to match the three prescribed values in order. Expanding the parts would give a flow of \(H_{\{x,y\}}\), contrary to (1).

Apply (2) to \(W\) and pull its partition back to the subdivision of \(P\). Each of the ten parts must contain one of the ten original Petersen vertices, hence exactly one. Name each part by that vertex. The common occurrences of \(x\) must then have label \(j\), and those of \(y\) label \(i\). This contradicts the prefix–suffix property on the edge \(ij\). Therefore **all forced \(i\)-labels precede all forced \(j\)-labels** on \(Q_{ij}\).

Now choose one edge on each \(Q_{ij}\) separating its \(i\)-labeled vertices from its \(j\)-labeled vertices, counting the two endpoints as labeled. Add the prefix up to that edge to \(D_i\) and the suffix after it to \(D_j\). The enlarged sets remain connected. They remain disjoint because every shared interior vertex was forced to the same part on every path using it. The chosen edges join precisely the pairs needed for a Petersen minor in \(G\). This is the desired contradiction. \(\square\)

**Where the argument stops.** A counterexample must therefore have a component with at least **18 odd-degree vertices**. At that threshold it is not enough to improve the bookkeeping by one vertex: the 18-vertex Blanuša snarks have no 4-flow and do **not** contract onto \(P\). They are not counterexamples to Tutte, but they show that the exact-partition input used to control route intersections cannot simply be continued to larger orders. ([math.wvu.edu](https://math.wvu.edu/~hlai2/Pdf/Hong-Jian_Lai_Pdf/034-JGT_1995.pdf))