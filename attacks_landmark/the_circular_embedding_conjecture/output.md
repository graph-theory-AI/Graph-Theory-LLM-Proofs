```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Every Hamiltonian graph of maximum degree at most six has a circular embedding; at maximum degree four, any specified Hamiltonian cycle can be made facial with a 5-colorable dual.",
  "would_publish": true,
  "caveats": "The surface need not be orientable. The general conjecture remains open; novelty is relative to the literature located.",
  "status_check": "open",
  "status_sources": [
    "Sang-il Oum, A proof of the cycle double cover conjecture by OpenAI: An exposition, arXiv:2607.16356v3",
    "Radek Hušek and Robert Šámal, Exponentially Many Circuit Double Covers, arXiv:2607.24724",
    "Cun-Quan Zhang, Some Early Results by Tutte Regarding the Cycle Double Cover Conjecture in 1948, arXiv:2609.10618",
    "Xiaoya Zha, Closed 2-cell Embeddings of 5-crosscap Embeddable Graphs, DOI:10.1006/eujc.1995.0116",
    "Cun-Quan Zhang, Nowhere-zero 4-flows and cycle double covers, DOI:10.1016/0012-365X(95)00047-Z",
    "Giuseppe Mazzuoccolo and Vahan Mkrtchyan, Normal edge-colorings of cubic graphs, arXiv:1804.09449"
  ],
  "new_relative_to": "Zhang's Theorem 2.6 gives a double cover by even subgraphs containing a prescribed Hamiltonian cycle, not a facial cover. The construction below makes that cycle facial in a circular embedding for maximum degree four, then glues two such embeddings to reach degree six. Independently, the cubic flow-lifting result extends to all 2-connected subquartic graphs with at most two vertices of degree four."
}
```

## Phase 1 — Status as of November 30, 2026

