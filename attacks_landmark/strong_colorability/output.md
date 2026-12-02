```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For maximum degree two, I prove strong 4-colorability with up to six triangles, and improve the general bound on the number of vertices that must be left uncolored from n/22 to n/28.",
  "would_publish": true,
  "caveats": "The unrestricted conjecture remains open, including for maximum degree two; the recent packing results found in the status check have additional hypotheses.",
  "status_check": "partially_advanced",
  "status_sources": [
    "P. E. Haxell, On the Strong Chromatic Number, DOI 10.1017/S0963548304006157",
    "P. E. Haxell, An improved bound for the strong chromatic number, DOI 10.1002/jgt.20300",
    "Ron Aharoni, Eli Berger, Ran Ziv, Independent systems of representatives in weighted graphs, DOI 10.1007/s00493-007-2086-y",
    "Allan Lo, Nicolás Sanhueza-Matamala, An asymptotic bound for the strong chromatic number, arXiv:1711.08214",
    "Jessica McDonald, Gregory J. Puleo, Strong coloring 2-regular graphs: Cycle restrictions and partial colorings, arXiv:2001.05051",
    "Aseem Dalal, Jessica McDonald, Songling Shan, A reduction of the “cycles plus K4's” problem, arXiv:2406.17723",
    "Xin Zhang, A proof of a conjecture on bipartite correspondence packing, arXiv:2611.20504",
    "Xin Zhang, An asymptotic bound for Yuster's independent transversal factor conjecture, arXiv:2611.26259"
  ],
  "new_relative_to": "McDonald–Puleo, Theorems 1.2, 1.3 and 4.1: the unconditional triangle cutoff increases from three to six, the triangle-dependent deletion bound improves from t/4 to t/6, and the order-dependent deletion bound improves from n/22 to n/28."
}
```

## Phase 1 — Status as of November 30, 2026

I found **no proof or counterexample for the unrestricted conjecture**. The general bounds I found are still Haxell’s \(3\Delta-1\) and, for sufficiently large \(\Delta\), \((11/4+\epsilon)\Delta\). Aharoni–Berger–Ziv prove the fractional result. Lo–Sanhueza-Matamala’s Theorem 1.3 gives the asymptotic bound in the dense regime, not the exact bound. ([cambridge.org](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/abs/on-the-strong-chromatic-number/943BC5E191E2E3ED8624880CA2962604))

There are two updates worth distinguishing:

