```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The root limit remains open; I obtain the local bound r(k+1,k+1) < 23.552 r(k,k) for all sufficiently large k.",
  "would_publish": false,
  "caveats": "This bounds consecutive terms, not the exponential base. The smallest global upper bound I found is a November 2026 announcement, not a paper I could audit.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Joel Spencer, Ramsey’s theorem—A new lower bound, DOI 10.1016/0097-3165(75)90071-0",
    "Marcelo Campos, Simon Griffiths, Robert Morris and Julian Sahasrabudhe, An exponential improvement for diagonal Ramsey, arXiv:2303.09521",
    "Parth Gupta, Ndiamé Ndiaye, Sergey Norin and Louis Wei, Optimizing the CGMS upper bound on Ramsey numbers, arXiv:2407.19026v2",
    "Zhipeng Lu and Sichen Wang, Retained-Set Descent for Diagonal Ramsey Numbers, arXiv:2609.14525",
    "Zhipu Zhao, William Booth-Clibborn and Casper Schwahn, A (3.49...)^k bound for diagonal Ramsey numbers, October 8, 2026, GitHub: w2ll2am/diagonal-ramsey",
    "EvolvingPrograms, An eventual diagonal Ramsey bound, GitHub: EvolvingPrograms/DiagonalRamsey, theorem eventual_diagonal_bound",
    "Quantavane, R(k,k) ≤ (3.4827 + o(1))^k: a record diagonal Ramsey bound, November 19, 2026, research announcement; no arXiv ID or DOI located",
    "Robert J. Betts, A nonconstructive Proof to show the Convergence of the n-th root of diagonal Ramsey Number r(n,n), arXiv:1208.4618v9; claimed proof has a gap"
  ],
  "new_relative_to": "Conlon–Fox–Sudakov, Short proofs of some extremal results III, arXiv:1910.08661, Lemma 5.5 and the following remark, give an unspecified absolute bound for consecutive diagonal ratios. I give an explicit eventual factor and sharpen the mixed-neighborhood coefficient in Wigderson, Ramsey numbers upon vertex deletion, DOI 10.1002/jgt.23093, Lemma 4.1."
}
```

## Phase 1 — Status as of November 30, 2026

