```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Bondy's conjecture remains open, but among all graphs obtained by wiring m Petersen four-poles over a 4-edge-connected quartic skeleton, the minimum circumference is exactly 7m+2 for every m≥3.",
  "would_publish": true,
  "caveats": "The exact formula requires Petersen four-poles. A second linear bound allows pieces of unbounded order but requires a planar embedding of each piece with its four terminals on one face.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Ján Mazák, Cubic graphs with circumference ratio 21/22 and cyclic connectivity 5, arXiv:2611.22037",
    "Jie Ma and Ziyuan Zhao, Linear circumference in vertex-transitive graphs, arXiv:2610.02053",
    "OpenAI, Paired states and Hamiltonian cycles in cubic bipartite planar graphs, OpenAI Math Release, September 24, 2026; exposition by Zhentao Li, A note on the proof of Barnette's conjecture, arXiv:2610.30490",
    "Edita Máčajová and Ján Mazák, Cubic graphs with large circumference deficit, arXiv:1310.1042, DOI:10.1002/jgt.21911",
    "Klas Markström, Improved bounds for the shortness coefficient of cyclically 4-edge connected cubic graphs and snarks, arXiv:1309.3870",
    "Qinghai Liu, Xingxing Yu and Zhao Zhang, Circumference of 3-connected cubic graphs, arXiv:1708.08865, DOI:10.1016/j.jctb.2017.08.008"
  ],
  "new_relative_to": "Máčajová–Mazák, Theorem 2, determine the circumference for a ring of Petersen four-poles; Markström, Corollary 2.4, gives positivity for fixed-block substitutions. The formula below determines the circumference for every wiring of the Petersen four-pole, proving that the ring is extremal over all such wirings."
}
```

## Phase 1 — Status as of November 30, 2026

**I found no proof or disproof for the full class.** I searched for the conjecture under Bondy's name, the shortness coefficient of cyclically 4-connected cubic graphs, the dominating-cycle and 4-connected-line-graph formulations, papers citing the circumference-deficit construction, and results in the OpenAI mathematics release. Three developments since September 10 are relevant:

