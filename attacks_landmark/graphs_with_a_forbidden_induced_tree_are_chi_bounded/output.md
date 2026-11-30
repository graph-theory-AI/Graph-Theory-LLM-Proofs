```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I obtain an O_{T,k}((log n)^k) chromatic bound for arbitrary T-free graphs of clique number at most k, and a bound independent of n for arbitrary subgraphs of shift graphs.",
  "would_publish": true,
  "caveats": "The unrestricted conjecture remains open. The exponent improvement uses Bierbaumer–Bucić's block-system lemma; their preprint also anticipates optimizations, so the comparison is to their stated theorem.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Martin Bierbaumer and Matija Bucić, Polylogarithmic bound for the Gyárfás-Sumner conjecture, arXiv:2611.06699v1",
    "Sarosh Adenwalla, Samuel Braunfeld, Tomáš Hons, John Sylvester and Viktor Zamaraev, Set-defined graph classes: χ-boundedness meets tropical algebra, arXiv:2607.23754v2",
    "Tung H. Nguyen and Sang-il Oum, Ramsey-type χ-bounds for χ-bounded graph classes, arXiv:2605.08848",
    "Shenwei Huang, Yidong Zhou and Yuwen Zhou, A quasi-polynomial χ-bound for P₆-free graphs, arXiv:2610.33407",
    "Tung Nguyen, Alex Scott and Paul Seymour, Trees and near-linear stable sets, arXiv:2409.09397"
  ],
  "new_relative_to": "Theorem 1 of Bierbaumer–Bucić gives exponent 14k for arbitrary hosts; the argument below gives exponent k. The shift-graph result extends Lemma 6.5 of Adenwalla et al. from induced subgraphs of canonical shift graphs to arbitrary subgraphs, answering their Problem 1.13."
}
```

## Phase 1 — Status as of November 30, 2026

