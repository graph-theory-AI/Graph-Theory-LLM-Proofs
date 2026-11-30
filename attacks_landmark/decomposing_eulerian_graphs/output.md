```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I obtain a uniform bound of 24-edge-connectivity, and at the conjectured bound of 6 I prove the result whenever every non-loop edge has a parallel mate.",
  "would_publish": true,
  "caveats": "The unrestricted 6-edge-connected case remains open. The parallel-edge result uses the 2026 cycle double cover theorem; the bound of 24 does not. Novelty is relative to the literature located.",
  "status_check": "open",
  "status_sources": [
    "Matt DeVos, Stable Bases and Circuit Decompositions, SFU manuscript, Conjecture 1.4, Theorem 1.5 and Corollary 1.6",
    "Ron Aharoni and Eli Berger, The intersection of a matroid and a simplicial complex, DOI 10.1090/S0002-9947-06-03833-5, Theorem 12.2",
    "Herbert Fleischner, Behrooz Bagheri Gh., Cun-Quan Zhang and Zhang Zhang, Cycle covers (III) – Compatible circuit decomposition and K5-transition minor, DOI 10.1016/j.jctb.2018.11.008, Theorem 1",
    "Nikolay Ulyanov, Graph Puzzles III.1: A proof of Sabidussi’s compatibility conjecture with 4 colours, arXiv:2607.13225v2, Theorem 1.1",
    "OpenAI, A proof of the cycle double cover conjecture, July 2026; independent exposition by Sang-il Oum, A proof of the cycle double cover conjecture by OpenAI: An exposition, arXiv:2607.16356, Theorem 1",
    "Guantao Chen and Songling Shan, An Asymptotically Sharp Form of the Overfull Conjecture, arXiv:2611.32763, Theorem 5.16 and its application",
    "Hideto Ishihara, Fundamental theory of information technology, DOI 10.11517/jsaisigtwo.2025.AGI-031_01, §2.196, Theorem 104 (claim without a lifting argument)"
  ],
  "new_relative_to": "DeVos explicitly obtains 80; substituting Aharoni–Berger into his five-tree argument already gives 40. The three-tree parity argument below gives 24 and four compatible even edge sets. The parallel-edge theorem allows arbitrary forbidden pairs, not just the canonical pairs of a doubled graph or the previously proposed 3H+2J family."
}
```

## Phase 1 — Status as of November 30, 2026

I found **no verified resolution for arbitrary \(P\) at edge-connectivity 6**. I searched for “compatible circuit decomposition,” “2-transition system,” and “forbidden system” together with DeVos, edge-connectivity, spanning trees, and doubled graphs; checked recent papers citing the decomposition results; and searched the OpenAI mathematics manuscript index. A November 24 preprint by Chen and Shan is a recent citation, but its Theorem 5.16 invokes Fan–Zhang for \(K_5\)-minor-free quotients, not for arbitrary 6-edge-connected graphs. The 2019 theorem of Fleischner et al. has a transition-minor exclusion. Ishihara’s §2.196 does state the target as Theorem 104, but its proposed induction does not explain how to lift a decomposition through the contraction while preserving the forbidden pairs. I do not count it as a proof. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/CONTENTS.md))

