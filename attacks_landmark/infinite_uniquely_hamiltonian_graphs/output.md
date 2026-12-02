```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "In the cubic end-degree-four case, uniqueness forces a spanning pair of disjoint double rays, forces the Hamilton circle to cross every sufficiently remote four-edge cut exactly twice, and admits a reduction to a single repeating finite block.",
  "would_publish": false,
  "caveats": "These are necessary conditions and a search reduction, not an example or a nonexistence proof; there is no bound here on the size of the repeating block.",
  "status_check": "open",
  "status_sources": [
    "Max F. Pitz, Hamilton cycles in infinite cubic graphs, DOI 10.37236/7033, arXiv:1705.07031",
    "Karl Heuer, Hamiltonicity in locally finite graphs: two extensions and a counterexample, DOI 10.37236/6773, arXiv:1701.06029",
    "Babak Miraftab and Dave Witte Morris, On vertex-transitive graphs with a unique hamiltonian cycle, DOI 10.1002/jgt.23166, arXiv:2303.11124",
    "Haiyang Liu, Xu Liu and Bo Ning, Every r-regular Hamiltonian graph with r ≥ 17 contains a second Hamilton cycle, arXiv:2611.06985"
  ],
  "new_relative_to": "Pitz's Theorem 6 rules out cubic examples of end-degree at most three and singles out end-degree four as the next case. The obstructions and periodic-block reduction below apply at end-degree four without a cutwidth assumption on the finite regions between cuts."
}
```

## Phase 1 — Status as of November 30, 2026

