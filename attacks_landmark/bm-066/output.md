```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Eight vertices suffice if no theta subgraph has exactly one cycle of length at least k; in particular, this proves the conjecture for k ≥ 8 whenever the shortest long cycle has length at least 2k−3.",
  "would_publish": true,
  "caveats": "The eight-vertex bound is conditional. I do not resolve the configurations containing a theta with exactly one long cycle, or claim that eight is optimal.",
  "status_check": "open",
  "status_sources": [
    "Étienne Birmelé, J. Adrian Bondy, Bruce A. Reed, The Erdős–Pósa Property for Long Circuits, DOI 10.1007/s00493-007-0047-0",
    "Jie Ma, Chunlei Zu, Towards a conjecture of Birmelé–Bondy–Reed on the Erdős–Pósa property of long cycles, arXiv:2112.14065, DOI 10.1002/jgt.22911",
    "F. Mousset, A. Noever, N. Škorić, F. Weissenberger, A tight Erdős–Pósa function for long cycles, arXiv:1603.07588, DOI 10.1016/j.jctb.2017.01.004",
    "Gwenaël Joret, Piotr Micek, Note on the treewidth of graphs excluding a disjoint union of cycles as a minor, arXiv:2602.05844"
  ],
  "new_relative_to": "Ma–Zu give (3k+7)/2 unconditionally. For a bound independent of k at packing number one, Joret–Micek, Theorem 3, extract such a bound when all lengths from k through 6k are absent. The result below gives eight when only lengths from k through 2k−4 are absent, and more generally under a local theta condition."
}
```

## Phase 1 — Status as of November 30, 2026

