```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For every fixed finite loopless multigraph G, its uniform parallel-edge dilations attain the fractional chromatic lower bound at a set of multiplicities with bounded gaps, and the additive error at every multiplicity is bounded by a constant depending only on G.",
  "would_publish": true,
  "caveats": "The result does not force equality at multiplicity one. Neither the gap bound nor the additive constant is uniform in G.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Amir Jafari, The List Edge-Coloring Conjecture for New Infinite Families, arXiv:2608.22895v2",
    "Jeff Kahn, Asymptotics of the list-chromatic index for multigraphs, DOI:10.1002/1098-2418(200009)17:2<117::AID-RSA3>3.0.CO;2-9",
    "Guantao Chen and Songling Shan, An Asymptotically Sharp Form of the Overfull Conjecture, arXiv:2611.32763",
    "Jonathan A. Noel, The List Total Colouring Conjecture is False, arXiv:2609.38417v2",
    "Wouter Cames van Batenburg, Jan Goedgebeur, Giuseppe Mazzuoccolo and Pietro Negrini, Counterexamples to the List Total Colouring Conjecture from any regular graph, arXiv:2611.37707"
  ],
  "new_relative_to": "On the dilations tG of a fixed G, Kahn's Theorem 1.1 gives an o(t) additive error. The result below gives O_G(1) and exact attainment on a bounded-gap set. For Jafari's complete-graph families, the multiplicity-one signed certificate yields exact attainment for a density-one set of multiplicities."
}
```

## Phase 1 — Status as of November 30, 2026

