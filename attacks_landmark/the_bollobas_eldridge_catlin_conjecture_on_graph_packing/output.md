```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For sufficiently large n, I obtain BEC for every bipartite guest of maximum degree at most n/(C log n), and extend the logarithmic improvement for bipartite guests to degree n^(99/100), allowing some edges inside one part as well.",
  "would_publish": true,
  "caveats": "The result is asymptotic and requires a partition condition on one graph; it does not settle unrestricted BEC.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Peter Allen, Julia Böttcher, Jozef Skokan and Benny Sudakov, Breaking the Bollobás–Eldridge–Catlin Barrier for Bipartite Graphs, arXiv:2607.17808v2, Theorems 1 and 2",
    "Béla Csaba, On the Bollobás–Eldridge Conjecture for Bipartite Graphs, DOI:10.1017/S0963548307008395",
    "James M. Shook, Packing a Degree Sequence Realization With A Graph, arXiv:2308.13130"
  ],
  "new_relative_to": "Allen–Böttcher–Skokan–Sudakov, Theorem 1: the upper cutoff 0.001 n^(1/5) is raised to n^(99/100) at the same host-degree bound; in the growing-degree range the guest can also have a nonempty graph of controlled maximum degree inside its larger part."
}
```

## Phase 1 — Status as of November 30, 2026

