```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For every trivalent tree with n leaves, all but an O((log n)^2/n) fraction of the simple 2-factors on its leaves extend to five-class cycle double covers containing the prescribed 2-factor.",
  "would_publish": false,
  "caveats": "The bound is uniform in the tree but not a worst-case guarantee for the prescribed subgraph; the full conjecture remains unresolved.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Arthur Hoffmann-Ostenhof, Cun-Quan Zhang, Zhang Zhang, Cycle double covers and non-separating cycles, arXiv:1711.10614, DOI 10.1016/j.ejc.2019.06.006",
    "Xiaoyu Li, Rong-Xia Hao, Rong Luo, Cun-Quan Zhang, Non-separating cycles and 5-cycle double covers, DOI 10.1016/j.disc.2025.114515",
    "Nikolay Ulyanov, Graph Puzzles III.2-preview: Strong five-cycle double covers, DOI 10.5281/zenodo.23189149",
    "Sang-il Oum, A proof of the cycle double cover conjecture by OpenAI: An exposition, arXiv:2607.16356",
    "Herbert Fleischner, Roland Häggkvist, Circuit double covers in special types of cubic graphs, DOI 10.1016/j.disc.2008.05.018"
  ],
  "new_relative_to": "The tree-complement theorems of Hoffmann-Ostenhof–Zhang–Zhang and Li–Hao–Luo–Zhang give a worst-case guarantee up to three prescribed components. The density bound below allows unboundedly many components and proves that the contracted graph has a nowhere-zero 4-flow for almost every placement, uniformly over the tree shape. There is also a deterministic six-class consequence of Ulyanov's single-circuit theorem."
}
```

## Phase 1 — Status as of November 30, 2026

