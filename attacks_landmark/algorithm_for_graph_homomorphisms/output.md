```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I find no resolution for unrestricted graphs, but derive a deterministic plain-exponential algorithm for arbitrary targets with log |V(H)| = O((log |V(G)|)^(1/4)), and a subexponential algorithm below that threshold.",
  "would_publish": false,
  "caveats": "The quantitative bound uses a tensor-contraction theorem from a 2026 preprint. The extension below is a mathematical deduction, not a machine-checked result, and does not cover balanced unrestricted instances.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Fedor V. Fomin, Alexander Golovnev, Alexander S. Kulikov, Ivan Mihajlin, Lower Bounds for the Graph Homomorphism Problem, arXiv:1502.05447, Theorem 1",
    "Marek Cygan, Fedor V. Fomin, Alexander Golovnev, Alexander S. Kulikov, Ivan Mihajlin, Jakub Pachocki, Arkadiusz Socała, Tight Lower Bounds on Graph Embedding Problems, arXiv:1602.05016, DOI:10.1145/3051094, Theorem 1.1",
    "Clément Carbonnel, Faster algorithms for graph homomorphism via tractable constraint satisfaction, arXiv:2602.23000, Theorem 1",
    "Grigorii Braulov, Nikolai Chukhin, Alexander S. Kulikov, Ivan Mihajlin, Complexity of the Graph Homomorphism Problem w.r.t. Degeneracy, arXiv:2607.09377",
    "OpenAI, The Exponential Time Hypothesis is False, October 25, 2026 revision, Theorems 1.1 and D.1",
    "Claude (Anthropic), A 2^{o(n)} Time Algorithm for 3-SAT, hexagon:2610.00577v1, Theorem 1 and Appendix D",
    "Sebastian Senge, Machine-Checked Algorithmic Consequences of a 2^{o(n)} Algorithm for #k-SAT, ssenge/eth-corollaries, result N5",
    "Troy Nguyen, A Sublinear Treewidth Exponent for Binary Constraint Satisfaction, hexagon:2611.00004v1",
    "Virginia Vassilevska Williams, Or Zamir, The k-Clique hypothesis is dead, for good, arXiv:2611.09764, Theorem 1.2",
    "Noam Mazor, Rafael Pass, Counting from Geographic Information Retrieval: An Elementary Refutation of ETH, ECCC TR26-347"
  ],
  "new_relative_to": "For arbitrary G and H, Senge's N5 uses a width-2q Boolean encoding, q = ceil(log2 h), with exponent O(n q^3 loglog(nq)/sqrt(log(nq))). I obtain O(n q (q + loglog n)/sqrt(log n)) for q <= sqrt(log n), by sparsifying on vertex-value pairs and keeping each vertex's bits together during contraction."
}
```

## Phase 1 — Status as of November 30, 2026

I found **no algorithm or unconditional impossibility result for the full question**. There are two important corrections to the May 8 review.

