```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "In every union-closed family with at least four members, two distinct elements each occur in more than a 0.3828852549667978 fraction of the members.",
  "would_publish": true,
  "caveats": "This does not prove the half-frequency conjecture or improve the limiting universal constant for the most frequent element. The proof uses Costa–Sadhu's computer-assisted Proposition 6.3.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Simone Costa and Ankan Sadhu, Beyond Liu's 0.382709 threshold for the union-closed sets conjecture, arXiv:2610.02295",
    "Yunjiang Jiang, Entropy bounds and global couplings for union-closed families, arXiv:2609.08291",
    "Deep Bhattacharjee and Ushashi Bhattacharya, Attaining the entropy limit for union-closed families: paper, interval verification and checks, DOI:10.5281/zenodo.23645724",
    "Chenxiao Tian, Frankl's Conjecture at Height Four and the Structure of Height-Five Counterexamples, arXiv:2608.25147",
    "Shunpei Shimizu, A Lean-verified proof of the empty-set-free height-five case of Frankl's conjecture, DOI:10.5281/zenodo.23244603",
    "Mingchang Liu, Frankl-complete configurations and Morris's asymptotic conjecture, DOI:10.5281/zenodo.22734469",
    "Yimeng Wang, The weighted union-set conjecture is false, arXiv:2609.25101",
    "Shagnik Das and Saintan Wu, Frequent elements in union-closed set families, arXiv:2412.03862v3"
  ],
  "new_relative_to": "Das–Wu, Theorem 1.4 and Corollary 4.1: the second frequency was strictly above 1/3 outside the near-2-cube, with asymptotic lower bound (3−sqrt(5))/2. I obtain the Costa–Sadhu constant uniformly outside that same exception, and a positive correction of order 1/log|F| for the first frequency above the Costa–Sadhu bound."
}
```

## Phase 1 — Status on November 30, 2026

