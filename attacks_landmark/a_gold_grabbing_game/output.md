```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I obtain an exact O*(3^(n/2)) strategy algorithm for arbitrary trees, a polynomial-time test and strategy for a class of subdivided stars, and a characterization of the graphs on which greedy play is always optimal.",
  "would_publish": true,
  "caveats": "The general tree algorithm is exponential, and the subdivided-star test characterizes when the hub may be reserved until last, not all polynomially solvable instances.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Piotr Micek and Bartosz Walczak, A Graph-Grabbing Game, DOI: 10.1017/S0963548311000071",
    "Deborah E. Seacrest and Tyler Seacrest, Grabbing the gold, DOI: 10.1016/j.disc.2012.01.010",
    "Josef Cibulka, Jan Kynčl, Viola Mészáros, Rudolf Stolař and Pavel Valtr, Graph sharing games: complexity and connectivity, arXiv:1202.0847",
    "Daniel E. Brown and Lawrence G. Brown, Graph games and the pizza problem, arXiv:1509.07533",
    "Heitor Melo de Lucas Brandão and Hebert Coelho, Abordagens Computacionais para o Gold Grabbing Game, DOI: 10.59254/sbpo-2025-212396",
    "Jean-Claude Bermond, Michel Cosnard, Frédéric Havet, Takako Kodate and Stéphane Pérennes, Directed Grabbing Games or How to Politely Grab the Maximum Number of Olives in a Reception, DOI: 10.4230/LIPIcs.FUN.2026.8",
    "Heitor Melo de Lucas Brandão, Hebert Coelho da Silva and Julliano Rosa Nascimento, Greedy approaches for Gold Grabbing on subclasses of split graphs, arXiv:2608.12053"
  ],
  "new_relative_to": "The all-tree bound improves on enumerating connected vertex subsets. The subdivided-star criterion identifies exactly when the known disjoint-stack solver gives the unrooted value at every hub-containing position. The greedy characterization extends Theorems 1 and 8 of arXiv:2608.12053 from stars and book graphs to an if-and-only-if theorem for connected graphs."
}
```

## Phase 1 — Status as of November 30, 2026