I found no proof, counterexample, or post–September 10 improvement to the **unconditional** bound. The strongest one I verified is Ma–Zu, Theorem 1.2: \(\tau_k(G)\le \lfloor(3k+7)/2\rfloor\), where \(\tau_k\) denotes the minimum size of a long-cycle transversal. Their preprint appeared in 2021 and the journal article in 2023. The original Birmelé–Bondy–Reed paper records the settled cases \(k=3,4,5\). ([arxiv.org](https://arxiv.org/pdf/2112.14065))

Two sources omitted from the supplied review matter for the attack. Dirk Meierling’s 2014 workshop abstract announces a \(k+4\) bound if there is no cycle of length between \(k\) and \(7k/2\). Joret and Micek’s 2026 preprint, Theorem 3, extracts from Mousset–Noever–Škorić–Weissenberger a bound depending only on the packing parameter if all lengths in \([k,6k]\) are absent. The result below reduces that interval to \([k,2k-4]\) at packing number one. ([umv.science.upjs.sk](https://umv.science.upjs.sk/c%26c/history/14abs.pdf))

I searched the conjecture name, the Ma–Zu title and DOI for citing work, “two disjoint long cycles” with “transversal” and “length gap,” recent arXiv results, and searches including language-model credits. I also checked the November 24 `openai/math` research overview. The nearby 2026 papers I inspected concern, among other things, far-apart packings and induced packings with neighborhood transversals; those are not the vertex-transversal assertion here. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

## Phase 2 — An eight-vertex bound and a structural reduction

Let \(G\) be a finite simple graph, \(k\ge3\), and call a cycle **long** if its length is at least \(k\), and **short** otherwise. A theta consists of three internally vertex-disjoint paths with the same two distinct ends. Call it **exceptional** if exactly one of its three cycles is long.

**Theorem.** Suppose the long cycles of \(G\) pairwise intersect. If \(G\) contains no exceptional theta, then
\[
\tau_k(G)\le 8.
\]

In particular, if \(b_k(G)\) is the minimum number of vertices meeting every exceptional theta, then **without any additional hypothesis** beyond pairwise intersection,
\[
b_k(G)\ \le\ \tau_k(G)\ \le\ b_k(G)+8. \tag{1}
\]
The lower bound holds because every exceptional theta contains a long cycle. For the upper bound, delete a minimum transversal of the exceptional thetas and apply the theorem. Thus a counterexample for \(k\ge8\) would have to retain an exceptional theta after **every** deletion of at most \(k-8\) vertices.

### Proof of the theorem

Under the hypothesis, whenever two cycles of a theta are short, so is the third. This is the biased-graph theta axiom, with “balanced” meaning “short.” The proof uses the axiom twice: first to find a place to cut a shortest long cycle, and then to turn a path transversal into a cycle transversal. ([academia.edu](https://www.academia.edu/103258446/Disjoint_non_balanced_A_paths_in_biased_graphs))

**1. Finding the cut vertex on the cycle.** We first need a closure observation. If all fundamental cycles of a connected subgraph \(H\), with respect to a spanning tree \(R\), are short, then every cycle of \(H\) is short. Otherwise choose a long cycle \(D\) with as few edges outside \(R\) as possible. It has at least two such edges. There is a path in \(R\) between different components of \(D\cap R\), with no internal vertex on \(D\): follow a tree path between components and take consecutive contacts with \(D\) where the component changes. This path splits \(D\) into two cycles, each using fewer non-tree edges, since each of the two arcs of \(D\) contains a non-tree edge. Both cycles are short, contrary to the theta axiom.

It follows that if \(H\) has only short cycles, adding an ear to \(H\) preserves this property provided the ear has **one** short closure by a path of \(H\). Indeed, take a spanning tree containing that closing path and extend it by all but one edge of the ear. All fundamental cycles remain short.

Now suppose \(H\) is also 2-connected, and a short cycle \(Q\) shares an edge with \(H\). Then \(H\cup Q\) is again 2-connected and has only short cycles. To see this, split the new parts of \(Q\) into ears at its visits to \(H\). Add first the ears of length at most \(\lfloor k/2\rfloor\). Each has a short closure: its ends lie on a common cycle of the current 2-connected subgraph, so they are joined there by a path of length at most \(\lfloor(k-1)/2\rfloor\). Each addition preserves 2-connectivity. There is at most one longer ear because \(|Q|\le k-1\); add it last, using the rest of \(Q\) as its short closure.

If there is no long cycle we are done. Otherwise take a shortest long cycle \(C\), of length \(L\). **There is a vertex \(v\in C\) such that no short cycle contains both edges of \(C\) incident with \(v\).** Indeed, if every vertex had a witnessing short cycle, the witnesses at consecutive vertices would share their intervening edge of \(C\). Gluing the witnesses in cyclic order by the preceding paragraph would give a subgraph with only short cycles that contains \(C\).

**2. Six vertices hit the relevant ears.** Work in \(G-v\), and let \(T=C-v\), a path. A \(T\)-ear is a path with distinct ends \(x,y\in T\), internally disjoint from \(T\), and not an edge of \(T\). Call an ear \(P\) **good** if \(P\cup T[x,y]\) is long.

For a good ear, **both** closures by arcs of \(C\) are long: the other closure uses both edges of \(C\) incident with \(v\). If the two arcs have lengths \(a,b\), shortestness of \(C\) gives
\[
|P|+a\ge L,\qquad |P|+b\ge L,\qquad
|P|\ge\max(a,b)\ge L/2. \tag{2}
\]

There cannot be four vertex-disjoint good ears. Suppose there were, and take their union with \(C\). Every cycle in this union is long: one using no ear is \(C\); one using exactly one ear is one of its two long closures; and one using at least two ears has length at least \(L\) by (2).

On the other hand, this union contains two vertex-disjoint cycles. Suppress its degree-two vertices. The resulting cubic multigraph has eight vertices, the eight ear endpoints, and twelve edges. It has a cycle of length \(g\le4\): parallel edges suffice, and in a simple cubic graph of girth at least five a radius-two neighborhood has at least \(1+3+6=10\) vertices. Deleting the \(g\) vertices removes at most \(2g\) edges, leaving at least \(12-2g\ge8-g\) edges on \(8-g\) vertices. Hence another cycle remains. The two cycles lift disjointly, giving the contradiction.

Now apply **Geelen–Rodriguez, *Disjoint non-balanced A-paths in biased graphs*, Theorem 1.1**. For a tree \(T\) in a biased graph, the paths with ends in \(V(T)\) whose closure in \(T\) is unbalanced have a vertex transversal of size at most twice their maximum vertex-disjoint packing number. Here these are exactly the good ears in \(G-v\). We obtain a set \(X\) of at most **six** vertices meeting every good ear. Importantly, \(X\) hits the ear itself, not merely its closure. ([academia.edu](https://www.academia.edu/103258446/Disjoint_non_balanced_A_paths_in_biased_graphs))

**3. One more vertex suffices in \(G-v-X\).** Every remaining long cycle \(D\) meets \(T\), since it must meet \(C\) and avoids \(v\). It cannot meet \(T\) in two or more vertices. Otherwise decompose \(D\) at its visits to \(T\). None of its ears is good, since \(D\) avoids \(X\). A spanning tree of \(T\cup D\) is obtained by keeping \(T\) and omitting one edge from each ear of \(D\); its fundamental cycles are precisely the short ear closures. The closure observation in step 1 would make \(D\) short.

Finally, all remaining long cycles meet \(T\) at the **same** vertex. Otherwise take two, \(D_u,D_w\), whose unique contacts are distinct vertices \(u,w\). Follow \(D_u\) from \(u\) to its first contact \(z\) with \(D_w\), which exists by pairwise intersection. The two \(z\)-to-\(w\) arcs of \(D_w\), together with the path from \(z\) back to \(u\) and then along \(T[u,w]\), form a theta. Since \(D_w\) is long, at least one other cycle of this theta is long. Its part off \(T\) is a good \(u\)-to-\(w\) ear contained in \(D_u\cup D_w\), and therefore avoids \(X\). This contradicts step 2.

Taking the common contact if any cycle remains, together with \(X\) and \(v\), costs at most \(1+6+1=8\). \(\square\)

### Consequence for the original conjecture

The long cycle of an exceptional theta has length at most
\[
(k-1)+(k-1)-2=2k-4,
\]
because its two short cycles share a path of at least one edge. Thus if the shortest long cycle has length at least \(2k-3\), the theorem applies. For \(k\ge8\) this gives the conjectured bound, in fact with the absolute constant eight.

What remains is the exceptional-theta regime. Merely finding one such theta is not a counterexample: a theta alone has a one-vertex transversal. The obstruction still to be ruled out is a pairwise-intersecting long-cycle family in which, as quantified by (1), even the exceptional thetas require a transversal of size at least \(k-7\).