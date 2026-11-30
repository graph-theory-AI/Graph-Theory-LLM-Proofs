```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For fixed k, minimum outdegree exp(O_k(sqrt(log n))) suffices in every n-vertex digraph; for abelian Cayley digraphs, O(k^5) suffices independently of n.",
  "would_publish": true,
  "caveats": "The general bound still depends on the host order. In particular, it does not establish the existence of f(5).",
  "status_check": "open",
  "status_sources": [
    "Chun-Hung Liu and Youngho Yoo, Tight minimum degree conditions for apex-outerplanar minors and subdivisions in graphs and digraphs, arXiv:2403.11470v2, Section 1.4",
    "Daniela Kühn, Deryk Osthus and Andrew Young, A note on complete subdivisions in digraphs of large outdegree, DOI 10.1002/jgt.20255, Theorem 2",
    "William Lochet, Immersion of transitive tournaments in digraphs with large minimum outdegree, arXiv:1710.11482",
    "Nemanja Draganić, David Munhá Correia, Benny Sudakov and Raphael Yuster, Ramsey number of 1-subdivisions of transitive tournaments, DOI 10.1016/j.jctb.2022.06.001, Theorem 1.1",
    "Raphael Steiner, Openly disjoint cycles and directed tree-width of regular digraphs, arXiv:2604.13700v2, Corollary 9 and Conjecture 5",
    "Bin Chen, Jianfeng Hou, Xinmin Hou, Siyue Liu, Xinjie Wang and Xinyu Zhou, The exact digirth and out-degree bounds for C(k,k)-subdivision and out-forest in digraphs, arXiv:2610.38574, Theorem 1.4",
    "Hao Zhang and Panpan Cheng, Sharp digirth bounds for C(k,k)-subdivisions in digraphs, arXiv:2611.00720v2"
  ],
  "new_relative_to": "For fixed k, Kühn–Osthus–Young's Theorem 2 gives a sufficient outdegree of order n^(3/4), with the stronger bidirected target. For the transitive target, the argument below lowers the sufficient outdegree to exp(O_k(sqrt(log n))) and gives a local out-ball version."
}
```

## Phase 1 — Status as of November 30, 2026

