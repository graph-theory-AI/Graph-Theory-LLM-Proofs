```json
{
  "verdict": "proved",
  "confidence": "high",
  "one_line": "For some absolute c > 0, undirected planar MaxEDP admits a polynomial-time O(sqrt(n)/(log log n)^c)-approximation with congestion one.",
  "would_publish": true,
  "caveats": "This is a little-o(sqrt(n)) improvement, not an n^(1/2-epsilon) bound. The approximation theorem is for planar supply graphs; the structural lemma used in its proof also holds for nonplanar graphs.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Chandra Chekuri, Sanjeev Khanna, F. Bruce Shepherd, An O(√n) Approximation and Integrality Gap for Disjoint Paths and Unsplittable Flow, DOI 10.4086/toc.2006.v002a007",
    "Julia Chuzhoy, David H. K. Kim, Rachit Nimavat, Almost Polynomial Hardness of Node-Disjoint Paths in Grids, DOI 10.4086/toc.2021.v017a006, Theorem 1.2",
    "Julia Chuzhoy, David H. K. Kim, Shi Li, Improved Approximation for Node-Disjoint Paths in Planar Graphs, arXiv:1603.05520, Theorem 1.3",
    "Niklas Schlomberg, An improved integrality gap for disjoint cycles in planar graphs, arXiv:2404.17813, Theorem 27",
    "Chandra Chekuri, Guyslain Naves, Joseph Poremba, F. Bruce Shepherd, Uncrossed Multiflows and Applications to Disjoint Paths, arXiv:2511.00254, DOI 10.4230/LIPIcs.APPROX/RANDOM.2026.12",
    "Dario Cavallaro, Maximilian Gorsky, Stephan Kreutzer, Dimitrios M. Thilikos, Sebastian Wiederrecht, Optimal Bounds for the k-Disjoint Paths Problem, arXiv:2605.14902, Theorem 2.2"
  ],
  "new_relative_to": "The O(sqrt(n)) bound of Chekuri–Khanna–Shepherd on unrestricted planar supply graphs. The improvement does not require the demand edges to be planar, the supply graph to be nearly subcubic, or a modulator to be supplied."
}
```

## Phase 1 — Literature status as of November 30, 2026