**The general conjecture has advanced since the May 8 review, but I found no resolution.** The main update is Bierbaumer and Bucić’s November 4 preprint. Their Theorem 1 states that every \(n\)-vertex \(T\)-free graph with \(\omega(G)\le k\) and \(n\ge2\) satisfies
\[
\chi(G)\le C_{T,k}(\log n)^{14k}.
\]
This improves the \(n^{o(1)}\) bound of Nguyen, Scott and Seymour. The dependence on \(n\) is essential to the distinction between the theorem and the conjecture; Bierbaumer and Bucić explicitly ask whether even the dependence of the *exponent* on \(k\) can be removed. ([arxiv.org](https://arxiv.org/pdf/2611.06699))

There are also advances for restricted hosts or particular trees:

- Nguyen and Oum, Theorem 1.8, give \(\chi(G)\le C_{T,s}R(s,\omega(G)+1)\) when both an induced \(T\) and an induced \(K_{s,s}\) are excluded. In particular, for \(s\ge2\) this applies under the earlier attempt’s stronger exclusion of an induced \(K_{2,s}\). ([arxiv.org](https://arxiv.org/pdf/2605.08848))
- Adenwalla, Braunfeld, Hons, Sylvester and Zamaraev, in the version revised November 20, prove that a nearly full set-defined class either is polynomially \(\chi\)-bounded or contains all forests. Their Problem 1.13 asks separately about **arbitrary subgraphs** of shift graphs. The distinction matters: deleting edges can destroy the induced tree supplied by their Lemma 6.5. ([arxiv.org](https://arxiv.org/abs/2607.23754))
- For \(T=P_6\), Huang, Zhou and Zhou give the improved bound \(\omega(G)^{O(\log\omega(G))}\) in Theorem 1.1. This improves the binding function for a known case, rather than adding all trees. ([arxiv.org](https://arxiv.org/abs/2610.33407))

I searched the conjecture name, both papers in the supplied review by title, the November preprint and follow-ups by title and arXiv identifier, and combinations with language-model names. I also checked the `openai/math` overview. I found no general solution there; its result on Gyárfás’s monochromatic tree-cover conjecture concerns a different problem. ([github.com](https://github.com/openai/math/blob/main/overview.tex))

## Phase 2 — Two partial results

### 1. An \(n\)-independent bound for subgraphs of shift graphs

**Theorem.** Root \(T\) at any vertex. Let \(h\) be its height in edges and let \(\ell\) be the number of vertices with no children. If \(G\) is a \(T\)-free subgraph of a shift graph, then
\[
\boxed{\chi(G)\le h\ell.}
\]
Thus \(c(T)=h\ell+1\) answers Problem 1.13 of Adenwalla et al. No assumption that \(G\) is an *induced* subgraph of the shift graph is needed. ([arxiv.org](https://arxiv.org/pdf/2607.23754))

**Proof.** Write the vertices as distinct pairs \((a,b)\) with \(a<b\). Orient each retained edge in its shift direction, \((a,b)\to(b,c)\). Call \(b\) the **head** of \((a,b)\). Two facts will be used: heads increase along oriented edges, and the out-neighbours of any one vertex have distinct heads.

Set \(X_0=V(G)\), and recursively let
\[
X_{i+1}=\{v\in X_i:\ |N^+(v)\cap X_i|\ge\ell\}.
\]
Each \(X_i\setminus X_{i+1}\) is \(\ell\)-colourable: colour in decreasing order of head, so that a vertex has fewer than \(\ell\) already coloured neighbours in that layer. If \(\chi(G)>h\ell\), it follows that \(X_h\ne\varnothing\).

Place the root in \(X_h\). We embed a vertex at depth \(j\) in \(X_{h-j}\), always giving a child an out-neighbour of its parent. The key is to keep **all heads in the embedding distinct**, not just the heads of siblings.

Maintain the frontier of embedded but unprocessed vertices and process its vertex of smallest head next. Suppose the frontier has size \(f\), and its selected vertex \(v\) has \(s>0\) children. In the tree, replacing \(v\) on the frontier by its children gives an antichain. Each member of an antichain has a different descendant leaf available to it, so
\[
f-1+s\le\ell .
\]
There are at least \(\ell\) eligible out-neighbours of the image of \(v\) in the next required set \(X_{h-j-1}\). Their heads exceed that of \(v\). Previously processed heads cannot interfere: the heads processed so far are increasing, since every newly inserted head exceeds the one just processed. The other frontier vertices therefore forbid at most \(f-1\) heads. At least \(s\) distinct fresh choices remain. A leaf is simply removed from the frontier.

This embeds the whole tree. The first coordinate of each nonroot image is its parent’s head, and the first coordinate of the root is smaller than every embedded head. Since heads are distinct, a shift edge between two embedded vertices is possible **only** from a parent to its child. Those edges were chosen in \(G\) itself. Thus the copy is induced, a contradiction. \(\square\)

### 2. A better exponent for unrestricted hosts

Let \(g(G)\) be the degeneracy of \(G\), and put \(L(x)=2+\log_2(1+x)\).

**Theorem.** For each tree \(T\) and \(k\ge1\), every nonempty \(n\)-vertex \(T\)-free graph \(G\) with \(\omega(G)\le k\) satisfies
\[
\alpha(G)\ \ge\ \frac{n}{C_{T,k}L(g(G))^{k-1}},
\qquad
\chi(G)\ \le\ C'_{T,k}L(g(G))^{k-1}(1+\ln n).
\]
In particular, \(\chi(G)=O_{T,k}((\log n)^k)\) for \(n\ge2\).

The idea is to pack bipartite blocks according to the **degeneracy of the remaining graph**. This controls the *total* number of edges between blocks at one scale, even if individual degrees are very large. Also, extracting a block needs only a lower bound on the independence ratio in neighbourhoods, not a colouring of each neighbourhood. We can therefore postpone conversion from stable sets to colours until after the induction on \(k\).

**Input from Bierbaumer–Bucić.** Write \(t=|T|\). Their Lemma 7 implies the following. Suppose disjoint blocks in a \(T\)-free graph of clique number at most \(k\) each have size at most \(D\) and induce bipartite graphs of minimum degree at least \(\lambda D\). Suppose their union induces maximum degree at most \(D\), and each vertex of a block has at most \(\lambda D/(8t)\) neighbours in each other block. Then
\[
\alpha(G)\ge a_{t,k,\lambda}\left|\bigcup_i B_i\right|,
\qquad a_{t,k,\lambda}>0 .
\]
We use this lemma without modifying its embedding argument. Their §3 also suggests extracting dense neighbourhood pairs directly from the tree-indexed walk; the accounting below uses that suggestion. ([arxiv.org](https://arxiv.org/pdf/2611.06699))

It suffices to consider \(t\ge3\). We prove the following local-to-global estimate: if \(q\ge1\) and
\[
\alpha(G[W])\ge |W|/q
\quad\text{for every }v\in V(G)\text{ and }W\subseteq N(v),
\tag{1}
\]
then
\[
|G|\le C_{T,k}\,q\,L(g(G))\,\alpha(G).
\tag{2}
\]

**Extracting one block.** Fix
\[
\beta=\frac{1}{4t^2},\qquad
\lambda=\frac{\beta}{64},\qquad
\varepsilon=\frac{\lambda}{8t},\qquad
d_0=\left\lceil\frac{8q}{\beta}\right\rceil.
\]
Let \(J\) be an induced subgraph with minimum degree at least an integer \(d\ge d_0\). We first find disjoint sets \(U,V\), each contained in an open neighbourhood and of size at most \(d\), with
\[
e(U,V)\ge\beta d^2.
\tag{3}
\]

For this, map \(T\) randomly into \(J\): start its root at a vertex with probability proportional to degree and send each child independently to a uniform neighbour of its parent’s image. The law is unchanged by rerooting, by reversibility of the simple random walk. Since \(J\) is \(T\)-free, some nonadjacent pair of tree vertices must have images equal or adjacent. By the union bound there is a *fixed* such pair for which this happens with probability at least \(1/\binom t2\).

Condition on the internal images along the path between this pair. The two endpoint images are independent uniform choices from the neighbourhoods of their respective internal neighbours; this follows by rooting the walk at the first internal vertex, and applies also to a path of length two. Equality thus has probability at most \(1/d\). Consequently some two neighbourhoods have ordered edge density at least
\[
1/\binom t2-1/d\ \ge\ 1/t^2.
\]
Choose a uniform \(d\)-subset of each neighbourhood independently. Then randomly assign each vertex to a left or right side, retaining elements of the first subset on the left and of the second on the right. Each ordered adjacent pair in the two subsets survives with probability \(1/4\). This proves (3), including when the original neighbourhoods overlap.

Put \(s=\lfloor\beta d/(4q)\rfloor\) and \(D=2s\). By (3), at least \(\beta d/2\) vertices in \(U\) have at least \(\beta d/2\) neighbours in \(V\). By (1), select a stable \(s\)-set \(X\) among them. Counting edges from \(X\) to \(V\), at least \(\beta d/4\) vertices of \(V\) have at least \(\beta s/4\) neighbours in \(X\). Select a stable \(s\)-set \(Y\) among these, again by (1). The induced bipartite graph on \(X\cup Y\) has at least
\[
\beta s^2/4=\beta D^2/16
\]
edges. Delete vertices of current degree less than \(2\lambda D\) until none remain to be deleted. This cannot delete the entire graph, since the total edge loss would be at most \(2\lambda D^2<\beta D^2/16\). We have found a block of size at most \(D\), minimum internal degree at least \(2\lambda D\), and maximum internal degree at most \(D/2\).

**Packing by degeneracy.** Use scales \(d=d_0,2d_0,4d_0,\ldots\). Whenever the current graph has degeneracy \(\gamma\ge d_0\), take the scale \(d\le\gamma<2d\). There is an induced subgraph of minimum degree at least \(d\), so extract one block as above, remove just that block, and repeat. The remainder has degeneracy less than \(d_0\).

Fix one nonempty scale, and let \(M\) be the union of its blocks, \(m=|M|\). All these blocks have the same parameter \(D\). At the time the first was removed, the remaining graph contained all of \(M\) and had degeneracy less than \(2d\). Hence
\[
2e(G[M])\le 4dm.
\tag{4}
\]

Select each block of this scale independently with probability
\[
p=\frac{\beta\varepsilon\lambda}{64q}.
\]
Mark a vertex in a selected block if it has more than \(\varepsilon D\) neighbours in the other selected blocks. Conditional on its own block being selected, its expected external degree is \(p\) times its external degree in \(G[M]\). Thus, by (4), the expected number \(Z\) of marked vertices satisfies
\[
\mathbb E Z\le\frac{4p^2dm}{\varepsilon D}
          \le\frac{16p^2qm}{\beta\varepsilon},
\]
where \(D=2\lfloor\beta d/(4q)\rfloor\ge\beta d/(4q)\).

Discard any selected block containing more than \(\lambda D\) marks, and in the others delete only marked vertices. The total loss from selected blocks is at most \(Z/\lambda\): a discarded block costs at most \(D\) vertices, and a retained block loses one vertex per mark. The expected surviving volume is therefore at least \(pm/2\).

Fix an outcome attaining this volume. Every surviving block still has minimum degree at least \(\lambda D\). Each surviving vertex has internal degree at most \(D/2\) and **total** external degree at most \(\varepsilon D\), so all hypotheses of the cited block-system lemma hold. It follows that
\[
\alpha(G)\ge a_{t,k,\lambda}\,pm/2
           \ge c_{T,k}\,m/q.
\tag{5}
\]

The remainder is \(d_0\)-colourable, so its size, too, is at most \(O_T(q)\alpha(G)\). There are at most \(L(g(G))\) parts when we count one part per nonempty scale and one for the remainder. Summing (5) and the remainder estimate proves (2).

**Finishing the induction.** For \(k=1\) the graph is edgeless. For \(k\ge2\), every induced subgraph of an open neighbourhood is \(T\)-free, has clique number at most \(k-1\), and has degeneracy at most \(g(G)\). The induction hypothesis therefore supplies (1) with
\[
q=C_{T,k-1}L(g(G))^{k-2}.
\]
Substitution in (2) proves the asserted independence bound. It applies to every induced subgraph with the same denominator \(Q=C_{T,k}L(g(G))^{k-1}\). Repeatedly removing a stable set of at least a \(1/Q\) fraction of the remaining vertices colours \(G\) in at most \(1+\lceil Q\ln n\rceil\) colours. \(\square\)

The remaining gap is explicit: the unrestricted argument pays for the number of degeneracy scales at each clique level, and then for covering the graph by stable sets. Neither cost is bounded in terms of \(T,k\) alone here. The shift-graph proof avoids both costs, but relies on an injective ordered-pair representation unavailable in general.