I found a post-review advance, but no verified general proof or counterexample. Allen, Böttcher, Skokan and Sudakov posted their preprint on **July 20, 2026**, and revised it on **August 12, 2026**. Their Theorem 1 proves that an \(n\)-vertex host \(G\) with
\[
n-\delta(G)\le \frac{n\log d}{500d}
\]
contains every \(n\)-vertex **bipartite** graph of maximum degree at most \(d\), for sufficiently large \(n\) and \(2e^{1000}\le d\le 0.001n^{1/5}\). Their Theorem 2 shows that the order \((\log d)/d\) is best possible up to a constant. Neither theorem resolves unrestricted BEC. ([arxiv.org](https://arxiv.org/abs/2607.17808v2))

I checked recent arXiv results, citing papers for the bounded-codegree result, searches combining the conjecture's name with “language model” and “ChatGPT,” and the OpenAI manuscript map. Shook's result allows a different realization of a prescribed degree sequence; it does not embed the prescribed graph. I also checked the purported Theorem 146 in Ishihara's *Fundamental theory of information technology*: its argument does not establish that the two edge-color sets simultaneously contain copies of the prescribed graphs. I found no general resolution in these sources. ([cambridge.org](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/packing-graphs-of-bounded-codegree/95F60E36C02E097BF6C15DB74E6CA903))

## Phase 2 — A larger degree range and a non-bipartite extension

Write \(H=G_1\) for the guest and \(G=\overline{G_2}\) for the host. If \(d=\Delta(H)\), the question's strict product condition is exactly
\[
(d+1)(n-\delta(G))\le n.
\]
The usual literature formulation also allows the product to equal \(n+1\). ([arxiv.org](https://arxiv.org/html/2607.17808v2))

**Theorem.** There are absolute constants \(c,C>0\) with the following property for all sufficiently large \(n\). Let \(H,G\) have \(n\) vertices, with \(\Delta(H)\le d\). Suppose \(V(H)=X\mathbin{\dot\cup}Y\), where \(X\) is independent and \(|Y|\ge n/2\). Put \(k=\Delta(H[Y])\). Then \(G\) contains \(H\) under either row of the table:
\[
\begin{array}{c|c|c|c}
 &\text{range of }d & n-\delta(G) & k\\ \hline
\mathrm{L} &(\log n)^2\le d\le n^{99/100}
 &\le n\log d/(500d)&\le d^{99/100}\\[2pt]
\mathrm{B} &(\log n)^2\le d\le n/(C\log n)
 &\le n/d&\le cd .
\end{array}
\]

For bipartite \(H\), take \(X\) to be the smaller color class, so \(k=0\). Row L extends the degree range of the 2026 theorem without worsening its constant. Row B gives BEC up to \(n/(C\log n)\), with the smaller degrees supplied by earlier results as detailed below. For example, at \(n=d(d+1)\), it covers **every** \(d\)-regular bipartite \(G_1\) against **every** \(G_2\) of maximum degree \(d-1\), exactly at the product boundary in the question. Such a \(G_1\) has degeneracy \(d\), not small degeneracy.

The proof uses the random embedding of one part followed by a matching, as in Allen–Böttcher–Skokan–Sudakov. The new step is to test a large set of host vertices by sampling a **small subset** of it. The test is determined by the inverse images of only a few forbidden neighborhoods. This gives simultaneous control of all large cuts and leaves enough choices to repair edges inside \(Y\). ([arxiv.org](https://arxiv.org/html/2607.17808v2))

### 1. Random lists of admissible images

Let \(m=|Y|\). Set \(\lambda=(\log d)/500\) in row L and \(\lambda=1\) in row B. Define
\[
b=\frac{\lambda n}{d},\qquad
p=e^{-5\lambda/4},\qquad
a=\frac p{16},\qquad
t=\left\lceil\frac2p\log\frac{16}{a}\right\rceil .
\]
Every host vertex has at most \(b\) nonneighbors, **counting itself**.

Choose a uniformly random bijection \(\phi:V(H)\to V(G)\). Keep the images of \(X\), and let \(U=\phi(Y)\) be the available positions. For \(y\in Y\), put
\[
D_y=N_H(y)\cap X,\qquad L_y=\bigcap_{x\in D_y}N_G(\phi(x)),
\]
with the empty intersection equal to \(V(G)\). The auxiliary bipartite graph \(F\) on \(Y,U\) has edges \(yv\) for \(v\in L_y\cap U\).

We use the following permutation exposure bound. If a statistic is determined by exposing \(\ell\) specified images, or \(\ell\) specified inverse images, and a transposition changes it by at most \(M\), either one-sided deviation by \(z\) has probability at most \(\exp(-z^2/(2\ell M^2))\). Indeed, completions for two choices of the next revealed value are coupled by a transposition, so the exposure martingale has increments bounded by \(M\); then apply Azuma's inequality. ([jstage.jst.go.jp](https://www.jstage.jst.go.jp/article/tmj1949/19/3/19_3_357/_article/-char/en))

For each fixed \(v\in V(G)\) and \(y\in Y\), sampling the images of \(D_y\) without replacement gives
\[
\Pr(v\in L_y)\ \ge\
\exp\left(-\frac{db}{n-d-b}\right)\ \ge\ p. \tag{1}
\]
The first inequality follows by applying \(\log(1-z)\ge-z/(1-z)\) to the sampling factors. The second uses \(d+b\le n/5\), valid eventually in both rows.

Fix any \(W\subseteq V(G)\) of size \(w\ge am\). By (1), \(\mathbb E|L_y\cap W|\ge pw\). A transposition changes this count by at most \(b\): replacing one image can lose only nonneighbors of the incoming vertex and gain only nonneighbors of the outgoing vertex. Exposing at most \(d\) images therefore gives
\[
\Pr\bigl(|L_y\cap W|<pw/2\bigr)
 \le \exp\left(-\frac{p^2w^2}{8db^2}\right)
 \le \eta,\qquad
\eta:=\exp\left(-\frac{p^4d}{8192\lambda^2}\right). \tag{2}
\]
Here \(w\ge pn/32\).

In particular, \(|L_y|\ge pn/2\) except with probability \(\eta\). Conditional on the images of \(D_y\), \(U\) is a uniform \(m\)-subset of the remaining vertices, and \(L_y\) is contained in those remaining vertices because \(G\) has no loops. Thus, when \(|L_y|\ge pn/2\), the conditional mean of \(|L_y\cap U|\) is at least \(pm/2\). The exposure bound with \(M=1\) gives
\[
\Pr\bigl(d_F(y)<pm/4\bigr)\le \eta+e^{-p^2m/32}. \tag{3}
\]

### 2. Small tests control all large cuts

For \(T\subseteq V(G)\), define
\[
Z_T=\bigl|\{y\in Y:L_y\cap T=\varnothing\}\bigr|.
\]
Importantly, this statistic uses the lists in the **whole host**, not just in the random set \(U\). It is determined by the inverse images of
\[
\bigcup_{v\in T}\bigl(V(G)\setminus N_G(v)\bigr).
\]
There are at most \(|T|b\) such inverse images. A transposition affects at most \(2d\) rows, since each vertex of \(X\) occurs in at most \(d\) sets \(D_y\). Hence for every fixed \(T\) of size \(1\) or \(t\),
\[
\Pr\bigl(Z_T>\mathbb EZ_T+am/8\bigr)
 \le \exp\left(-\frac{a^2n}{2048t\lambda d}\right). \tag{4}
\]

We can enforce (3)'s degree conclusion for every row and (4)'s upper bound on \(Z_T\) for every test simultaneously. Here are the parameter checks:

- In row L, \(p=d^{-1/400}\) and \(t=O(d^{1/400}\log d)\). Both \(p^2m\) and \(p^4d/\lambda^2\) grow faster than \(\log n\), using \(d\ge(\log n)^2\). The exponent in (4), divided by \(t\log n\), is at least a constant times
  \[
  \frac{n}{d^{101/100}(\log n)^4}
  \ \ge\ \frac{n^{1/10000}}{(\log n)^4}\ \longrightarrow\ \infty.
  \]
  Thus the union bound over at most \(2n^t\) tests succeeds.
- In row B, \(p,a,t\) are absolute constants. Taking \(C>2048t(t+3)/a^2\) makes the exponent in (4) greater than \((t+3)\log n\). Again (3) succeeds for all rows since \(d\ge(\log n)^2\).

In both cases \(t\le am\) and \(\eta\le a/16\) for sufficiently large \(n\). Fix a bijection satisfying all these conclusions. Every row of \(F\) has degree at least \(pm/4=4am\). Every column does too: by (1), \(\mathbb E Z_{\{v\}}\le(1-p)m\), and the singleton test gives \(d_F(v)\ge pm-am/8\) for \(v\in U\).

We now show that for **every** \(A\subseteq Y\) and \(W\subseteq U\) with \(|A|,|W|\ge am\),
\[
\text{some }y\in A\text{ has }\ |L_y\cap W|>\frac{|W|}{2t}. \tag{5}
\]
To see why simultaneous control is possible, first take any fixed \(W\subseteq V(G)\) of size at least \(am\), and draw a uniform \(t\)-subset \(T\) of \(W\). For a fresh random bijection, (2) gives
\[
\mathbb E_T\mathbb E_\phi Z_T
 \le m\bigl(\eta+(1-p/2)^t\bigr)\le am/8.
\]
Indeed, a row whose list occupies at least a \(p/2\) fraction of \(W\) is missed with probability at most \((1-p/2)^t\). Since our **fixed** bijection satisfies \(Z_T\le\mathbb E_\phi Z_T+am/8\) for every test, it follows that \(\mathbb E_T Z_T\le am/4\) for this bijection, for every such \(W\). If (5) failed, each row in \(A\) would be missed by \(T\) with probability at least \(1/2\), by the union bound over its \(t\) sampled positions. This would give \(\mathbb E_T Z_T\ge |A|/2\ge am/2\), a contradiction.

### 3. Complete the embedding and repair the internal edges

First, \(F\) has a perfect matching. Otherwise Hall's theorem gives a nonempty \(A\subseteq Y\) with \(|N_F(A)|<|A|\). Set \(W=U\setminus N_F(A)\). The row minimum degree implies \(|A|>4am\); the column minimum degree implies \(m-|A|\ge4am\), since \(W\ne\varnothing\). Consequently \(|W|>4am\), contradicting (5). ([londmathsoc.onlinelibrary.wiley.com](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/jlms/s1-10.37.26))

Write \(J=H[Y]\). Among perfect matchings \(f:Y\to U\) of \(F\), choose one minimizing the number of edges of \(J\) mapped to nonedges of \(G\). The following inequality suffices to show that this number is zero:
\[
kb+k+1\le \frac{am}{2t}. \tag{6}
\]

To prove this, put an arc \(u\to v\) on \(Y\) when \(f(v)\in L_u\) and \(f(v)\) is adjacent in \(G\) to \(f(z)\) for every \(z\in N_J(u)\). Relative to the arcs defined just by \(f(v)\in L_u\), the second condition deletes at most \(kb\) arcs out of any vertex, and at most \(kb\) arcs into any vertex. For the incoming bound, at most \(b\) vertices \(z\) have \(f(z)\notin N_G(f(v))\), and each such \(z\) has at most \(k\) neighbors in \(J\).

Suppose \(u\) is incident with a conflict. Take its out-neighbors \(A\) and in-neighbors \(B\) in this digraph, removing \(u\) and \(N_J(u)\) from both. By the minimum degrees of \(F\) and (6), both sets have size at least \(am\). Apply (5) to \(A,f(B)\). Some \(v\in A\) has more than \(|B|/(2t)\) candidate images in \(f(B)\). At most \(kb\) corresponding arcs were deleted, and at most \(k+1\) choices are \(v\) or a neighbor of \(v\) in \(J\). By (6), a choice \(w\in B\) remains. Thus
\[
u\to v\to w\to u
\]
is a directed cycle on three distinct, pairwise nonadjacent vertices of \(J\).

Rotate their images along the cycle. This is still a perfect matching of \(F\). Every \(J\)-edge incident to a moved vertex now has its other endpoint fixed and is correctly embedded by the arc condition. In particular the conflict at \(u\) is gone, contradicting minimality.

Finally, (6) holds in both rows. In row L its left side is \(O(n d^{-1/100}\log d+1)\), whereas its right side is \(\Omega(n d^{-1/200}/\log d)\). In row B choose \(c=a/(16t)\); then the left side is at most \(2cn+1\le am/(2t)\) for large \(n\). This proves the theorem.

### Consequence for BEC and remaining gap

For a bipartite guest, the interval below \((\log n)^2\) introduces no gap in the stated BEC consequence. For \(2e^{1000}\le d<(\log n)^2\), it is covered by Allen–Böttcher–Skokan–Sudakov, since eventually \((\log n)^2<0.001n^{1/5}\). Below \(2e^{1000}\) there are only finitely many degree pairs for the two color classes: use Csaba's Theorem 2 when both class maxima are at least two, and Wang's forest theorem when one is at most one. Wang's exceptional pairs violate the BEC product bound. Thus one sufficiently large \(n_0\) works for the entire bounded-degree remainder. ([arxiv.org](https://arxiv.org/html/2607.17808v2))

The gap for general \(H\) is structural: there need not be an independent \(X\) leaving \(\Delta(H-X)\) small. For example, a \(K_{d+1}\) in \(H\) leaves a clique of order at least \(d\) after any independent set is removed. The repair inequality (6) does not handle that situation.