The **hardness alternative was already answered affirmatively**. Chuzhoy, Kim and Nimavat, *Almost Polynomial Hardness of Node-Disjoint Paths in Grids*, Theorem 1.2, explicitly treats **edge**-disjoint paths on walls. For every fixed \(0<\varepsilon<1\), it rules out a polynomial-time \(2^{O((\log n)^{1-\varepsilon})}\)-approximation unless \(\mathrm{NP}\subseteq\mathrm{DTIME}(n^{\mathrm{polylog}\,n})\). Since walls are planar, the lower bound applies to both planar and general graphs. ([theoryofcomputing.org](https://theoryofcomputing.org/articles/v017a006/v017a006.pdf))

I found two relevant updates to the supplied review:

- For **fully planar** instances, Schlomberg's Theorem 27 gives a factor \((20+\sqrt{130})/9<3.5\). For the broader **pairwise-planar** class, Chekuri, Naves, Poremba and Shepherd give a constant-factor result in Corollary 4 of *Uncrossed Multiflows and Applications to Disjoint Paths*. Its preprint predates the review, but version 3 is dated May 26, 2026, and the proceedings paper appeared September 9, 2026. Their maximization formulation allows multiple units per commodity; they explicitly distinguish the one-unit-per-request formulation in §4.2. Neither result covers arbitrary demand locations in a planar supply graph. ([arxiv.org](https://arxiv.org/abs/2404.17813))
- Cavallaro, Gorsky, Kreutzer, Thilikos and Wiederrecht's May 14, 2026 preprint gives a \(2^{2^{p^{O(1)}}}|V|^{O(1)}\)-time algorithm for disjoint paths with **\(p\) prescribed pairs** in an arbitrary undirected graph. This is not directly a MaxEDP approximation: the difficulty is selecting which pairs to prescribe. It does, however, give a quantitative saving in the argument below. ([arxiv.org](https://arxiv.org/abs/2605.14902))

I searched recent arXiv and proceedings results for planar MaxEDP, MEDP, congestion-one routing, and papers referring to the Chuzhoy–Kim–Nimavat and fully planar results. I also searched for language-model-assisted results and checked the OpenAI mathematics manuscript index. I did not find an existing \(o(\sqrt n)\) upper bound for unrestricted planar MaxEDP. The \(O(\sqrt n)\) benchmark is the Chekuri–Khanna–Shepherd bound; the result below is my argument, not a claim made by the papers above. ([zesty2.cs.uchicago.edu](https://zesty2.cs.uchicago.edu/articles/v002a007/))

## Phase 2 — An improvement for unrestricted planar MaxEDP

**Theorem.** There is an absolute \(c>0\) and a polynomial-time algorithm for MaxEDP on an undirected \(n\)-vertex planar supply graph with approximation ratio
\[
O\!\left(\frac{\sqrt n}{(\log\log n)^c}\right).
\]
The output paths are edge-disjoint. Parallel supply edges and repeated terminal occurrences are allowed. Each listed request may be served once.

The key is to look at the **vertex-intersection graph of an unknown optimal edge-disjoint routing**. An independent set in it gives a node-disjoint routing. A clique looks like the opposite obstruction, but it too can be exploited: its paths give a clique minor in the line graph, with demand endpoints attached to the minor in a way that can be detected without knowing the routing.

### 1. Extracting routes from pairwise-intersecting routes

**Lemma.** There is an algorithm with running time
\[
2^{2^{p^{O(1)}}}S^{O(1)},
\]
where \(S\) is the input length, with the following guarantee on **any** undirected supply graph. If there exist \(12p\) edge-disjoint routes for distinct requests such that every two routes share a vertex, the algorithm outputs \(p\) edge-disjoint routes for distinct requests. The \(12p\) routes are **not** given.

**Proof.** Add a private leaf edge for each endpoint occurrence of each request, moving that endpoint to the new leaf. Let \(H\) be the line graph of the resulting multigraph. The two private edges of a request are now two distinct **root vertices** of \(H\). A linkage of request roots in \(H\) projects to an edge-disjoint routing: the edges represented by each line-graph path form a connected edge set containing both private edges, from which we extract a supply path. Different line-graph paths use disjoint edge sets.

Suppose the promised routing exists. Its extended paths give \(12p\) disjoint connected vertex sets \(C_1,\ldots,C_{12p}\) in \(H\), every two joined by an edge. They are the branch sets of a clique minor. They will be used **only in the proof**.

Put \(\theta=4p\). A vertex separation \((A,B)\) has \(A\cup B=V(H)\), no edge between \(A\setminus B\) and \(B\setminus A\), and order \(|A\cap B|\). For \(X\subseteq V(H)\), define
\[
r(X)=\min\Bigl(\{\theta\}\ \cup\
 \bigl\{|A\cap B|:\ X\subseteq A,\ (A,B)\text{ a separation},
                 \ A\cap C_i=\varnothing\text{ for some }i\bigr\}\Bigr).
\]
Call \(X\) **free** if \(r(X)=|X|\). This is the rank associated with the clique tangle; here is the short justification for the rank properties we need. ([cs.bme.hu](https://cs.bme.hu/~dmarx/papers/marx-wollan-sidma-immersion.pdf))

If \(A\) misses a branch set and the separation has order \(d\), at most \(d\) branch sets meet \(A\). Indeed, each branch meeting \(A\) must meet the separator: otherwise it lies entirely in \(A\setminus B\) and cannot be adjacent to the missed branch. Now take minimizing separations for \(X_1,X_2\) when both ranks are less than \(\theta\). Some branch misses the union of their two small sides, since \(12p>2(\theta-1)\). Thus the intersection and union corner separations are candidates for \(X_1\cap X_2\) and \(X_1\cup X_2\), respectively. Their orders sum to the sum of the two original orders. This proves submodularity of \(r\); if either rank equals \(\theta\), the inequality follows by monotonicity. Also \(r(X)\le |X|\), by using \((X,V(H))\) when \(|X|\le\theta\).

**How to test freeness without the minor.** Compute a \(\theta\)-lean tree decomposition of \(H\) by Korhonen's Theorem 1.2. We need just its same-bag property: for every bag \(W\) and separation \((A,B)\) of order \(d<\theta\),
\[
\min\{|W\cap A|,\ |W\cap B|\}\le d. \tag{1}
\]
Indeed, otherwise \(d+1\) bag vertices on either side would be separated by only \(d\) vertices, contrary to leanness with the two bags both equal to \(W\). The decomposition takes \(\theta^{O(\theta^2)}|H|^{O(1)}\) time. ([arxiv.org](https://arxiv.org/abs/2411.02658))

There is a bag \(W_*\) meeting every \(C_i\): the bags meeting a connected branch set form a subtree, these subtrees meet pairwise because the branch sets are adjacent, and subtrees of a tree have the Helly property. For every separation of order \(d<\theta\), the branches avoiding the separator are all on the same side. That side contains at least \(12p-d\) whole branches, hence more than \(d\) vertices of \(W_*\). By (1), the other side meets \(W_*\) in at most \(d\) vertices.

For **each** bag \(W\) of size at least \(2\theta\), fix any \(Z\subseteq W\) of size \(2\theta\). Use this test on a set \(X\) of size \(j\le\theta\):
\[
\text{For every \(j\)-subset \(Y\subseteq Z\), can \(X\) be linked onto \(Y\)
by \(j\) vertex-disjoint paths, with arbitrary pairing?} \tag{2}
\]
These are ordinary max-flow tests, allowing length-zero paths for shared vertices. At \(W_*\), (2) is **equivalent** to freeness:

- If \(r(X)<j\), take a witnessing separation with \(X\) on the small side. There are at least \(j\) vertices of \(Z\) outside that side. Choosing those as \(Y\) makes the linkage impossible.
- If a test fails, Menger's theorem gives a separation \((A,B)\) of order \(d<j\) with \(X\subseteq A\) and \(Y\subseteq B\). Since \(B\) contains \(j>d\) vertices of \(W_*\), it is the side containing the whole branches that avoid the separator. Thus \(A\) misses a branch and \(r(X)<j\).

**Why there are sufficiently many free whole pairs.** Choose \(2p\) of the promised paths. Assign each chosen path two distinct helper paths from the remaining ones, using no helper twice. On each chosen path, mark a meeting with each helper. From one terminal take the prefix to the earlier meeting; from the other take the suffix to the later meeting. These pieces are edge-disjoint even when the meetings are the same vertex: it is an internal vertex after the private leaf edges were added.

In \(H\), join each such piece to its helper's **entire branch set**. This gives \(4p\) pairwise disjoint connected sets, one containing each chosen root and each containing a whole helper branch. Let \(F\) be the set of these \(4p\) roots. If \(F\subseteq A\) and \(A\) misses a branch, every one of the \(4p\) connected sets must hit \(A\cap B\). Otherwise it would be wholly in \(A\setminus B\) with its helper branch, impossible because that branch either is the missed branch or is adjacent to it. Therefore
\[
r(F)=4p. \tag{3}
\]

**The algorithm.** At each candidate bag, scan the requests, adding a pair whenever the enlarged set of roots passes (2). Stop at \(p\) pairs, if reached. At \(W_*\) this greedy scan must reach \(p\). Otherwise its final root set \(I\) has size \(2q\) with \(q<p\). Each unselected pair had rank gain at most one when rejected, so by submodularity its gain over \(I\) is still at most one. Selected pairs have gain zero. Summing over the \(2p\) pairs defining \(F\) gives
\[
4p=r(F)\le r(I\cup F)\le 2q+2p<4p,
\]
a contradiction.

Whenever a bag produces \(p\) pairs, run a **prescribed-pairs** vertex-disjoint paths algorithm on \(H\); if it fails, continue to the next bag. At \(W_*\) it cannot fail. The selected \(2p\) roots are free, and the rooted clique-minor linkage theorem of Robertson and Seymour, *Graph Minors XIII*, (5.4), says precisely that they can be linked in the prescribed pairing when there are at least \(3p+1\) clique branches and no separation of order less than \(2p\) puts all roots on a side missing a branch. We have \(12p\) branches. ([research.nii.ac.jp](https://research.nii.ac.jp/~k_keniti/quaddp1.pdf))

There are at most \(2^{2\theta}\) flow tests per attempted addition per bag. The double-exponential parameter bound for the prescribed-pairs call follows from Cavallaro et al., Theorem 2.2, with \(2p\) roots and detail zero. A decision algorithm suffices: on a yes-instance, delete dispensable edges until an inclusion-minimal linkage remains. Since \(H\) has size polynomial in \(S\), this proves the stated runtime and the lemma. ([arxiv.org](https://arxiv.org/html/2605.14902v1))

### 2. Applying the lemma without knowing the optimum

Write \(Q=\mathrm{OPT}_{\rm EDP}\) and \(D=\mathrm{OPT}_{\rm NDP}\) on the original planar graph. For computing the latter we may suppress parallel edges and duplicate requests. Chuzhoy–Kim–Li, Theorem 1.3, gives a polynomial-time routing of at least
\[
\frac{D^{1/19}}{C(\log(2n))^b}
\]
pairs for absolute constants \(C,b\). It is their **optimum-dependent** theorem, not just their \(n^{9/19}\) approximation ratio, that is needed here. ([arxiv.org](https://arxiv.org/abs/1603.05520))

Take
\[
p=\left\lfloor(\log\log n)^a\right\rfloor
\]
for a sufficiently small absolute \(a>0\), treating bounded \(n\) separately. The lemma now takes polynomial time: if the inner exponent in its runtime is \(O(p^d)\), choose \(ad<1\).

Run both the planar NDP algorithm and the lemma's algorithm. I claim that for all sufficiently large \(n\),
\[
Q\ge n^{1/3}\quad\Longrightarrow\quad
\text{at least \(p\) pairs are returned by one of the algorithms}. \tag{4}
\]

To see this, form the vertex-intersection graph \(J\) of the paths of an optimal edge routing. Set
\[
u=\left\lceil\bigl(Cp(\log(2n))^b\bigr)^{19}\right\rceil.
\]
An independent set of size \(u\) in \(J\) implies \(D\ge u\), so the NDP algorithm returns at least \(p\) pairs. A clique of size \(12p\) gives exactly the promise of the lemma. The elementary Ramsey bound gives
\[
R(12p,u)\le \binom{12p+u-2}{12p-1}
            \le (12p+u)^{12p}=n^{o(1)},
\]
since \(p(\log p+\log\log n)=o(\log n)\). Thus \(Q\ge n^{1/3}\) suffices for one of the two cases. Neither algorithm needs to construct \(J\). This proves (4).

### 3. Converting the routing guarantee to an approximation ratio

We also use a polynomial-time congestion-one routing of size
\[
\Omega\!\left(\frac{Q^2}{n+Q}\right). \tag{5}
\]
For simple planar graphs the shortest-path greedy algorithm suffices: at least half the optimal paths have length at most \(2m/Q\), and each greedy choice, while one of those paths survives, eliminates at most \(2m/Q+1\) of them, including a possible loss from serving the same request differently. Here \(m=O(n)\).

For completeness, (5) also holds with arbitrarily many parallel edges. Merge each parallel class into an edge of capacity \(h\), and temporarily give it capacity \(\max(1,\lfloor h/2\rfloor)\). One third of an optimal routing is fractionally feasible with these capacities. The congestion-two LP rounding of Séguin-Charbonneau and Shepherd therefore returns \(M=\Omega(Q)\) routed requests. For \(h\ge2\) the resulting load is already at most \(h\); for \(h=1\) it is at most two. Make a conflict edge between the two routes on each overloaded unit edge. There are \(O(n)\) conflict edges because the underlying simple graph is planar. At least half the \(M\) routes have conflict degree \(O(n/M)\); greedy selection among them gives an independent set of size \(\Omega(M^2/(M+n))\). Its routes respect all the original capacities, proving (5). ([ieee-focs.org](https://ieee-focs.org/FOCS-2011-Papers/Maximum%20Edge-Disjoint%20Paths%20in%20Planar%20Graphs%20with%20Congestion%202.pdf))

Return the largest routing obtained, including a single routable request if \(Q>0\). For \(Q<n^{1/3}\) the ratio is at most \(n^{1/3}\). For \(n^{1/3}\le Q\le n\), (4) and (5) give
\[
\frac{Q}{\mathrm{ALG}}
 \le \min\!\left\{\frac{Q}{p},\,O\!\left(\frac nQ\right)\right\}
 =O\!\left(\sqrt{\frac np}\right).
\]
For \(Q>n\), (5) gives a constant ratio. Taking \(c=a/2\) proves the theorem. Zero-length requests, if permitted, can simply be served before running the algorithm.

The improvement is relative to the **integral** optimum: (4) uses an actual family of edge-disjoint paths, so it does not contradict the \(\Omega(\sqrt n)\) planar integrality gap of the standard flow LP. For **general graphs**, the extraction lemma and the wall hardness still apply, but the independent-set case of (4) uses the planar NDP theorem. I do not obtain a better worst-case approximation ratio for general graphs, or an \(O(n^{1/2-\varepsilon})\) ratio for planar graphs. ([arxiv.org](https://arxiv.org/abs/1603.05520))