Two AI-assisted results matter here. Ulyanov’s Theorem 1.1, first posted July 14 and revised October 5, proves the Euler-tour-induced case, even with four even colour classes. Its hypothesis is **one prescribed Euler tour**; following an arbitrary full pairing can instead produce several closed trails. The cycle double cover theorem proves the canonical doubled-graph case, where the two copies of each edge are forbidden together. It does not directly assign those copies when \(P\) instead pairs copies of *different* edges. That assignment is the issue addressed in Theorem 2 below. ([arxiv.org](https://arxiv.org/abs/2607.13225))

There is also a correction to the quantitative baseline. DeVos explicitly proves **80**, but his proof uses the connectivity bound to obtain five edge-disjoint spanning trees whose **union** is stable in a maximum-degree-two conflict graph. Aharoni–Berger’s Theorem 12.2 gives a stable base from four disjoint matroid bases in this setting. Applied to the fivefold union of the graphic matroid, twenty spanning trees therefore suffice, so **40 is already implicit**. The improvement below is from five trees with stable union to three, not just the substitution of the stronger stable-base theorem. ([sfu.ca](https://www.sfu.ca/~mdevos/papers/sbase.pdf))

## Phase 2 — Two partial results

A cycle here is a connected 2-regular subgraph, so two parallel edges can form a cycle. Under the question’s definition using parts of the **edge set**, loops can be set aside as individual cycles. We may thus work with loopless multigraphs.

### 1. A uniform bound of 24

**Theorem 1.** Let \(G\) be Eulerian and contain twelve edge-disjoint spanning trees. For every 2-transition system \(P\), the edges of \(G\) can be partitioned into at most four even edge sets, each containing no forbidden pair. In particular, every **24-edge-connected** Eulerian graph admits a compatible cycle decomposition for every \(P\).

**Proof.** Form the conflict graph \(\Gamma\) on \(E(G)\), joining two edges if they form a forbidden pair. Each edge has at most one partner at each end, so \(\Delta(\Gamma)\le 2\).

Let \(M\) be the union of three copies of the graphic matroid of \(G\): an independent set is one partitionable into three forests. Its rank is \(3(|V(G)|-1)\), since \(G\) contains three disjoint spanning trees. Grouping the twelve given trees in threes gives four disjoint bases of \(M\). By Aharoni–Berger’s stable-base theorem, \(M\) has a base \(S\) stable in \(\Gamma\). Partition \(S\) into three forests \(T_1,T_2,T_3\). By the size of \(S\), each is a spanning tree. ([sfu.ca](https://www.sfu.ca/~mdevos/papers/sbase.pdf))

Precolour the edges of \(T_i\) with colour \(i\). Since \(S\) is stable, this is a proper partial colouring of \(\Gamma\). Extend it greedily to a proper three-colouring of \(\Gamma\); each vertex being coloured has at most two coloured neighbours. Write \(A_i\) for colour class \(i\).

Now introduce **one spare colour**. For each \(i\), let \(O_i\) be the odd-degree vertices of \((V(G),A_i)\). There is a set \(J_i\subseteq T_i\) whose odd-degree vertex set is exactly \(O_i\): pair up the vertices of \(O_i\) and take the symmetric difference of the corresponding tree paths. Move \(J_i\) from colour \(i\) to the spare colour. Then:

- Each \(A_i\setminus J_i\) is even and remains stable.
- The spare class \(J_1\cup J_2\cup J_3\) is stable because it is contained in \(S\).
- The spare class is even because its complement is the disjoint union of three even sets and \(G\) is even.

Splitting each even class into simple cycles now gives the required decomposition. Finally, a 24-edge-connected graph has twelve edge-disjoint spanning trees by Nash-Williams–Tutte: a partition into \(r\ge2\) parts has at least \(24r/2\ge12(r-1)\) crossing edges. \(\square\) ([arxiv.org](https://arxiv.org/abs/0911.2809))

### 2. At connectivity 6: all parallel classes of size at least two

**Theorem 2.** Let \(G\) be an Eulerian multigraph in which every edge has a parallel mate. For any 2-transition system \(P\), there is a compatible cycle decomposition **if and only if no two-edge cut is a forbidden pair**. In particular, **4-edge-connectivity suffices** in this class.

The point is that the forbidden pairs need not respect the parallel classes. We first handle that issue for doubled graphs.

**Doubled-graph lemma.** Let \(2H\) be obtained by doubling each edge of a loopless multigraph \(H\). Call \(e\in E(H)\) *locked* if its two copies are paired by \(P\) at at least one end. Then \((2H,P)\) has a compatible decomposition if and only if no locked edge is a bridge of \(H\).

**Proof.** A locked bridge gives a forbidden two-edge cut in \(2H\), proving necessity. For sufficiency, write \(L\) for the locked edges and choose a spanning forest \(F\) of \((V(H),E(H)\setminus L)\). Every \(e\in L\) is still a nonbridge in \(L\cup F\): an alternative path between its ends in \(H-e\) can have each unlocked segment replaced by a walk in \(F\). Delete all bridges of \(L\cup F\), obtaining \(K\). Thus
\[
L\subseteq E(K),\qquad K\text{ is bridgeless},\qquad E(K)\setminus L\subseteq F.
\]
For every edge outside \(K\), put its two copies in their own digon. This is legal since the edge is unlocked.

Take a cycle double cover of \(K\), component by component, using the cycle double cover theorem. Regard the cycles as indexed, even when two are identical. Each \(e\in E(K)\) has two cover occurrences. We must biject its two physical copies to these occurrences, using the **same assignment at both ends**. ([cdn.openai.com](https://cdn.openai.com/pdf/04d1d1e4-bc75-476a-97cf-49055cd98d31/cdc_proof.pdf))

**Local claim.** At a vertex \(v\), the assignments can be made to avoid all forbidden pairs at \(v\), even if the assignment on one incident edge is prescribed.

To see this, form a multigraph \(D_v\) whose vertices are the \(K\)-edges incident with \(v\). For every cover cycle passing through \(v\), join the two edges it uses there. Then \(D_v\) is loopless and 2-regular. An assignment at a vertex \(e\) of \(D_v\) puts one copy of \(e\) on each of its two incident links. We need the two copies placed on each link not to be forbidden together.

Consider one cycle component of \(D_v\).

- **Length two.** After the assignment at one end is chosen, there are two bijections to the copies at the other end. The forbidden cross-pairs form a matching in \(K_{2,2}\), so at least one bijection avoids them.
- **Length at least three, with an unconstrained link.** Delete a link across which no pair is forbidden. On the resulting path, extend in both directions from the prescribed assignment, or from any starting vertex if none is prescribed. At each step the already placed copy forbids at most one of the two choices.
- **Length \(r\ge3\), with every link constrained.** The \(r\) links require at least \(r\) distinct forbidden pairs. There are only \(2r\) copies in the component, and the forbidden pairs at \(v\) are disjoint. Hence there is exactly one forbidden pair per link; at each vertex one copy is paired toward each neighbour. At every vertex except the possibly prescribed one, put each copy on the link **opposite** its forbidden partner. Every link has at least one such endpoint, so every link is safe.

This proves the claim. Notice also that if the two copies of \(e\) are paired to each other at \(v\), the assignment on \(e\) is irrelevant at \(v\): no cover cycle uses \(e\) twice, and neither copy has another partner there.

To make the local choices consistent, root each tree of the forest \(E(K)\setminus L\) and process vertices parent before child. At \(v\), at most one unlocked incident edge has an assignment already fixed: its parent edge. For a locked edge, choose its assignment at the endpoint where its copies are **not** paired to each other, if such an endpoint exists. At the other endpoint its assignment is irrelevant. If the copies are paired at both ends, choose arbitrarily. The local claim therefore applies at every step with at most one relevant prescription.

The resulting lifted cover cycles use each physical copy exactly once and avoid all forbidden pairs. Together with the digons set aside earlier, they prove the lemma. \(\square\)

**Proof of Theorem 2.** Necessity follows because a cycle using one edge of a two-edge cut must use the other.

For sufficiency, let \(m_{uv}\) be the multiplicity of the bundle between \(u\) and \(v\). Form the simple graph \(Q\) with edge \(uv\) precisely when \(m_{uv}\) is odd. Since \(G\) is even, \(Q\) is even. Decompose \(Q\) into simple cycles. Realize each of these cycles in \(G\) by greedily choosing one physical copy of each of its edges. Every odd bundle has at least **three** copies. The two neighbours of an edge on its chosen cycle exclude at most two copies in total, so all these cycles can be made compatible.

After removing them, the remaining graph is \(2H\), where \(H\) has \(\lfloor m_{uv}/2\rfloor\) edges between \(u\) and \(v\). Pair the remaining copies within each bundle arbitrarily to define this doubling. Suppose \(H\) has a bridge. Across its bridge cut there is exactly one bundle of \(G\), since every original bundle survives in \(H\). Its original multiplicity was either two or three. Every cut of \(G\) is even, so that multiplicity was **two**. These are the original two edges of a cut of \(G\); by hypothesis they were not forbidden together at either end. Thus the bridge is not locked.

The doubled-graph lemma applies to the remaining graph with the restricted transition system. Adding back the compatible cycles chosen from \(Q\) completes the decomposition. \(\square\)

**What remains.** A counterexample to the original conjecture must therefore have an edge with no parallel mate and fewer than twelve edge-disjoint spanning trees. The gap at 6 is not just a loose use of the tree-packing theorem: in a fully paired 6-regular graph on \(n>2\) vertices, a stable edge set has degree at most three at each vertex, hence at most \(3n/2<3(n-1)\) edges. It cannot contain the three spanning trees used in Theorem 1.