I found **an advance, but no general proof or counterexample**. Amir Jafari’s preprint, submitted August 24 and revised September 16, 2026, proves the stronger online equality for \(K_{p-1}\) and \(K_{2p}\) for every odd prime \(p\) (Theorems 1.1 and 1.2). Section 6 also treats deletion of a perfect matching and specified cyclic families of perfect matchings. What matters for the attack below is that Jafari proves **nonvanishing of a signed count**, not just existence of list colorings. ([arxiv.org](https://arxiv.org/abs/2608.22895v2))

I checked recent work citing Kahn and the OpenAI manuscript index. Chen and Shan’s November 24 overfull-conjecture preprint uses Kahn’s asymptotic list theorem in Lemma 5.14; it does not replace it by exact list equality. The AI-assisted counterexample of Noel and the November 27 generalization by Cames van Batenburg, Goedgebeur, Mazzuoccolo and Negrini concern **total** coloring. Indeed, some of the latter counterexamples are bipartite, where Galvin’s edge-list equality holds. I found no resolution of the edge conjecture in the OpenAI index. ([arxiv.org](https://arxiv.org/abs/2611.32763))

The earlier model’s case of deleting one parallel class to make the graph bipartite is already exactly Theorem 14 of Plantholt and Tipnis. I do not count it as progress. ([ajc.maths.uq.edu.au](https://ajc.maths.uq.edu.au/pdf/19/ocr-ajc-v19-p157.pdf))

## Phase 2 — Exact attainment under parallel-edge dilation

Write \(tG\) for the multigraph obtained by replacing **each individual edge** of \(G\) by \(t\) parallel copies. Every copy gets its own list; lists of parallel copies need not agree. Write \(\rho=\chi'_f(G)\) for the fractional chromatic index.

**Theorem.** For every finite loopless multigraph \(G\), there is a positive integer \(b=b(G)\) such that
\[
\chi'_\ell((bn)G)=\chi'((bn)G)=bn\rho
\tag{1}
\]
for all positive integers \(n\) outside a set of upper Banach density zero. Consequently:

1. The multiplicities \(t\) satisfying \(\chi'_\ell(tG)=\chi'(tG)=t\rho\) have bounded gaps.
2. There is a constant \(C_G\) such that, for **every** \(t\ge1\),
   \[
   \lceil t\rho\rceil\le \chi'(tG)\le \chi'_\ell(tG)\le t\rho+C_G.
   \tag{2}
   \]

Here upper Banach density zero means that the proportion of exceptions in an interval of length \(L\) tends to zero as \(L\to\infty\), uniformly over the starting point. The uniformity over intervals is what gives bounded gaps.

Kahn’s theorem gives \(\chi'_\ell(tG)=t\rho+o(t)\) for fixed nonempty \(G\), but ratio convergence does not imply even a single exact attainment. The Alon–Tuza–Voigt fractional choice theorem concerns choosing several colors from **one list** at each vertex of a graph; applied to \(L(G)\), that is the restricted version in which copies of an edge have the same list. I did not find (1) or (2) for independent lists in the literature searched. ([sites.math.rutgers.edu](https://sites.math.rutgers.edu/~jkahn/LMULTI.pdf))

### 1. A coefficient that certifies a dilation

Let \(H\) be a \(d\)-regular multigraph on an ordered set of \(2r\) vertices, with \(d\ge1\). Give every edge its own variable \(x_e\), including when edges are parallel. Define the signed perfect-matching polynomial
\[
P_H(x)=\sum_{M\text{ perfect}}\epsilon(M)\prod_{e\in M}x_e.
\]
Here \(\epsilon(M)\) is the sign obtained by listing the vertices in matched pairs, smaller endpoint first in each pair. The order of the pairs does not matter. Put
\[
a_t=\left[\prod_{e\in E(H)}x_e^t\right]P_H(x)^{td}.
\]

**Claim.** If \(a_t\ne0\), then \(tH\) is \(td\)-edge-choosable.

The coefficient counts, with signs, ordered \(td\)-tuples of perfect matchings of \(H\) using each edge exactly \(t\) times. Each tuple lifts to precisely
\[
(t!)^{|E(H)|}
\]
edge colorings of \(tH\) with named colors \(1,\ldots,td\): independently for each edge of \(H\), biject its copies with the slots in which it occurs. These lifts all have the same product of matching signs.

Here is the signed-coloring criterion, including the parallel-edge detail. For a \(k\)-regular multigraph \(J\) on \(2r\) vertices, fix an order on its edge copies and form
\[
D_J(y)=\prod_{v\in V(J)}
       \prod_{\substack{e<f\\e,f\ni v}}(y_f-y_e).
\]
Parallel pairs contribute a factor at **both** endpoints. Thus \(\deg D_J=|E(J)|(k-1)\), and \(D_J\) is nonzero on a color assignment exactly when the coloring is proper. Lagrange interpolation on \(A^{E(J)}\), with \(A=\{1,\ldots,k\}\), gives
\[
\left[\prod_e y_e^{k-1}\right]D_J
 =
 \sum_{c:E(J)\to A}
 \frac{D_J(c)}
      {\displaystyle\prod_e\prod_{u\in A\setminus\{c(e)\}}(c(e)-u)}.
\]
Only proper colorings contribute. Each uses each color \(r\) times, so the denominator is constant on the contributing terms. The numerator is a fixed nonzero magnitude times the product of the local permutation signs at the vertices. This is the quantitative Alon–Tarsi coefficient argument. ([combinatorics.org](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v21i3p43/pdf/))

To identify that product, order the half-edges first by vertex and then by edge copy. Sort each vertex’s half-edges by color, transpose the vertex-by-color array, and then within each color list the matched endpoint pairs. The transpose has fixed sign; the last operation contributes precisely the matching sign of that color. Finally sort the pairs into fixed edge-copy order, an even permutation of half-edges. The initial and final orders are fixed. Hence the product of local signs agrees, up to a coloring-independent sign, with the product of matching signs. This argument does not identify parallel copies. ([arxiv.org](https://arxiv.org/html/2608.22895v2))

It follows that \(a_t\ne0\) makes the displayed coefficient nonzero for \(J=tH\), \(k=td\). Applying the interpolation formula now on the product of the **actual** \(k\)-element lists gives a proper coloring. The finitely many color names can be embedded in \(\mathbb Q\). This proves the claim. ([combinatorics.org](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v21i3p43/pdf/))

### 2. Why some dilation has a nonzero coefficient

Suppose \(H\) has a one-factorization \(M_1,\ldots,M_d\). Consider the single integer Laurent polynomial
\[
F_H(x)=\frac{P_H(x)^d}{\prod_{e\in E(H)}x_e}.
\]
Then \(a_t=\operatorname{CT}(F_H^t)\), where \(\operatorname{CT}\) denotes the constant term.

The origin belongs to the Newton polytope of \(F_H\). Indeed, each vector
\[
d\,\mathbf1_{M_i}-\mathbf1
\]
is in its support: to obtain \(x^{d\mathbf1_{M_i}}\) in \(P_H^d\), every factor must supply \(M_i\), so this coefficient cannot cancel. The average of the displayed vectors is zero because the \(M_i\) partition \(E(H)\).

Now apply the theorem of **Duistermaat and van der Kallen**: if every positive power of a complex Laurent polynomial has zero constant term, the origin lies outside its Newton polytope. Therefore there exists \(s\ge1\) with
\[
a_s\ne0.
\tag{3}
\]
This step does **not** assume that the one-factorizations of \(H\) itself have nonzero signed sum. ([webspace.science.uu.nl](https://webspace.science.uu.nl/~kalle101/powers.pdf))

### 3. From one nonzero coefficient to almost all multiples

**Lemma.** If \(F\) is an integer Laurent polynomial with \(c=\operatorname{CT}(F)\ne0\), then
\[
\{n\ge1:\operatorname{CT}(F^n)=0\}
\]
has upper Banach density zero.

**Proof.** Constant-term sequences of powers of a Laurent polynomial have rational-diagonal generating functions, and hence satisfy linear recurrences with polynomial coefficients by Lipshitz’s diagonal theorem. By the zero-set theorem of Bell, Ghioca and Tucker, such a sequence in characteristic zero has a zero set that is a finite union of infinite arithmetic progressions and a set of upper Banach density zero. Finitely many initial indices do not matter. It remains to exclude an infinite arithmetic progression of zeros. ([arminstraub.com](https://arminstraub.com/downloads/pub/constantterms.pdf))

Fix a residue \(u\bmod m\). Choose a prime \(\ell\nmid mc\) larger than the absolute value of every coordinate of every exponent of \(F\). For any distinct nonnegative integers \(j_1<\cdots<j_k\), Frobenius gives
\[
\operatorname{CT}\!\left(F^{\ell^{j_1}+\cdots+\ell^{j_k}}\right)
\equiv
\operatorname{CT}\!\left(\prod_{i=1}^k F(x^{\ell^{j_i}})\right)
=c^k\pmod\ell.
\tag{4}
\]
For the middle constant term, a contributing tuple of exponents must satisfy \(\sum_i\ell^{j_i}v_i=0\). Divide by \(\ell^{j_1}\) and reduce modulo \(\ell\): every coordinate of \(v_1\) is divisible by \(\ell\), so \(v_1=0\). Induction forces every \(v_i=0\).

Take \(h\ge1\) with \(\ell^h\equiv1\bmod m\), take \(k\ge1\) with \(k\equiv u\bmod m\), and choose the \(j_i\) to be arbitrarily large distinct multiples of \(h\). The resulting indices in (4) lie in the prescribed residue class and have nonzero constant term. Thus no tail of any residue class consists of zeros. This proves the lemma. \(\square\)

Applying the lemma to \(F_H^s\), with \(s\) from (3), shows that \(a_{sn}\ne0\) outside an exceptional set of upper Banach density zero in \(n\). By the coefficient claim, \((sn)H\) is \(snd\)-edge-choosable there.

### 4. Passing to an arbitrary multigraph

The edgeless case is immediate. Otherwise take a rational optimal fractional edge coloring of \(G\): nonnegative weights on matchings, of total weight \(\rho\), covering each edge with total weight exactly one. Clear denominators by \(q\). The resulting \(d=q\rho\) matchings, counted with repetition, give a proper \(d\)-edge-coloring of \(qG\). Conversely, any \(k\)-edge-coloring of \(tG\) projects to matchings of \(G\) which, given weight \(1/t\) per color class, form a fractional edge coloring. In particular, \(\chi'(tG)\ge t\rho\). ([sites.math.rutgers.edu](https://sites.math.rutgers.edu/~jkahn/LMULTI.pdf))

Take two identically colored disjoint copies of \(qG\). For each vertex \(v\) and each color missing at \(v\), add an edge of that color between the two copies of \(v\). The resulting multigraph \(H\) is \(d\)-regular and its \(d\) colors are perfect matchings. Use the regular result on \(H\), and set \(b=qs\). For every nonexceptional \(n\), restriction to one original copy gives
\[
bn\rho
\ \le\ \chi'((bn)G)
\ \le\ \chi'_\ell((bn)G)
\ \le\ snd
\ =\ bn\rho.
\]
This proves (1).

A set of upper Banach density zero cannot contain arbitrarily long intervals. Thus there is an \(L=L(G)\) such that, for every \(t\), some good multiple \(bn\) lies between \(t\) and \(t+bL\). Since \(tG\subseteq (bn)G\), monotonicity gives
\[
\chi'_\ell(tG)\le bn\rho\le t\rho+bL\rho.
\]
This proves both remaining assertions. \(\square\)

### Explicit consequence of the 2026 advance

For \(H=K_{p-1}\) or \(K_{2p}\), Jafari’s signed count gives \(a_1\ne0\): the ordered coefficient is \(d!\) times the unordered signed sum. Thus **no preliminary rescaling is needed**. For either of those complete graphs, all multiplicities \(t\) outside a set of upper Banach density zero satisfy
\[
\chi'_\ell(tH)=t\bigl(|V(H)|-1\bigr).
\]
There is also an explicit family: for \(H=K_{p-1}\), this equality holds whenever the base-\(p\) digits of \(t\) are all \(0\) or \(1\). Indeed, Jafari gives \(a_1\not\equiv0\bmod p\), and the exponent coordinates of \(F_H\) lie between \(-1\) and \(p-3\), so (4) applies with \(\ell=p\). ([arxiv.org](https://arxiv.org/html/2608.22895v2))

**Why this stops short of the conjecture.** The missing step is control at a *prescribed* multiplicity, especially \(t=1\). Nonvanishing cannot simply be asserted there: for \(K_{3,3}\), the matching polynomial is, up to sign, a \(3\times3\) determinant, and swapping two rows shows that the squarefree coefficient of its cube is zero. Yet \(K_{3,3}\) is 3-edge-choosable by Galvin. Thus the coefficient is a sufficient certificate, not a necessary one; the dilation theorem gives no descent from a good multiple to \(G\). ([kostochk.web.illinois.edu](https://kostochk.web.illinois.edu/math581/galvin.pdf))