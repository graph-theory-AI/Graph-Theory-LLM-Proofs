```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The general conjecture remains open, but the argument below gives a nowhere-zero 5-flow for every bridgeless graph of Euler genus at most 37 and for every bridgeless graph on fewer than 142 vertices.",
  "would_publish": true,
  "caveats": "The proof uses previously reported exact rational matrix ranks for short cycles, including the 11-cycle computation; I inspected the tables and their use but did not rerun those computations.",
  "status_check": "partially_advanced",
  "status_sources": [
    "P. D. Seymour, Nowhere-zero 6-flows, DOI 10.1016/0095-8956(81)90058-7",
    "Giuseppe Mazzuoccolo and Eckhard Steffen, Nowhere-zero 5-flows on cubic graphs with oddness 4, arXiv:1412.5398",
    "Jiaao Li and Bo Su, Nowhere-zero 5-flows for graphs with bounded genus, DOI 10.15960/j.cnki.issn.1007-6093.2025.03.006",
    "Amir Jafari, The Modular Nash–Williams Theorem, arXiv:2610.07034v4",
    "Sang-il Oum, A proof of the cycle double cover conjecture by OpenAI: An exposition, arXiv:2607.16356v3",
    "Felipe Santibáñez-Leal, Exact Invariants of Five Counterexamples to the Petersen Coloring Conjecture: Covers, Flows, Defect Two and Unbounded Abnormal Edges, DOI 10.5281/zenodo.24239715",
    "Imran Allie, Weak oddness to resistance ratios in snarks, arXiv:2611.32276"
  ],
  "new_relative_to": "Li and Su prove the conjecture through Euler genus 20. I obtain Euler genus 37 by combining a surface-preserving short-face reduction with an order bound from the irregular Moore bound and a balanced valuation."
}
```

## Phase 1 — Status as of November 30, 2026