**I found advances, but no verified resolution of the unrestricted conjecture.** The supplied review also needs one correction: Liu’s \(0.382709\ldots\) was conditional on numerically supported hypotheses. Costa and Sadhu prove that threshold without those hypotheses and then prove \(0.3828852549667978\) in Theorem 1.2. Jiang independently obtains \(0.38288525\), with a positive finite-size correction in Proposition 10.3. ([arxiv.org](https://arxiv.org/html/2306.08824v1))

Two later claims are relevant. Bhattacharjee and Bhattacharya report \(0.38288525996679779\ldots\) and a computer-assisted proof of the half bound for families of at most 54 members. Quantavane attributes a bound of \(0.38317525996679\ldots\) to AI runs on November 18–19. Its announcement lists the arXiv submission as pending; I did not find a public manuscript establishing that number, and do not use it below. ([zenodo.org](https://zenodo.org/records/23645724))

On the structural side, Tian proved the empty-set-free height-four case, and Shimizu posted an AI-assisted Lean development for empty-set-free height five, with height counting members of a chain. Mingchang Liu’s result concerns **Morris’s conjecture on Frankl-complete configurations**, not Frankl’s conjecture for arbitrary families. Likewise, Wang’s counterexample is to a **weighted** generalization. ([arxiv.org](https://arxiv.org/html/2608.25147v1))

I also checked full-proof claims and the OpenAI manuscript map. In Demontis’s claimed proof, the invocation of Theorem 4 in Theorem 5 requires a quasiminimality witness for a *specified pair*; the preceding conditional statement does not supply it. A separate audit identifies the same gap. I found no Frankl or union-closed entry in the OpenAI manuscript map. ([arxiv.org](https://arxiv.org/abs/2405.03731))

## Phase 2 — Two frequent elements, with one exceptional family

Write \(N=|\mathcal F|\), \(U=\bigcup\mathcal F\), and let \(p_1\ge p_2\ge\cdots\) be the **relative** element frequencies. Set
\[
c=0.3828852549667978,\qquad b=1-c.
\]

**Theorem.** If \(|U|\ge2\), then \(p_2>c\), with precisely the exceptions
\[
\mathcal F=\{\varnothing,\{x\},U\},\qquad x\in U,\quad |U|\ge2.
\]
In those exceptions \(p_2=1/3\). Moreover, for the original most-frequent-element problem, every family with \(N\ge2\) satisfies
\[
\boxed{\displaystyle
p_1>c+\frac{b}{\ln N}\left(0.1792-\frac{1.075}{N^2}\right).}
\tag{1}
\]
For example, when \(N=1000\), the bounds below give one element in at least **399** sets and a second in at least **384**.

Das and Wu proved \(p_2>1/3\) for \(N\ge4\). For every fixed \(k\), they proved \(p_k\ge(3-\sqrt5)/2-o(1)\) and explicitly asked at the end of §4.2 whether the limiting constant could be increased. The distinction here is that the improvement for \(p_2\) holds **without** a large-family assumption. ([arxiv.org](https://arxiv.org/html/2412.03862v3))

The idea is to delete the most frequent element. This preserves union-closure, but the projected law is no longer uniform: some sets have two preimages. To handle that distortion, we use a feature not expressed by the bound \(H(X\cup Y)\le\ln N\): in an inclusion-compatible ordering, a union can occur early only if **both** inputs occur early.

### 1. The coupling and its event bounds

All entropies below use natural logarithms. Let \(\pi\) be any law on subsets of a finite ground set, and let \(p\) be its largest coordinate frequency. Use the Costa–Sadhu coupling: with probability
\[
w=\frac1{2b}+\frac1{800000000}
\]
take two independent samples \(X,Y\) from \(\pi\). Otherwise use their dependent protocol with \(\ell=1409/2000\). Concretely, at each coordinate draw a fresh shared fair sign \(\epsilon\). If the conditional absence probability given a sample’s own past is \(x\), use absence probability \(x+\epsilon\ell x(1-x)\), with independent private randomness for the two samples. Both marginals are \(\pi\). ([arxiv.org](https://arxiv.org/html/2610.02295v1))

For \(Z=X\cup Y\), the entropy input we need is
\[
H(Z)\ \ge\ \frac{1-p}{b}H(\pi).
\tag{2}
\]
Here one needs Costa–Sadhu’s **Proposition 6.3**, not merely their frequency theorem for uniform families. Indeed, at coordinate \(i\), the conditional absence probabilities have a common law of mean \(1-p_i\). In the dependent protocol their joint law is a mixture of product squares, by conditioning on the shared signs. Proposition 6.3 therefore bounds the protocol-weighted conditional entropy of the union bit, given both pasts and the protocol choice, below by
\((1-p_i)H(X_i\mid X_{<i})/b\). Summing and using the entropy chain rule gives (2). ([arxiv.org](https://arxiv.org/html/2610.02295v1))

For any event \(E\) on the sample space, put \(u=\pi(E)\). This same coupling satisfies
\[
u^2\ \le\ \Pr(X,Y\in E)\
\le\ u^2+\frac1{40}u(1-u).
\tag{3}
\]
The lower bound is Jensen’s inequality: conditional on the protocol choice and shared signs, the samples are iid.

For the upper bound, work first in the dependent protocol. Given the two pasts, the covariance of the next absence bits is
\(\ell^2x(1-x)y(1-y)\), so their absolute correlation is at most \(\ell^2/4\); a deterministic bit gives zero covariance. Apply this to the Doob martingales for \(1_E(X)\) and \(1_E(Y)\) obtained by revealing their respective coordinates. They remain martingales in the joint past filtration because each next bit has the correct marginal given both pasts. Cross-time increments are orthogonal. At equal times each increment is a centered function of one binary bit, so its covariance with the other increment is at most \(\ell^2/4\) times the product of their conditional standard deviations. Summation and Cauchy–Schwarz bound the total covariance by \(\ell^2u(1-u)/4\). The independent protocol contributes zero covariance, and \((1-w)\ell^2/4<1/40\). This proves (3).

### 2. An entropy loss from the inclusion order

Suppose the support \(\mathcal G\) of \(\pi\) is union-closed. Write \(\nu\) for the law of \(Z\) and \(\tau=\max_{A\in\mathcal G}\pi(A)\). I claim
\[
D(\nu\Vert\pi)>0.1792-1.075\,\tau^2.
\tag{4}
\]

List the sets in a linear extension of inclusion, write their masses as \(\pi_i\), and put \(t_j=\sum_{i\le j}\pi_i\), \(t_0=0\). If the union belongs to the first \(j\) sets, both inputs do. Thus (3) gives
\[
\sum_{i\le j}\nu_i\le g(t_j),\qquad
g(t)=(1-a)t+at^2,\qquad a=\frac{39}{40}.
\]
Define \(q_i=g(t_i)-g(t_{i-1})\). Then \(q\) is a probability law, and
\[
\frac{q_i}{\pi_i}=g'\!\left(\frac{t_{i-1}+t_i}{2}\right)
\]
is increasing in \(i\). Since the initial-segment masses of \(\nu\) are at most those of \(q\), summation by parts gives
\[
D(\nu\Vert\pi)
=D(\nu\Vert q)+\sum_i\nu_i\ln(q_i/\pi_i)
\ \ge\ \sum_i q_i\ln(q_i/\pi_i).
\tag{5}
\]

The right side is a midpoint sum for \(F(t)=g'(t)\ln g'(t)\). On an interval of length \(h\), the integral of a twice differentiable convex function exceeds its midpoint approximation by at most \((h^2/8)\int F''\): integrate Taylor’s formula on the two sides of the midpoint. The total error in (5) is therefore at most
\[
\frac{\tau^2}{8}\bigl(F'(1)-F'(0)\bigr)
=\frac{a\ln79}{4}\tau^2<1.075\,\tau^2.
\]
Finally, expanding \((1+s)\ln(1+s)\) at \(s=a(2t-1)\), the odd powers integrate to zero, and
\[
\int_0^1F(t)\,dt
=\sum_{j\ge1}\frac{a^{2j}}{(2j-1)(2j)(2j+1)}
\ge \frac{a^2}{6}+\frac{a^4}{60}+\frac{a^6}{210}+\frac{a^8}{504}
>0.1792.
\]
This proves (4).

For uniform \(\pi\) on \(\mathcal F\), we have \(D(\nu\Vert\pi)=\ln N-H(Z)\) and \(\tau=1/N\). Combining (2) and (4) proves **(1)**. Its correction is of order \(1/\ln N\), versus order \(N^{-2}\) in the size-only estimate of Jiang’s Proposition 10.3. It is not a larger limiting universal constant. ([arxiv.org](https://arxiv.org/html/2609.08291v1))

### 3. Deleting the most frequent element

Delete a most frequent element \(x\), let \(\mathcal G\) be the family of distinct resulting traces, and now let \(\pi\) be the **pushforward** of the uniform law on \(\mathcal F\). Its maximum coordinate frequency is exactly \(p_2\). Each trace has mass \(1/N\) or \(2/N\).

Let \(\mathcal D\) be the traces with two preimages and put \(d=\pi(\mathcal D)\). Crucially, \(\mathcal D\) is itself union-closed: for two doubled traces we can form their union both with and without \(x\). Consequently (3) gives
\[
\nu(\mathcal D)\ge\Pr(X,Y\in\mathcal D)\ge d^2.
\]
Since \(\ln\pi(A)=-\ln N+1_{\mathcal D}(A)\ln2\), we have the exact identity
\[
H(\pi)-H(Z)
=D(\nu\Vert\pi)+\bigl(\nu(\mathcal D)-d\bigr)\ln2.
\]
Thus the loss caused by the unequal fibre sizes is at most \(d(1-d)\ln2\le(\ln2)/4\). Using (4) with \(\tau\le2/N\), then (2), gives
\[
\boxed{\displaystyle
(p_2-c)H(\pi)>
b\left(0.0057-\frac{4.3}{N^2}\right).}
\tag{6}
\]
Here \(0.1792-(\ln2)/4>0.0057\). In particular \(p_2>c\) for **every \(N\ge28\)**.

For completeness, the following closes all smaller sizes.

* **\(11\le N\le27\).** If \(p_2\le c\), integrality gives \(p_2\le\lfloor Nc\rfloor/N\), and \(H(\pi)\ge\ln(N/2)>3/2\). The three short ranges below contradict (6): in each row, \(3/2\) times the difference between \(c\) and the middle entry exceeds the last entry.
  
  | \(N\) | Maximum of \(\lfloor Nc\rfloor/N\) | Upper bound on \(b(4.3/N^2-0.0057)\) |
  |---|---:|---:|
  | 11–15 | \(4/11\) | \(0.0185\) |
  | 16–20 | \(3/8\) | \(0.0069\) |
  | 21–27 | \(8/21\) | \(0.0026\) |

* **\(N=4,5,6,7,9,10\).** Das–Wu’s strict \(p_2>1/3\), rounded to the next multiple of \(1/N\), gives \(p_2\ge2/5>c\). ([arxiv.org](https://arxiv.org/html/2412.03862v3))

* **\(N=8\).** Suppose every surviving coordinate occurs at most three times. Then \(|\mathcal G|\le6\): if it were seven or eight, (1) applied to the uniform law on \(\mathcal G\) would give a coordinate in at least four distinct traces. Hence at least two traces are doubled. Distinct doubled traces must be disjoint, since a common element would occur four times. As their union is also doubled, at most one doubled trace can be nonempty. It follows that \(\mathcal D=\{\varnothing,T\}\) for some nonempty \(T\), and \(|\mathcal G|=6\).
  
  Let \(V=\bigcup\mathcal G\). If \(T\ne V\), each element of \(T\) already has three occurrences from \(T\) and \(V\). Every other nonempty trace \(B\) is disjoint from \(T\) and must satisfy \(T\cup B=V\). This leaves just one possibility, \(B=V\setminus T\), not enough for six traces. If \(T=V\), the four nonempty proper traces must be pairwise disjoint because \(V\) is doubled. The union of two must then be \(V\), which is impossible in the presence of a third disjoint nonempty trace.

* **\(N\le3\).** For \(N\le2\), every element occurs in the top set and hence has frequency at least \(1/2\). For \(N=3\), if \(p_2\le c\), all but at most one element occur only in the top set \(U\). The two distinct remaining sets must therefore be \(\varnothing\) and \(\{x\}\). This is exactly the stated exception.

Finally, the fixed-\(k\) question also has a short consequence. Delete the \(k-1\) most frequent elements. The projected law has entropy at least \(\ln N-(k-1)\ln2\), while its coupled union has support of size at most \(N\). Hence (2) gives, whenever \(N>2^{k-1}\),
\[
p_k\ge c-\frac{b(k-1)\ln2}{\ln N-(k-1)\ln2}.
\]
This raises the Das–Wu asymptotic lower bound to \(c\) for every fixed rank. What is still missing for Frankl’s conjecture is a gain proportional to \(\ln N\) in the uniform-family entropy comparison: the positive constant in (4) improves finite-size bounds, but vanishes after division by \(\ln N\).