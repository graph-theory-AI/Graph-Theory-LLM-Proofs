```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For every k ≥ 2, every (2k+1)-edge-connected finite graph has a faithful cover for every edge weighting with values in {2,4,…,2k}.",
  "would_publish": true,
  "caveats": "The connectivity hypothesis is sufficient, not necessary; the full finite conjecture remains unresolved in the literature I found.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Leandro Aurichi, Paulo Magalhães Júnior and Luisa Seixas, Limits of cycles and cover conjectures, DOI:10.1016/j.disc.2025.114724",
    "Sang-il Oum, A proof of the cycle double cover conjecture by OpenAI: An exposition, arXiv:2607.16356",
    "Nikolay Ulyanov, Graph Puzzles III.2-preview: Strong five-cycle double covers, DOI:10.5281/zenodo.23189149"
  ],
  "new_relative_to": "For positive even weights at most 2k, the sufficient edge-connectivity in DeVos–Johnson–Seymour, Cut Coloring and Circuit Covering, Theorem 3.1, drops from 4k to 2k+1, at the cost of allowing 2k+2 rather than 2k+1 even subgraphs. A second result handles unbounded weights when the maximum-weight edges contain a suitable connected spanning subgraph."
}
```

## Phase 1 — Status as of November 30, 2026

I found **no proof or counterexample for the full finite conjecture**. I searched for “faithful cycle cover,” “faithful circuit cover,” and Seymour’s half-integral cycle-cone formulation; searched for recent work citing Alspach–Goddyn–Zhang and DeVos–Johnson–Seymour; and checked recent arXiv results and the OpenAI mathematics preprint overview. Three findings affect the starting point. ([jacobi.math.wvu.edu](https://jacobi.math.wvu.edu/~cqzhang/Publication-files/my-paper/TrAMS-1994-AGZ.pdf))

- **The paper in the supplied review is identifiable.** Aurichi, Magalhães Júnior and Seixas, *Limits of cycles and cover conjectures*, appeared in *Discrete Mathematics* **349**(2), 114724 (2026). Its finite-to-infinite implication uses \(\mathcal F\)-limits of cycles; it does not prove the finite weighted assertion. ([researchgate.net](https://www.researchgate.net/publication/394414992_Limits_of_cycles_and_cover_conjectures))
- **The ordinary double-cover case was settled before the review date.** OpenAI’s *A proof of the cycle double cover conjecture*, Theorem 1.1, covers \(p\equiv2\); Oum gives an exposition. This also has a nonconstant consequence worth distinguishing from new work: DeVos–Johnson–Seymour, Lemma 3.5, now gives every admissible \(\{16t,18t\}\)-weighting for \(t\ge1\), since a constant \(2t\)-cover is obtained by repeating a double cover. Thus the arbitrary-*difference* question in the context, as literally phrased, is not a remaining obstruction. ([cdn.openai.com](https://cdn.openai.com/pdf/04d1d1e4-bc75-476a-97cf-49055cd98d31/cdc_proof.pdf))
- **There is a post-review weighted special case.** Ulyanov’s October 6, 2026 working paper gives a five-even-subgraph double cover containing a prescribed circuit \(C\) of a connected cubic graph \(G\) when \(G-V(C)\) is 3-edge-colourable. The condition and conclusion are explicit in the manuscript’s “Prescribed circuit” theorem. Deleting \(C\) from that cover and taking two copies of what remains gives a faithful cover with weight **2 on \(C\) and 4 off \(C\)**. This is a consequence of the preprint, not a result claimed below. ([zenodo.org](https://zenodo.org/records/23189149))

## Phase 2 — A better connectivity bound

**Theorem 1.** Let \(k\ge2\). If \(G\) is a finite \((2k+1)\)-edge-connected graph, then every map
\[
p:E(G)\longrightarrow\{2,4,\ldots,2k\}
\]
has a faithful cycle cover. In fact, \(p\) is the sum of the incidence vectors of at most \(2k+2\) even subgraphs.

In particular, **5-edge-connectivity suffices for arbitrary assignments of 2 and 4**, with no restriction on which edges receive 4. The comparison is with Theorem 3.1 of DeVos–Johnson–Seymour: their \(4k\)-edge-connectivity hypothesis gives \(2k+1\) even subgraphs and also allows admissible weights down to 1. The improvement here is in connectivity on the stated weight range, not in the number of subgraphs. ([web.math.princeton.edu](https://web.math.princeton.edu/~pds/papers/cutcolouring/paper.pdf))

I prove a weighted partition criterion. Its key feature is that it corrects the degree parity of one colour at a time **without ever changing the number of colours on an edge**.

### Partition criterion

Let \(G=(V,E)\) be finite, connected and loopless. Write \(\delta(\mathcal P)\) for the edges between different parts of a vertex partition \(\mathcal P\). Fix \(s\ge1\), and put
\[
D=2s+1,\qquad N=D+1.
\]
Suppose \(0\le p(e)\le N\) is integral and the sum of incident weights is even at each vertex. Define
\[
b_e=\min\{p(e),\,N-p(e),\,s\}.
\]
Then \(p\) is the sum of \(N\) even-subgraph incidence vectors provided that, for every vertex partition \(\mathcal P\),
\[
\sum_{e\in\delta(\mathcal P)}b_e\ \ge\ D\bigl(|\mathcal P|-1\bigr). \tag{1}
\]

**Proof.** First construct \(D\) connected spanning subgraphs \(H_x\), indexed by \(x\in\mathbb Z_D\), such that the positions \(x\) at which \(e\in H_x\) form a cyclic interval of length \(b_e\).

For this, use the cographic matroid of \(G\): deleting an independent set leaves \(G\) connected. Its rank on \(A\subseteq E\) is
\[
r^*(A)=|A|-c(G-A)+1,
\]
since one must retain, and need only retain, \(c(G-A)-1\) edges of \(A\) to reconnect the components. Apply (1) to the partition into those components. All crossing edges belong to \(A\), so
\[
\sum_{e\in A}(D-b_e)\le D\,r^*(A).
\]
Also, (1) rules out a bridge, so the cographic matroid is loopless. The weighted cyclic-interval theorem of van den Heuvel and Thomassé, Theorem 2.1, now assigns each edge a cyclic interval of length \(D-b_e\) such that the edges present at each position are independent. Delete those edges at that position to obtain \(H_x\). The complementary interval \(I_e=\{x:e\in H_x\}\) has length \(b_e\), as required. ([arxiv.org](https://arxiv.org/abs/0912.2929))

Use colours \(0,1,\ldots,D\). Order the positions as
\[
x_j=(j-1)s\pmod D,\qquad 1\le j\le D.
\]
This is a permutation since \(\gcd(s,2s+1)=1\). Consecutive positions in this order are at cyclic distance \(s\); no interval of at most \(s\) consecutive positions contains both.

On each edge \(e\), reserve the colour pair \(\{j-1,j\}\) whenever \(x_j\in I_e\). **The \(b_e\) pairs reserved on a given edge are disjoint:** two distinct pairs could overlap only for consecutive indices. Initially give \(e\) exactly one colour from each reserved pair, then choose further colours outside all its reserved pairs until it has exactly \(p(e)\) colours. This is possible precisely because
\[
b_e\le p(e)\le N-b_e.
\]

For \(j=1,\ldots,D\), correct colour \(j-1\). Let \(U\) be the vertices at which the edges carrying that colour have odd degree. The set \(U\) has even cardinality. Since \(H_{x_j}\) is connected and spanning, it contains an edge set \(J\) whose odd-degree vertices are exactly \(U\): pair the vertices of \(U\) and take the symmetric difference of paths joining the pairs.

On every edge of \(J\), exchange colours \(j-1\) and \(j\). Each such edge still carries exactly one of the two, because its earlier exchanges used disjoint reserved pairs. The exchange makes colour \(j-1\) even at every vertex, preserves each edge’s colour count, and does not affect any colour already corrected.

After the last exchange, colour \(D\) is even as well: at each vertex the sum of the degrees in all colours is the prescribed even weighted degree. The \(N\) colour classes are therefore even subgraphs with incidence sum \(p\). Decomposing each into edge-disjoint cycles gives a faithful cover. \(\square\)

### Deducing the bound

In Theorem 1 take \(s=k\). Then \(N=2k+2\) and \(b_e\ge2\) for every edge. For a partition into \(t\ge2\) parts, summing their cut sizes gives
\[
\sum_{e\in\delta(\mathcal P)}b_e
\ \ge\ 2|\delta(\mathcal P)|
\ \ge\ (2k+1)t
\ \ge\ D(t-1).
\]
This proves Theorem 1.

The same calculation gives a ratio-sensitive version: for distinct positive even integers \(a<b\), **all even weightings in \([a,b]\)** have faithful covers if
\[
a\,\lambda(G)\ \ge\ 2(a+b-1),
\]
where \(\lambda(G)\) is edge-connectivity. Indeed, take \(N=a+b\); then \(s=(a+b-2)/2\ge a\) and every \(b_e\ge a\). Both bounds apply componentwise to the positive-weight support after zero-weight edges are deleted.

## A separate sparse case: maximum-weight edges along a path

**Theorem 2.** Let \(p\) be even and admissible. Suppose its maximum-weight edges contain a connected spanning subgraph \(H\) whose bridge tree is a path, possibly a single vertex. Then \((G,p)\) has a faithful cover, with **no bound on the weight ratio**. In particular, this holds if some spanning path consists of maximum-weight edges.

**Proof.** Write \(q=p/2\) and \(m=\max q\); the case \(m=0\) is immediate. Start \(m\) subgraphs, called layers, each containing \(H\). It suffices to assign each edge \(e\notin H\) to exactly \(q(e)\) distinct layers while making every layer bridgeless. The ordinary cycle double cover theorem applied separately to the layers then gives coverage \(2q=p\). ([cdn.openai.com](https://cdn.openai.com/pdf/04d1d1e4-bc75-476a-97cf-49055cd98d31/cdc_proof.pdf))

Let \(B_0,\ldots,B_h\) be the components left by deleting the bridges of \(H\), in path order. If \(h=0\), any assignment to the required numbers of layers works. Otherwise form a directed network on \(0,\ldots,h\):

- An edge \(e\notin H\) between \(B_i\) and \(B_j\), \(i<j\), gives an arc \(i\to j\) of capacity \(q(e)\).
- For \(1\le j\le h\), add a backward arc \(j\to j-1\) of capacity \(m\).

Every \(0\)-to-\(h\) cut has capacity at least \(m\). A source side that is not a prefix has a backward arc leaving it. For a prefix, exactly one edge of \(H\) crosses the corresponding cut of \(G\); that bridge has weight \(q=m\), so admissibility forces total forward capacity at least \(m\).

Integral max-flow therefore supplies \(m\) unit paths respecting the capacities. Assign one path to each layer and put its forward edges in that layer. Every path crosses every prefix cut in the forward direction, so every layer now has an edge bypassing each bridge of \(H\). Each outside edge has been assigned to at most \(q(e)\) layers; fill its remaining assignments arbitrarily in distinct layers. Edges internal to a block can likewise be assigned arbitrarily. Each layer is connected and bridgeless: the old bridges have been bypassed, and any added edge has its endpoints already joined in \(H\). This proves the claim. \(\square\)

**Remaining gap.** Neither argument handles arbitrary cubic instances. For example, take a 3-edge-connected cubic graph on \(n\ge4\) vertices and put weight 4 on a perfect matching and 2 elsewhere. This is admissible, but its maximum-weight edges do not contain a connected spanning subgraph. For the partition into singletons, the left side of (1) is at most \(3ns/2\), strictly less than \((2s+1)(n-1)\). Thus even varying the palette size cannot make the partition proof cover this family.