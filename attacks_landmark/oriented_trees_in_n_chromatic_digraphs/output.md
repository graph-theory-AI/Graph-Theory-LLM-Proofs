```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I obtain f(k) ≤ 12e ln(k!) + O(k) in general, O(k√log k) for arborescences, and the conjectured 2k−2 bound when the host's undirected girth exceeds the target tree's diameter.",
  "would_publish": true,
  "caveats": "The unrestricted bound still loses a logarithmic factor. The girth result uses a locally injective homomorphism, which need not be globally injective in a host with short cycles.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Liangdong Fan, Junying Lu, Yaojun Chen, A near-linear upper bound for Burr's conjecture, arXiv:2609.18175",
    "Stéphane Bessy, Daniel Gonçalves, Amadeus Reinald, Oriented trees in O(k√k)-chromatic digraphs, a subquadratic bound for Burr's conjecture, arXiv:2402.19351v2, DOI:10.1016/j.jctb.2026.09.007",
    "Giovanne Santos, Maya Stein, Ella Williams, Are trees really just butterflies in disguise?, arXiv:2609.09142",
    "Oliver Riordan, Alex Scott, A short proof of the Erdős–Sós Conjecture, arXiv:2609.15893v3",
    "Dhruv Mubayi, Jacques Verstraëte, Erdős-Sós for digraphs, arXiv:2609.10987"
  ],
  "new_relative_to": "Fan–Lu–Chen's Theorem 1.2 gives 31 log₂(k!), with 36 ln(k!) + O(k) obtainable before their final rounding. I improve the latter coefficient to 12e, and improve the order of the bound for arborescences by combining a multiple-neighbour absorbing set with Bessy–Gonçalves–Reinald's directed-path gluing lemma. The 2k−2 result for hosts of girth greater than the target diameter is independent of these estimates."
}
```

## Phase 1 — Status as of November 30, 2026

**I found advances since the May 8 review, but no resolution of Burr’s conjecture in general.**

