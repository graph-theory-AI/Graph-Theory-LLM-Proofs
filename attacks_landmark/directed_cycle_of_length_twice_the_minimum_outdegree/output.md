```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I improve the general path-length bound to 2k − O(k exp(−a(log k)^(1/3))) for an absolute a > 0, and prove the exact 2k bound when k ≥ 0.4999n and n is sufficiently large.",
  "would_publish": true,
  "caveats": "The general bound still has an unbounded additive error; the new arguments below have not been independently refereed.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Xinyao Ren, Yisai Xue, Ai Yang, An asymptotic form of Thomassé’s directed path conjecture, arXiv:2611.29486v1, Theorem 1.2",
    "Yangyang Cheng, Peter Keevash, On the Length of Directed Paths in Digraphs, arXiv:2402.16776, DOI:10.1137/24M1648375, Proposition 2 and Theorem 4"
  ],
  "new_relative_to": "Ren–Xue–Yang prove a deficit of O(k log log k / log k). I replace their linear-in-r reachability-depth estimate by O((log r)^2), improving the deficit to O(k exp(−a(log k)^(1/3))). The exact dense case is a separate argument."
}
```

## Phase 1 — Status as of November 30, 2026

**The conjecture has been advanced, but I found no exact resolution.** On November 22, 2026, Xinyao Ren, Yisai Xue and Ai Yang posted *An asymptotic form of Thomassé’s directed path conjecture*, arXiv:2611.29486v1. Their Theorem 1.2 gives
\[
\ell(D)\ge 2k-O\!\left(\frac{k\log\log k}{\log k}\right),
\]
where \(\ell(D)\) is the maximum number of arcs in a directed simple path. The paper distinguishes this from the exact statement, its Conjecture 1.1, and explicitly credits ChatGPT with assistance on proof strategies and calculations. This supersedes the \(3k/2\) bound in Cheng–Keevash, Theorem 4. Their counterexamples in Proposition 2 concern the stronger girth-dependent assertion, not the \(2k\) assertion. ([arxiv.org](https://arxiv.org/abs/2611.29486))

I searched the conjecture by name and statement, for papers citing Cheng–Keevash, for results subsequent to arXiv:2611.29486, and in the OpenAI math overview. One apparent exact result was worth checking: the item labelled Theorem 141 in *Fundamental theory of information technology*, §2.236. Its argument neither specifies the contraction used for induction nor proves that it preserves the hypotheses and lifts the desired path. I do not count it as a proof. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

## Phase 2 — Two partial results

**Theorem A.** There is an absolute \(a>0\) such that every oriented graph of minimum outdegree at least \(k\), for all sufficiently large \(k\), satisfies
\[
\boxed{\ell(D)\ge 2k-O\!\left(k e^{-a(\log k)^{1/3}}\right).}
\]

**Theorem B.** If \(D\) has \(n\) vertices, \(n\) is sufficiently large, and \(\delta^+(D)=k\ge 0.4999n\), then \(\ell(D)\ge 2k\). There is no minimum indegree hypothesis.

The main point in Theorem A is a **two-step counting argument**. Ren–Xue–Yang grow a set of vertices reachable by many walks. Their one-step estimate forces growth until the set contains enough red vertices. If one step grows slowly, however, the old vertices must use almost every available arc into part of the next set. Vertices reached later cannot use the reverses of those arcs. Counting their outdegrees gives a second inequality, which shortens the number of steps from \(O(r)\) to \(O((\log r)^2)\). The comparison is with Claims 3.4–3.5 of their paper. ([arxiv.org](https://arxiv.org/pdf/2611.29486))

### 1. The walk-count lemma

Let \(H\) be a digraph on a set \(X\) of \(m\) vertices, \(R\subseteq X\) a set of red vertices, and \(\sigma\) a permutation of \(X\). Suppose that
\[
F=\{x\to \sigma(y):x\notin R,\ x\to y\in H\}
\]
is an oriented graph. It is **not** necessary that \(H\) be oriented.

**Lemma.** Put \(s=1/r\), where \(r\ge16\), and suppose
\[
\delta^+(H)\ge qm,\qquad q=\tfrac12+3s.
\]
For some \(2\le j=O((\log r)^2)\), at least
\[
m^j\exp\!\bigl(-O((\log r)^3)\bigr)
\]
ordered closed walks of length \(j\) in \(H\) start at a red vertex. All constants are absolute.

**Proof.** Write \(\mu(S)=|S|/m\), and normalize arc counts by \(m^2\). Set \(\tau=s^3\), and define nested sets
\[
U_0=\{v:d_H^-(v)\ge m/2\},\qquad
U_{i+1}=U_i\cup\{v:|N_H^-(v)\cap U_i|\ge\tau m\}.
\]
Write \(u_i=\mu(U_i)\). At most \(\tau m^2\) arcs go from \(U_i\) outside \(U_{i+1}\). By averaging indegrees, \(u_0\ge s\). Consequently
\[
u_0q\le u_0u_1+\tau,\qquad u_1\ge \tfrac12+2s.
\]

For \(i\ge1\) put \(a_i=u_i-\tfrac12\) and \(\Delta_i=u_{i+1}-u_i\). Consider an index for which \(\mu(U_i\cap R)<s\). Define
\[
V_i=\sigma(U_{i+1}),\qquad W_i=(U_i\setminus R)\cap V_i,\qquad w=\mu(W_i).
\]
Inclusion–exclusion gives
\[
w\ge 2a_i+\Delta_i-s\ge3s. \tag{1}
\]
Let \(M_i\) be the normalized number of missing ordered arcs from \(W_i\) to \(V_i\setminus W_i\) in \(F\). Vertices of \(W_i\) have normalized total outdegree at least \(wq\); at most \(\tau\) of it goes outside \(V_i\). Since \(F[W_i]\) is oriented, its normalized arc count is at most \(w^2/2\). Thus
\[
0\le M_i\le w(u_{i+1}-w/2-q)+\tau. \tag{2}
\]
Equations (1)–(2) yield
\[
\Delta_i\ge4s,\qquad
w\le 2(a_i+\Delta_i),\qquad
M_i\le w\Delta_i/2+\tau. \tag{3}
\]
Indeed, (2) gives \(w\le2(a_i+\Delta_i-3s)+2\tau/w\), and \(2\tau/w\le s\). Also,
\[
\mu\bigl(X\setminus(U_i\cup V_i)\bigr)
 \le 1-u_i-u_{i+1}+w+s
 \le\Delta_i+s. \tag{4}
\]

Here is the estimate involving **two different indices**. Suppose \(j\ge i\), \(\mu(U_j\cap R)<s\), and \(a_{j+1}\le 3a_i/2\). I claim that
\[
a_j-a_i\le5\Delta_i. \tag{5}
\]
Let \(T=((U_j\setminus U_i)\cap V_i)\setminus R\), with \(t=\mu(T)\). By (4),
\[
t\ge a_j-a_i-\Delta_i-2s.
\]
Now \(T\subseteq V_i\setminus W_i\). Every arc of \(F\) from \(T\) to \(W_i\) certifies a distinct missing reverse arc counted by \(M_i\). Moreover, \(W_i\subseteq V_j\) by nesting, and the normalized number of arcs from \(T\) outside \(V_j\) is at most \(\tau\). Counting outdegrees of \(T\) gives
\[
tq\le t(u_{j+1}-w)+M_i+\tau.
\]
By (1), \(q-u_{j+1}+w\ge a_i/2\); by (3), \(w\le 2a_{j+1}\le3a_i\). Hence
\[
t\le3\Delta_i+4\tau/a_i.
\]
Combining the two bounds on \(t\), and using \(a_i\ge2s\) and \(\Delta_i\ge4s\), proves (5).

Let \(h\) be the first index with \(\mu(U_h\cap R)\ge s\). It exists by the growth bound in (3). To bound \(h\), group the indices \(1,\ldots,h-1\) by the geometric bands
\[
b\le a_i<3b/2,\qquad b=2s(3/2)^p,\quad p=0,1,\ldots .
\]
There are \(O(\log r)\) bands. If the indices in one band run from \(p_0\) through \(b_0\), apply (5) with \(j=b_0-1\). For \(p_0\le i\le b_0-2\),
\[
a_{b_0-1}-a_{i+1}\le \tfrac45(a_{b_0-1}-a_i).
\]
The initial difference is at most one, and the last positive difference is at least \(4s\) by (3). Thus a band contains \(O(\log r)\) indices, proving \(h=O((\log r)^2)\).

It remains to count walks, since the nested sets allow a vertex to stay in the set without taking another step. Let \(p_t(v)\) be the number of length-\(t\) walks from \(U_0\) to \(v\), and set
\[
f_i(v)=\sum_{t=0}^i p_t(v)m^{-t}.
\]
Inductively, \(f_i(v)\ge\tau^i\) for \(v\in U_i\): an old vertex retains its previous bound, and a new vertex has at least \(\tau m\) predecessors in \(U_{i-1}\).

Each walk from \(x\in U_0\) to \(y\in R\cap U_h\) can close by \(y\to z\to x\) in at least \(3sm\) ways, since \(d_H^+(y)+d_H^-(x)\ge(1+3s)m\). With the closed walk ordered starting at \(y\), followed by \(z\), these choices do not overcount for a fixed length. If \(A_j\) counts the ordered red-starting closed walks, then
\[
\sum_{t=0}^h\frac{A_{t+2}}{m^{t+2}}
 \ge \frac{3s}{m}\sum_{y\in R\cap U_h}f_h(y)
 \ge3s^2\tau^h.
\]
One summand is at least \(3s^2\tau^h/(h+1)=\exp(-O((\log r)^3))\). This proves the lemma. \(\square\)

### 2. From the walk count to Theorem A

The improved cycle-deletion assertion is as follows. For an absolute \(A\), put
\[
M(r)=\exp(A(\log r)^3).
\]
If \(C\) is a nonspanning longest directed cycle in an oriented graph \(D\) of minimum outdegree \(d\), and \(c=|C|\ge M(r)\), then \(D-C\) has a nonempty induced subgraph \(J\) with
\[
\delta^+(J)\ge d-(\tfrac12+8/r)c. \tag{6}
\]
The change from Ren–Xue–Yang, Lemma 2.1, is the threshold \(M(r)\) in place of \(r^{10r}\). ([arxiv.org](https://arxiv.org/pdf/2611.29486))

Suppose (6) fails. Use the construction in §3.1 of their proof, through their equation (3.1). It gives a cyclically ordered \(X\subseteq C\), of size \(m=r\lfloor c/r^2\rfloor\), a red set \(R\subseteq X\), and an auxiliary digraph \(H_0\) with minimum outdegree at least \((1/2+4/r)m\). Writing \(y^+\) for the actual successor on \(C\), an auxiliary arc \(x\to y\) represents a path \(x\to\cdots\to y^+\). For a nonred tail it is a single arc; for a red tail its interior is nonempty and outside \(C\). Representations from distinct tails have disjoint interiors. Also \(|X^+\setminus X|\le m/r\). **The threshold matters here:** their linkage, Claim 3.2, needs \(m\le c/r\), and their sampling failure bound is \((c+cm)e^{-m/(2r^3)}\). This is already less than one for \(c\ge r^{12}\), since \(m\ge c/(2r)\). Thus this part of their construction is valid at our threshold. ([arxiv.org](https://arxiv.org/pdf/2611.29486))

Delete from \(H_0\) all arcs whose head \(y\) has \(y^+\notin X\); call the result \(H\). At most \(m/r\) possible heads are lost. With \(\sigma\) the cyclic successor permutation **in \(X\)**, every retained head satisfies \(\sigma(y)=y^+\). Therefore the reindexed arcs from nonred tails form a subgraph of \(D[X]\), which is oriented. The walk-count lemma applies.

In particular, for some \(j=O((\log r)^2)\), a fraction \(\eta\ge\exp(-B(\log r)^3)\) of the ordered \(j\)-tuples are red-starting closed walks, for an absolute \(B\). To check that this density suffices for reassembly, label \(X\) cyclically modulo \(m\) and put \(L=\lfloor\sqrt m\rfloor\). A fraction at most \(j^2L/m\) of tuples have two coordinates at cyclic distance less than \(L\). For a uniform tuple, the expected number of its simultaneous shifts by \(0,\ldots,L-1\) that are both separated and red-starting closed walks is consequently at least
\[
L\eta-j^2L^2/m\ge L\eta-j^2>j
\]
when \(A\) is sufficiently large. Choose \(j\) such shifts in increasing order. They give \(j\) disjoint rows of positions on \(C\), one per coordinate, with one directed \(j\)-cycle of \(H\) in each column.

For completeness, the reason this yields **one** longer cycle, rather than just a cycle cover, is the first-return calculation of Ren–Xue–Yang, §3.3. At row \(i\), column \(t\), replace the successor arc of \(C\) by the path to the successor of row \(i+1\), column \(t\), with row indices modulo \(j\). For \(t<j\) the next selected position is \((i+1,t+1)\). At the end of the last column one proceeds to the first position of the next row in the original cyclic order. Thus after \(j\) moves the first-column positions are permuted by the cyclic order of the rows, a single \(j\)-cycle. Every resulting component meets a selected position, so there is only one component. It covers \(C\) and, because a red tail was used, also a vertex outside \(C\). This contradiction proves (6). ([arxiv.org](https://arxiv.org/pdf/2611.29486))

Finally, for fixed \(r\ge16\), induction on the order gives
\[
\delta^+(D)\le(\tfrac12+8/r)\ell(D)+M(r). \tag{7}
\]
Indeed, the assertion is immediate for \(d\le M(r)\) or \(\ell(D)\ge2d\), and one can pass to a sink strong component if \(D\) is not strong. Otherwise Ren–Xue–Yang, Lemma 2.2, gives a nonspanning longest cycle \(C\) with \(c\ge d+1\) and \(c+\ell(D-C)\le\ell(D)\). Apply induction to the subgraph \(J\) from (6) and add \((1/2+8/r)c\). This proves (7). ([arxiv.org](https://arxiv.org/pdf/2611.29486))

Take \(r=\lfloor\exp((\log k/(2A))^{1/3})\rfloor\). Then \(M(r)\le\sqrt k\), and (7) gives
\[
\ell(D)\ge\frac{2(k-\sqrt k)}{1+16/r}.
\]
This is Theorem A. In particular, the relative error is smaller than every fixed inverse power of \(\log k\).

### 3. Proof of Theorem B: the exact dense case

Let \(s=n-1-2k\ge0\), and let \(B\) consist of the vertices with indegree less than \(2n/5\). Write \(b=|B|\) and \(G=V(D)\setminus B\). Every indegree is at most \(K=n-1-k\), and
\[
\sum_v(K-d^-(v))\le ns.
\]
Since \(s\le n/5000\) and \(K-2n/5\ge0.09n\) for large \(n\), it follows that \(b\le n/400\).

The key is that **all but at most \(s\) vertices of \(B\) can be matched to distinct predecessors in \(G\)**. To prove this, take any \(U\subseteq B\), set \(T=N^-(U)\cap G\), and write \(t=|T|\). We need \(t\ge |U|-s\), which is immediate if \(t\ge b\). Otherwise \(P=G\setminus T\) has size \(p=n-b-t\ge n-2b\). There are no arcs from \(P\) to \(U\). Each vertex of \(B\setminus U\) receives fewer than \(2n/5\le p/2\) arcs from \(P\). Counting every arc leaving a vertex of \(P\) gives
\[
kp\le\binom p2+pt+(b-|U|)p/2.
\]
Consequently \(2k\le n-1+t-|U|\), exactly the required inequality. Hall's theorem, with \(s\) dummy predecessors added, proves the matching claim.

Write the matched arcs as \(g_i\to b_i\), \(1\le i\le h\). Join them in this order into one path, using at most two extra vertices of \(G\) per join. Indeed, when joining \(b_i\) to \(g_{i+1}\), forbid all of \(B\), all matched \(g_j\), and all previously used connectors, at most \(4b\) vertices. The available outneighbours \(Y\) of \(b_i\) and inneighbours \(Z\) of \(g_{i+1}\) satisfy
\[
|Y|\ge k-4b\ge0.48n,\qquad |Z|\ge 2n/5-4b\ge0.39n.
\]
If they intersect, one connector suffices. If they are disjoint, there must be an arc \(Y\to Z\): otherwise the average outdegree in \(D\) of vertices of \(Y\) would be at most
\[
(|Y|-1)/2+n-|Y|-|Z|<k.
\]
Such an arc supplies two connectors.

Let \(G'\) be the unused vertices of \(G\). At most \(4b\) vertices of \(D\) are outside \(G'\), so \(D[G']\) has minimum in- and outdegree at least \(0.39n>3|G'|/8\). By Keevash–Kühn–Osthus, *An exact minimum degree condition for Hamilton cycles in oriented graphs*, Theorem 1, \(D[G']\) has a directed Hamilton cycle for sufficiently large \(n\). If \(h>0\), the last \(b_h\) has an outneighbour on that cycle since \(k>4b\); enter there and traverse the cycle as a path. If \(h=0\), just use the cycle as a path. ([arxiv.org](https://arxiv.org/abs/0801.0394))

The resulting path covers all of \(G\) and the \(h\) matched vertices of \(B\). It therefore has at least \(n-s=2k+1\) vertices, hence at least \(2k\) arcs. This proves Theorem B. The unrestricted exact \(2k\) bound remains unresolved.