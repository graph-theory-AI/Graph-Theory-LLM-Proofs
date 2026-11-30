```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For every even n, I obtain a 1-factorization when d ≥ (1+√5)n/4, lowering the all-order sufficient coefficient from 0.822876 to 0.809017.",
  "would_publish": true,
  "caveats": "This improves the degree bound without an order cutoff; it does not reach d = n/2. The proof uses the published Cariolaro–Hilton reduction.",
  "status_check": "partially_advanced",
  "status_sources": [
    "B. Csaba, D. Kühn, A. Lo, D. Osthus, A. Treglown, Proof of the 1-factorization and Hamilton decomposition conjectures, DOI 10.1090/memo/1154",
    "J. Lai, D. Li, W. Yan, Covering dense r-graphs by perfect matchings, arXiv:2611.24019",
    "G. Chen, S. Shan, An Asymptotically Sharp Form of the Overfull Conjecture, arXiv:2611.32763",
    "A. G. Chetwynd, A. J. W. Hilton, 1-factorizing regular graphs of high degree—an improved bound, DOI 10.1016/0012-365X(89)90082-4",
    "T. Niessen, L. Volkmann, Class 1 conditions depending on the minimum degree and the number of vertices of maximum degree, DOI 10.1002/jgt.3190140211",
    "D. Cariolaro, A. J. W. Hilton, An application of Tutte’s Theorem to 1-factorization of regular graphs of high degree, DOI 10.1016/j.disc.2008.05.046"
  ],
  "new_relative_to": "The all-order coefficient (√7−1)/2 of Chetwynd–Hilton and independently Niessen–Volkmann is replaced by (1+√5)/4. The new step rules out the remaining large-Tutte-set obstruction of Cariolaro–Hilton in this degree range."
}
```

## Phase 1 — Status as of November 30, 2026