The strongest unrestricted result I found is Fan, Lu and Chen, *A near-linear upper bound for Burr’s conjecture*, submitted September 16, 2026. Their Theorem 1.2 gives
\[
f(k)\le \lfloor 31\log_2(k!)\rfloor.
\]
The key is to reserve a low-chromatic set for attaching a leaf, rather than deleting all vertices of low outdegree. Also, the November 23 revision of Bessy–Gonçalves–Reinald states its general bound as \(\frac83 k^{3/2}+7k\), not with the leading coefficient in the supplied review. ([arxiv.org](https://arxiv.org/abs/2609.18175v1))

**The antidirected case is now solved.** Santos, Stein and Williams, Theorem 6.1 and Corollary 6.2, prove the density theorem and explicitly deduce Burr’s bound for all antidirected trees. Riordan and Scott independently prove the density theorem in §2. Both works explain how they adapt the GPT-6 Astra Erdős–Sós argument. There is also an AI-produced result for **arbitrary tree orientations in Eulerian hosts**: Mubayi and Verstraëte, Theorem 2.2, prove that average outdegree greater than \(k-2\) suffices there; Riordan and Scott give another proof in v3, Theorem 5. This does not settle Burr: a chromatic-critical subgraph has the requisite density, but need not be Eulerian. ([arxiv.org](https://arxiv.org/pdf/2609.09142))

I searched the conjecture and tree-embedding terms, the titles and identifiers of the two general-bound papers for follow-ups, and the OpenAI math research catalog. I found no general resolution there. The large-\(k\) theorem of Kühn, Mycroft and Osthus is explicitly for **tournaments**. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

## Phase 2 — Partial results

Write \(u(T)\) for the least chromatic number forcing \(T\). It suffices to work with finite oriented hosts: deleting one arc of each digon preserves the underlying graph. Throughout, \(k\ge2\).

### 1. Attaching a batch of leaves at additive cost \(O(s+\log k)\)

The useful improvement over attaching leaves one at a time is that the logarithmic cost need only be paid **once per batch**, even when the leaves have different parents.

**Multiple-neighbour absorption lemma.** Let \(H\) have maximum outdegree at most \(d\), and let \(s\ge1\). There is a set \(S\subseteq V(H)\) such that every vertex outside \(S\) has at least \(s\) outneighbours in \(S\), and
\[
\chi(H[S])\le C\bigl(s+\ln(d+2)\bigr)
\tag{1}
\]
for an absolute constant \(C\). For \(s=1\), one can take the bound
\[
12e\ln(d+1)+O(1).
\tag{2}
\]

**Proof.** First suppose the maximum indegree is also bounded, by \(h\). Put
\[
M=(d+1)(h+1),\qquad a=1+8\bigl(s+\ln(2eM)\bigr).
\]
Write \([z]_0^1=\min(1,\max(0,z))\). By Brouwer’s theorem there is a fixed point in the unit cube of the map
\[
x_v\longmapsto \left[a-\sum_{u\in N^+(v)}x_u\right]_0^1.
\]
Thus, writing \(\mu_v=\sum_{u\in N^+(v)}x_u\),
\[
x_v<1\ \Longrightarrow\ \mu_v\ge a-1,\qquad
x_v>0\ \Longrightarrow\ \mu_v\le a.
\tag{3}
\]
This is a multiple-neighbour version of the fixed-point step of Fan–Lu–Chen. ([arxiv.org](https://arxiv.org/pdf/2609.18175))

Select vertices independently with probabilities \(x_v\), and let \(X_v\) count selected outneighbours of \(v\). Declare a bad event at \(v\) if either
\[
x_v<1\text{ and }X_v<s,\qquad\text{or}\qquad
x_v>0\text{ and }X_v>2a.
\]
In the first case the lower-tail probability is at most \(e^{-(a-1)/8}\), since \(s\le\mu_v/2\). In the second case, \(\mathbb E[2^{X_v}]\le e^{\mu_v}\), so the upper-tail probability is at most \(e^{-(2\ln2-1)a}\). The bad event therefore has probability at most \(1/(eM)\). It depends only on the variables at the outneighbours of \(v\), and shares a variable with at most \(dh\) other events. Since \(dh+1\le M\), the symmetric local lemma gives a selection with no bad events. Every unselected vertex then has at least \(s\) selected outneighbours, while the selected subgraph has maximum outdegree at most \(2a\).

For unbounded indegree, use Fan–Lu–Chen’s Lemma 3.5: for \(d\ge1\) there are integer-indexed layers of internal maximum indegree at most \(h=(d+1)^2-1\), and between distinct layers of the same parity all arcs go from lower to higher index. ([arxiv.org](https://arxiv.org/pdf/2609.18175))

Process each parity separately, from highest layer to lowest. In the current layer discard from consideration those vertices already having \(s\) outneighbours selected in higher layers. Apply the bounded-degree construction to the graph induced by the remaining vertices of this layer. Every vertex not selected is now accounted for. Each selected vertex has at most \(2a\) selected outneighbours in its layer, at most \(s-1\) in higher layers of its parity, and none in lower layers of its parity. An oriented graph of maximum outdegree \(m\) is \(2m\)-degenerate, by counting edges in every induced subgraph. Using two palettes, one per parity, proves (1). The case \(d=0\) is immediate.

For the sharper estimate (2), set \(s=1\) and instead take \(a=1+\ln(2eM)\). The two tail bounds needed are now
\[
\Pr(X_v=0)\le e^{-(a-1)}\quad(x_v<1),\qquad
\Pr(X_v\ge ea)\le e^{-a}\quad(x_v>0).
\]
The latter follows from \(\mathbb E[e^{X_v}]\le\exp((e-1)\mu_v)\). The same local lemma applies. There are now **zero** selected outneighbours in higher layers for a vertex selected in the current layer. The two palettes therefore cost at most \(4ea+2\) colors in total. Substituting \(M=(d+1)^3\) gives (2). \(\square\)

**Batch extension.** Suppose \(T'\) is obtained from \(T\) by deleting \(s\) leaves, all directed from their parent towards the leaf, with \(T'\ne\varnothing\). Then
\[
u(T)\le u(T')+O\bigl(s+\ln(k+1)\bigr).
\tag{4}
\]
Indeed, apply (1) inside the set of host vertices of outdegree at most \(k-2\), then embed \(T'\) outside the resulting \(S\). Attach the leaves in any order. A low-outdegree parent has \(s\) choices in \(S\), of which at most \(s-1\) have been used. Any other parent has at least \(k-1\) outneighbours, of which at most \(k-2\) have been used. The reverse-orientation version follows by reversing all arcs.

There are three consequences:

* **Unrestricted coefficient.** Using (2) for a single leaf at each step gives
  \[
  \boxed{f(k)\le 12e\ln(k!)+O(k).}
  \]
  This is a constant optimization, not a change of asymptotic order: the corresponding coefficient before the final rounding in Fan–Lu–Chen’s proof is \(36\), versus \(12e<36\) here. ([arxiv.org](https://arxiv.org/pdf/2609.18175))
* **Radius bound.** Every oriented tree of order \(k\) and underlying radius \(r\) satisfies
  \[
  \boxed{u(T)=O\bigl(k+r\ln(k+1)\bigr).}
  \]
  Root at a center and build by levels. Each level takes at most two batches, one per direction, and the batch sizes sum to \(k-1\). In particular, radius \(O(k/\log k)\) suffices for a linear bound, with no restriction on orientations.
* **Arborescences.** Every in- or out-arborescence of order \(k\) satisfies
  \[
  \boxed{u(T)=O\bigl(k\sqrt{\ln(k+1)}\bigr).}
  \]
  Here is the argument for an out-arborescence. Set \(p_0=\lceil\sqrt{\ln(k+1)}\rceil\). While the remaining rooted tree has more than \(p_0\) nonroot leaves, strip all those leaves in one batch. There are at most \(k/p_0\) such rounds. By (4), the total cost to reattach them is
  \[
  O\!\left(k+\frac{k}{p_0}\ln(k+1)\right).
  \]
  The remaining tree can be built from its root by attaching at most \(p_0\) directed paths: visit its leaves in any order and add the as-yet missing suffix of each root-to-leaf path. Bessy–Gonçalves–Reinald’s Lemma 11 says that appending a directed path of length \(\ell\) to a \(c'\)-universal tree of order \(k'\) gives universality at \(c'+k'+2\ell-2\). Thus each attachment costs at most \(2k\), for a total of \(O(kp_0)\). Combining the estimates proves the claim. This improves on applying the general \(O(k\log k)\) bound to arborescences, not merely on the older \(O(k^{3/2})\) arborescence bound. ([arxiv.org](https://arxiv.org/html/2402.19351v2))

### 2. Burr’s threshold for hosts of girth greater than the target diameter

There is also an exact-threshold result independent of the asymptotic estimates above.

**Theorem.** If \(\chi(D)\ge 2k-2\), then every oriented \(k\)-vertex tree \(T\) has a **locally injective** homomorphism to \(D\): distinct neighbours of any one vertex of \(T\) have distinct images. Consequently, if the underlying graph of \(D\) has girth greater than \(\operatorname{diam}(T)\), then \(D\) contains \(T\) as a subdigraph.

The host hypothesis in the consequence is purely chromatic apart from girth; in particular there is no minimum-semidegree assumption, unlike the large-girth embedding theorem of Lu and Chen. ([arxiv.org](https://arxiv.org/abs/2509.17756))

**Proof.** We need an exact form of a reserve when the maximum outdegree equals the demand:

> If \(\Delta^+(H)\le s\), \(s\ge1\), there is \(S\) with \(\chi(H[S])\le 2s\) such that every vertex outside \(S\) has \(s\) outneighbours in \(S\).

To see this, iteratively peel vertices of underlying degree less than \(2s\). In the remaining core the minimum degree is at least \(2s\), but the average degree is at most \(2s\) by the outdegree bound. Thus the core is \(2s\)-regular and every core vertex has exactly \(s\) outneighbours in the core. Omit one representative from each connected component of the core and take \(S\) to be **all** other vertices of \(H\). Every representative has its \(s\) outneighbours in \(S\). Deleting one vertex from a connected \(2s\)-regular graph leaves a \((2s-1)\)-degenerate graph: a surviving subgraph of minimum degree \(2s\) would have been closed under all neighbours in the original component. Restoring the peeled vertices in reverse order preserves \(2s\)-colorability. This also covers an empty core.

Now induct on \(k\), the single edge being immediate. Root \(T\) at a leaf. Take a deepest vertex \(p\) having children; for \(k>2\) it is not the root and all its children are leaves. Pick a nonempty group of **all** its children in one direction, of size \(s\), and delete them to form \(T'\). By reversal assume the deleted arcs leave \(p\). Among the remaining neighbours of \(p\), **at most one** is an outneighbour: only the parent of \(p\) could be one.

In \(D\), let \(L=\{v:d^+(v)\le s\}\) and apply the exact reserve to \(D[L]\). Then
\[
\chi(D-S)\ge 2k-2-2s=2|T'|-2.
\]
Inductively map \(T'\) locally injectively into \(D-S\), and let \(x\) be the image of \(p\). If \(x\in L\), map the deleted children to its \(s\) distinct outneighbours in \(S\). If \(x\notin L\), it has at least \(s+1\) outneighbours. At most one is forbidden by local injectivity at \(p\): images of the retained in-neighbours of \(p\) cannot be outneighbours of \(x\) in an oriented host. Again the \(s\) children can be mapped. No other old vertex of \(T'\) acquires a new neighbour, so local injectivity holds everywhere.

Finally, if the map is not injective, choose a colliding pair at minimum tree distance. That distance is at least three, by looplessness and local injectivity. The path between the pair maps to a simple underlying cycle, since any other repetition on it would give a closer colliding pair. Its length is at most \(\operatorname{diam}(T)\), a contradiction under the girth hypothesis. \(\square\)

In fact, the proof identifies a more specific obstruction: **any counterexample at \(2k-2\) must contain an oriented cycle obtained by identifying the endpoints of a path in the missing tree \(T\)**. The regular-tournament out-star example shows that \(2k-2\) cannot be lowered for the locally injective theorem on unrestricted hosts. What remains unresolved is how to prevent those longer-distance collisions when the host does contain the corresponding short cycles. ([arxiv.org](https://arxiv.org/abs/2609.18175))