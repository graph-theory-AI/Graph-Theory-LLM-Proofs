```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "A weighted count of stacked triangulations gives f(n) >= [log(10/3)/log(7/3)] n - O(log n), raising the lower-bound coefficient from 1.293... to 1.42095... without settling linearity.",
  "would_publish": true,
  "caveats": "The new lower bound is still linear, and it does not improve Gordon's near-linear upper bound.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Taylor Gordon, Almost Linear Universal Point Sets for Planar Graphs, arXiv:2609.10916, Theorems 1.1 and 5.1",
    "Manfred Scheucher, Hendrik Schrezenmaier, Raphael Steiner, A Note On Universal Point Sets for Planar Graphs, arXiv:1811.06482, Theorem 1 and Lemma 4",
    "Michael J. Bannister, Zhanpeng Cheng, William E. Devanny, David Eppstein, Superpatterns and Universal Point Sets, arXiv:1308.0403, DOI:10.7155/jgaa.00318"
  ],
  "new_relative_to": "Scheucher, Schrezenmaier and Steiner's (1.293... - o(1))n lower bound, already valid for stacked triangulations. The improved coefficient also holds for stacked triangulations with no prescribed outer face."
}
```

## Phase 1 — Status as of November 30, 2026

**The problem has advanced since the review, but I found no resolution of the \(O(n)\) question.** Taylor Gordon’s September 10, 2026 preprint gives
\[
f(n)\le n\exp\!\bigl(O(\sqrt{\log n})\bigr)=n^{1+o(1)}
\]
for **all** planar graphs. This is Theorem 1.1; Theorem 5.1 constructs the superpattern used in the proof. It improves the quadratic bound of Bannister, Cheng, Devanny and Eppstein. Gordon credits GPT-6 Astra with assistance in developing the construction and proof. ([arxiv.org](https://arxiv.org/html/2609.10916v1))

I searched for later work by Gordon’s title and arXiv ID, for improved superpatterns, and for lower bounds citing the stacked-triangulation result; I also checked the OpenAI math index. The strongest prior lower bound I found was Scheucher, Schrezenmaier and Steiner’s \((\alpha-o(1))n\), where \(\alpha=1.293\ldots\) satisfies \(\alpha^\alpha/(\alpha-1)^{\alpha-1}=2\). The known superlinear lower bound for superpatterns does **not** transfer to point sets: the reduction goes only in the other direction. ([arxiv.org](https://arxiv.org/pdf/1811.06482))

## Phase 2 — An improved lower bound

**Theorem.** Let \(f_s(n)\) be the minimum size of a point set universal for the \(n\)-vertex stacked triangulations, with no prescribed embedding or outer face. Then
\[
\boxed{\displaystyle
 f(n)\ \ge\ f_s(n)\ \ge\
 \frac{\log(10/3)}{\log(7/3)}\,n-O(\log n).
}
\]
In particular, \(1.42n\) points are insufficient for all sufficiently large \(n\).

The improvement comes from counting **distinct extensions of a drawing**, rather than injections of all the remaining labels. For example, if a triangular face contains ten unused points but receives just one new vertex, those ten placements give only one labeled graph extension. The argument below exploits this loss without making any assumption about how the point set is distributed among the faces.

### 1. Count extensions face by face

Start with \(K_4\) on \([4]\), and successively insert vertex \(i\) into a face of the current spherical triangulation, joining it to the three corners. Write \(\mathcal T_t\) for the resulting labeled graphs on \([t]\). A graph in this family determines its history by restriction to successive label prefixes. Since there are \(2i-4\) faces at size \(i\),
\[
|\mathcal T_t|=2^{t-4}(t-3)!.
\]
Also, any fixed injection of \([t]\) into a point set realizes at most one member of \(\mathcal T_t\): at each step the point of the new vertex determines the face, and thus its three neighbors, if insertion is possible at all. These are the counting and uniqueness facts used in the earlier lower bound. ([arxiv.org](https://arxiv.org/pdf/1811.06482))

Fix \(4\le t\le n\), put \(k=n-t\), and consider one of the \(F=2t-4\) faces of a prefix. If a specified set of \(j\) later labels goes into this face and its descendants, the number of abstract local histories is
\[
h_j=1\cdot3\cdots(2j-1),\qquad
d_j:=\frac{h_j}{j!}=2^{-j}\binom{2j}{j},
\]
with \(h_0=d_0=1\). Indeed, after \(i\) local insertions there are \(2i+1\) descendant faces to choose from.

Take finitely supported nonnegative weights \(w_j\), with \(w_0=1\), and set
\[
A(z)=\sum_{j\ge0}w_jd_jz^j.
\]
Give a continuation weight \(\prod_f w_{j_f}\), where \(j_f\) is the number of later labels assigned to prefix face \(f\). For any fixed abstract prefix, the total weight of its continuations is exactly
\[
k!\,[z^k]A(z)^F. \tag{1}
\]
The multinomial factor assigns the labels to the faces; within each face their insertion order is already fixed by the labels.

Now fix a **geometric** prefix placement. If a face contains \(r\) unused candidate points, the number of realizable local histories for a specified set of \(j\) labels is at most
\[
\min\{h_j,(r)_j\}
=j!\min\!\left\{d_j,\binom rj\right\}, \tag{2}
\]
where \((r)_j\) is the falling factorial, taken as zero for \(j>r\). The second bound holds because each ordered injection into the face determines at most one local history. This also applies to the unbounded face: the point and the existing segments still determine the face of each insertion. Unused points lying on prefix edges cannot participate in any continuation, since those edges persist.

Suppose the weights satisfy the following inequality for every integer \(r\ge0\):
\[
\sum_{j\ge0}w_j\min\!\left\{d_j,\binom rj\right\}\le 2^r. \tag{3}
\]
If \(r_f\) denotes the supply of points in face \(f\), (2) and the multinomial count show that the total continuation weight realizable from this placement is at most
\[
k!\prod_f\left(\sum_j w_j\min\!\left\{d_j,\binom{r_f}j\right\}\right)
\le k!2^{m-t}, \tag{4}
\]
where \(m\) is the size of the point set. In the first bound we have dropped the restriction \(\sum_f j_f=k\), which only increases the product.

If the set is universal for stacked triangulations, every labeled history has some realization: universality for its underlying unlabeled graph suffices. There are at most \((m)_t\) prefix placements, each supporting at most one abstract prefix. Comparing (1) and (4) and canceling \(k!\) gives
\[
2^{t-4}(t-3)!\,[z^{n-t}]A(z)^{2t-4}
\le (m)_t\,2^{m-t}. \tag{5}
\]

### 2. Sum over the prefix size

Define
\[
S_n=\sum_{t=4}^n (2/3)^t[z^{n-t}]A(z)^{2t-4}.
\]
Using \((m)_t=t!\binom mt\) in (5) gives
\[
S_n\le16n^3\sum_{t=4}^n\binom mt(1/3)^t2^{m-t}
\le16n^3(7/3)^m. \tag{6}
\]
On the other hand, summing the defining series gives the exact identity
\[
\sum_{n\ge4}S_nz^n
=\frac{((2/3)z)^4A(z)^4}{1-Q(z)},
\qquad Q(z)=(2/3)zA(z)^2. \tag{7}
\]

It therefore suffices to find weights satisfying (3) and
\[
A(3/10)^2\ge5. \tag{8}
\]
Here is why this gives a bound for **every** sufficiently large \(n\), not merely a subsequence. Put \(x=3/10\); then (8) says \(Q(x)\ge1\). Write \(Q(z)=\sum_{i=1}^D q_i z^i\) and
\[
u_n=x^n[z^n](1-Q(z))^{-1}.
\]
All \(u_n\) are positive because \(q_1>0\). For \(n\ge D\),
\[
u_n=\sum_{i=1}^D q_ix^i u_{n-i},
\qquad \sum_{i=1}^D q_ix^i\ge1.
\]
Induction gives \(u_n\ge\min_{0\le i<D}u_i>0\). The numerator of (7) has nonnegative coefficients and a positive degree-four coefficient. Consequently \(S_n\ge c(10/3)^n\) for an absolute \(c>0\). Comparing with (6) yields
\[
m\log(7/3)\ge n\log(10/3)-3\log n-O(1).
\]

### 3. Exact weight certificate

The following weights satisfy (3) and (8):
\[
4(w_0,\ldots,w_{18})=
(4,4,8,12,14,16,34,31,40,64,84,76,112,160,200,200,256,256,320),
\]
with \(w_j=0\) thereafter. Only \(0\le r\le22\) need to be checked individually in (3), since its left side is at most \(A(1)<2^{23}\). Here is the complete rational-arithmetic verification:

```python
from fractions import Fraction as F
from math import comb

v = [4,4,8,12,14,16,34,31,40,64,84,76,112,160,200,200,256,256,320]
w = [F(a, 4) for a in v]
J = range(len(w))
d = [F(comb(2*j, j), 2**j) for j in J]

for r in range(23):
    assert sum(w[j] * min(d[j], comb(r, j))
               for j in J if j <= r) <= 2**r

assert sum(w[j] * d[j] for j in J) < 2**23
x = F(3, 10)
assert sum(w[j] * d[j] * x**j for j in J)**2 > 5
```

This completes the lower-bound proof. Its coefficient is \(1.42095\ldots\); the argument does not require or imply that \(f(n)/n\) grows without bound. Thus the gap is narrower on the lower side, but a linear-size universal set remains possible.