**I found no post-review proof or disproof of the general conjecture.** Oum’s Theorem 1 is the cycle double cover theorem; Conjecture 2, immediately following it, is the strong embedding conjecture. Oum explicitly distinguishes the cubic implication from the open general case. There are older noncubic results as well: for example, Zha proves the conjecture for every 2-connected graph embeddable in the surface with five crosscaps. ([arxiv.org](https://arxiv.org/pdf/2607.16356))

I searched for “circular embedding conjecture,” “strong embedding conjecture,” and “closed 2-cell embedding,” both unrestricted and date-filtered after September 6, 2026; for references to Oum’s arXiv identifier and to the Ghanbari–Šámal paper; and for the Hamiltonian and near-cubic cases below. I also checked the `openai/math` manuscript index. The Hušek–Šámal paper citing Oum develops the cubic flow construction and counting results, but predates the review. The September 8 paper by Cun-Quan Zhang is historical: its embedding corollaries concern cubic graphs. The later AI-assisted Grace17 formalization proves the cycle double cover theorem, not the surface assertion. ([arxiv.org](https://arxiv.org/abs/2607.24724))

For the attack, an important benchmark is Zhang’s 1996 Theorem 2.6: a Hamiltonian cycle can already be included in a double cover by three **even subgraphs**. The gain below is not a smaller abstract cover. It is that the components are facial cycles and that the link of every vertex is a single circle. ([math.wvu.edu](https://math.wvu.edu/~cqzhang/Publication-files/my-paper/DM-1996-5CDC.pdf))

## Phase 2 — Two partial results

I obtain the following for finite loopless graphs. In multigraphs, a pair of parallel edges is allowed as a cycle.

**Theorem A.** Let \(C\) be a specified Hamiltonian cycle of \(G\).

1. If \(\Delta(G)\le 4\), then \(G\) has a circular embedding in which \(C\) is a face and the dual is 5-colorable.
2. If \(\Delta(G)\le 6\), then \(G\) has a circular embedding with an 8-colorable dual.

**Theorem B.** Let \(G\) be 2-connected, with \(\Delta(G)\le 4\) and at most two vertices of degree four. Then \(G\) has a circular embedding with an 8-colorable dual. No Hamiltonicity assumption is needed.

### A certificate for a circular embedding

Assign each edge \(e\) an unordered pair \(P_e\) of distinct colors. At \(v\), form a multigraph \(K_v\) on the colors that occur there, with one edge \(P_e\) for each \(e\) incident with \(v\).

The certificate we will use is
\[
                         K_v\text{ is a single cycle for every }v. \tag{1}
\]
Indeed, the edges carrying any one color have degree zero or two at every vertex. Their nontrivial components are therefore cycles in \(G\). Glue a disk along each such component, retaining the color of the disk. Every edge has two incident disks of different colors. At \(v\), the vertices of the topological link correspond to the edges of \(K_v\), and its corners correspond to successive edges around \(K_v\). Thus the link is a circle, including when \(K_v\) is a digon. This gives a closed surface, not merely a pseudosurface. In fact, distinct faces incident with the same vertex have distinct colors.

### Proof of Theorem A: making the Hamiltonian cycle facial

Put \(D=G-E(C)\), and first suppose \(\Delta(D)\le 2\). Call the edges of \(D\) chords. We use the five colors
\[
                          \{*\}\ \cup\ U,\qquad U=\mathbb F_2^2.
\]
The color \(*\) will occur exactly on \(C\).

Orient \(C\) cyclically. At each vertex, list the ends of its zero, one, or two chords in some order. Reading these lists around \(C\) gives a cyclic word in which every chord occurs twice. Write \(e\sim f\) if their occurrences alternate. Assign each chord a value \(x_e\in U-\{0\}\), properly on \(D\): chords meeting at a vertex get different values. Such an assignment exists since \(D\) consists of paths and cycles.

Walk around the word with a running label in \(U\), adding \(x_e\) on passing an occurrence of \(e\). This is cyclically consistent since every value is added twice. We would like to label \(e\) by the pair immediately before and after either occurrence. The two occurrences give the **same unordered pair** precisely when
\[
                  \sum_{f\sim e}x_f\in\langle x_e\rangle.
\]
To see this, between the two occurrences of \(e\), the contributions from chords occurring twice cancel; the chords occurring once are precisely those interlaced with \(e\). Thus, writing \([x,y]\) for the determinant over \(\mathbb F_2\), our equations are
\[
                       b_e:=\sum_{f\sim e}[x_e,x_f]=0
                       \qquad(e\in E(D)). \tag{2}
\]

There are two ways to adjust the data. Swapping the two ends listed at a vertex of chord-degree two toggles just one interlacement, between its two chords \(e,f\). Since their values are distinct and nonzero, \([x_e,x_f]=1\); the swap toggles \(b_e,b_f\) and nothing else. Consequently the swaps can clear all errors **if the errors sum to zero on each edge-containing component of \(D\)**. This follows by pairing the errors along paths in the line graph of that component.

The second adjustment achieves exactly those component parities. Here is the parity argument in full.

**Parity lemma.** At each site \(i\), choose \(a_i\) from a set of three states. For each pair of sites let \(p_{ij}(a_i,a_j)\in\mathbb F_2\), with \(p_{ji}(b,a)=p_{ij}(a,b)\). Suppose each table \(p_{ij}\) has all row and column sums zero in \(\mathbb F_2\). Then there is a choice of states such that
\[
                         \sum_{j\ne i}p_{ij}(a_i,a_j)=0
                         \quad\text{at every site }i.
\]

*Proof.* The number of good choices, modulo two, is
\[
                \sum_{\mathbf a}\prod_i
                \left(1+\sum_{j\ne i}p_{ij}(a_i,a_j)\right).
\]
In expanding the product, represent a choice of \(p_{ij}\) by an arc \(i\to j\). Each site has outdegree at most one. Any term with a site of total degree one sums to zero over that site's states. In any remaining nonempty term, all incident sites have total degree at least two. Since there are at most as many arcs as incident sites, every such site has indegree and outdegree one. The arcs form disjoint directed cycles.

Terms with a cycle of length at least three cancel in pairs: reverse the cycle of length at least three containing the least-indexed eligible site. The product does not change. If only 2-cycles remain, a 2-cycle contributes \(p_{ij}^2=p_{ij}\), which sums to zero over either endpoint. Only the empty term survives, contributing \(3^{\#\mathrm{sites}}=1\bmod 2\). ∎

Apply the lemma with a site for each edge-containing component of \(D\). Let \(T\) be the linear automorphism of \(U\) cyclically permuting its three nonzero vectors. State \(a_i\in\{0,1,2\}\) applies \(T^{a_i}\) to all chord values in component \(i\), preserving properness. Define
\[
 p_{ij}(a_i,a_j)=
 \sum_{\substack{e\in E(D_i),\ f\in E(D_j)\\e\sim f}}
             [T^{a_i}x_e,T^{a_j}x_f].
\]
These tables are symmetric under exchanging the sites. Their row and column sums vanish by bilinearity and \(x+Tx+T^2x=0\). Interlacements internal to a component contribute twice to its total error, so \(\sum_{j\ne i}p_{ij}\) is precisely its error parity. The lemma clears the component parities; the swaps then give (2).

Now assign each chord its well-defined pair. Give each edge of \(C\) the pair consisting of \(*\) and the running label on that edge. At a vertex with \(k\) chord ends, let \(s_0,\ldots,s_k\) be the successive running labels in its list. These are distinct: for \(k=2\) the two increments are nonzero and different, and the smaller cases are immediate. Hence \(K_v\) is exactly
\[
                             *\,s_0\,s_1\,\cdots\,s_k\,* .
\]
For \(k=0\) this is a digon. This construction also covers \(D=\varnothing\) by taking the running label constantly zero. Certificate (1) proves the first assertion, and the unique face of color \(*\) is \(C\).

For the second assertion, \(\Delta(D)\le4\). Partition \(E(D)\) into two subgraphs \(D_1,D_2\) of maximum degree at most two. One way is to take two copies of \(D\), join corresponding vertices by \(4-d_D(v)\) parallel edges, and alternate two colors around an Euler tour of each resulting 4-regular component. Each tour has even length, so every vertex gets two edges of each color. Restrict to the original copy.

Embed \(C\cup D_i\) by the first assertion. **Delete the interiors of the two specified facial disks and glue their boundary cycles by the identity on \(C\).** This is a surface gluing along boundary circles. The resulting graph is \(G\), and every remaining face keeps its original simple boundary. Using disjoint four-color palettes for the non-\(*\) faces on the two sides gives the claimed eight colors. ∎

In particular, for a uniformly random labelled 4-regular graph, with probability tending to one there is a 5-face-colorable circular embedding with a Hamiltonian face. This holds for odd as well as even orders, by Theorem A and Robinson–Wormald’s Hamiltonicity theorem. ([users.monash.edu.au](https://users.monash.edu.au/~nwormald/papers/hamreg.pdf))

### Proof of Theorem B: forcing the links by a three-bit flow

Let \(W=\mathbb F_2^3\). Call a nowhere-zero \(W\)-flow *locally minimal* if no nonempty proper subset of any vertex star sums to zero. For degrees two and three this is automatic. For degree four it is equivalent to the four values being distinct.

**Flow criterion.** A connected loopless graph of minimum degree at least two and maximum degree at most four with a locally minimal \(W\)-flow has an 8-colorable circular embedding.

To prove this, use the prescribed-flow form of the 2026 cubic lifting result: for a nowhere-zero \(W\)-flow on a cubic graph, one can assign pairs of colors in \(W\) to its edges so that the two colors on \(e\) sum to the given flow value, and each color has even incidence at every vertex. It is important here that the lift works for the **given** flow, not just for some flow. See Geelen, §§2–3, or Hušek–Šámal, Observations 2.1 and 3.5; the loopless multigraph version uses the same equations in Oum, Lemma 12 and the proof of Proposition 15. ([arxiv.org](https://arxiv.org/abs/2607.15399))

Expand a degree-\(d\) vertex to a ring of length \(d\), with one original edge at each ring vertex; use a digon for \(d=2\). Extend the flow over the ring by adding the successive external values to a starting value. The sum around the ring is zero, and at most \(d\le4\) of the eight starting values are forbidden by the nowhere-zero condition. Apply cubic lifting and keep only the pairs on the original edges. Summing color parities over a ring shows that \(K_v\) is even. Every cycle in \(K_v\) corresponds to a zero-sum subset of the star, since the sums of endpoint colors telescope. By local minimality, any such cycle uses the entire star. Thus \(K_v\) is a single cycle, proving the criterion by (1).

It remains to produce the locally minimal flow. First let \(G\) be simple and 3-connected. Split each degree-four vertex into two adjacent vertices, giving each two of the old edges. The resulting graph \(H\) is simple, cubic and 3-connected: a split preserves 3-connectivity because, if one new vertex and at most one old vertex are removed, the old graph minus the split vertex and that old vertex is connected and the surviving new vertex still attaches to it. Removing both new vertices leaves the old graph minus one vertex; a deletion avoiding the new vertices can be checked by contracting the split edge.

Let \(R\) be the set of at most two split edges. We need a perfect matching \(M\) of \(H\) that avoids \(R\) and meets every 3-edge cut exactly once. The all-\(1/3\) vector belongs to Edmonds’ perfect matching polytope: the vertex equations hold and every odd cut has size at least three. In a convex decomposition of this vector, every positive-weight matching meets each 3-cut exactly once, since the expected intersection is one and every intersection is odd. Also \(\mathbb E|M\cap R|\le2/3\), so some matching in the decomposition avoids \(R\). This is the tight-cut argument of Kaiser, Král’ and Norine with a cost on \(R\). ([math.u-szeged.hu](https://www.math.u-szeged.hu/~hajnal/courses/MSc_Optimalizalas/2014/Edmonds%20-%20Maximum%20matching%20and%20a%20polyhedron%20with%2001%20vertices%201964.pdf))

Contract the cycles of \(F=H-M\) to form \(J\), retaining loops. Every nontrivial cut of \(J\) has size at least four: it lifts to a cut of \(H\) entirely in \(M\), which cannot be a 3-cut. For \(xy\in R\), write \(m_x,m_y\) for the matching edges at its endpoints. They are distinct since \(H\) is simple. We claim that \(J\) has a nowhere-zero \(\mathbb F_2^2\)-flow \(\theta\) satisfying
\[
                           \theta(m_x)\ne\theta(m_y)
                           \qquad(xy\in R). \tag{3}
\]

Here is the two-pair argument. Discard duplicate unordered pairs in (3). In each remaining pair choose a representative \(p_i\) not belonging to the other pair, and call its partner \(q_i\). Deleting the at most two representatives leaves two edge-disjoint spanning trees \(T_1,T_2\): for a partition into \(t\ge2\) parts there were at least \(2t\) crossing edges and at least \(2(t-1)\) remain, so the Nash-Williams–Tutte theorem applies. For a one-vertex \(J\), take both trees empty. This uses the same tree-packing principle as the prescribed-value lemmas of Mazzuoccolo and Mkrtchyan, whose cubic rich-edge lemma treats two adjacent edges. ([iris.univr.it](https://iris.univr.it/retrieve/e14ff6e5-5cc5-0209-e053-6605fe0ad24c/finalversion.pdf))

For coordinate \(j\), initially prescribe 1 on every edge outside \(T_j\). For each \(i\), choose \(j\) with \(q_i\notin T_j\), and change that coordinate of \(p_i\) to 0. Arbitrary binary values off a spanning tree extend to a binary flow by taking the corresponding sum of fundamental cycles. The two resulting coordinates give a nowhere-zero flow: every nonrepresentative is outside at least one tree and retains a 1 there, while every representative retains its other 1. The chosen coordinate distinguishes \(p_i\) from \(q_i\). This proves (3).

Regard \(U=\mathbb F_2^2\) as a plane in \(W\), and fix \(z\notin U\). Give the matching edges their \(\theta\)-values. Around each cycle of \(F\), propagate values in \(z+U\) by adding the matching value at each successive vertex. The propagation closes by flow conservation at the corresponding vertex of \(J\), with loops counted twice. At \(xy\in R\) the four external values are
\[
                   \theta(m_x),\quad \theta(m_y),\quad
                   \phi(xy)+\theta(m_x),\quad\phi(xy)+\theta(m_y),
\]
where \(\phi(xy)\in z+U\). These are distinct by (3) and the separation of the two cosets. Contracting the split edges therefore gives a locally minimal flow on \(G\).

Finally, the flow property needed here survives 2-sums in maximum degree four. Split at a separating pair \(u,v\), adding a virtual edge \(uv\) on each side. Given locally minimal flows on the two augmented sides, apply a linear automorphism so their virtual values agree, say at \(h\ne0\), then delete both virtual edges. Conservation holds. At a seam vertex where one side contributes just one real edge, its value is \(h\), so the other side’s star is unchanged in values. The only other case is a \(2+2\) split. The two pairs of real values then have the form
\[
                         \{a,a+h\},\qquad\{b,b+h\}.
\]
We need their nonzero cosets in \(W/\langle h\rangle\) to differ. The stabilizer of \(h\) induces all six permutations of the three nonzero cosets. Each seam vertex forbids at most two permutations; the two seam vertices together cannot forbid all six. Apply an allowed permutation on the second side. Both seam stars are now locally minimal.

For completeness, this gives an induction on edge count: split the components at a separating pair into two nonempty sides, or split off a parallel class as one side if there are parallel edges and at least three vertices. Each augmented side is 2-connected, has fewer edges, and has no degree larger than its original counterpart, so neither side gains a degree-four vertex. The base cases besides the simple 3-connected graphs are a triangle and two-vertex bonds. A triangle takes a constant nonzero flow; bonds of size \(2,3,4\) take respectively \((a,a)\), \((a,b,a+b)\), and \((a,b,c,a+b+c)\) for independent \(a,b,c\). The flow criterion completes the proof. ∎

**Limit of the attack.** In Theorem A the prescribed face is what makes the degree-six gluing possible; that face is consumed by the gluing, so the operation cannot simply be iterated along the same cycle. In Theorem B the two exceptional vertices are handled simultaneously, but the matching and tree-packing arguments do not supply arbitrarily many prescribed inequalities. Neither proof yields the conjecture for unrestricted 2-connected graphs or guarantees orientability.