Write \(R_k=r(k,k)\). **I found advances on the upper bound for \(\limsup R_k^{1/k}\), but no proof that the limit exists or fails to exist.** The diagonal lower bound I found still has exponential base \(\sqrt2\). The recent lower bounds for \(r(k,Ck)\) with \(C>1\) do not improve that base at \(C=1\). ([cs.umd.edu](https://www.cs.umd.edu/~gasarch/COURSES/752/S25/slides/spencerLBR.pdf))

The upper-bound trail goes substantially beyond the review:

| Source | What the source establishes or claims |
|---|---|
| Gupta–Ndiaye–Norin–Wei, Theorem 1 | The review’s approximate \(3.799\) is \(4e^{-0.14/e}=3.7992\ldots\), with \(R_k\le (4e^{-0.14/e})^{k+o(k)}\). ([arxiv.org](https://arxiv.org/html/2407.19026v2)) |
| Lu–Wang, September 13, 2026, Theorem 1 | \(R_k\le 3.69507^k\) eventually. Their lower bound on an *optimal exponent* is for their specified proof method, not for \(R_k\). ([arxiv.org](https://arxiv.org/html/2609.14525v1)) |
| Zhao–Booth-Clibborn–Schwahn, October 8, 2026; then EvolvingPrograms | The first manuscript gives \(3.4986238^k\) eventually. The subsequent public Lean development states \(3.49135655^k\) eventually. I inspected the theorem statement, not an independent rebuild. ([raw.githubusercontent.com](https://raw.githubusercontent.com/w2ll2am/diagonal-ramsey/main/preprint/main.tex)) |
| Quantavane, November 19, 2026 | The smallest base I found: the announcement claims \(\limsup R_k^{1/k}\le 3.4826255125\). It describes exact certificate checks and says the paper is in preparation. I distinguish this claim from the publicly inspectable proofs above. ([quantavane.com](https://quantavane.com/major-results/diagonal-ramsey-upper-bound/)) |

I also checked two apparent routes to a different status. The OpenAI result on consecutive Ramsey numbers fixes one clique parameter and lets the other tend to infinity; it is not a diagonal limit theorem. Betts’s preprint does claim diagonal convergence, but Corollary 2.1 passes from vanishing **adjacent** differences in (29) to the Cauchy condition for **arbitrary** pairs in (30)–(31). That inference is invalid. The alternative argument in Theorem 2.2 likewise treats infinitely many visits to a neighborhood as convergence. ([github.com](https://github.com/openai/math/blob/main/overview.tex))

## Phase 2 — A bound on consecutive diagonal terms

The partial result is
\[
\boxed{\displaystyle
R_{k+1}\le 2+\frac{2093^2}{93\cdot 2000}(R_k-1)
       <23.552\,R_k\qquad\text{for all sufficiently large }k.}
\tag{1}
\]
The point is not to iterate \(23.552^k\), which would be a poor global bound. It is to bound an individual jump even when \(R_k\) is much smaller than its known upper bound. Conlon, Fox and Sudakov proved \(R_{k+1}=O(R_k)\); their remark after Lemma 5.5 does not specify the constant. The proof below uses one off-diagonal estimate from Lu–Wang, but does not depend on either November announcement. ([people.math.ethz.ch](https://people.math.ethz.ch/~sudakovb/essays-in-combinatorics3.pdf))

### 1. Transferring an off-diagonal bound through the edge density

Use natural logarithms, and put \(H(x)=-x\log x-(1-x)\log(1-x)\). Suppose that for each \(k\) under consideration there is a coloring on \(N_k\) vertices with no monochromatic \(K_{k+1}\) and red edge density at most \(p\). For fixed \(0<p<s<1\), I claim that
\[
\limsup_{k\to\infty}\frac1k
\log\frac{N_k}{r(k+1,\lfloor sk\rfloor+1)}
\le H(p)-sH(p/s).
\tag{2}
\]
This holds along subsequences as well. In particular, for \(p=1/2\) it applies to **every** diagonal critical coloring, by naming the sparser color red.

Fix \(p<q<\theta<s\), and abbreviate \(N=N_k\). It suffices to consider \(N>k^2\); smaller orders contribute at most zero to the normalized log ratio. Choose a vertex set \(U\) maximizing
\[
q\binom{|U|}{2}-e_R(U).
\]
Writing \(M=|U|\), comparison with the full vertex set gives
\[
q\binom M2\ge(q-p)\binom N2,
\]
so \(M=\Omega_{p,q}(N)\). Comparison with \(U\setminus\{u\}\) gives \(d_R(u,U)\le q(M-1)\) for every \(u\in U\).

Let \(A\) be a largest blue clique in \(U\). Label its vertices by distinct elements of \([k]\), which is possible since \(|A|\le k\). For each \(v\in U\setminus A\), let \(D_v\subseteq[k]\) be the labels of its red neighbors in \(A\). Then
\[
\frac{1}{M-|A|}\sum_{v\in U\setminus A}|D_v|
 \le \frac{|A|q(M-1)}{M-|A|}
 \le (q+o(1))k.
\]
Consequently a positive fraction of \(U\setminus A\) has \(|D_v|\le t=\lfloor\theta k\rfloor\).

Choose a uniform \(j\)-subset \(T\) of \([k]\), where \(j=\lfloor sk\rfloor\). Each of those vertices has probability at least \(\binom jt/\binom kt\) of satisfying \(D_v\subseteq T\). But the set of **all** vertices satisfying this condition outside \(A\) has size less than \(r(k+1,j+1)\): it has no red \(K_{k+1}\), and a blue \(K_{j+1}\) could be joined to all vertices of \(A\) whose labels lie outside \(T\). At most \(j\) vertices of \(A\) would be lost, contradicting maximality of its size.

Taking expectations therefore gives
\[
c_{p,q,\theta}N\frac{\binom jt}{\binom kt}<r(k+1,j+1)
\]
for all sufficiently large \(k\), with \(c_{p,q,\theta}>0\). Stirling’s formula followed by \(\theta\downarrow p\) proves (2).

### 2. A density threshold for diagonal critical colorings

Set
\[
s=\frac{93}{2000},\qquad p=\frac{s}{1+s}=\frac{93}{2093}.
\]
I claim that, for all sufficiently large \(k\), **both** colors have density greater than \(p\) in every coloring on \(R_{k+1}-1\) vertices avoiding a monochromatic \(K_{k+1}\).

Here is where the post-review result enters. Lu–Wang’s equations (3)–(4) give the continuous off-diagonal exponent
\[
f(s)=h(s)+se^{-s}P(s),\qquad
h(s)=(1+s)\log(1+s)-s\log s.
\]
At the chosen \(s\), their rational source table gives \(P(s)<-2/5\). This is an actual tabulated node, not an interpolation or a plotted value. ([arxiv.org](https://arxiv.org/html/2609.14525v1))

If the density claim failed infinitely often, apply (2) along those indices, naming the sparse color red. Since \(p/s=1-p\) and \(h(s)=(1+s)H(p)\), it gives
\[
\limsup\frac{\log(R_{k+1}-1)}{k}
\le 2H(p)+se^{-s}P(s)
\le 2H(p)-\tfrac25s(1-s)
<\tfrac12\log 2.
\tag{3}
\]
This contradicts the Erdős lower bound. ([cs.umd.edu](https://www.cs.umd.edu/~gasarch/COURSES/752/S25/slides/spencerLBR.pdf))

For reproducibility, the two strict numerical comparisons in this argument can be checked using only integers and the file `data/source.json` from Lu–Wang. The last assertion checks the slightly stronger inequality \(e^{2H(p)}/(1+\tfrac25s(1-s))<\sqrt2\) by raising both sides to an integer power. ([raw.githubusercontent.com](https://raw.githubusercontent.com/sichen-wang/diagonal-ramsey-numbers/main/data/source.json))

    import json
    from fractions import Fraction as F

    with open("data/source.json") as file:
        z = json.load(file)
    a, b = 93, 2000
    c = a + b
    s = F(a, b)
    assert F(z["nodes"][200]) == s
    assert F(z["values"][200]) < -F(2, 5)
    u = 1 + F(2, 5)*s*(1-s)
    assert c**(4*c) * u.denominator**(2*c) < (
        2**c * a**(4*a) * b**(4*b) * u.numerator**(2*c)
    )

### 3. A sharp mixed-neighborhood inequality

In a coloring of \(K_N\), \(N\ge2\), let \(d_u\) be the red degree of \(u\), let \(\rho\) be the red edge density, and write
\[
b_{uv}=|N_R(u)\cap N_B(v)|\qquad(u\ne v).
\]
Then
\[
\max_{u\ne v} b_{uv}\ \ge\ (N-1)\rho(1-\rho).
\tag{4}
\]
For a coloring with both densities at least \(\varepsilon\), this improves the coefficient \(\varepsilon/4\) in the Kamčev–Müyesser lemma recorded as Lemma 4.1 of Wigderson to \(\varepsilon(1-\varepsilon)\). ([onlinelibrary.wiley.com](https://onlinelibrary.wiley.com/doi/10.1002/jgt.23093))

To prove it, set \(D=N-1\) and let \(\sigma^2\) be the variance of the red degrees over the vertices. For a uniform ordered pair \((u,v)\) of distinct vertices, counting paths by their middle vertex gives
\[
\mathbb E b_{uv}=D\rho(1-\rho)-\frac{\sigma^2}{D}.
\]
The variance term has the unfavorable sign. It is recovered by choosing the better orientation of the pair: \(b_{uv}-b_{vu}=d_u-d_v\). Thus
\[
\begin{aligned}
\max_{u\ne v}b_{uv}
&\ge \mathbb E b_{uv}+\tfrac12\mathbb E|d_u-d_v|\\
&\ge \mathbb E b_{uv}+\frac{1}{2D}\mathbb E(d_u-d_v)^2\\
&=D\rho(1-\rho)+\frac{\sigma^2}{D^2},
\end{aligned}
\]
where the last equality uses \(\mathbb E(d_u-d_v)^2=2N\sigma^2/D\). This proves (4). Its leading coefficient is sharp for general colorings: with independent red probability \(\rho\), each \(b_{uv}\) is binomial with parameters \(N-2,\rho(1-\rho)\), so concentration and a union bound give a matching maximum up to \(o(N)\).

Finally take \(N=R_{k+1}-1\) and a critical coloring. Every mixed neighborhood has size at most \(R_k-1\): a red \(K_k\) in it extends through \(u\), and a blue \(K_k\) extends through \(v\). By the density threshold and (4),
\[
R_k-1\ge (R_{k+1}-2)p(1-p).
\]
Since \(1/[p(1-p)]=2093^2/(93\cdot2000)=23.551876\ldots\), this proves (1).

**What remains open.** The estimate controls a single increment of \(\log R_k\). The requested limit depends on the average of those increments over arbitrarily long intervals. Bounded increments can have nonconvergent averages, so (1) neither proves existence nor improves the global upper base reported in Phase 1.