I found no post-review resolution or direct advance on Mohar’s **one-ended** question. I searched for “one-ended uniquely Hamiltonian,” “unique Hamiltonian double ray,” “end-degree 4” with Pitz and Mohar, the titles of the key papers in citation searches, and post-May 8 arXiv and language-model-related results. I also checked Pitz’s publication list and the `openai/math` research overview. The Hamiltonicity result I found there concerns **finite** cubic bipartite planar graphs, not uniqueness of a Hamilton circle in an infinite graph. ([sfu.ca](https://www.sfu.ca/~mohar/Problems/P0703_HamiltonicityInfinite.html))

Two details of the baseline matter for the attack. Pitz’s published Theorem 6 covers end-degree **at most three**, and he explicitly identifies four as the next case. His Example 17 is uniquely Hamiltonian and cubic with **two** ends of degree three. Heuer’s Theorem 1.11 answers the equal-vertex-and-end-degree question without the one-end restriction. Miraftab and Morris’s Corollary 1.7 rules out every one-ended vertex-transitive example. ([combinatorics.org](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v25i3p3/pdf/))

There is a relevant update on the finite side: Liu, Liu and Ning, arXiv:2611.06985, Theorem 1.3, give the bound \(r\ge17\). It has an immediate, limited transfer to the infinite problem. If a Hamiltonian one-ended \(r\)-regular graph has a two-edge cut with a nonempty finite shore, the Hamilton double ray must traverse that shore as a spanning path between its two ports. Joining two copies of the shore at corresponding ports gives a finite \(r\)-regular graph with exactly \(p^2\) Hamilton cycles, where \(p\) is the number of such paths. Thus for \(r\ge17\) the finite theorem rules out uniqueness in this two-edge-cut case. It does not handle larger cuts. ([arxiv.org](https://arxiv.org/abs/2611.06985))

## Phase 2 — The cubic case of end-degree four

In a one-ended locally finite graph, Hamilton circles correspond to spanning double rays. In a cubic graph the edge- and vertex-degrees of the end agree. Write \(\delta(S)\) for the edges with exactly one endpoint in \(S\). ([combinatorics.org](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v25i3p3/pdf/))

**Theorem.** Let \(G\) be one-ended and cubic, with end-degree four and a unique spanning double ray \(D\). Then:

1. For every \(e\in E(D)\), there is a spanning union of **exactly two** vertex-disjoint double rays that omits \(e\).
2. There is a finite \(K\subset V(G)\) such that whenever \(K\subseteq S\), \(S\) is finite, and \(|\delta(S)|=4\), one has
   \[
   |E(D)\cap\delta(S)|=2.
   \]
   In particular, **every** such \(S\) is a single interval in the vertex order of \(D\).

Thus either the absence of a spanning pair of double rays, or four crossings by \(D\) on arbitrarily remote four-edge cuts, suffices to rule out uniqueness. There is no bound on the complexity of the graph between the cuts.

### 1. Parity at a four-edge cut

Take a finite shore \(S\) with four boundary edges, called *ports*, labelled \(1,2,3,4\). We will use shores large enough that the ports have distinct endpoints on each side. Indeed, once \(S\) contains the starts of four vertex-disjoint rays, each ray must use exactly one cut edge.

Let \(\mathcal P\) be the three partitions of the ports into two pairs. Define:

- \(p_A\), for a two-element set \(A\) of ports, to be the number of spanning paths in \(S\) between the endpoints of those ports;
- \(q_m\), for \(m\in\mathcal P\), to be the number of spanning covers of \(S\) by two disjoint paths pairing the four ports according to \(m\).

For \(m=\{A,A^c\}\), the key identity is
\[
p_A\equiv p_{A^c}\equiv \sum_{j\in\mathcal P\setminus\{m\}}q_j\pmod 2. \tag{1}
\]
To prove it, close the shore by adding two edges, one joining the endpoints of \(A\), the other those of \(A^c\). The result is a finite cubic multigraph. A Hamilton cycle using the first new edge either uses it alone among the two new edges, contributing \(p_A\), or uses both, contributing \(\sum_{j\ne m}q_j\). The total is even by the Smith–Thomason parity theorem, valid also for this multigraph. Interchange the new edges to get the other equality. ([dpmms.cam.ac.uk](https://www.dpmms.cam.ac.uk/~agt2/HC.pdf))

Write \(b_m\) for the common parity in (1). Its significance is that it tests **both** ways a double ray can traverse the cut. Fix the exterior part of a prospective spanning double ray, including its chosen ports.

- With two ports \(A\) used, the exterior consists of two rays. It has \(p_A\) completions.
- With all four ports used, the exterior consists of two rays and one finite path. If that path joins the ports of \(A\), the number of completions is \(\sum_{j\ne\{A,A^c\}}q_j\): precisely the excluded pairing closes the finite path into a cycle.

In both cases the parity of the completion count is \(b_{\{A,A^c\}}\). Under uniqueness, the exterior of \(D\) has exactly one completion, so some \(b_m=1\). And since \(\sum_m b_m=0\pmod2\), **exactly two** of the three \(b_m\)'s are one.

We need two different uses of this observation. For \(m\in\mathcal P\), let \(K_m\) be the cap consisting of two adjacent new vertices, with the two ports in each part of \(m\) attached to the corresponding vertex.

**Odd finite closure.** Close \(S\) with \(K_m\). Its number of Hamilton cycles is
\[
\sum_{\substack{|A|=2\\ A\notin m}}p_A+\sum_{j\ne m}q_j
\equiv b_m\pmod2. \tag{2}
\]
The first sum counts cycles using the edge between the cap vertices; its terms cancel modulo two in complementary pairs. Consequently every such shore in our hypothetical example has a finite cubic closure with an odd number of Hamilton cycles.

**Two-vertex replacement.** In the opposite direction, keep the *infinite exterior* and replace \(S\) by \(K_{m_0}\), where \(m_0\) is the unique partition with \(b_{m_0}=0\). This preserves unique Hamiltonicity. In fact the new cap supplies exactly one completion of an exterior trace of class \(m\ne m_0\), and zero of class \(m_0\), for either kind of trace above. These are the old completion counts **exactly**, since under global uniqueness each was zero or one.

### 2. An odd closure gives a spanning pair of double rays

Take an increasing exhaustion by finite four-edge shores \(S_n\). Such shores exist by the end cut–ray lemma, applied to finite connected sets containing the starts of four disjoint rays. We may space the cuts apart and include any prescribed finite set in \(S_1\). ([combinatorics.org](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v25i3p3/pdf/))

Fix \(e\in E(D)\) in the interior of \(S_1\). By (2), close each \(S_n\) to a finite cubic graph with an odd number of Hamilton cycles. An even number of these cycles use \(e\), so choose one that omits \(e\). ([dpmms.cam.ac.uk](https://www.dpmms.cam.ac.uk/~agt2/HC.pdf))

Pass to a subsequence on which the indicators of all original edges converge coordinatewise. The limit is spanning and 2-regular: every fixed vertex and all its incident edges eventually lie in the interior. It contains no finite cycle, since all edges of such a cycle would eventually occur together in a Hamilton cycle of a strictly larger graph. Hence its components are double rays.

There are at most two components, since three would give six vertex-disjoint rays in the end. There cannot be just one: the limit omits \(e\), whereas \(D\) is the unique spanning double ray. This proves assertion 1. The distinction between **one** and **two** limit components is essential; compactness alone did not give a second Hamilton circle.

### 3. Splicing rules out four crossings arbitrarily far out

Fix one spanning two-double-ray factor \(F\) obtained above. Cut its two double rays into finite central pieces and four labelled tails. Beyond a finite set containing those pieces and the starts of the tails, every four-edge boundary is traversed exactly once by each tail. In particular, between two sufficiently spaced nested such cuts, \(F\) gives four disjoint paths **covering the entire intervening region**, with each label carried to itself.

Suppose assertion 2 fails. Take a nested cofinal sequence of four-edge shores on whose boundaries \(D\) uses all four edges. Inside each shore \(D\) is two finite paths, so it determines one of three pairings of the tail labels. Pass to an infinite subsequence with the same pairing.

Choose two shores \(S_i\subset S_j\) from this subsequence, far enough apart that \(S_j\) contains the finite subpath of \(D\) from the first to the last vertex of \(S_i\) in the order of \(D\). Now keep \(D\) inside \(S_i\) and outside \(S_j\), but use the four paths of \(F\) between the cuts. At the outer cut the modified prefix has exactly the original pairing: it simply transported the inner pairing along the four labels. Thus it glues to the unchanged exterior to give a spanning double ray.

It is a **different** double ray. In the original restriction to \(S_j\), the two paths of \(D\) in \(S_i\) have already been joined. In the modified restriction they still lie in different paths. This contradicts uniqueness and proves assertion 2.

### 4. A finite-block normal form for the remaining case

The preceding argument also narrows the construction problem:

**Normal form.** If a one-ended uniquely Hamiltonian cubic graph of end-degree four exists, then one exists consisting of a two-vertex cap followed by copies of **one finite connected block** \(B\), with four left and four right ports joined by label. The block admits both a spanning four-path linkage from left to right and a spanning two-path linkage from a fixed pair of left labels to the same pair of right labels. For each proposed \(B\) and cap, uniqueness is finitely testable.

Here is the reduction. Use the factor \(F\) to label the cuts of an exhaustion. The shores can be chosen connected with connected complement: take the finite side of a minimum cut around a prescribed connected set and fill finite exterior components. The next shore can include a finite connected subgraph of the exterior joining all outer endpoints of the preceding cut. This makes the intervening block connected, since each of its vertices can reach the preceding shore inside the next shore. Space cuts far enough that the two sets of ports of a block have disjoint endpoints. By assertion 2 and pigeonhole, pass to cuts at which \(D\) uses the same two labels. Between any two of them \(D\) supplies a spanning two-path linkage, and \(F\) a spanning four-path linkage.

To see why a *single* block suffices, use nine states for a finite prefix:

- six states recording the two ports of a single spanning path;
- three states recording the pairing of four ports by two spanning paths.

For a block between two cuts, enumerate its edge selections, including the chosen ports. Given an input state, keep a selection if it covers the block with degree two at each real vertex after including the ports and, on attaching the input paths, gives an output state with no closed component. Distinguish **pure four-through** transitions, in which the block selection consists of four left-to-right paths, from all other transitions. Record each transition multiplicity, separately for these two kinds, truncated to \(0,1,\ge2\). This table takes only finitely many values.

An infinite run gives a spanning cycle-free 2-factor. It gives a **connected** one if and only if it takes infinitely many transitions that are not pure four-through. Indeed, an eventually pure run extends the two paths of a finite prefix by four separate tails. Conversely, in a disconnected run there must be exactly two double rays, and once their central pieces are inside a prefix, their four tails exhaust every subsequent four-edge cut. All subsequent transitions are then pure.

Color each pair of cut indices by the table of its intervening block. Infinite Ramsey gives a subsequence on which all these tables agree. Keep the initial shore of that subsequence and repeat its first block indefinitely. The existence and uniqueness of an accepting run are unchanged: the possible state and transition-kind sequences are identical, and truncated multiplicity retains exactly the distinction between a unique realization and multiple ones. The repeated connected blocks give one end, of degree exactly four by the four-linkage and the four-edge interfaces. Finally apply the two-vertex replacement to the initial shore.

For an individual block the test is explicit. In its finite transition multigraph retain the states that can reach a directed cycle containing a non-pure transition. There is exactly one accepting run precisely when there is one live initial cap realization and no reachable branching among live transitions, counting multiplicity. This tests a proposed infinite example without mistaking a spanning pair of double rays for a Hamilton circle.

**Remaining gap.** I do not know whether a finite cubic block passes this test. The reduction gives neither a bound on the order of \(B\) nor a parity identity excluding every such block. It therefore leaves even the unrestricted end-degree-four case open, while ruling out two classes of candidates and reducing any positive witness in that case to finite data.