```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For every fixed ε>0, the displayed digraph conjecture holds for all sufficiently large n with n≤(4−ε)k; the proof also gives the sharp minimum-semidegree threshold uniformly in k.",
  "would_publish": true,
  "caveats": "The result does not settle the conjecture at arbitrary order, in particular for fixed k and sparse digraphs. The bipartite-subgraph title and review concern a different problem.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Jørgen Bang-Jensen and Shuo Wei, Degree conditions for k-strong orientations of digraphs, arXiv:2609.36551",
    "Hanzhi Bai, Jørgen Bang-Jensen and Jin Yan, Sharp connectivity thresholds for mixed rigidity packings and improved bounds for highly connected orientations of graphs, arXiv:2609.24463",
    "G. Gutin, Y. Hao and Y. Zhou, An O(k log(n/k)) Bound on Spanning Bipartite Connectivity, arXiv:2609.23262",
    "Micha Christoph, Zach Hunter and Benny Sudakov, Thinning and sprinkling: from robust sampling to almost Hamiltonicity, arXiv:2609.30165"
  ],
  "new_relative_to": "Bang-Jensen and Wei, arXiv:2609.36551, Theorem 1.2 and Proposition 3.2: their sharp semidegree theorem covers fixed k and, uniformly, k≤αn for α<0.094882…. The proof below gives the sharp threshold for every feasible k simultaneously, and a separate connectivity-based result for orders up to (4−ε)k."
}
```

## Phase 1 — Status as of November 30, 2026