**I found no resolution, even for \(TT_5\).** Liu and Yoo’s June 18, 2026 revision explicitly identifies \(TT_5\) as open immediately after Conjecture 1.13. Their results cover, among other targets, certain in-arborescences with an added source and certain directed wheels. Lochet’s theorem for all \(k\) gives an immersion: paths for different arcs can share internal vertices. ([arxiv.org](https://arxiv.org/html/2403.11470v2))

There are updates to the supplied review. For tournament hosts, Draganić, Munhá Correia, Sudakov and Yuster had already proved the stronger \((2+o(1))k^2\) bound for 1-subdivisions. Steiner’s April 2026 preprint forces cylindrical-wall subdivisions in regular digraphs of sufficiently high degree, but a wall is planar and cannot contain a \(TT_5\)-subdivision. The October 2026 paper of Chen et al. determines the sharp digirth threshold \(r+1\) for a \(C(r,r)\)-subdivision at minimum outdegree two; Zhang and Cheng’s November revision treats several exceptional vertices of outdegree one. These are results about two paths with common endpoints, not about routing all ten arcs of \(TT_5\). ([people.math.ethz.ch](https://people.math.ethz.ch/~sudakovb/1-subdivision-transitive-tournaments.pdf))

I searched for “Mader”, “transitive tournament subdivision”, “acyclic digraph”, and “minimum outdegree” in combination, including post-May-8 date filters, papers citing the subdivision and immersion results, and searches with AI/GPT terms. I also checked the `openai/math` manuscript index for “Mader” and “transitive tournament”; neither appeared. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/CONTENTS.md))

## Phase 2 — A subpolynomial sufficient outdegree

Write \(TT_k\) for the transitive tournament, and take digraphs to be finite and simple, allowing opposite arcs. All logarithms are natural.

**Theorem.** Let \(D\) have \(n\) vertices and minimum outdegree \(d\ge2\). For \(k\ge2\), if
\[
\log d\ \ge\ 32\sqrt{\log n\,\log(3k)},
\tag{1}
\]
then \(D\) contains a subdivision of \(TT_k\). Moreover, for fixed \(\varepsilon>0\) and \(k\), if \(d\ge n^\varepsilon\) and \(n\) is sufficiently large, every replacement path can be taken to have length less than
\[
2(3k)^{\lceil24/\varepsilon\rceil}.
\]

The direct literature comparison I found is Kühn–Osthus–Young, Theorem 2: they force a subdivision of the **bidirected** clique of order \(\lfloor d^2/(8n^{3/2})\rfloor\). Thus (1) improves the dependence on \(n\) for a fixed **transitive** target; it does not improve their bidirected-clique conclusion. ([arxiv.org](https://arxiv.org/abs/math/0605178))

The proof selects branch vertices along one random walk. The key is to select times \(i<j\) for which no small set can intercept every path of length \(j-i\) between the observed endpoints. This is a statement about **vertex** obstructions, so the resulting paths can be routed as a subdivision rather than just an immersion.

### A local form

Let \(B^+_r(v)\) be the set reachable from \(v\) in at most \(r\) steps.

**Lemma.** Fix integers \(k\ge2\) and \(h\ge1\), and put \(L=2(3k)^h\). Suppose \(d\ge L^{32}\). If some vertex \(v\) satisfies
\[
N:=|B^+_{L-1}(v)|\le d^{h/24},
\tag{2}
\]
then \(D[B^+_{L-1}(v)]\) contains a \(TT_k\)-subdivision with every replacement path of length less than \(L\).

**Proof.** Write \(B=B^+_{L-1}(v)\). Start a random walk \(X_1=v,X_2,\ldots,X_L\), choosing an outneighbor uniformly at each step. Write \(\mu_i\) for the law of \(X_i\), and \(p_{ij}(x,y)\) for the \((j-i)\)-step transition probability, with \(p_{ii}\) the identity kernel. For \(i<j\),
\[
p_{ij}(x,y)\le 1/d,
\tag{3}
\]
by conditioning on the last step. On a sampled walk define
\[
w_i=\mu_i(X_i),\qquad R_{ij}=\frac{p_{ij}(X_i,X_j)}{w_j},\qquad A=d^{1/4}.
\]

**1. A comparison for nested time intervals.** For \(i\le a<b\le j\),
\[
\mathbb E\!\left[\frac{R_{ij}}{R_{ab}}\right]\le1.
\tag{4}
\]
Indeed, expand over \(X_i=x,X_a=u,X_b=z,X_j=y\). Cancel the factor \(p_{ab}(u,z)\) on its positive support, and then include the omitted terms to obtain the upper bound
\[
\sum_{\substack{x,y\\\mu_j(y)>0}}
\mu_i(x)\frac{p_{ij}(x,y)}{\mu_j(y)}
\left(\sum_u p_{ia}(x,u)\right)
\left(\sum_z\mu_b(z)p_{bj}(z,y)\right)=1.
\]
Thus, except on an event of probability at most \(L^4/A\),
\[
R_{ij}\le A R_{ab}\qquad(i\le a<b\le j).
\tag{5}
\]

**2. Small sets that intercept paths.** Put \(s=k+\binom{k}{2}L\). For each \(x\ne y\) in \(B\) and \(1\le r<L\), if possible fix a set
\[
S_r(x,y)\subseteq B\setminus\{x,y\},\qquad |S_r(x,y)|\le s,
\]
meeting every simple directed \(x\)-to-\(y\) path of length exactly \(r\) in \(D[B]\). Otherwise put \(S_r(x,y)=\varnothing\); also use the empty set for \(x=y\).

For \(i<t<j\), let
\[
q_{itj}(z)=\Pr(X_t=z\mid X_i,X_j).
\]
Conditional on the endpoints, the probability that \(X_t\) belongs to \(S_{j-i}(X_i,X_j)\) **and** \(q_{itj}(X_t)\le1/A\) is at most \(s/A\): there are at most \(s\) such atoms, each of mass at most \(1/A\). Hence, except on an event of probability \(L^3s/A\), no triple of times has both properties. Importantly, the intercepting sets were fixed before sampling the walk.

We can fix a realization with this property, with (5), with no repeated vertices, and with
\[
w_i\ge N^{-2},\qquad N^{-2}\le R_{ij}\le N^2.
\tag{6}
\]
Indeed, repetitions have probability at most \(L^2/d\) by (3). Each sampled marginal, and each sampled transition conditional on its starting vertex, has support of size at most \(N\), since the whole walk stays in \(B\). The probability of sampling an atom smaller than \(N^{-2}\) is therefore at most \(1/N\) per distribution. This gives (6) except with probability at most \(L^2/N\). The total failure probability is less than one, since \(N\ge d\ge L^{32}\), \(A\ge L^8\), and \(s\le L^3\).

**3. Selecting the branch times.** Partition the \(L\) time positions recursively into \(3k\) consecutive equal intervals per node for \(h\) levels; the leaves have two positions. For every interval \(I\) in this partition tree let
\[
U(I)=\max_{t\in I}w_t,\qquad V(I)=\min_{a<b\ \mathrm{in}\ I}R_{ab}.
\]
There is an internal node \(I\) such that **every** child \(J\) satisfies
\[
U(J)\ge U(I)/A,\qquad V(J)\le A V(I).
\tag{7}
\]
Otherwise descend each time into a child violating (7). Since \(U\) cannot increase and \(V\) cannot decrease on descent, \(V/U\) increases by a factor strictly greater than \(A\) at each step. By (6) it stays in \([N^{-2},N^4]\), whereas \(A^h=d^{h/4}\ge N^6\) by (2). This is impossible.

In children numbered \(1,4,7,\ldots,3k-2\) of \(I\), choose a position maximizing \(w_t\) in that child. These are the \(k\) branch times. Consider any two of them, \(i<j\). Between them lie two whole children in temporal order. In each, take a pair of positions attaining that child’s minimum \(V\).

For every \(i<t<j\), either \([t,j]\) contains the second such pair or \([i,t]\) contains the first. By (5) and (7), respectively,
\[
R_{tj}\le A^2R_{ij}\qquad\text{or}\qquad R_{it}\le A^2 R_{ij}.
\tag{8}
\]
Also \(w_t/w_j\le A\), since \(w_j\ge U(I)/A\). The conditional probability of the observed intermediate vertex has two useful expressions:
\[
q_{itj}(X_t)
=p_{it}(X_i,X_t)\frac{R_{tj}}{R_{ij}}
=p_{tj}(X_t,X_j)\frac{w_t}{w_j}\frac{R_{it}}{R_{ij}}.
\]
Use the first expression in the first case of (8) and the second in the other case. By (3), in both cases
\[
q_{itj}(X_t)\le A^3/d=1/A.
\]

It follows from step 2 that **none** of the intermediate vertices of this segment belongs to \(S_{j-i}(X_i,X_j)\). But the segment itself is a simple path in \(D[B]\) of length \(j-i\). Consequently no intercepting set of size at most \(s\) exists for this pair and length: if one existed, the fixed one would have to meet this very segment.

Now route all forward pairs of branch vertices greedily. For each pair forbid the other branch vertices and all previously used internal vertices, at most \(s\) vertices in total. The preceding conclusion supplies a path avoiding them, of length exactly the difference of the two branch times. This proves the lemma. \(\square\)

**Deriving the theorem.** Choose \(h=\lceil24\log n/\log d\rceil\). Then (2) holds for every starting vertex, and
\[
\log L\le 26\frac{\log n}{\log d}\log(3k).
\]
Under (1) this gives \(32\log L\le\log d\), as required by the lemma. If \(d\ge n^\varepsilon\), then \(h\le\lceil24/\varepsilon\rceil\), proving the path-length assertion as well. \(\square\)

### An order-independent case: abelian Cayley digraphs

There is also a short proof for a host class of unbounded order. Let \(G\) be a finite abelian group and let the arcs be \(x\to x+a\) for \(a\in S\subseteq G\setminus\{0\}\). No inverse-closure assumption is needed. A sufficient outdegree is
\[
|S|>
\left(k-1+\binom{k-1}{3}\right)
\left(1+\binom{k-1}{2}\right).
\tag{9}
\]

To see this, first construct a subdivision in the directed Boolean cube on \([k-1]\), where an arc adds one element. Use the prefixes \([0],[1],\ldots,[k-1]\) as branch vertices. From \([i]\) to \([j]\), add \(j,j-1,\ldots,i+1\) in that order. Each interior vertex has the form
\[
[i]\cup\{q,\ldots,j\},\qquad i+2\le q\le j.
\]
Its initial prefix and final run recover \(i,q,j\) uniquely, so the paths have disjoint interiors and contain no other branch vertices.

Choose \(a_1,\ldots,a_{k-1}\in S\) so that \(T\mapsto\sum_{t\in T}a_t\) is injective on the vertices used. At step \(j\), there are \(j+\binom j3\) old sets: the prefixes through \([j-1]\) and one interior set for each triple of branch indices through \(j-1\). There are \(1+\binom j2\) new sets containing \(j\). Deleting \(j\) from these new sets gives distinct old sets. Thus their images are already mutually distinct after translation by any \(a_j\); only collisions with old images need be excluded. Each old–new pair forbids at most one value of \(a_j\), so (9) permits the choice at every step. The injective sum map takes each used cube arc to a Cayley arc, proving the claim.

**Remaining gap.** For arbitrary hosts, the local lemma shows that a digraph avoiding \(TT_k\)-subdivisions must have rapid out-ball growth at every radius covered by the lemma. In particular, for fixed \(k\) and \(d\ge2\), its order must exceed \(\exp((\log d)^2/(1024\log(3k)))\). The argument does not rule out hosts of that size or larger. The Cayley argument removes the order dependence by commuting the steps of each path, an operation unavailable in a general digraph.