I found **no proof or disproof of the general conjecture**. I searched for both “5-flow” and “five-flow,” including post-review arXiv results, work citing the oddness and girth results, bounded-genus improvements, and AI-produced proofs. I also checked the `openai/math` manuscript index. Allie’s November 24 preprint still identifies Tutte’s conjecture as open. Seymour’s 6 remains the best universal **integer** bound I found. ([arxiv.org](https://arxiv.org/pdf/2611.32276))

There is a post-review advance on the **circular** bound. Jafari’s November 4 revision, Theorem 20, bounds the circular flow number by \(2+2/(\tau_f-1)\), where \(\tau_f\) is the fractional spanning-tree packing number. For a 3-edge-connected cubic graph on \(n\) vertices, the estimate in the same paper gives
\[
F_c(G)\le \frac{6n}{n+2}<6.
\]
This is strictly better than 6 for each such graph, but it does not give 5 for large \(n\). ([arxiv.org](https://arxiv.org/abs/2610.07034v4))

Two nearby results are worth distinguishing from a resolution. The AI-produced cycle-double-cover proof does not give the **orientable 5-cycle double cover** that would imply a 5-flow; Oum makes the distinction explicitly in §9.3. And the counterexamples to Petersen coloring are not counterexamples here: Santibáñez-Leal reports explicit nowhere-zero 5-flows on all five examined graphs. ([arxiv.org](https://arxiv.org/html/2607.16356v3))

For the attack below, the relevant published benchmark is missing from the supplied review: **Li and Su proved the conjecture for Euler genus at most 20 in 2025**. I found no larger published Euler-genus threshold. ([ort.shu.edu.cn](https://www.ort.shu.edu.cn/EN/10.15960/j.cnki.issn.1007-6093.2025.03.006))

## Phase 2 — A bounded-genus and bounded-order result

**Theorem.** A finite bridgeless graph has a nowhere-zero 5-flow if either

1. it has fewer than \(142\) vertices, or
2. its Euler genus is at most \(37\).

The distinction that matters in the proof is this: a counterexample minimal **on a surface** cannot simply be assumed to have all the properties of a globally minimal counterexample. I will show that the short-cycle reductions preserve the surface when applied to **facial** cycles. That suffices: a surface-minimal counterexample of Euler genus at most \(\gamma\) will have at most \(4(\gamma-2)\) vertices.

### 1. The short-cycle input

Work over \(\mathbb Z_5\); by Tutte’s equivalence this is enough for an integer nowhere-zero 5-flow. Consider a chordless cycle \(C_q\) in a cubic graph, with one external edge at each vertex. The following are the two local implications needed. In each, the conclusion is **existence** of a flow on the original graph, not extension of a particular flow. ([web.mat.upc.edu](https://web.mat.upc.edu/ignacio.m.pelayo/research/bgw2016-PAGE64.pdf))

* **Contraction.** For \(3\le q\le9\), if the graph with \(C_q\) contracted to a vertex has a nowhere-zero 5-flow, so does the original graph.
* **Adjacent-pair replacement.** For \(q=10,11\), choose four consecutive vertices \(a,b,c,d\) on \(C_q\). Let \(u,w\) be the off-cycle neighbors of \(b,c\), respectively. Delete \(b,c\) and add \(ad,uw\). If the resulting graph has a nowhere-zero 5-flow, so does the original graph. ([dspace.cuni.cz](https://dspace.cuni.cz/bitstream/handle/20.500.11956/62557/DPTX_2013_2_11320_0_392261_0_148932.pdf?isAllowed=y&sequence=1))

Here is why the cited computations give these implications for an **arbitrary exterior**, a point needed for the surface argument. For a network exterior \(I\), let \(L_I(s)\) count its nowhere-zero flows with prescribed nonzero terminal values \(s_1,\ldots,s_q\) summing to zero. For a partition \(P\) of the terminals put
\[
\chi_P(s)=\mathbf 1\!\left[\sum_{i\in B}s_i=0\ \text{for every block } B\in P\right].
\]
Then \(L_I\) is a linear combination of the \(\chi_P\). Indeed, use inclusion-exclusion on internal edges assigned zero. For any set of edges forced to zero, solvability requires precisely that the total terminal demand vanish in each remaining component; when solvable, the number of solutions is independent of the demands. This is the counting identity used in Kochol’s method. ([web.mat.upc.edu](https://web.mat.upc.edu/ignacio.m.pelayo/research/bgw2016-PAGE64.pdf))

For contraction, the rows \((\chi_P(s))_P\) for terminal tuples realizable on the cycle span all the rows for balanced nonzero tuples. For \(q\le4\), one can instead see extension directly: the starting value around the cycle has at most \(q\) forbidden residues. For \(q=5,\ldots,9\), the respective rational ranks, unchanged on adjoining all the rows, are \(11,40,147,568,2227\), in Korcsok’s Table 2.2. Thus if \(L_I\) vanishes on all cycle-realizable tuples, it vanishes on every tuple realizable at the contracted vertex. ([dspace.cuni.cz](https://dspace.cuni.cz/bitstream/handle/20.500.11956/62557/DPTX_2013_2_11320_0_392261_0_148932.pdf?isAllowed=y&sequence=1))

For the adjacent-pair replacement the rows are symmetrized over the dihedral group of the cycle. Adjoining the rows realizable on the shorter cycle plus the paired terminals does not increase the rank: the ranks are \(539\) for \(q=10\) and \(1699\) for \(q=11\). If the original graph has no flow, then \(\sum_{\pi\in D_q}L_I(\pi s)\) vanishes on the cycle-realizable tuples, since these tuples are dihedrally invariant as a set. The rank equality implies it vanishes on the replacement tuples. Every summand is nonnegative, so the identity summand vanishes there too. This proves the second implication without requiring any symmetry of \(I\). The replacement and its terminal ordering are also explicit in the source code, Appendix A.2. ([dspace.cuni.cz](https://dspace.cuni.cz/bitstream/handle/20.500.11956/62557/DPTX_2013_2_11320_0_392261_0_148932.pdf?isAllowed=y&sequence=1))

### 2. Minimal counterexamples under a surface or order restriction

Impose either an upper bound on the order or an upper bound on the Euler genus. Suppose there is a counterexample under that restriction, and choose one, \(G\), with as few edges as possible, discarding isolated vertices. It is connected. The reductions below never increase the order.

First, \(G\) is simple and has minimum degree at least three. A loop can be deleted and restored with any nonzero value. Parallel edges \(xy\) can be dealt with by identifying \(x,y\) and deleting the resulting loops: any required net transfer from \(x\) to \(y\) can be expressed as a sum of two nonzero residues modulo 5, after assigning any other parallel edges. Suppressing a degree-two vertex also preserves flowability. These reductions preserve embeddability and bridgelessness.

Every cut of size two or three with at least two vertices on each side is impossible. Both shores are connected, since otherwise at least four edges leave a disconnected shore in a connected bridgeless graph. Contract each shore in turn and delete its internal edges. The two smaller bridgeless minors have flows. For two or three terminals, every balanced nonzero tuple has the same partition indicators: no proper nonempty subset sums to zero. Hence the counting identity above shows that each shore admits **every** balanced nonzero boundary tuple if it admits one. The two flows can therefore be chosen to agree across the cut.

Now, if \(v\) has degree at least four, split off two edges \(vx,vy\), replacing them by \(xy\); choose them consecutive in the rotation at \(v\) if preserving an embedding. The only cuts that decrease have a shore omitting \(v\) and containing both \(x,y\), and their size decreases by two. Each had size at least four, by the preceding cut property or, if the opposite shore is \(\{v\}\), by the degree of \(v\). The split graph is thus connected and bridgeless. Its flow lifts along \(xvy\). This contradiction proves that \(G\) is cubic.

A shortest cycle of length at most nine could now be contracted by §1. Its contraction is an embeddable bridgeless minor, so \(G\) has girth at least ten.

Consider next a 10- or 11-cycle. It has no chord, and the vertices \(u,w\) in the adjacent-pair replacement are distinct, by the girth bound. **The replacement is bridgeless.** To check this, first contract the cycle to a hub and split off its edges to \(u,w\). A shore omitting the hub loses two cut edges only if it contains both \(u,w\); its boundary in \(G\) then had size at least four. All other cuts keep their size. Expanding the hub into the shorter cycle cannot create a bridge: a cut splitting that cycle already has size at least two.

With only an order restriction, the replacement is therefore always available, and \(G\) has girth at least twelve. With a surface restriction it is available whenever the cycle bounds a disk face: draw \(ad\) inside that face and draw \(uw\) along the old path \(ubcw\). These arcs do not cross. Thus a surface-minimal \(G\) has **no simple facial cycle of length less than twelve**.

Take a cellular embedding of \(G\) of Euler genus \(h\le\gamma\); one may obtain such an embedding by capping the boundary of a regular neighborhood of an embedding. A facial walk cannot immediately reverse an edge in this cubic graph. If it repeats a vertex, the two positive-length closed portions each contain a cycle and hence each have length at least ten. Consequently **every facial walk has length at least twelve**, even without assuming that every face boundary is simple.

Writing \(n=|V(G)|\) and \(f\) for the number of faces gives
\[
12f\le 3n,\qquad 2-h=n-\frac{3n}{2}+f\le-\frac n4.
\]
We have proved the surface reduction
\[
\boxed{n\le4(\gamma-2).} \tag{1}
\]

### 3. Ruling out small cubic graphs of girth at least twelve

We first prove a useful separate case:

**Lemma.** A bridgeless cubic graph of girth at least twelve, order at most \(168\), and oddness at most eight has a nowhere-zero 5-flow.

Choose a spanning 2-factor \(F\) with \(2t\le8\) odd cycles. Let \(M=E(G)\setminus E(F)\), a perfect matching. Choose a matching \(N\) on \(F\) covering every vertex except one on each odd cycle. Give the vertices signs \(+,-\) alternating on the components of \(M\cup N\). This is possible: those components are even cycles and paths starting and ending with \(M\). In particular there are \(t\) unmatched vertices of each sign for \(N\), and the total sign sum is zero. This is the matching-based balanced-valuation approach; the additional ingredient here is a lower bound on the order of a violating shore. ([researchgate.net](https://www.researchgate.net/publication/2129265_Tutte's_5-Flow_Conjecture_for_Highly_Cyclically_Connected_Cubic_Graphs))

For a vertex subset let \(k\) be the absolute value of its sign sum and \(c\) its cut size. By Jaeger’s balanced-valuation characterization for cubic graphs it suffices to prove \(5k\le3c\) for every subset. Suppose \(5k>3c\). Take the smaller shore \(S\) of this cut, writing \(s=|S|\le84\); the absolute imbalance on either shore is \(k\). ([arxiv.org](https://arxiv.org/abs/1412.5398))

At least \(k\) cut edges belong to \(M\), and at least \(k-t\) belong to \(N\), by cancellation on internal matched pairs. Hence \(c\ge2k-t\). Also \(c\equiv k\pmod2\) by cubicity. Put \(j=(c-k)/2\). Then
\[
3j<k\le2j+t,\qquad j\le t-1,\qquad c=k+2j\le5t-4\le16. \tag{2}
\]

The path components of \(F[S]\), counting isolated vertices as paths, number
\[
p=\tfrac12|\delta(S)\cap E(F)|\le j.
\]
Each such path has absolute imbalance at most three: its internal \(N\)-edges cancel, leaving at most two vertices matched across its ends and at most one vertex unmatched on its original cycle. A whole even cycle has imbalance zero. If \(S\) contained no whole odd cycle of \(F\), we would have \(k\le3p\le3j\), a contradiction. A whole odd cycle has length at least thirteen and contains at least six \(N\)-pairs. There are therefore at least six vertices of each sign in \(S\), giving
\[
s\ge k+12,\qquad c<\tfrac53(s-12). \tag{3}
\]

Now \(G[S]\) has average degree \(3-c/s>2\) by (2)–(3). The Alon–Hoory–Linial irregular Moore bound, applied with girth at least twelve, gives
\[
s\ \ge\ 2\sum_{i=0}^{5}(2-c/s)^i. \tag{4}
\]
The bound applies even if \(G[S]\) is disconnected, by taking a component of at least the average degree. ([web.math.princeton.edu](https://web.math.princeton.edu/~nalon/PDFS/ahl1.pdf))

Here is the arithmetic excluding all remaining \(s\). If \(s\le21\), (3) gives \(2-c/s>1/3+20/s>5/4\), and the right side of (4) exceeds \(21\). If \(22\le s\le84\), put \(x=2-16/s\), so \(5/4\le x\le38/21\). Equations (2) and (4) imply
\[
(2-x)\sum_{i=0}^{5}x^i\le8.
\]
But \(P(x)=(2-x)\sum_{i=0}^{5}x^i=2+x+x^2+x^3+x^4+x^5-x^6\) has its minimum on this interval at an endpoint: \(P'(x)/x^5\) is strictly decreasing for \(x>0\). Both endpoint values exceed eight, as follows respectively from \(3\cdot5^6>11\cdot4^6\) and \(38^6>35\cdot21^6\). This contradiction proves the lemma.

### 4. Finishing both bounds

Let \(G\) now be bridgeless cubic of girth at least twelve and order \(n\le140\). Grow two binary trees to depth five from the ends of any edge, not traversing the root edge. Their vertices are distinct by the girth bound, giving
\[
2(1+2+4+8+16+32)=126
\]
vertices. More importantly, **these vertices induce a bipartite subgraph**. Any additional edge must join leaves; two leaves on the same side would make a cycle of length at most eleven, and leaves on opposite sides have opposite tree colors.

Extend this coloring to all vertices, minimizing the number of monochromatic edges subject to the fixed tree colors. Each outside vertex is incident with at most one monochromatic edge, since otherwise flipping it improves the coloring. Every monochromatic edge meets the outside, so their set \(R\) has size at most \(n-126\le14\).

The constant \(1/3\) vector belongs to the perfect matching polytope of a bridgeless cubic graph. By averaging, some perfect matching contains at least \(|R|/3\) edges of \(R\). Its complementary 2-factor therefore contains at most \(2|R|/3\le28/3\) monochromatic edges. Each odd cycle needs one, and the number of odd cycles is even. Thus the oddness is at most eight, and the lemma applies. ([home.zcu.cz](https://home.zcu.cz/~kaisert/papers/union.pdf))

Finally, a counterexample on fewer than \(142\) vertices would, by the order-preserving reductions in §2, give a cubic counterexample of girth at least twelve on at most \(140\) vertices, since cubic graphs have even order. We have just ruled this out. A counterexample of Euler genus at most \(37\) would, by (1), give a cubic counterexample on at most \(4(37-2)=140\) vertices, also ruled out. This proves the theorem.

The limitation is explicit: the bipartite subgraph of order \(126\) controls oddness only when relatively few vertices remain outside it. The argument gives neither a bounded oddness nor a 5-flow for arbitrary large counterexamples.