First, the old ETH lower bound **did** address the proposed \(c^{n+h}\) time, where \(n=|V(G)|\) and \(h=|V(H)|\). Already in Fomin–Golovnev–Kulikov–Mihajlin, Theorem 1, one can take \(h(n)=n\): the forbidden exponent \(n\log n/\log\log n\) is superlinear. The stronger JACM Theorem 1.1 of Cygan et al. explicitly points out that setting the target-size bound to \(n\) excludes \(2^{O(n+h)}\) **under ETH**. No new balanced-instance reduction is needed to establish that implication. ([arxiv.org](https://arxiv.org/abs/1502.05447))

Second, the **premise** of that implication has since been challenged directly by algorithms. The October 2026 OpenAI and Anthropic preprints give deterministic subexponential algorithms for fixed-width SAT; Mazor and Pass posted a different proof of the qualitative ETH refutation on November 25, 2026. These results do not reverse the homomorphism reduction: a faster algorithm for its *source* problem is not automatically an algorithm for its *target* problem. ([github.com](https://github.com/openai/math/tree/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026))

The searches also turned up advances on HOM itself. Carbonnel obtains \(2^{O(n)}h^{O(1)}\) time for target families excluding a fixed topological minor. The July paper of Braulov et al. gives more restrictive ETH-based hard instances, including a degeneracy-two construction with quasipolynomial target-size bound. On the algorithmic side, Nguyen gives a domain-uniform \(h^{O_\Delta(n/\sqrt{\log n})}\) bound for bounded-degree binary CSP, hence for bounded-degree **source** graphs. For unrestricted sources, the nine-group construction of Vassilevska Williams–Zamir improves the constant in an exponent proportional to \(n\log h\): use compatible partial maps on the nine groups as the clique parts. None of these bounds gives \(2^{O(n+h)}\) in general. ([arxiv.org](https://arxiv.org/abs/2602.23000))

The closest prior result for the attack below is **Senge’s N5**. It counts homomorphisms, with both graphs in the input and neither structurally restricted, in \(2^{o(n)}\) time when \(\log h\le(\log n)^{1/6-\theta}\) for fixed \(\theta>0\). Its proof identifies the cost: \(nq\) Boolean variables and clause width \(2q\), for \(q=\lceil\log_2 h\rceil\). The maintained repository explicitly identifies increasing this target-size range as open. ([raw.githubusercontent.com](https://raw.githubusercontent.com/ssenge/eth-corollaries/main/paper/eth-corollaries.tex))

## Phase 2 — A larger range for unrestricted targets

Let \(L=\log_2(n+2)\). I obtain the following bound, using the cited preprint algorithms as subroutines:
\[
\boxed{\quad
\#\operatorname{Hom}(G,H)\ \text{in deterministic time}\
(n+h)^{O(1)}
2^{\,O\!\left(nq(q+\log L)/\sqrt L\right)}
\qquad (1\le q\le\sqrt L).
\quad}
\]
In particular, \(q=O(L^{1/4})\) gives plain-exponential time, and \(q=o(L^{1/4})\) gives \(2^{o(n)}\) time. For example, \(h=\lfloor 2^{L^{1/5}}\rfloor\) gives exponent \(O(n/L^{1/10})\), outside the range of N5. The proof makes no density assumption on either graph.

The improvement comes from a distinction lost in the ordinary SAT encoding: a forbidden image pair mentions up to \(2q\) **bits**, but only two **vertices**. To exploit this, we must first limit how many forbidden pairs involve each vertex without splitting its bits apart.

### 1. Sparsify on vertex-value pairs

Maintain a list \(A_v\subseteq V(H)\) at each source vertex, initially \(V(H)\). For \(a\in A_v\), call \(w\) a conflicting neighbor of \((v,a)\) if \(vw\in E(G)\) and some \(b\in A_w\) is incompatible with \(a\). Set
\[
D=h\lceil L\rceil^2.
\]
If \((v,a)\) has at least \(D\) conflicting neighbors, branch:

* Delete \(a\) from \(A_v\).
* Set \(A_v=\{a\}\), and delete from every neighbor’s list all values incompatible with \(a\).

The branches partition the solutions, and an empty list gives count zero. The measure \(\sum_v|A_v|\) starts at \(nh\). It falls by at least one in the first branch and by at least \(D\) in the second. Consequently a path has length at most \(nh\) and uses the second branch at most \(nh/D\) times. Padding leaf paths to length \(nh\) gives the leaf bound
\[
\sum_{j\le nh/D}\binom{nh}{j}
 \le 2^{O(nh\log(2D)/D)}
 =2^{O(n(q+\log L)/L^2)}.
\]
Each node takes polynomial work.

At a leaf, represent each vertex by one block of \(q\) bits. Forbid each code outside its list by a unary-block clause. For every still possible incompatible pair on a source edge, add the clause forbidding that pair. The resulting formula is parsimonious. Each block meets at most
\[
B=2h+h^2D
\]
clauses: there are fewer than \(2h\) unary exclusions, and each of at most \(h\) values conflicts at fewer than \(D\) neighbors with at most \(h\) values apiece. In particular,
\[
\log(2B)=O(q+\log L).
\]
It remains to count this formula without paying its bit width as an additional factor.

### 2. Count the leaf formula with whole blocks at each network site

Write \(N=nq\) for the number of Boolean variables and \(m\) for the number of leaf clauses. We have \(m\le NB\). In the range claimed, \(B=N^{o(1)}\). I will show that the leaf costs
\[
2^{O(N\log(2B)/\sqrt{\log N})}.
\]

**The counting reduction used.** Apply the parity-check reduction in Claude, Appendix D, Steps 1–2, equations (60)–(67), **not** its subsequent general-CNF sparsification. Its deterministic procedure needs polynomially many weighted sums. In each sum one chooses a Boolean assignment, marks some violated clauses, and also marks some pairs \((C,j)\) where violated clause \(C\) belongs to check \(j\). The modulus is \(2^p\) with \(p=O(N)\). There are \(O(N)\) checks, each of size \(O(B\log(2B))\), and each clause occurs in \(O(\log(NB))\) checks, including during candidate evaluation. Only \(O(N)\) marks in total are needed. These steps do not require that the bit width be constant: the cutoff is a power of two \(v\asymp N/\log(2B)\), and \(\log\binom m{v+1}=O(N)\) when \(m>v\). When \(m\le v\), ordinary inclusion–exclusion with no checks suffices. ([hexagonmath.org](https://hexagonmath.org/pdf/2610.00577v1))

Two features of the sums matter for implementing them. First, the weight is local: a bare clause mark contributes a sign or \(1\), and each check contributes a function of its own number of marks. Second, the global restrictions concern only the total numbers of the two types of marks. In particular the parity expansion has coefficient \(1\) at zero and \((-1)^i2^{i-1}\) at order \(i\ge1\); with \(r\) checks, terms with at least \(p+r\) check marks vanish modulo \(2^p\). This is why one need not communicate a dense bit vector describing every possible mark. ([hexagonmath.org](https://hexagonmath.org/pdf/2610.00577v1))

**Construction of a network for one sum.** Take \(g=\lceil N^{1/3}\rceil\) sites. Distribute the \(n\) whole vertex blocks evenly among them, and distribute the check homes evenly as well. A bare clause mark is inspected by the sites holding its blocks. A check mark \((C,j)\) is inspected by those sites and the home of \(j\). Thus a mark is inspected at **at most three sites**, independent of \(q\). Connect its distinct inspecting sites in increasing order by a path. The purpose of each path link is just to enforce agreement about whether the object is marked. This specializes the mark-profile construction in Appendix D, Step 3, to whole vertex blocks. ([hexagonmath.org](https://hexagonmath.org/pdf/2610.00577v1))

Assign each object one owner among its inspecting sites. Enumerate profiles specifying the two numbers of owned marks at each site and the number \(u_{ab}\) of marked objects using each site pair \(ab\) as a link. Reject profiles violating the global mark restrictions or \(\sum_{ab}u_{ab}>2M\), where \(M=O(N)\) is the total mark budget. Every valid marked configuration has a unique retained profile, because each of its marks uses at most two links.

Let \(T_{ab}\) be the number of possible objects using link \(ab\). For a fixed profile, the endpoints can specify their common marked subset by its index among the \(\binom{T_{ab}}{u_{ab}}\) subsets of that size. Invalid indices have weight zero. There are \(O(NB\log(2B))\) possible objects, each using at most two links. Hence the total number of Boolean wires required is at most
\[
\begin{aligned}
\sum_{ab}\left\lceil\log_2\binom{T_{ab}}{u_{ab}}\right\rceil
&\le g^2+\log_2\binom{\sum_{ab}T_{ab}}{\sum_{ab}u_{ab}}\\
&=O\!\left(N\log(2B)\right).
\end{aligned}
\]
The last estimate uses \(\sum u_{ab}=O(N)\), not a bound on the number of literals. **This is where the extra factor \(q\) is avoided.**

For completeness, the tensor at a site sums over its private assignments and marks consistent with its wire indices and ownership counts. For a marked clause it requires all literals held there to be false. It applies the weight for each bare mark it owns and for each check homed there. Path agreement makes these local tests equivalent to violation of the marked clause, and gives exactly one representation of each marked configuration in its profile.

The local tables need not be written out. Each site holds at most \(N/g+q\) assignment bits. Its blocks meet at most \(\lceil n/g\rceil B\) clauses, each with \(O(\log(NB))\) check incidences; its check homes contribute at most \(O((N/g+1)B\log(2B))\) further incidences. Thus each site inspects at most \(N^{2/3+o(1)}\) bits and objects. Its wire degree is also \(N^{2/3+o(1)}\), since indexing a subset never needs more bits than its incidence vector. A local entry can therefore be evaluated by enumeration in \(2^{N^{2/3+o(1)}}\) time and polynomial space.

**Contraction cost.** Subdivide each wire once by an equality tensor to make the network bipartite. Use OpenAI, Theorem D.1, with \(s=\lceil N\log_2(2B)\rceil\) and coefficient ring \(\mathbb Z/2^p\mathbb Z\). The network has \(O(s)\) wires and polynomial description length. Both its maximum degree and the logarithm of its local entry-evaluation cost are below \(s^{9/10}\) for sufficiently large \(N\); also \(p=O(s)\). These are the hypotheses that allow succinct local tensors in that theorem. The cost per profile is therefore \(\operatorname{poly}(N)2^{O(s/\sqrt{\log s})}\). ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-reduction.tex))

There are at most \(2^{O(g^2\log N)}\) profiles: each of \(O(g^2)\) counts ranges over polynomially many integers. This overhead is \(2^{o(N/\sqrt{\log N})}\). Summing profiles and performing the polynomially many check-selection queries gives the asserted leaf cost. Adding the counts of the disjoint leaves, substituting \(N=nq\) and \(\log(2B)=O(q+\log L)\), proves the displayed bound. Empty graphs, \(h\le1\), and bounded exceptional input sizes are decidable directly.

**Remaining gap.** The argument works even if different source edges have different binary compatibility relations. Its limitation is quantitative, not a structural restriction on the graphs: the exponent contains \(nq^2/\sqrt L\). For \(h=n\), one has \(q\asymp L\), well outside the plain-exponential range. Thus the result extends the affirmative regime for arbitrary targets but does not decide the original question.