**I found no proof or counterexample for arbitrary prescribed \(S\).** The exact conjecture is Conjecture 1.2 of Hoffmann-Ostenhof, Zhang and Zhang. Their Proposition 1.5 shows that, for the universal conjecture, it suffices to handle the case where \(G-E(S)\) is a tree. This makes the tree case a relevant place to attack the problem, rather than just a convenient random-graph model. ([math.wvu.edu](https://www.math.wvu.edu/~cqzhang/Publication-files/my-paper/EJC-2019-Hoffmann-CDC.pdf))

Two distinctions matter for the status:

- **The 2025 theorem is not restricted to a single circuit.** Write \(k\) for the number of components of \(S\), and \(r\) for the cycle rank of \(G-E(S)\). Li, Hao, Luo and Zhang’s Theorem 1.6 applies when
  \[
  \left\lfloor r+\tfrac52 k\right\rfloor\le 8.
  \]
  It gives five even-subgraph classes, or six in the Petersen-contractible case, with \(S\) itself a class. In particular, its numerical condition does not reach \(k=4\), even for \(r=0\). ([sciencedirect.com](https://www.sciencedirect.com/science/article/abs/pii/S0012365X25001232))
- **There is a post-review advance for prescribed circuits.** Ulyanov’s October 6, 2026 working paper proves that, for a connected cubic graph and a single circuit \(D\), there is a five-class CDC with \(D\) itself a class if and only if \(G-V(D)\) is 3-edge-colourable. The paper also obtains the strong five-class property for snarks of colouring defect three. For the equivalence, the important new point is that \(D\) need not be non-separating; the non-separating sufficiency direction already followed from the 2019 contraction theorem. This distinction is useful in the deterministic argument below. ([zenodo.org](https://zenodo.org/records/23189149))

I searched for prescribed-circuit, non-separating-cycle, and strong-CDC results, checked later work citing Li et al., and searched the `openai/math` manuscript index. The July 2026 OpenAI result, as stated in Oum’s exposition, gives a CDC of every bridgeless graph, with **no prescription of its members**. The October citing paper of Zhou and Wang concerns perfect-matching covers, not the missing prescription. ([arxiv.org](https://arxiv.org/html/2607.16356v3))

Below, a *circuit* is a connected 2-regular graph, and a *five-class CDC* is a double cover by at most five even subgraphs. In a cubic graph these split into circuits. No circuit can occur twice after splitting: at any of its vertices that would exhaust two incident edges and leave no way to cover the third. Thus the resulting cover is a set in the sense of the question. ([arxiv.org](https://arxiv.org/abs/2607.24724))

## Phase 2 — Two partial results

### 1. A deterministic case: the prescribed vertices lie on one circuit

**Proposition.** Let \(G\) be a 2-connected cubic graph. Suppose there is a circuit \(D\) such that
\[
V(S)\subseteq V(D)
\qquad\text{and}\qquad
G-V(D)\text{ is 3-edge-colourable}.
\]
Then \(G\) has a six-class CDC with \(S\) itself a class. In particular, **if \(G-E(S)\) is a tree, it suffices that its leaves lie on one circuit of \(G\)**. There is no bound on the number of components of \(S\).

**Proof.** Use the chord-deletion transfer of Fleischner and Häggkvist, Theorem 3, keeping count of the classes. Put \(M=E(S)\setminus E(D)\). These edges are chords of \(D\) and form a matching by cubicity. In \(H=G-M\), all degree-two vertices lie on \(D\). Also \(H\) is connected and bridgeless: deleting chords does not disconnect \(D\), and any bridge of \(H\) would have all of \(D\), hence both ends of every deleted chord, on one side. ([doi.org](https://doi.org/10.1016%2Fj.disc.2008.05.018))

Suppress the degree-two vertices. Unless \(H=D\), there are at least two unsuppressed vertices on \(D\): exactly one would give a bridge leaving \(D\). Thus \(D\) suppresses to a circuit in a loopless cubic multigraph. Deleting this circuit’s vertices leaves precisely \(G-V(D)\). Ulyanov’s prescribed-circuit theorem therefore gives, after undoing suppression, a five-class CDC of \(H\) with \(D\) as a class. If \(H=D\), two copies of \(D\) suffice at this intermediate step. ([raw.githubusercontent.com](https://raw.githubusercontent.com/gexahedron/graph-puzzles-lean/main/papers/strong-five-cdc/strong_five_cycle_double_covers.tex))

Replace the class \(D\) by the two even subgraphs
\[
S,\qquad D\mathbin{\triangle}S.
\]
Every edge of \(M\) now occurs twice. On \(E(H)\), the two new classes together contribute exactly the old multiplicity of \(D\). This proves the proposition. In the tree case the leaves are exactly \(V(S)\), so deleting a circuit through them leaves a subgraph of the tree, which is 3-edge-colourable. \(\square\)

### 2. A uniform density bound for the tree-complement case

Here is the main partial result. It does **not** require finding a circuit through the leaves.

**Theorem.** Fix any tree \(T\) with \(n\) leaves and all other vertices of degree three. Choose a uniformly random simple 2-regular graph \(S\) on those leaves. Then
\[
\Pr\!\left[T\cup S\text{ has no five-class CDC with }S\text{ as a class}\right]
=O\!\left(\frac{(\log n)^2}{n}\right),
\]
with an absolute implied constant independent of \(T\).

There is a stronger fixed-length statement. Let \(B\) be any connected, properly 3-edge-colourable graph with \(n\) leaves, all other vertices of degree three, and \(|V(B)|\le Kn\) for fixed \(K\). Fix component lengths \(\ell_1,\ldots,\ell_k\ge3\) summing to \(n\), and partition the leaves uniformly into blocks of these sizes. Set
\[
d=4(3K+1),\qquad h=\lceil 10d\log n\rceil,\qquad
b=\sum_{i:\,\ell_i<h}\ell_i .
\]
Except with probability
\[
O_K\!\left(\frac{b^2}{n}+n^{-3}\right), \tag{1}
\]
**every choice of cyclic orders on the blocks** gives a prescribed \(S\) extendible to a five-class CDC of \(B\cup S\). In particular, the success probability tends to one for any fixed number of components of arbitrary lengths, or for \(k=o(\sqrt n/\log n)\). If every block has size at least \(h\), the error is \(O_K(n^{-3})\).

#### Proof: what the colouring must accomplish

Identify the three edge colours with the nonzero elements of \(\Gamma=\mathbb F_2^2\). For each block, take the sum in \(\Gamma\) of the colours incident with its leaves. The sum over all blocks is zero, because the three colours at each internal vertex sum to zero.

If **each** block sum is zero, identifying the leaves of each block to a vertex gives a nowhere-zero \(\Gamma\)-flow. The resulting graph is exactly \((B\cup S)/E(S)\), irrespective of the cyclic orders. It is bridgeless by the flow; consequently \(B\cup S\) is bridgeless too, since any bridge would lie outside \(S\) and survive the contraction. Theorem 3.1 of Hoffmann-Ostenhof, Zhang and Zhang now gives the desired five-class CDC. Thus the new assertion to prove is that a random partition permits all the block sums to be made zero. ([math.wvu.edu](https://www.math.wvu.edu/~cqzhang/Publication-files/my-paper/EJC-2019-Hoffmann-CDC.pdf))

For a colour \(a\), the nontrivial components using only the other two colours are cycles and leaf-to-leaf paths. Call the latter *paths of type \(a\)*. Swapping the two colours along such a path preserves properness and adds \(a\) to the colour at each endpoint. Swaps on vertex-disjoint paths can be chosen independently.

#### Two disjoint families of switches

Fix a proper colouring of \(B\) before exposing the partition. Let \(n_a\) count leaves of colour \(a\). There are \(N_a=(n-n_a)/2\) paths of type \(a\). Choose \(a,c\) with the smallest and second-smallest leaf counts. Then \(N_a\ge n/3\) and \(N_c\ge n/4\).

Put \(m=\lfloor n/d\rfloor\). The \(m\) shortest paths of type \(a\), measured in vertices, use at most \(3Km\) vertices altogether: all \(N_a\) paths are disjoint and use at most \(Kn\) vertices. They therefore meet at most \(3Km\) paths of type \(c\). Since
\[
N_c\ge (3K+1)m,
\]
we can select \(m\) paths of type \(c\) avoiding all the selected type-\(a\) paths. We now have two families of \(m\) paths each, with the entire collection vertex-disjoint.

The reason for wanting two families is algebraic. If the endpoint pairs of the first family connect all blocks, switches along a spanning tree of that block graph realize every zero-total pattern in the \(a\)-coordinate. The second family does the same in the \(c\)-coordinate. Distinct nonzero elements \(a,c\) form a basis of \(\Gamma\).

#### Small blocks

First expose the set \(X\) of \(b\) leaves in blocks of size less than \(h\), and their partition into those blocks. For a leaf \(x\), let \(Q_x\) be the union of the two bichromatic paths starting at \(x\). A vertex lies in at most six sets \(Q_x\): at most three bichromatic paths pass through it, each with two endpoints. Hence
\[
\sum_x |V(Q_x)|\le 6Kn,
\qquad
\#\{\{x,y\}:x\ne y,\ V(Q_x)\cap V(Q_y)\ne\varnothing\}\le 15Kn.
\]
Since \(X\) is a uniform \(b\)-subset, the probability that two of its \(Q_x\)'s meet is \(O_K(b^2/n)\). Also \(U=\bigcup_{x\in X}V(Q_x)\) has expected size at most \(6Kb\), so \(\Pr(|U|>n/(4d))=O_K(b/n)\).

Outside these failure events, choose two different leaves of each small block. At the first choose a path starting there; at the second choose a path of a different type, possible because each leaf has two types available. The other endpoints are in large blocks: a second endpoint in \(X\) would give intersecting \(Q_x\)'s. These switches are all vertex-disjoint. The two independent types allow us to set each small block sum to zero, changing only large block sums in the process.

Discard from the two previously selected families all paths meeting \(U\). For sufficiently large \(n\), at least
\[
m-|U|\ \ge\ n/(2d)
\]
paths remain in **each** family. Their endpoints form fixed matchings on the \(N=n-b\) remaining leaves, whose large-block partition is still uniform.

#### Large blocks

Consider one of these matchings, with \(q\ge n/(2d)\) pairs. A specified union of \(j\) large blocks, of total size \(t\le N/2\), occupies a uniform \(t\)-subset. The probability that no pair crosses it is at most
\[
(N+1)e^{-t/(2d)}. \tag{2}
\]
Indeed, mark the \(N\) positions independently with probability \(p=t/N\). Before conditioning, the probability of no crossing is
\[
(1-2p(1-p))^q\le e^{-qt/N}\le e^{-t/(2d)}.
\]
Conditioning on exactly \(t\) marks costs at most \(N+1\), since \(t\) is a mode of this binomial distribution.

If the matching fails to connect the large blocks, there is such a nonempty cut, taking the side with fewer leaves. Since \(t\ge jh\), a union bound in (2) gives at most
\[
(n+1)\sum_{j\ge1}n^j e^{-jh/(2d)}=O(n^{-3}).
\]
Apply this to both families. Once both block graphs are connected, their switches correct both coordinates on all large blocks: the discrepancies have zero total because the small blocks are already corrected. The switches do not touch the small-block repair paths. This proves (1). In fact the argument realizes **any** prescribed tuple of block sums with total zero, not just the all-zero tuple.

#### Uniform random simple 2-factor

A trivalent tree is properly 3-edge-colourable and has \(2n-2\) vertices, so take \(K=2\). It remains to average (1) over the component lengths. Here the needed estimate is \(\mathbb E b^2=O(h^2)\).

To see this, pair two stubs at each of \(n\) labelled vertices by a uniform perfect matching of the \(2n\) stubs. When tracing the component of a fixed vertex, at step \(i\), given that it has not closed, exactly one of the \(2n-2i+1\) possible partners closes it. Thus the probability of a component of size less than \(h\) is \(O(h/n)\), and \(\mathbb E b=O(h)\). In counting the ordered pairs contributing to \(b^2\), those in the same small component contribute at most \(hb\). For pairs in different small components, expose the first vertex’s component; the remaining pairing is uniform, with expected \(O(h)\) vertices in small components. This gives \(\mathbb E b^2=O(h^2)\).

Conditioning on simplicity costs only a constant factor: the expected numbers of loops and double edges tend to \(1/2\) and \(1/4\), respectively, by counting their stub pairs. Given simplicity the graph is uniform, since each simple 2-factor comes from exactly \(2^n\) pairings. Given its lengths, its block placement is uniform. Averaging (1) now proves the claimed \(O((\log n)^2/n)\) bound. \(\square\)

**What remains open.** The probabilistic argument supplies many placements with a 4-flow after contraction; it cannot turn that sufficient condition into a universal one. There are even tree-complement examples where the contraction has no 4-flow and \(S\) cannot be an exact class of a five-class cover. The conjecture asks for an unrestricted CDC on **every** admissible placement, including exceptional placements not handled by either argument above. ([math.wvu.edu](https://www.math.wvu.edu/~cqzhang/Publication-files/my-paper/EJC-2019-Hoffmann-CDC.pdf))