**The displayed statement is the Jackson–Thomassen orientation conjecture.** It is the digraph problem printed under “Connectivity” in Bondy–Murty, Appendix A, p. 585. It is not the spanning bipartite subgraph problem in the supplied title and review. I found recent advances but no general resolution of the displayed statement. Indeed, the recent orientation literature still records as open whether *any* constant connectivity suffices to force a spanning 2-strong oriented subdigraph in general digraphs. ([facom.ufu.br](https://www.facom.ufu.br/~nunes/teoria%20dos%20grafos/graph-theory.pdf))

The most relevant advance is Bang-Jensen and Wei’s September 29, 2026 preprint. For fixed \(k\) and sufficiently large \(n\), their Theorem 1.2 gives the sharp sufficient condition \(\delta^0(D)\ge\lfloor(n+k-1)/2\rfloor\); Theorem 1.5 gives a sharp degree-sum condition on missing arcs. Proposition 3.2 makes the first result uniform for \(k\le\alpha n\), for each fixed \(\alpha<0.094882\ldots\). The paper explicitly credits ChatGPT with contributions to the quantitative extension and the balanced-orientation argument. I also checked the OpenAI math overview and searched by conjecture name, paper title, and arXiv identifier for later results. ([arxiv.org](https://arxiv.org/abs/2609.36551))

Two distinctions matter for interpreting the search:

- For **symmetric digraphs**, Bai, Bang-Jensen and Yan improved the sufficient connectivity for a \(k\)-strong orientation to \((8+o(1))k^2\), not \(2k\); see their Theorems 1.8–1.9. ([arxiv.org](https://arxiv.org/html/2609.24463v1))
- For the **bipartite problem in the title**, Gutin, Hao and Zhou improved the general bound to \(O(k\log(n/k))\), Theorem 1.1. Christoph, Hunter and Sudakov then showed that an \(r\)-connected graph with \(r=\omega(\log n)\) has a spanning bipartite subgraph of connectivity \(\Omega(r)\), Theorem 1.6. Neither is an orientation theorem. ([arxiv.org](https://arxiv.org/abs/2609.23262))

## Phase 2 — Two dense-regime results

Write \(\delta^0(D)=\min_v\min\{d^+(v),d^-(v)\}\), counting distinct neighbors. An *orientation of \(D\)* below keeps every single arc and one arc of each digon.

**Theorem.**

1. For every fixed \(\eta>0\) and all sufficiently large \(n\), every \(2k\)-strong \(n\)-vertex digraph with
   \[
   \delta^0(D)\ge (1/2+\eta)n
   \]
   has a \(k\)-strong orientation. In particular, for every fixed \(0<\varepsilon<2\), the Jackson–Thomassen conjecture holds for all sufficiently large \(n\) with
   \[
   2k+1\le n\le (4-\varepsilon)k.
   \]
2. There is an absolute \(n_0\) such that, for every \(n\ge n_0\) and every \(1\le k\le(n-1)/2\), the sharp minimum-semidegree threshold forcing a \(k\)-strong orientation is
   \[
   \boxed{\displaystyle
   \max\left\{2k,\left\lfloor\frac{n+k-1}{2}\right\rfloor\right\}.}
   \]

The key to the first assertion is that one need not count all possible separating sets. Instead, polynomially many pairs of vertex sets suffice, and **one matching of prescribed arcs per pair** protects against every separator represented by that pair.

### 1. A random partial orientation that can still be balanced

Let \(F\) be the undirected graph of digons of \(D\). For now assume \(\delta(F)\ge cn\) for a fixed \(c>0\), and \(\delta^0(D)\ge 2k\). All probability estimates below are uniform under these assumptions.

Partition \(V(F)\) by repeatedly splitting any part whose induced graph has a nontrivial edge cut of size less than \(\sqrt n\). This deletes only \(O_c(\sqrt n)\) edges between parts. Indeed, if there were \(b=\lceil 2/c\rceil\) splits, at that point every vertex would still have internal degree at least \(cn-b\sqrt n\ge cn/2\). There would be \(b+1\) parts, each with more than \(cn/2\) vertices, which is impossible. Call the deleted edges *exceptional*. They are excluded only from sampling, not from the final orientation.

Independently for every nonexceptional edge of \(F\), prescribe a uniformly random direction with probability
\[
p=1-n^{-1/8};
\]
otherwise leave it free. All single arcs of \(D\) are retained.

**Claim 1.** With probability \(1-o(1)\), the prescriptions extend to an orientation of \(F\) in which indegree and outdegree differ by at most one at every vertex.

For an ordered cut of size \(m\) inside one part, the number of prescribed edges pointing out has distribution \(\operatorname{Bin}(m,p/2)\). The probability that this exceeds \(m/2\) is at most \(\exp(-m/(2n^{1/4}))\), by Hoeffding’s inequality. The part has minimum cut at least \(\sqrt n\). Thus, by Karger’s undirected cut-counting theorem, the number of ordered cuts with \(j\sqrt n\le m<(j+1)\sqrt n\) is at most \(2n^{2(j+1)}\). Summing the failure probabilities over \(j\ge1\) gives \(o(1)\). There are only \(O_c(1)\) parts. ([people.csail.mit.edu](https://people.csail.mit.edu/karger/Papers/skeleton-journal.pdf))

Consequently, simultaneously for every \(X\subseteq V(F)\), the number of prescribed edges leaving \(X\) is at most \(|\partial_F X|/2\): sum the inequalities inside parts and recall that no exceptional edge is prescribed.

Here is the completion argument, including parity. Add a dummy vertex adjacent to every odd-degree vertex of \(F\), obtaining an even graph \(F^*\). The cut inequality continues to hold. Let \(R\) denote the prescribed arcs and set
\[
b(v)=d_{F^*}(v)/2-d_R^+(v).
\]
We must assign each free edge a tail at one of its endpoints, with exactly \(b(v)\) tails assigned to \(v\). For every \(X\subseteq V(F^*)\),
\[
\sum_{v\in X}b(v)-|E_{\rm free}(X)|
=\tfrac12|\partial_{F^*}X|-|R(X,\overline X)|\ge0,
\]
where \(E_{\rm free}(X)\) denotes the free edges internal to \(X\). There is equality for the whole vertex set. These are precisely the Hall inequalities for matching free edges to tail slots at their endpoints. The resulting orientation of \(F^*\) is balanced; removing the dummy proves Claim 1.

In such a completion \(T\) of \(D\), each vertex retains all its single arcs and at least \(\lfloor d_F(v)/2\rfloor\) digon edges in each direction. In particular,
\[
\delta^0(T)\ge \lfloor\delta^0(D)/2\rfloor\ge k. \tag{1}
\]

**Claim 2.** With probability \(1-o(1)\), every completion \(T\) satisfies, for every \(u\ne v\) and each \(\sigma\in\{+,-\}\),
\[
|N_T^\sigma(u)\mathbin{\triangle}N_T^\sigma(v)|\ge cn/32. \tag{2}
\]

Fix \(u,v,\sigma\). There are at least \(cn/2\) choices of \(w\notin\{u,v\}\) such that \(uw\) is a nonexceptional digon edge and \(vw\) is not exceptional. If \(vw\) is a digon, the probability that both incidences are prescribed and give different neighborhood memberships is \(p^2/2\). If it is not a digon, membership at \(v\) is already determined and the probability of forcing a difference is \(p/2\). These events are independent over \(w\) and each has probability at least \(1/8\) for large \(n\). A Chernoff bound followed by a union bound over pairs and signs proves (2).

### 2. Polynomially many pairs suffice to locate bad cuts

A bad cut in a completion is an ordered partition \((A,S,B)\) with \(A,B\ne\varnothing\), \(s=|S|<k\), and no arc from \(A\) to \(B\). Write \(a=|A|,\ b=|B|\), and \(q=e_D(A,B)\).

In a balanced completion satisfying (2), a bad cut must have
\[
a,b\ge\gamma n,\qquad \gamma=c/64. \tag{3}
\]
A singleton side is impossible by (1). For distinct \(u,v\in A\), equations (1)–(2) give
\[
|N_T^+(u)\cup N_T^+(v)|\ge k+\gamma n.
\]
This union lies in \(A\cup S\). The same argument with inneighbors applies to \(B\).

Also, with probability \(1-o(1)\), no bad cut has \(q\ge4n\). If there is a single forward arc the cut is already safe. Otherwise, all \(q\) forward arcs belong to digons, of which at most \(O_c(\sqrt n)\) are exceptional. The probability that none is prescribed forward is at most
\[
(1-p/2)^{q-O_c(\sqrt n)}.
\]
For \(q\ge4n\), this beats the union bound over \(3^n\) ordered partitions.

It remains to consider the **deterministic** family of triples satisfying (3) and \(q<4n\). Put \(M=\lceil4/\gamma\rceil\). Some \(x\in A\) sends at most \(M\) arcs into \(B\), and some \(y\in B\) receives at most \(M\) arcs from \(A\). Write \(\overline N^\sigma(v)\) for the vertices other than \(v\) missing from \(N_D^\sigma(v)\). Then
\[
 A\subseteq P=\overline N^-(y)\cup E_A,\qquad
 B\subseteq Q=\overline N^+(x)\cup E_B,\qquad
 |E_A|,|E_B|\le M. \tag{4}
\]
There are only \(n^{O_c(1)}\) possible pairs \((P,Q)\), all enumerable from \(D\) before sampling. If each missing neighborhood has size at most \(L\), then
\[
|P|,|Q|\le L+M. \tag{5}
\]

### 3. Proof of the connectivity-based assertion

Let \(D\) be \(2k\)-strong and put \(\delta=\delta^0(D)\ge(1/2+\eta)n\). We have \(\delta\ge2k\), and
\[
\delta(F)\ge 2\delta-(n-1)\ge 2\eta n.
\]
Thus the preceding construction applies. Use \(L=n-1-\delta\) in (5).

Fix a candidate pair \((P,Q)\), and write
\[
U=P\setminus Q,\quad W=Q\setminus P,\quad Z=P\cap Q,\quad
J=V(D)\setminus(P\cup Q).
\]
Put \(t=|J|\), \(z=|Z|\). A compatible triple has \(J\subseteq S\), so we need only consider \(t<k\).

**Matching certificate.** There is a matching of forward arcs \(U\to W\) in \(D\) of size at least
\[
2(k-t)+(2\delta-n)-3M. \tag{6}
\]

Indeed, the maximum size \(m\) of such a matching satisfies
\[
m\ge\min\{|U|,|W|,2k-t-z\}.
\]
Otherwise, by König’s theorem a vertex cover of the forward arcs of size \(m\), together with \(J\cup Z\), would delete fewer than \(2k\) vertices, leave both \(U\) and \(W\) nonempty, and leave no arc from the former to the latter. This contradicts \(2k\)-strongness. Now (5) gives
\[
|U|,|W|\ge\delta+1-t-M,\qquad
z\le n-2\delta+t+2M-2.
\]
Since \(\delta\ge2k\), the displayed minimum is at least \(2k-t-z-M\), proving (6).

Choose such a matching for each candidate pair before sampling. Apart from \(O_c(\sqrt n)\) exceptional edges, each of its arcs is retained by the partial prescription independently with probability at least \(p/2\) (probability one for single arcs). By (6) and \(2\delta-n\ge2\eta n\), the expected number already retained is at least
\[
k-t+\eta n-o(n).
\]
The matching has at most \(n\) edges, so the probability of retaining fewer than \(k-t\) is \(\exp(-\Omega_\eta(n))\). The polynomial union bound from (4) applies.

Intersect this event with Claims 1–2 and the large-cut event, and take a balanced completion. If a compatible bad triple existed, its \(S\setminus J\) could meet at most \(k-t-1\) of the \(k-t\) disjoint retained arcs. A surviving arc goes from \(U\setminus S\subseteq A\) to \(W\setminus S\subseteq B\), a contradiction. This proves assertion 1. Its order bound follows because \(n\le(4-\varepsilon)k\) implies
\[
\delta^0(D)\ge2k\ge \frac{2}{4-\varepsilon}n>\frac n2
\]
with a fixed linear margin.

### 4. Proof and sharpness of the uniform semidegree assertion

For \(k\le n/20\), Bang-Jensen–Wei Proposition 3.2 already gives the assertion uniformly. Suppose \(k>n/20\) and the stated semidegree hypothesis holds. Then \(\delta(F)\ge k-1\ge n/25\) for large \(n\), so use the construction with \(c=1/25\). This time take
\[
L=\left\lfloor\frac{n-k}{2}\right\rfloor
=n-1-\left\lfloor\frac{n+k-1}{2}\right\rfloor .
\]
([arxiv.org](https://arxiv.org/html/2609.36551v1))

For a candidate bad triple, \(a+b\ge n-k+1\ge2L+1\). Hence its containing pair from (4) satisfies
\[
|P\setminus A|+|Q\setminus B|
\le 2(L+M)-(2L+1)<2M.
\]
Thus there are polynomially many **triples**, not just polynomially many containing pairs. Moreover, one of \(a,b\) is at least \(L+1\). If \(b\ge L+1\), every vertex in \(A\) sends an arc to \(B\); if \(a\ge L+1\), every vertex in \(B\) receives an arc from \(A\). In either case \(q\ge\min(a,b)\ge\gamma n\). Each such triple therefore has probability at most
\[
(1-p/2)^{\gamma n-O(\sqrt n)}=\exp(-\Omega(n))
\]
of lacking a prescribed forward arc. Another polynomial union bound proves assertion 2.

Both terms in the threshold are necessary. For the floor term, take two complete symmetric digraphs overlapping in \(k-1\) vertices, with their private parts as equal as possible and no arcs between them. The semidegree is \(\lfloor(n+k-1)/2\rfloor-1\), but the digraph itself is not \(k\)-strong. For the \(2k\) term, add a vertex with exactly \(2k-1\) bidirectional neighbors to a complete symmetric digraph on \(n-1\) vertices. In any orientation that vertex has indegree or outdegree below \(k\). These are the obstructions in Bang-Jensen–Wei Propositions 1.3 and 1.6; the new point is the matching upper bound uniformly across the two regimes. ([arxiv.org](https://arxiv.org/html/2609.36551v1))

**What remains.** The surplus \(2\delta-n\) in (6) has a concrete role. At \(n=4k\), take two bidirected cliques of order \(2k\) joined by a bidirected perfect matching. The digraph is \(2k\)-strong, but a \(k\)-strong orientation must send **exactly \(k\)** matching edges each way: fewer in either direction can all be hit by fewer than \(k\) vertices. Thus concentration around half, which suffices with linear surplus, does not enforce the necessary equality at this cut. This is a limitation of the argument, not a disproof of the conjecture.