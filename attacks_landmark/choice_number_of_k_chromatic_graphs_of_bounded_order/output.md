```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For graphs of order at most 4k, the maximum choice number is within O(log k) of the conjectured value floor(3k/2); for order at most 5k, its leading term is 8k/5.",
  "would_publish": true,
  "caveats": "The exact conjecture remains open. For m=4, the argument confines any counterexample to a complete multipartite profile with only O(log k) parts of size different from four.",
  "status_check": "open",
  "status_sources": [
    "Jonathan A. Noel, Choosability of Graphs with Bounded Order: Ohba's Conjecture and Beyond, arXiv:1309.0225",
    "Jonathan A. Noel, Douglas B. West, Hehui Wu, Xuding Zhu, Beyond Ohba's Conjecture: A bound on the choice number of k-chromatic graphs with n vertices, arXiv:1308.6739",
    "H. A. Kierstead, Andrew Salmon, Ran Wang, On the choice number of complete multipartite graphs with part size four, arXiv:1407.3817",
    "Noga Alon, Problems and results in Extremal Combinatorics -- IV, arXiv:2009.12692",
    "Nandana K Vasudevan, K Somasundaram, N Narayanan, List-Coloring and Chromatic-Choosability -- A Dynamic Survey, arXiv:2606.31702"
  ],
  "new_relative_to": "For arbitrary part sizes, Noel–West–Wu–Zhu give ceilings of (5k-1)/3 at order 4k and 2k at order 5k. Kierstead–Salmon–Wang give the exact 4k target for equal parts. The bounds here cover arbitrary profiles, and give the exact 4k target whenever at least C log(k+2) parts have size different from four."
}
```

## Phase 1 — Status as of November 30, 2026

