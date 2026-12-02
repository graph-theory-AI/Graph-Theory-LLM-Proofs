```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For every t-vertex tree T, I obtain a chromatic bound of O(t^8 log^2(2+n)) for n-vertex triangle-free graphs with no induced T.",
  "would_publish": false,
  "caveats": "The bound still depends on n. Bierbaumer and Bucić announce further optimizations, so I would check for overlap before submitting.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Martin Bierbaumer and Matija Bucić, Polylogarithmic bound for the Gyárfás-Sumner conjecture, arXiv:2611.06699v1",
    "Tung Nguyen, Alex Scott and Paul Seymour, Trees and near-linear stable sets, arXiv:2409.09397v2",
    "Ryan R. Martin, A note on a conjecture of Gyárfás, arXiv:1605.06638",
    "András Gyárfás, Endre Szemerédi and Zsolt Tuza, Induced subtrees in graphs of large chromatic number, DOI 10.1016/0012-365X(80)90230-7",
    "Amir Nikabadi, On (Pathwidth, Clique)-boundedness, arXiv:2611.22552"
  ],
  "new_relative_to": "Bierbaumer–Bucić, arXiv:2611.06699v1, Theorem 1 gives exponent 28 for clique number two; specializing their proof in §2.6 to independent neighborhoods gives exponent 14. The argument below gives exponent 2, with polynomial dependence on the order of the tree."
}
```

## Phase 1 — Status as of November 30, 2026