**I found progress since the May 8 review, but no general polynomial-time optimal strategy for leaf deletion on trees.** The distinction is between securing half and maximizing one’s score. Seacrest–Seacrest proved the former for every even-order tree. Cibulka et al., Problem 2, explicitly ask for the computational complexity on trees and single out trees with just one branching vertex. Walczak’s polynomial algorithm is for the different rule that the **taken** vertices stay connected; his Problem 10.3 asks about the **remaining**-connected rule here. ([researchgate.net](https://www.researchgate.net/publication/256693993_Grabbing_the_gold))

Two post-review results are relevant:

- On **August 12, 2026**, Brandão, da Silva and Nascimento posted arXiv:2608.12053. Theorems 1 and 8 prove optimality of taking a heaviest legal vertex on stars and on the complete split graphs \(CS_{(2,n)}\), respectively. Their conclusion asks which graph structures characterize greedy optimality. The September proceedings version reports the same two positive classes. Their earlier 2025 paper also describes dynamic programs for paths and complete bipartite graphs. ([arxiv.org](https://arxiv.org/abs/2608.12053))
- On **May 15, 2026**, Bermond et al. published an \(O(n\log q)\) optimal-play algorithm for \(q\) disjoint directed paths, Corollary 6. These are one-ended stacks, also treated by Brown and Brown. This does **not** directly solve a subdivided star: when only one arm survives, the hub becomes a legal move at the opposite end. Theorem 2 below addresses exactly that difference. ([drops.dagstuhl.de](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FUN.2026.8))

I searched under *gold grabbing*, *graph grabbing*, and *graph sharing game R*, including title and citation searches for Seacrest–Seacrest and Hollom, searches for subdivided stars and optimal strategies, and searches for language-model-assisted results. I also checked the `openai/math` manuscript map for “grabbing”, “Seacrest”, and “Rosenfeld”, with no match. Hollom’s counterexamples concern a stronger conjecture on general graphs, not optimal play on trees. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/CONTENTS.md))

## Phase 2 — Three partial results

Write \(V(H)\) for the optimal score of the player to move **minus** the opponent’s score, counting only the remaining board. Then
\[
V(\varnothing)=0,\qquad
V(H)=\max_{x\ \mathrm{legal}}\bigl(g(x)-V(H-x)\bigr).
\]
The mover’s optimal gold total is \((g(H)+V(H))/2\). The recurrence itself is not the advance; the first result bounds how many of its states need to be visited. ([arxiv.org](https://arxiv.org/abs/2608.12053))

### 1. An exact algorithm on arbitrary trees

**Theorem 1.** Let \(T\) have \(n\ge3\) vertices, and let \(p\) be the number of distinct vertices adjacent to an original leaf. An optimal move can be computed in time and space
\[
O^*\!\left((1+n/p)^p\right)\ \subseteq\ O^*(3^{n/2}),
\]
where \(O^*\) suppresses factors polynomial in the input length. In particular, optimal play is polynomial-time computable for bounded \(p\), with **no restriction on the number or weights of the gold-bearing vertices**.

**Proof.** Changing one remaining vertex weight by \(\delta\) changes \(V\) by at most \(|\delta|\): every terminal score difference changes by at most this much, and taking maxima and minima preserves the bound.

Consider two remaining original leaves \(x,y\) with the same neighbor, of weights \(a\ge b\). The boards after deleting \(x\) or \(y\) are isomorphic except that the surviving leaf has weight \(b\) or \(a\). Consequently
\[
V(H-x)-V(H-y)\le a-b,
\qquad
a-V(H-x)\ge b-V(H-y).
\]
Thus, **within each original sibling group, it suffices to offer its heaviest surviving leaf**. Fix a tie order. This does not require taking a leaf from that group rather than making a move elsewhere.

Run memoized minimax with this restriction. In every visited state the surviving vertices form a connected set, and in each sibling group they form a suffix of its deletion order. It remains to count these sets.

Fix an original nonleaf \(r\) that survives, and orient the tree away from \(r\). For counting only, replace each group of leaf children by a chain attached to their parent, ordered from lightest to heaviest, reversing the fixed deletion order. Every counted set containing \(r\) is ancestor-closed in this modified rooted tree: original connectivity forces the ancestors through the parent, and the suffix condition forces the ancestors within the new chain. **The game is not played on the modified tree.**

The modified tree has exactly \(p\) rooted leaves, one per group. Partition its vertices into \(p\) downward paths by selecting one child at every nonleaf and keeping just those selected edges. If the path lengths in vertices are \(s_1,\ldots,s_p\), an ancestor-closed set intersects each path in a prefix. There are at most
\[
\prod_{i=1}^{p}(s_i+1)\le (1+n/p)^p
\]
possibilities. Every connected state of size at least two contains an original nonleaf, so summing over \(r\) costs only a factor \(n\). Singletons and the empty state add at most \(n+1\).

Finally, the \(p\) parents and one leaf per parent give \(2p\) distinct vertices. Thus \(p\le n/2\); since \((1+n/p)^p\) increases with \(p\), the claimed uniform bound follows. Each state requires only polynomial work and can store a maximizing move. After an opponent takes an out-of-order sibling, rerun the algorithm on the actual remaining tree. This preserves the bounded-\(p\) guarantee: if a deletion creates a new leaf, that leaf’s former degree was two, so its former status as a leaf-parent is lost as its neighbor potentially becomes a leaf-parent. Trees of size at most two are immediate. \(\square\)

The exponential base is sharp **for this state enumeration**, not necessarily for the problem. On a star with each of its \(d\) edges subdivided once, all \(3^d\) choices of zero, one, or two surviving vertices per arm are reachable with the hub present. There are \(2d+1\) vertices and no original sibling pair to prune.

### 2. Exactly when a subdivided star can be played as independent stacks

Let \(h\) be the hub’s weight. Write each arm in order from its tip toward the hub, **excluding** the hub. For a nonempty suffix \(s=(a_1,\ldots,a_t)\) of one arm, define
\[
E(s)=a_1-a_2+\cdots+(-1)^{t-1}a_t,
\]
and let \(P(s)\) be the optimal score difference on the ordinary two-ended path \(s\), without the hub.

**Theorem 2.** Requiring the hub to be taken last preserves the optimal value at **every reachable position containing the hub** if and only if
\[
\boxed{\quad 2h\le E(s)+P(s)
\quad\text{for every odd-length suffix of every arm.}\quad} \tag{1}
\]
When (1) holds, both players have polynomial-time optimal strategies. In particular, if every arm has length at most two, it suffices that the hub be no heavier than any of its neighbors; all tip weights are unrestricted.

**Proof.** With at least two nonempty arms, the legal moves in the unrestricted and hub-last games are identical. With just one arm suffix \(s\) remaining, the hub-last value is
\[
R(s)=E(s)+(-1)^t h.
\]
The unrestricted game has precisely one extra option: take the hub now, for move value \(h-P(s)\).

Induct on \(t\), starting with the lone hub. If the games agree for the shorter suffix, taking \(a_1\) has value \(R(s)\) in both. Hence they agree at \(s\) exactly when \(R(s)\ge h-P(s)\). For odd \(t\), this is (1). For even \(t\), it is automatic: the path parity strategy gives \(P(s)\ge |E(s)|\). This proves agreement for all one-arm positions under (1), and backward induction gives agreement at every multi-arm position. Conversely, any offending odd suffix is reachable as the sole remaining arm. There, taking the hub is strictly better than the hub-last value. ([piotrmicek.staff.tcs.uj.edu.pl](https://piotrmicek.staff.tcs.uj.edu.pl/pubs/graph-grabbing.pdf))

For the algorithm, compute \(P\) for all needed suffixes by interval dynamic programming, in \(O(\sum_i |A_i|^2)\) arithmetic operations for arms \(A_i\). Once (1) passes, play the optimal move for the disjoint one-ended stacks \(A_i\): the final hub contributes a fixed signed amount, independent of stack play. Corollary 6 of Bermond et al. supplies the stack solver. Recompute its first move on the remaining stacks after a deviation; if the opponent takes the hub early, the remainder is an ordinary path. For arms of length at most two, the only odd suffix to test on each arm is its innermost singleton, giving the stated special case. \(\square\) ([drops.dagstuhl.de](https://drops.dagstuhl.de/storage/00lipics/lipics-vol366-fun2026/html/LIPIcs.FUN.2026.8/LIPIcs.FUN.2026.8.html))

Failure of (1) certifies a difference at a specific reachable position. It need not certify a difference at the *initial* position. This is an exact-strategy result on either parity, distinct from the earlier half-guarantee for all even subdivided stars. ([piotrmicek.staff.tcs.uj.edu.pl](https://piotrmicek.staff.tcs.uj.edu.pl/pubs/graph-grabbing.pdf))

### 3. Which graphs admit a universally optimal greedy strategy?

This gives a converse to the post-review star result. Use the graph version in which a deletion must leave the remaining graph connected, with the last vertex also legal. Call greedy play *universally optimal* if, for every weighting, taking any heaviest legal vertex is optimal at every reachable position. ([arxiv.org](https://arxiv.org/abs/2608.12053))

**Theorem 3.** A finite connected graph admits universally optimal greedy play **if and only if it is complete multipartite**, including the singleton. In particular, among nontrivial trees, **exactly the stars** have this property.

**Sufficiency.** Induct on the number of vertices, the cases of at most two being immediate. In a star with at least two leaves, only leaves are legal, so the sibling comparison in Theorem 1 applies. In every other connected complete multipartite graph, every vertex is legal: a deletion could disconnect it only by leaving at least two vertices all in one part, which would make the original graph a star.

Let \(x\) have maximum weight \(a\), and compare an alternative \(y\) of weight \(b\). If \(G-\{x,y\}\) is disconnected, its vertices all belong to one part, and \(x,y\) both lie outside that part since either alone can be deleted legally. Swapping \(x,y\) is therefore an automorphism of the unweighted graph. The same one-weight comparison as for siblings shows that taking \(x\) is no worse.

Otherwise put \(K=G-\{x,y\}\). After \(y\), the opponent can reply \(x\), so the value of opening with \(y\) is at most \(b-a+V(K)\). On \(G-x\), temporarily raise \(y\)’s weight to \(a\). It is now a legal maximum, hence optimal by induction, and the modified value is \(a-V(K)\). The one-weight bound gives
\[
V(G-x)\le a-V(K)+(a-b).
\]
Thus opening with \(x\) gives at least \(b-a+V(K)\), as required. This promotion argument is also used for maximum-weight sinks in the directed game; the disconnected-pair case is what must be handled separately here. ([drops.dagstuhl.de](https://drops.dagstuhl.de/storage/00lipics/lipics-vol366-fun2026/html/LIPIcs.FUN.2026.8/LIPIcs.FUN.2026.8.html))

**Necessity.** Two four-vertex obstructions suffice. Take the path \(a-b-c-d\), either without an extra edge or with the extra edge \(bd\) (the latter graph is a triangle with a pendant leaf). In both cases assign weights
\[
(g(a),g(b),g(c),g(d))=(3,10,1,2).
\]
The unique greedy opening is \(a\). The opponent takes \(b\), leaving the opener a final total of \(5\). Opening with \(d\) instead leaves the path \(a-b-c\): either reply exposes \(b\), and the opener obtains \(12\).

Every connected graph that is not complete multipartite contains one of these obstructions as an **induced** subgraph. Indeed, nonadjacency, with equality included, is not transitive, so there are an edge \(uv\) and a vertex \(z\) adjacent to neither endpoint. If the distance from \(z\) to \(\{u,v\}\) is at least three, the first four vertices of a shortest path induce a four-vertex path. If the distance is two, an intermediate vertex is adjacent to one or both endpoints, giving respectively the induced path or the triangle with a pendant leaf.

Finally, any connected induced subgraph \(H\) can be left on the board: extend a spanning tree of \(H\) to a spanning tree of \(G\), then prune outside leaves. If desired, assign the outside vertices distinct weights greater than \(10\), decreasing in this chosen deletion order. The obstruction is then reached **under greedy play itself**, and the player to move there has a strictly profitable deviation. This proves necessity. \(\square\)

The remaining gap is the unrestricted tree question: Theorem 1 still has exponentially many states in the worst case, and Theorem 2 does not cover every weighting even with a single branching vertex. Neither limitation is a hardness result.