**I found no resolution for all even orders.** Theorem 1.1.1 of Csaba, Kühn, Lo, Osthus and Treglown proves the sharper threshold \(d\ge 2\lceil n/4\rceil-1\), but assumes \(n\ge n_0\). Two preprints since the September 10 review are relevant. ([web.mat.bham.ac.uk](https://web.mat.bham.ac.uk/S.A.Lo/pub/1fact_final.pdf))

- **An all-order covering bound.** Lai, Li and Yan, arXiv:2611.24019, November 18, prove in Theorem 1.8 that at most \(2d-1\) perfect matchings suffice to **cover** the edges in the stated degree range. Their proof actually gives \(d+n/2-1\). Their odd-cut hypothesis is automatic here: if the smaller shore has size \(s\le n/2\le d\), the cut has at least \(s(d-s+1)\ge d\) edges. The distinction is that the covering matchings may overlap; the conjecture asks for exactly \(d\), which would force them to be disjoint. ([arxiv.org](https://arxiv.org/abs/2611.24019))
- **A stronger asymptotic factorization theorem.** Chen and Shan, arXiv:2611.32763, November 24, Theorem 1.1 and Corollary 1.2, give a 1-factorization for sufficiently large regular graphs with \(d\ge(1/4+\varepsilon)n\) and no \(d\)-overfull vertex set. This strengthens the large-order theory, not the all-order conclusion. Their AI statement credits ChatGPT with assistance on technical details and manuscript revision, and attributes the proof strategy to the authors. ([arxiv.org](https://arxiv.org/abs/2611.32763))

I searched both spellings of *1-factorization*, the overfull conjecture, perfect-matching covers, papers citing the 2016 memoir, and the OpenAI mathematics manuscript index. The strongest prior **all-order, degree-only** factorization bound I found was \(d\ge(\sqrt7-1)n/2\); the November 18 preprint also identifies this as the boundary of the general all-order result. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

## Phase 2 — An improved all-order degree bound

**Theorem.** Let \(G\) be a simple \(d\)-regular graph on \(n\) vertices, with \(n\) even. If
\[
d\ \ge\ \frac{1+\sqrt5}{4}\,n,
\]
then \(G\) has a 1-factorization.

The idea is to use the maximum number \(p\) of common nonneighbors of two vertices **twice**. In the Cariolaro–Hilton reduction, a larger \(p\) means that fewer matchings can be deleted in constructing an obstruction. Conversely, their remaining obstruction has a large set spanning very few surviving edges. Counting pairs of common nonneighbors inside that set forces \(p\) to be large. The two inequalities give the new coefficient. ([personal.reading.ac.uk](https://www.personal.reading.ac.uk/~smshiltn/papers/webtutte.pdf))

### 1. The obstruction supplied by Cariolaro–Hilton

Suppose \(G\) is a counterexample to the theorem. Write
\[
n=2m,\qquad \lambda=d/n,\qquad r=n-d,\qquad
p=\max_{v\ne w}|N_{\bar G}(v)\cap N_{\bar G}(w)|,\qquad Q=2r-p.
\]

We use Lemmas 1–2 and Theorem 6 of Cariolaro–Hilton. Here is the precise input, with \(n\) denoting the **total** order. There is a graph \(H\) of even order \(2h=n-a\), obtained from \(G\) by deleting \(a\) vertices and the edges of \(b\) matchings. It has a set \(S\) such that
\[
s:=|S|\ge\delta(H),\qquad \operatorname{odd}(H-S)\ge s+2.
\tag{1}
\]
Theorem 6 applies because \(\lambda\ge(1+\sqrt5)/4>4/5>\lambda_*\), where their threshold is \(\lambda_*\approx0.785\). The \(+2\) in (1) follows from the parity of the order of \(H\). ([personal.reading.ac.uk](https://www.personal.reading.ac.uk/~smshiltn/papers/webtutte.pdf))

For clarity, the deletion bounds matter here, including their additive constants. In their notation \(H=G_t^{**}\), where
\[
q\le Q-3,\qquad q+2\le(1-\lambda^2)n,\qquad
t\le q-3,\qquad b=t+1,\qquad a\le q-t+2.
\]
Indeed, the deleted matchings are \(M_0,F_1,\ldots,F_t\); the deleted vertices are \(w,\xi_{t+1}\) and at most \(q-t\) endpoints of the next prescribed matching. Thus \(a+b\le q+3\le Q\) and \(b\le Q-5\). Averaging these last two bounds gives \(a/2+b+2\le Q\). Also, each deleted matching costs at most one in degree, so
\[
\delta(H)\ge d-a-b\ge d-q-3
\ge(\lambda^2+\lambda-1)n-1.
\tag{2}
\]
This is the full input from their reduction. ([personal.reading.ac.uk](https://www.personal.reading.ac.uk/~smshiltn/papers/webtutte.pdf))

### 2. Counting common nonneighbors on the far side of \(S\)

Put \(U=V(H)\setminus S\) and \(u=h-s\), so \(|U|=h+u\). By (1), \(u\ge1\). Since \(\lambda\ge4/5\) and \(h\le n/2\), (2) gives
\[
s\ge \frac{11}{25}n-1\ge\frac67h-1,
\qquad\text{hence}\qquad 7(u-1)\le h.
\tag{3}
\]

The graph \(H[U]\) has at least \(s+2\) components. Among graphs on \(|U|\) vertices with at least this many components, the edge count is maximized by putting all possible edges in one component and leaving the others singletons. Consequently
\[
e(H[U])\le \binom{|U|-(s+2)+1}{2}=\binom{2u-1}{2}.
\]
In particular, its average degree is at most
\[
\frac{(2u-1)(2u-2)}{h+u}
\le\frac{4u(u-1)}{h+u}\le\frac u2,
\tag{4}
\]
where the last inequality uses \(8(u-1)\le h+u\) from (3).

Now define
\[
x=m-Q=m-2r+p.
\]
We have \(x>0\), since \(r<m/2\). Two further bounds are useful:
\[
h-b-2=m-(a/2+b+2)\ge x,\qquad x<r.
\tag{5}
\]
For the second, \(d-Q\le\delta(H)\le s<h\le m\), so \(m-Q<2m-d=r\).

Let \(J=\bar G[U]\), and let \(k\) be its average degree. Restoring the \(b\) deleted matchings adds at most \(b\) to the average degree on \(U\). By (4) and (5),
\[
k\ge |U|-1-b-u/2=h+u/2-b-1
\ge x+u/2+1.
\]

Count length-two paths in \(J\) by their unordered pair of endpoints. Each pair has at most \(p\) common neighbors, so convexity gives
\[
p\binom{|U|}{2}
\ \ge\ \sum_{v\in U}\binom{d_J(v)}2
\ \ge\ \frac{|U|\,k(k-1)}2.
\]
It follows that
\[
p\ge \frac{(k-1)^2}{|U|}
\ge \frac{(x+u/2)^2}{h+u}
\ge \frac{x^2}{h}
\ge \frac{x^2}{m}.
\tag{6}
\]
The penultimate inequality uses \(0<x\le h\): after cross-multiplication the difference is \(ux(h-x)+hu^2/4\ge0\).

### 3. The contradiction

By (5), \(0<x<r<m/2\). The function \(y-y^2/m\) is strictly increasing on this interval. Since \(x-p=m-2r\), (6) implies
\[
m-2r=x-p\le x-\frac{x^2}{m}
<r-\frac{r^2}{m}.
\]
Hence
\[
r^2-3mr+m^2<0,
\qquad\text{so}\qquad
\frac rm>\frac{3-\sqrt5}{2}.
\]
But then
\[
\frac dn=1-\frac{r}{2m}<\frac{1+\sqrt5}{4},
\]
contrary to the hypothesis. This proves the theorem. \(\square\)

**Remaining gap.** The argument excludes every degree at or above \(0.80901699\ldots\,n\), with no lower bound on \(n\). It does not exclude a counterexample with \(n/2\le d<(1+\sqrt5)n/4\) below the order cutoff of Csaba et al.; that is where the full conjecture remains unresolved. ([web.mat.bham.ac.uk](https://web.mat.bham.ac.uk/S.A.Lo/pub/1fact_final.pdf))