- **Omitted from the review, but predating it:** Dalal–McDonald–Shan, Theorem 1.4, reduce the degree-two problem to a particular 3-colorability problem on triangles and short paths. Their theorem is an implication, not a resolution. The unconditional degree-two results against which I compare below are McDonald–Puleo’s. ([arxiv.org](https://arxiv.org/pdf/2406.17723))
- **After the review:** Xin Zhang’s November 16 and November 19, 2026 preprints give full packings of independent transversals in restricted settings. The former treats correspondence covers of bipartite graphs; the latter treats \(r\) parts with a matching between every pair and gives a sufficient part size \(r+O(r^{20/21})\). An arbitrary partition in the present problem has neither restriction. The former paper explicitly credits GPT-6.1 Sol with suggesting its explicit numerical choice of packing size. ([arxiv.org](https://arxiv.org/abs/2611.20504))

I searched under “strong chromatic number,” “strong coloring conjecture,” “cycles plus \(K_4\)’s,” “path-linked triangles,” and “independent transversal factor/packing,” including searches for work citing McDonald–Puleo and Lo–Sanhueza-Matamala. I also checked the OpenAI math overview under both spellings of coloring and under “independent transversal”; I found no entry resolving this conjecture. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

## Phase 2 — A Hall-deficiency bound for maximum degree two

Let \(H\) be a finite simple graph of maximum degree at most two, and let \(\mathcal P\) be any partition into sets of size at most four. Write \(z=z(H,\mathcal P)\) for the minimum number of vertices that must be deleted so that the remainder has a proper 4-coloring, rainbow on every remaining part. Let \(t\) be the number of triangle components, and \(q\) the number of odd cycle components of length at least five.

**Theorem.**
1. \(z\le \min\{\lfloor t/6\rfloor,\lfloor q/2\rfloor\}\). In particular, \(z\le\lfloor |V(H)|/28\rfloor\).
2. If \(t\le 6\), then \(z=0\). If \(H\) has no 5-cycle, the same holds for \(t\le 8\).

The \(q/2\) term is due to McDonald–Puleo. Their previous bounds were \(t/4\) and \(|V(H)|/22\), with full colorability for \(t\le3\) or \(q\le1\). The improvement comes from using a Hall obstruction twice: it bounds how many cycles have to be broken, but it also identifies a union of parts across which there are few edges. ([arxiv.org](https://arxiv.org/pdf/2001.05051))

### 1. Matching cycles to parts

Pad each part to size four with isolated vertices. This changes neither \(t\) nor \(q\). Form the bipartite incidence graph between the cycle components \(\mathcal C\) of \(H\) and the parts \(\mathcal P\), with incidence meaning nonempty intersection.

**Claim.** If the incidence graph has a matching covering all cycles, then \(z=0\).

Choose a designated vertex of each cycle in its matched part. By Haxell’s independent transversal theorem, there is an independent set \(R\) containing exactly one vertex from each part. If a cycle is missed by \(R\), put its designated vertex into \(R\), removing the previous representative of that part. Independence is preserved: the newly inserted vertex is on a previously missed component. An inserted designated vertex is never displaced, because the designated parts are distinct. Thus the process terminates with \(R\) meeting every cycle. This is the cycle-hitting strategy used in McDonald–Puleo’s Section 4. ([arxiv.org](https://arxiv.org/pdf/2001.05051))

Now \(H-R\) is a linear forest, and each remaining part has size three. Join the paths into a spanning cycle and apply the Fleischner–Stiebitz cycle-plus-triangles theorem to obtain a 3-coloring rainbow on the triples. Giving \(R\) the fourth color proves the claim. ([gerad.ca](https://www.gerad.ca/en/papers/G-94-02))

Consequently, if
\[
d=\max_{S\subseteq\mathcal C}\bigl(|S|-|N(S)|\bigr),
\]
then
\[
z\le d. \tag{1}
\]
Indeed, Hall’s theorem gives a matching missing at most \(d\) cycles. Delete one vertex from each missed cycle, pad its part again, and apply the claim. All matched cycles and their designated vertices survive.

### 2. Cutting at a family of maximum deficiency

Assume \(d>0\), and choose \(S\) attaining it. Define
\[
 A=\bigcup_{C\in S}V(C),\qquad
 W=\bigcup_{P\in N(S)} P,\qquad
 U=W\setminus A,\qquad b=|U|.
\]
Let \(t_S\) count the triangles in \(S\), and put
\[
 e=\sum_{\substack{C\in S\\ |C|\ge5}}(|C|-4).
\]
Counting \(W\) first by parts and then by cycles and leftover vertices gives the identity
\[
 \boxed{t_S=4d+e+b.} \tag{2}
\]

Maximality of the deficiency also gives, for every \(D\subseteq\mathcal C\setminus S\),
\[
 |N(D)\setminus N(S)|\ge |D|;
\]
otherwise \(S\cup D\) would have larger deficiency. Thus all cycles outside \(S\) can be matched to distinct parts **outside \(W\)**. Two consequences are important:

- \(H[U]\) has no cycle: such a cycle would be a cycle component outside \(S\) having no part outside \(W\).
- The instance on \(H-W\) is fully colorable by the claim in Section 1. Every cycle that survives intact there retains its matched part.

On \(W\), the only cycles are those of \(S\), since \(A\) is a union of components and \(H[U]\) is acyclic. Write \(q_S\) for the number of long odd cycles in \(S\). McDonald–Puleo’s Theorem 2.1 colors the instance on \(W\) after deleting at most \(q_S/2\) vertices. ([arxiv.org](https://arxiv.org/pdf/2001.05051))

Combine this partial coloring with a full coloring outside \(W\), applying a uniformly random permutation of the four colors to the outside. No partition part crosses the cut. Every crossing edge of \(H\) is incident with \(U\), so there are at most \(2b\) such edges. Each surviving crossing edge is monochromatic with probability \(1/4\). For some permutation there are therefore at most \(b/2\) monochromatic edges; delete one endpoint from each. This proves
\[
 2z\le q_S+b\le e+b. \tag{3}
\]
Combining (1), (2), and (3) yields
\[
 6z\le 4d+e+b=t_S\le t.
\]
Also \(2z\le q\) by McDonald–Puleo applied to the whole graph. Therefore, with \(n\) the **original, unpadded** order,
\[
 28z=18z+10z\le 3t+5q\le n.
\]
This proves the quantitative assertion and already gives full colorability for \(t\le5\).

### 3. A switching lemma for two pentagons

The case of six triangles leaves one exceptional configuration in (2). The following lemma handles it.

**Lemma.** Suppose every component of a graph has order at most four, except for at most two components isomorphic to \(C_5\). Then the graph is strongly 4-colorable.

**Proof.** Call the components *pieces*. We will keep every small piece rainbow, a stronger requirement than properness there. Initially split each pentagon into a four-vertex set and a singleton. The two partitions—these split pieces and the prescribed parts—can be made simultaneously rainbow: represent each vertex by an edge between its two containing sets, and 4-edge-color the resulting bipartite multigraph of maximum degree at most four. This standard incidence argument is also used for the bounded-component case of strong coloring. ([lars-daniel.se](https://www.lars-daniel.se/papers/3or4characterisation.pdf))

Each pentagon now uses all four colors, with one repeated. It is bad precisely when the repeated vertices are consecutive. We repair a bad pentagon \(C\) without changing the equality pattern on any other piece.

Here is the switch. Suppose the repeated color on \(C\) is \(a\), and \(s\ne a\) occurs at most once on each **other** piece. On the vertices colored \(a,s\), draw:

- a blue edge between the two colors in each prescribed part containing both;
- red edges joining every \(a\)-vertex to every \(s\)-vertex in the same piece **other than \(C\)**.

Swapping \(a,s\) throughout a connected component preserves the rainbow property of the parts. On any other piece it either transposes the two labels or leaves its equality pattern unchanged. Crucially, the two \(a\)-vertices of \(C\) are in different switch components. A simple path starting at one of them must start with blue. At an \(s\)-vertex reached by blue it must continue by red, since blue is a matching; at an \(a\)-vertex reached by red it must continue by blue, since an \(a\)-vertex has red degree at most one. It cannot reach the other \(a\)-vertex of \(C\), which has no red edge.

Write the colors around \(C\) as
\[
 (a,a,x,s,y),
\]
with \(a,x,s,y\) distinct. If \(s\) is not repeated on another piece, switch \(a,s\) on the component of the first vertex. The second vertex stays \(a\). Whether or not the fourth vertex switches, the new repeated pair is nonconsecutive, so \(C\) is repaired.

Otherwise the other pentagon repeats \(s\). Switch \(a,x\) on the component of the first vertex; this is allowed since \(x\) is not repeated elsewhere. If the third vertex stays \(x\), the new pattern is \((x,a,x,s,y)\), which is proper. If it switches, the pattern is
\[
 (x,a,a,s,y).
\]
The common nonneighbor of the new consecutive \(a\)-pair has color \(y\). The other pentagon still repeats \(s\), since the last switch did not involve \(s\). Thus the first repair applies with \(y\) in place of \(s\).

Every repair preserves the equality pattern on the other pentagon. Repairing the bad pentagons in turn proves the lemma. \(\square\)

### 4. Exact coloring for six triangles

Suppose \(t\le6\). If \(d=0\), Section 1 applies. Otherwise (2) gives
\[
 e+b\le2.
\]
Color \(H-A\) using the original parts outside \(W\) and **one new part \(U\)** if \(U\ne\varnothing\). This is possible by Section 1: all cycles outside \(S\) have a matching to the unchanged parts outside \(W\). In particular, \(U\) is rainbow.

For the inside instance on \(W\), take the cycles of \(S\) and a separate clique on \(U\) as the base graph, with the original parts \(N(S)\). There are two cases.

- If \(S\) contains at most one long odd cycle, the inside is fully colorable by McDonald–Puleo: the extra clique has order at most two and adds no cycle. ([arxiv.org](https://arxiv.org/pdf/2001.05051))
- If \(S\) contains at least two long odd cycles, then \(e\ge2\). Equality is forced: \(b=0\), those cycles are exactly two pentagons, and all other cycles in \(S\) have order three or four. The switching lemma colors the inside.

The two colorings are both injective on \(U\), so one permutation makes them agree there. Every original base edge is respected, since \(A\) is a union of components, and every original part is rainbow. This proves the six-triangle assertion.

Finally, suppose \(t\le8\) and there is no pentagon. Now \(e+b\le4\), and every long odd cycle costs at least three in \(e\). Thus \(S\) contains at most one such cycle. The same gluing works when \(b\le3\), since the added clique on \(U\) still has maximum degree at most two and is not a long odd cycle. When \(b=4\), we have \(e=0\), so every inside piece, including the clique on \(U\), has order at most four; the bipartite edge-coloring argument applies directly. \(\square\)

The remaining obstacle is explicit: a family of cycles with positive Hall deficiency can contain several long odd cycles **and** have a large interface \(U\). The cut estimate controls the number of vertices lost there, but it does not force that number to be zero. Thus the argument improves both the exact and approximate degree-two results without resolving the general conjecture.