I found no post-review proof, disproof, or improved bound for this specific extremal problem. Noel’s original statements are Conjectures 5.6 and 5.8 of his thesis. The survey posted on June 30, 2026, still states the main problem as Conjecture 7.3. The relevant prior bounds I verified are Theorem 1.3 of Noel–West–Wu–Zhu and Theorem 7 of Kierstead–Salmon–Wang. Alon’s Theorem 3.2 also establishes the existence of the limiting choice-number coefficient for each fixed **equal** part size. ([arxiv.org](https://arxiv.org/pdf/1309.0225))

I searched the two key paper titles and citing literature, arXiv searches for Noel’s extremal conjecture and for choice number at order \(4k\), and AI-result searches including the `openai/math` manuscript index. Two recent hits concern different questions: Noel’s AI-assisted counterexample is to the **Partial List Colouring Conjecture**, and the November 20 paper of Allred et al. concerns **enumerating** list colourings of graphs with small parts. Neither gives the comparison asked for here. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

## Phase 2 — Bounds for arbitrary part sizes

Write
\[
M_m(k)=\max\{\operatorname{ch}(G):\chi(G)=k,\ |V(G)|\le mk\},
\qquad q_k=\lfloor 3k/2\rfloor.
\]

**Theorem.** There is an absolute constant \(C\) such that:

1. \(q_k\le M_4(k)\le q_k+O(\log(k+2))\).
2. If \(G\) has at most \(4k\) vertices and has a proper \(k\)-colouring in which at least \(C\log(k+2)\) nonempty classes have size different from four, then \(\operatorname{ch}(G)\le q_k\).
3. \(M_5(k)=(8/5+o(1))k\), and \(\operatorname{ch}(K_{5*k})=(8/5+o(1))k\), as \(k\to\infty\).

The key point for \(m=4\) is a **strict saving** on the graph formed by the non-four classes. The saving holds even when every oversized class has size five and is offset by just one class of size three. It does not require the shortfall to be large relative to the number of oversized classes.

We may add all edges between different classes of a proper colouring. It therefore suffices throughout to prove upper bounds for complete multipartite graphs.

### 1. From weighted set covers to list colourings

Let \(\gamma_s\) be the worst integrality gap of weighted set cover on an \(s\)-element ground set. Thus, for a covering family \(\mathcal F\) with nonnegative costs \(w_S\), compare the minimum integral cover cost with
\[
\min\left\{\sum_{S\in\mathcal F} w_Sx_S:
  x_S\ge0,\quad \sum_{S\ni v}x_S\ge1\ \text{for every }v\right\}.
\]
Take the supremum of the ratio over instances of positive fractional optimum. If the fractional optimum is zero, there is also a zero-cost integral cover.

**Bounded-part lemma.** Fix \(B\). Uniformly over \(1\le s_i\le B\),
\[
\operatorname{ch}(K_{s_1,\ldots,s_r})
   \le \sum_{i=1}^r\gamma_{s_i}+o_B(r).
\tag{1}
\]

**Proof.** Put \(A=\sum_i\gamma_{s_i}\), fix \(\varepsilon>0\), and truncate all lists to size \(t=\lceil A+\varepsilon r\rceil\). Within part \(i\), the *type* of a colour is the subset of vertices whose lists contain it. Write \(n_{i,S}\) for the number of colours of nonempty type \(S\).

Discard, locally in each part, types of multiplicity less than \(\delta r\), where \(2^B\delta\le\varepsilon/2\). Every vertex retains at least
\[
T=t-2^B\delta r\ge A+\varepsilon r/2
\]
colours. Consequently \(x_S=n_{i,S}/T\), on the retained types, is a fractional set cover of part \(i\).

There is a distribution on integral covers of this part such that
\[
\Pr(S\text{ is selected})\le \gamma_{s_i}x_S
\quad\text{for every retained type }S.
\tag{2}
\]
Indeed, the convex hull of the incidence vectors of integral covers, plus the nonnegative orthant, contains \(\gamma_{s_i}x\). Otherwise a separating nonnegative cost vector \(w\) would give minimum integral cost greater than \(\gamma_{s_i}w\cdot x\), contrary to the definition of \(\gamma_{s_i}\).

Sample these covers independently across parts. Each selected type creates one slot needing one colour of that type. Give its \(n_{i,S}\) candidate colours fractional load \(1/n_{i,S}\) each. For a fixed colour \(c\), its expected total load is at most \(A/T\) by (2). This is bounded away from one for fixed \(B,\varepsilon\): indeed \(\gamma_s\le s\), by covering the elements separately. The contributions from the \(r\) parts are independent and each is at most \(1/(\delta r)\). Hoeffding’s inequality therefore bounds the probability that the load exceeds one by \(\exp(-\Omega_{B,\varepsilon}(r))\). There are at most \(Brt=O_{B,\varepsilon}(r^2)\) colours, so some outcome has every load at most one. ([cs.rpi.edu](https://www.cs.rpi.edu/academics/courses/spring06/random/hoefding.pdf))

Now every collection of slots sends its full unit load per slot into its candidate colours, each of capacity one. This is Hall’s condition. Match the slots to distinct colours. The matched types cover each part, so every vertex can use a matched colour from its list. This proves (1). \(\square\)

In fact this identifies Alon’s balanced-part limit:
\[
\lim_{k\to\infty}\frac{\operatorname{ch}(K_{s*k})}{k}=\gamma_s.
\tag{3}
\]
Only the lower bound remains after (1). Take any weighted instance on \(s\) points with fractional optimum normalized to one, optimal vector \(x\), and integral optimum \(z\). For \(t=\lfloor(z-\varepsilon)k\rfloor\), create \(\lceil t x_S\rceil\) colours of type \(S\), each of price \(w_S\), using the **same** colours and types in every part. Each list has size at least \(t\). The whole palette costs at most \(t+\sum_S w_S<kz\) for sufficiently large \(k\). But a colouring would use colours of cost at least \(z\) in every part, with no colour used in two parts. Taking the supremum over instances proves (3). Alon’s prior result establishes existence of this limit; the set-cover description is what is useful here. ([web.math.princeton.edu](https://web.math.princeton.edu/~nalon/PDFS/extremal4.pdf))

### 2. The set-cover estimates

The estimates we need are
\[
\begin{array}{c|ccccccccc}
s&1&2&3&4&5&6&7&8&9\\ \hline
\gamma_s\le b_s&1&1&4/3&3/2&8/5&5/3&9/5&19/10&2 .
\end{array}
\tag{4}
\]

Here is a proof including the finite arithmetic check. The first two entries follow directly: on two points one can use the set containing both points or cover them separately, and fractional mixing cannot improve on the cheaper option.

For \(3\le s\le9\), normalize fractional optimum to one and choose an optimal basic solution \(x\). It has at most \(s\) positive coordinates, since there are only \(s\) covering constraints. If the full ground set has a positive coordinate, its cost is one by complementary slackness, and we are done. Otherwise every set in the support has size \(r<s\).

Select such a set \(S\) outright. On the remaining \(s-r\) points there is a fractional cover of cost at most \(1-w_Sx_S\), obtained by deleting that coordinate. Thus the integral optimum \(z\) satisfies, with \(b=b_{s-r}\),
\[
z\le b+(1-bx_S)w_S.
\tag{5}
\]
Set \(R=s(s-2)\) and \(a=(s-1)r\). The entries of (4) satisfy
\[
R(b_s-b)\ge(\sqrt a-\sqrt b)^2
\qquad(1\le r<s).
\tag{6}
\]
For reproducibility, all 35 inequalities in (6) can be checked without floating-point arithmetic:
```python
from fractions import Fraction as F
b = [0, 1, 1, F(4,3), F(3,2), F(8,5), F(5,3), F(9,5), F(19,10), 2]
for s in range(3, 10):
    for r in range(1, s):
        a, u = (s-1)*r, b[s-r]
        d = a + u - s*(s-2)*(b[s]-u)
        assert max(0, d)**2 <= 4*a*u
```

If \(z>b_s\), (5) gives \(1-bx_S>0\) and
\[
w_Sx_S>
\frac{(b_s-b)x_S}{1-bx_S}
\ge \frac{(s-1)r x_S-1}{s(s-2)}.
\]
The last inequality follows from (6) and the identity
\[
(\sqrt a-\sqrt b)^2x-(ax-1)(1-bx)=(1-\sqrt{ab}\,x)^2.
\]
Sum over the support. Since \(\sum_S |S|x_S\ge s\) and the support has size at most \(s\), the sum on the right is at least one. This contradicts \(\sum_S w_Sx_S=1\), proving (4).

Two consequences will handle arbitrarily large parts. First,
\[
\gamma_s\le (s+11)/10\qquad(s\ge1).
\tag{7}
\]
The table covers \(s\le9\). For \(s\ge10\), some support set of size \(r\) has cost at most \(r/s\), since \(\sum_S |S|x_S\ge s\). Select it. If \(r<s\), the remaining fractional optimum is at most one, so induction gives total cost at most
\[
r/s+(s-r+11)/10\le(s+11)/10.
\]
If \(r=s\), that set alone suffices.

Second, \(\gamma_{100}\le H_{100}<10\). Indeed, with \(u\) points still uncovered, the same averaging argument finds a set covering \(d>0\) of them at cost at most \(d/u\). Summing these costs gives at most \(H_{100}\).

It follows that any part of size \(s\) can be split into pieces of size at most 100 whose **sum of \(\gamma\)-values** is at most
\[
f(s)=\min\left\{\frac{s+5}{6},\frac{s+11}{10}\right\}
     =\frac{s+5}{6}-\frac{(s-4)_+}{15}.
\tag{8}
\]
For \(s\le4\), use (4) without splitting. For \(s>4\), take pieces of size 100 and one remainder if necessary. Each full piece costs at most \(100/10\), and only the remainder needs the additive \(11/10\) in (7). Splitting a part merely adds edges, so an upper bound after splitting is valid for the original graph.

### 3. Order \(5k\)

Apply (1) to the pieces from (8). There are between \(k\) and \(5k\) pieces, so the error is uniformly \(o(k)\). For \(n\le5k\) this gives
\[
\operatorname{ch}(G)
 \le \sum_{i=1}^k f(s_i)+o(k)
 \le \frac{n+11k}{10}+o(k)
 \le \frac85k+o(k).
\]
The matching lower bound already holds for \(K_{5*k}\), by Construction 1.4 of Noel–West–Wu–Zhu. This proves assertion 3. Also, (3)–(4) give the balanced limit \(5/3\) for part size six: for either \(s=5\) or \(6\), the \(s\) unit-cost complements of singletons have integral optimum two and fractional optimum \(s/(s-1)\). ([arxiv.org](https://arxiv.org/pdf/1308.6739))

### 4. Order \(4k\): why only logarithmically many exceptional parts remain

Call a part *exceptional* if its size is not four. Let \(U\) be the graph on the \(h\) exceptional parts. It has at most \(4h\) vertices. Write
\[
D=\sum_{s_i<4}(4-s_i),\qquad E=\sum_{s_i>4}(s_i-4).
\]
Then \(D\ge E\). The number of short parts is at most \(D\), and the number of long parts is at most \(E\), so \(D\ge h/2\). By (8),
\[
\sum_{i:\,s_i\ne4} f(s_i)
=\frac32h-\frac{D-E}{6}-\frac E{15}
\le \frac32h-\frac h{30}.
\]
After splitting there are at most \(4h\) pieces. Thus (1) yields, uniformly for sufficiently large \(h\),
\[
\operatorname{ch}(U)\le(3/2-\eta)h,\qquad \eta=1/60.
\tag{9}
\]

Now give every vertex a list of size exactly \(q_k\). Reserve each palette colour independently for \(U\) with probability chosen so that the expected number of reserved colours in each list is
\[
\mu=(3/2-\eta/2)h.
\]
This probability is at most one for sufficiently large \(h\). By the binomial Chernoff bound, the probability that a given list deviates from \(\mu\) by more than \(\eta h/4\) is at most \(2e^{-c h}\) for an absolute \(c>0\). Hence, if \(h\ge C\log(k+2)\) with \(C\) sufficiently large, some reservation meets this tolerance on all at most \(4k\) lists. ([cs.rpi.edu](https://www.cs.rpi.edu/academics/courses/spring06/random/hoefding.pdf))

Every list in \(U\) then has enough reserved colours by (9). Every list in a four-part loses at most \((3/2-\eta/4)h\) colours. For sufficiently large \(h\), this is at most
\[
q_k-q_{k-h}\ge 3h/2-1/2.
\]
Consequently the four-parts can be coloured from the unreserved colours by Kierstead–Salmon–Wang’s exact theorem, while \(U\) uses only reserved colours. This proves assertion 2. ([arxiv.org](https://arxiv.org/pdf/1407.3817))

Finally, if \(h<C\log(k+2)\), split each exceptional part into singletons. There are at most \(4h\) such vertices, so the whole graph embeds in \(K_{4*(k+3h)}\). Its choice number is therefore at most \(q_{k+3h}=q_k+O(\log(k+2))\). The lower bound \(M_4(k)\ge q_k\) is attained by the balanced graph. ([arxiv.org](https://arxiv.org/pdf/1407.3817))

**Remaining gap.** For \(m=4\), the unresolved profiles thus have a core of four-parts and only \(O(\log k)\) other vertices. The reservation argument does not remove the last additive error there: when \(h\) is small, its saving on the exceptional parts does not guarantee simultaneous control of all the core lists. For \(m=5\), the leading coefficient is sharp, but the exact finite comparison is still undecided.