- **A new upper bound for a stricter class.** Ján Mazák, arXiv:2611.22037, November 17, 2026, Theorem 1, constructs cyclically 5-edge-connected graphs of order \(22m\) and circumference exactly \(21m\), for every \(m\ge3\). This improves \(24/25\) to \(21/22\) for that class. It does **not** improve the \(7/8\) asymptotic upper bound for cyclic connectivity four. The introduction explicitly reports that no general linear lower bound is known for any fixed cyclic connectivity; the acknowledgments credit language models with assistance on the proofs and code. ([arxiv.org](https://arxiv.org/pdf/2611.22037))
- **A linear lower bound under symmetry.** Jie Ma and Ziyuan Zhao, arXiv:2610.02053, October 1, 2026, Theorem 1.1, obtain an absolute linear circumference bound for every connected vertex-transitive graph of order at least three. This settles the vertex-transitive subcase here, with no cyclic-connectivity assumption. Their AI declaration describes the role of GPT-6. ([arxiv.org](https://arxiv.org/pdf/2610.02053))
- **A planar bipartite result.** The September 24 OpenAI manuscript gives a proof of Barnette's conjecture, with an October 21 exposition by Zhentao Li. Its main theorem gives circumference \(n\) under the additional hypotheses of planarity and bipartiteness. For the planar subcase of Bondy's problem, even without bipartiteness, a dominating cycle and hence a \(3n/4\) bound were already known. ([github.com](https://github.com/openai/math/blob/main/preprints/Paired-states-and-Hamiltonian-cycles-in-cubic-bipartite-planar-graphs-September-24-2026/build/paper.tex))

For the unrestricted attack, the relevant benchmarks are Liu–Yu–Zhang's \(\Omega(n^{4/5})\) lower bound for all 3-connected cubic graphs, with a small further exponent improvement noted in their concluding remarks, and Máčajová–Mazák's graphs of order \(8m\) and circumference \(7m+2\). The latter give limiting ratio \(7/8\), not merely the rounded \(0.876\) in the review. ([arxiv.org](https://arxiv.org/abs/1708.08865))

## Phase 2 — Can a different wiring beat the \(7/8\) construction?

The answer is **no if the eight-vertex building block is kept fixed**, even if both the skeleton and every attachment are changed. In fact, the circumference deficit is exactly a connected vertex-cover number minus one.

### 1. Exact circumference for Petersen four-pole substitutions

Let \(B\) be the Petersen graph with two adjacent vertices deleted. Its four degree-two vertices are its *terminals*. The two terminals formerly adjacent to each deleted vertex form a *side*. Let \(F\) be a connected loopless 4-regular multigraph on \(m\ge3\) vertices. Replace every vertex by a copy of \(B\), assigning its four incident edge-ends bijectively to the terminals in any order. Write \(G\) for the resulting cubic graph. When \(F\) is 4-edge-connected, \(G\) is cyclically 4-edge-connected by Markström's substitution lemma, and is therefore also 3-connected. ([arxiv.org](https://arxiv.org/abs/1309.3870))

At each vertex of \(F\), pair the edge-ends belonging to the same side of \(B\). Following these pairings partitions \(E(F)\) into closed trails, which I call **tracks**. Define a multigraph \(T\):

- its vertices are the tracks;
- each copy of \(B\) gives one edge of \(T\), joining the tracks on its two sides.

The edge is a loop if the two sides belong to the same track. The graph \(T\) is connected because \(F\) is connected. Let \(\tau_c(T)\) be the least size of a nonempty vertex cover inducing a connected subgraph; a loop must be covered by its endpoint.

**Theorem.** For every such wiring,
\[
\boxed{\operatorname{circ}(G)=8m-\tau_c(T)+1.}
\]
Moreover, some cycle attaining this length is dominating.

**Local path choices.** Label \(B\) as the cycle \(0,1,\ldots,7,0\) with chords \(15\) and \(37\). Its sides are \(\{0,4\}\) and \(\{2,6\}\). The following witnesses give all the lower bounds needed; rotation by two gives the other symmetric cases. ([combinatorics.org](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v23i2p6/pdf))

| Required traversal | Paths in \(B\) | Vertices covered |
|---|---|---:|
| One path joining the terminals of one side | \(0,1,2,3,7,6,5,4\) | 8 |
| Two paths, each joining the terminals of its own side | \(0,1,5,4\) and \(2,3,7,6\) | 8 |
| Two paths pairing terminals across sides | \(0,1,2\) and \(4,3,7,6\) | 7 |

The crucial upper bound is that **a traversal changing sides cannot cover eight vertices**. For a single across-sides path, restoring the two deleted vertices and their common edge would complete a spanning path to a Hamilton cycle of the Petersen graph. For two disjoint across-sides paths covering all eight vertices, restoring the two deleted vertices, now *without* their common edge, would again give a Hamilton cycle. This is the local obstruction used by Máčajová–Mazák. ([arxiv.org](https://arxiv.org/pdf/1310.1042))

**Lower bound.** Take a minimum connected vertex cover \(S\) of \(T\). Keep all external edges belonging to tracks in \(S\). Every block has at least one selected side. If it has one, use the spanning path in the first row of the table; if it has two, use the spanning pair in the second row. The result covers all \(8m\) vertices with exactly \(|S|\) disjoint cycles, one per selected track.

Choose a spanning tree of \(T[S]\). In the block corresponding to each tree edge, switch from the second row to the third. Each switch merges two cycles and loses exactly one vertex: after any subset of the tree edges has been processed, the cycles correspond to the components of that forest on \(S\). Thus the final result is one cycle of length \(8m-|S|+1\). The missed vertices are nonterminals, at most one per block, so they form an independent set.

**Upper bound.** Consider a cycle \(C\) using external edges, and let \(S\) be the tracks of those edges. Read their track labels in order around \(C\). A change of label takes place in a block joining the corresponding two vertices of \(T\). Consequently, the distinct blocks where the label changes give a connected graph on \(S\). There are at least \(|S|-1\) such blocks, and each misses at least one vertex by the local obstruction.

Let \(q=|E(T-S)|\), counting loops and multiplicities. The \(q\) corresponding blocks are not visited at all. Hence
\[
|C|\le 8m-8q-(|S|-1).
\]
Although \(S\) need not cover \(T\), it can be extended to a connected vertex cover by adding at most \(q\) vertices. Indeed, take any component of \(T-S\) containing an edge. It has a vertex adjacent to \(S\); that vertex is incident to an uncovered edge of the component, including when the component is a singleton with a loop. Adding it preserves connectivity and decreases \(q\). Thus \(\tau_c(T)\le |S|+q\), giving the required upper bound.

A cycle wholly inside one block has length at most eight and cannot be longer: there are at most \(m\) tracks, since they partition \(2m\) edges and each has length at least two. The lower-bound construction therefore already gives at least \(7m+1\). This completes the proof.

**Sharp extremal consequence.** If \(T\) has at most \(m-1\) vertices, then \(\tau_c(T)\le m-1\). Otherwise every track has length two. The degree of a track in \(T\), counting loops twice, equals its length, so in this case \(T\) is a connected 2-regular multigraph on \(m\ge3\) vertices: it is \(C_m\), with \(\tau_c(T)=m-1\). In all cases,
\[
\operatorname{circ}(G)\ge 7m+2.
\]
Equality is attained by taking \(F\) to be a doubled \(m\)-cycle and pairing each pair of parallel edges at both ends. Then \(T=C_m\). Thus the Máčajová–Mazák ring is extremal among **all** these substitutions, not just among circular arrangements. For comparison, if \(F\) is simple, every track has length at least three, and the stronger bound is \(8m-\lfloor2m/3\rfloor+1\). ([arxiv.org](https://arxiv.org/pdf/1310.1042))

### 2. A linear case with pieces of unbounded order

There is also a way to remove the fixed-block assumption. Suppose a graph \(G\) in Bondy's class is partitioned into induced 2-connected pieces \(H_i\). Exactly four edges leave each piece, at four distinct terminals. Suppose each \(H_i\) has a plane embedding with its terminals on one face. **Neither the graph obtained by contracting the pieces nor \(G\) itself is required to be planar.**

**Proposition.** Such a \(G\) has a dominating cycle using *every* edge between pieces. In particular, \(\operatorname{circ}(G)\ge 3|V(G)|/4\), independently of the orders of the pieces.

The assembly fact is that it suffices to realize **two distinct pairings** of the terminals in each piece by disjoint paths with the desired coverage. Start with any of the allowed pairings everywhere. If the resulting union has several cycles, connectedness of the contracted graph gives a piece whose two paths belong to different cycles. Switching to the other pairing merges those cycles. This is the transition argument underlying Markström's lifting lemma; the issue here is to preserve domination at every switch. ([arxiv.org](https://arxiv.org/abs/1309.3870))

To do that, write \(a,b,c,d\) for the terminals in cyclic order on the outer face of one piece \(H\). Draw a new path \(bxc\) in that face, with \(a,d\) and the edge \(bx\) still on the outer face. The augmented graph is 2-connected. Thomassen's Tutte-path theorem gives an \(a\)-to-\(d\) path through \(bx\) such that every component off the path has at most three attachment vertices on it. The path must use \(xc\) as well. Deleting \(x\) yields two disjoint paths in \(H\). Their pairing is \(ab\mid cd\): the alternative \(ac\mid bd\) is impossible for alternating terminals in a disk. Rotating the labels gives \(bc\mid da\). ([onlinelibrary.wiley.com](https://onlinelibrary.wiley.com/doi/abs/10.1002/jgt.3190070205))

For either pairing, consider a component \(K\) missed by the paths. All four terminals were visited, so \(K\) has no edges leaving the piece. Each attachment vertex has room for at most one edge to \(K\): internal path vertices use two edges, and the path endpoints \(a,d\) have degree two in the piece. Hence \(|\delta_G(K)|\le3\).

In a 3-connected, cyclically 4-edge-connected cubic graph, such a cut cannot have at least two vertices on both shores. Indeed, a forest on \(s\ge2\) vertices with \(k\ge1\) components has \(s+2k\ge4\) outgoing edges in a cubic graph; a cut of size at most three with two nonsingleton shores would therefore have cycles on both sides. Since the complement of \(K\) contains all four terminals, \(K\) is a singleton.

Both local pairings thus leave an independent set uncovered. The assembly step preserves this property globally because all terminals are covered. Finally, if the resulting cycle has length \(L\), the \(n-L\) omitted vertices send \(3(n-L)\) edges to it, and each cycle vertex receives at most one. Thus \(3(n-L)\le L\), as claimed.

**Remaining gap.** The exact formula rules out an attempt to disprove Bondy's conjecture by rewiring the known eight-vertex obstruction. The second result handles arbitrarily large pieces when their terminals lie on one face. Neither hypothesis is forced by cyclic 4-edge-connectivity: a cyclically 5-edge-connected graph does not even admit a partition of this kind into cyclic four-terminal pieces. I obtain no absolute linear lower bound in that remaining case. ([arxiv.org](https://arxiv.org/pdf/2611.22037))