I found a post-review advance, but no proof or counterexample for the full triangle-free conjecture. On **November 4, 2026**, Bierbaumer and Bucić posted *Polylogarithmic bound for the Gyárfás-Sumner conjecture*. Their Theorem 1 gives
\[
\chi(G)\le C_{T,k}(\log n)^{14k}
\]
for \(n\)-vertex induced-\(T\)-free graphs with clique number at most \(k\). This improves the \(n^{o(1)}\) bound of Nguyen, Scott and Seymour. The stated exponent for triangle-free graphs is 28; in the proof in §2.6, setting the neighborhood coloring parameter \(q=1\) already gives an independent set of size \(\Omega_T(n/\log^{13}n)\), hence chromatic exponent 14. Neither bound is uniform in \(n\). ([arxiv.org](https://arxiv.org/pdf/2611.06699))

I searched under both conjecture names, the infinite-chromatic formulation, Erdős problem 738, the titles of Martin’s and Nguyen–Scott–Seymour’s papers, and for subsequent work citing Bierbaumer–Bucić. The distinction between host and target matters: Gyárfás–Szemerédi–Tuza’s Theorem 5 handles radius-two **targets** in arbitrary triangle-free hosts; Martin’s Theorem 2.1 handles particular radius-three targets in radius-two **hosts**. A November 17 result of Nikabadi, Theorem 1.9, gives a structural bound with an additional induced-theta exclusion. It does not cover arbitrary triangle-free hosts. ([users.renyi.hu](https://users.renyi.hu/~gyarfas/Cikkek/14_GyarfasSzemerediTuza_InducedSubtreesInGraphsOfLargeChromaticNumber.pdf))

I also checked the OpenAI mathematics index. Its Gyárfás counterexample concerns **monochromatic tree covers**, a different conjecture. The relevant AI credit is in Bierbaumer–Bucić itself: the authors credit ChatGPT with suggesting the stationary tree walk and a flow formulation. Their §3 explicitly suggests extracting dense pairs of neighborhoods directly and mentions planned optimizations, but does not state the square-logarithmic bound below. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

## Phase 2 — A square-logarithmic bound

**Theorem.** Let \(T\) be a tree on \(t\ge 3\) vertices. Let \(G\) be a nonempty \(n\)-vertex triangle-free graph with no induced copy of \(T\), and let \(d\) be its degeneracy. Put \(L_d=2+\log_2(1+d)\). Then
\[
\alpha(G)\ge \frac{n}{2^{24}t^8L_d},
\qquad
\chi(G)\le 1+2^{24}t^8L_d\ln n.
\]
In particular, \(\chi(G)=O(t^8\log^2(2+n))\), with an absolute implied constant.

The proof uses Bierbaumer–Bucić’s stationary tree walk and their idea of putting an even-depth tree vertex and its children in one block. The change is to pack the blocks **at one degeneracy scale at a time**. At a fixed scale, we can retain a constant fraction of the vertices while making each vertex’s **total** degree to other retained blocks small. This lets a failed embedding give a large independent set directly. ([arxiv.org](https://arxiv.org/pdf/2611.06699))

### 1. Finding a dense block at a prescribed scale

Set \(a=1/(4t^2)\). I first claim that if an induced-\(T\)-free graph \(H\) has minimum degree at least an integer \(s\ge t^2\), then it contains a nonempty set \(B\) with
\[
|B|\le 2s,\qquad \delta(H[B])\ge as. \tag{1}
\]

Map a root of \(T\) to a vertex of \(H\) with probability proportional to degree, and map each child independently to a uniform neighbor of its parent’s image. The probability of a particular homomorphism \(\phi\) is
\[
\frac{1}{2|E(H)|}\prod_{v\in V(T)}
       \deg_H(\phi(v))^{1-\deg_T(v)}.
\]
Thus the distribution does not depend on the root, and the images along any tree path form a stationary simple random walk. ([arxiv.org](https://arxiv.org/pdf/2611.06699))

For any two distinct tree vertices, the probability that their images coincide is at most \(1/s\), by exposing the last step along their path. The probability of any collision is therefore less than \(1/2\). Since \(H\) is induced-\(T\)-free, some nonadjacent pair of tree vertices has adjacent images with probability at least \(1/t^2\).

Condition on the images of the internal vertices of the path between this pair. By reversibility, the endpoint images are independent uniform neighbors of the two vertices next to the endpoints. Consequently there are two neighborhoods in \(H\) such that independent uniform draws, one from each, are adjacent with probability at least \(1/t^2\).

Take independent uniform \(s\)-subsets of these neighborhoods. The expected number of ordered adjacent pairs across the subsets is at least \(s^2/t^2\). Some union of the two subsets therefore spans at least \(s^2/(2t^2)\) edges, allowing for overlap and double counting. It has at most \(2s\) vertices. Repeatedly deleting a vertex of degree less than \(as\) cannot delete the whole union: that would remove strictly fewer than \(2s\cdot as=s^2/(2t^2)\) edges. This proves (1).

### 2. Packing by degeneracy

Let \(s_0=64t^3\). Process the scales \(s=2^j s_0\le d\), \(j\ge0\), in decreasing order. At scale \(s\), while the remaining graph has degeneracy at least \(s\), take an induced subgraph of minimum degree at least \(s\), extract a block by (1), and delete that block. Write \(U_s\) for the union of blocks deleted at this scale.

At the start of the scale, the remaining graph has degeneracy less than \(2s\). Thus, writing \(m=|U_s|\), we have
\[
\sum_{v\in U_s}\deg_{G[U_s]}(v)\le 4sm. \tag{2}
\]
Each block has size at most \(2s\) and internal minimum degree at least \(h:=as\). In particular \(h\ge16t\). After all scales are processed, the remaining graph \(R\) has degeneracy less than \(s_0\), so is \(s_0\)-colorable.

The key is now to prove \(\alpha(G[U_s])\ge 2^{-24}t^{-8}|U_s|\) **without a logarithmic loss within the scale**.

### 3. Making the total external degree small

Fix a nonempty \(U_s\). Retain each of its blocks independently with probability
\[
p=\frac{a^2}{1024t},\qquad\text{and set}\qquad b=\frac{h}{16t}.
\]
Call a vertex in a retained block bad if it has more than \(b\) neighbors in all other retained blocks combined. Conditional on retention of its own block, a vertex \(v\) has at most \(p\deg_{G[U_s]}(v)\) such neighbors in expectation. Markov’s inequality and (2) give
\[
\mathbb E[\#\text{ bad vertices}]
 \le \frac{p^2}{b}\,4sm
 =\frac{64t}{a}p^2m.
\]

Discard any retained block with more than \(h/4\) bad vertices; from the other retained blocks delete just the bad vertices. This costs at most \(8/a\) vertices per bad vertex, since a block has size at most \(2s\) and \(2s/(h/4)=8/a\). Hence some outcome leaves a vertex set \(W\) of size at least
\[
pm-\frac{512t}{a^2}p^2m=\frac{pm}{2}. \tag{3}
\]
Its blocks have internal minimum degree at least \(3h/4\). Every vertex has at most \(b\) neighbors outside its own block **within \(W\)**.

### 4. What a failed embedding gives

Consider any nonempty collection of residual blocks from \(W\) in which every block still has internal minimum degree at least \(h/2\). I claim there are sets \(X,Z\) with the following properties:

* \(X\) is independent, lies in one block, and \(|X|\ge h/4\);
* \(Z\) lies outside that block and \(|Z|\le h/16\);
* after deleting \(Z\), each \(x\in X\) has neighbors in at most \(2t\) other residual blocks.

To prove the claim, root \(T\) and attempt an induced embedding. Give each even-depth vertex its own block and put its odd-depth children in that block. Start with the root anywhere. At a step, let \(u\) be an embedded even-depth vertex, let \(c\) be one of its not-yet-embedded children, and let \(k\) be the number of children of \(c\). We try to embed \(c\) and all its children in this step.

Let \(X\) consist of the unused neighbors of the image of \(u\) in its block that have no other already embedded neighbor. The only old vertices in that block other than \(u\)’s image are images of earlier children of \(u\). Triangle-freeness makes them nonadjacent to every unused neighbor of \(u\)’s image. Old vertices in other blocks rule out at most \(tb\) candidates in total. Thus \(X\) is independent and
\[
|X|\ge h/2-t-tb\ge h/4.
\]
Let \(Z\) consist of the vertices in unused blocks adjacent to any already embedded vertex. Then \(|Z|\le tb=h/16\).

If some \(x\in X\) has neighbors outside \(Z\) in at least \(k\) distinct unused blocks, put \(c\) at \(x\) and its children at one such neighbor per block. The new children are pairwise nonadjacent because they all neighbor \(x\); exclusion of \(Z\) rules out every edge from them to an old vertex. This is an induced extension. In particular, a step with \(k=0\) always succeeds.

Because the graph is induced-\(T\)-free, the procedure must eventually fail. At that step, every \(x\in X\) sees at most \(k-1\) unused blocks outside \(Z\), and there are at most \(t\) used blocks. These are the claimed sets.

Now apply the claim repeatedly. Save \(X_i\), remove its entire block and \(Z_i\), and discard any other block once it has cumulatively lost at least \(h/4\) vertices to the sets \(Z_i\). Every block still in use has minimum degree at least \(h/2\), so the claim continues to apply. The original sizes of the blocks removed for their \(X_i\)’s sum to at most \((8/a)\sum_i|X_i|\). The original sizes of the discarded blocks sum to at most \((8/a)\sum_i|Z_i|\), by charging each to the \(h/4\) deletions that caused its discard. Since \(|Z_i|\le |X_i|\), this accounts for all of \(W\) and gives
\[
\sum_i |X_i|\ge \frac{a}{16}|W|. \tag{4}
\]

Each vertex of \(X_i\) has neighbors in at most \(2t\) **later** saved sets: they lie in distinct blocks and none of their vertices was deleted in \(Z_i\). Select each saved set independently with probability \(q=1/(4t)\). Keep a vertex if its own set is selected and no later set containing one of its neighbors is selected. The kept vertices are independent, and each is kept with probability at least \(q(1-2tq)=1/(8t)\). By (3) and (4),
\[
\alpha(G[U_s])
 \ge \frac{a|W|}{128t}
 \ge \frac{ap}{256t}m
 = 2^{-24}t^{-8}m. \tag{5}
\]

### 5. Coloring and the remaining gap

The remainder \(R\) has an independent set of size at least \(|R|/(64t^3)\), so (5)’s weaker fraction applies to it as well. The sets \(U_s\) and \(R\) partition \(V(G)\) into at most \(L_d\) parts. Taking an independent set from the largest part proves the asserted bound on \(\alpha(G)\).

Every induced subgraph has degeneracy at most \(d\) and retains both exclusions. Consequently each successive color class can remove at least a \(1/K\) fraction of the remaining vertices, with \(K=2^{24}t^8L_d\). After \(r\) colors at most \(ne^{-r/K}\) vertices remain. Taking \(r=\lfloor K\ln n\rfloor+1\) proves the chromatic bound.

For a fixed \(T\), a hypothetical sequence of triangle-free induced-\(T\)-free witnesses of chromatic number \(k\to\infty\) must therefore have order at least \(\exp(\Omega_T(\sqrt{k}))\). **This does not exclude such a sequence.** One logarithm was lost by taking an independent set from just one degeneracy scale, and the other by repeatedly removing independent sets. The conjecture requires a bound independent of the order of the witness.