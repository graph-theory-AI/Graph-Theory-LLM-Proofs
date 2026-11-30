```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For every a ≥ 3 and k = t + 2 ≥ 100a^7, the first b for which K_{a,b}+K_t is not k-choosable is exactly 1 + k ceil(k/(a−1)), determining phi(a,b) for each fixed a and all sufficiently large b.",
  "would_publish": true,
  "caveats": "The cutoff is deliberately coarse, and the exact value for arbitrary pairs, including the balanced regime, is not settled.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Kennedy Cano, Emily Gutknecht, Gautham Kappaganthula, George Miller, Jeffrey A. Mudrock, Ezekiel Thornburgh, On the Ohba Number and Generalized Ohba Numbers of Complete Bipartite Graphs, arXiv:2403.06291v3, DOI:10.1007/s00373-026-03039-3",
    "Alper Ferudun, On the Ohba Number of K_{3,b}: Exact Values for b ≤ 8 by a Certified Exhaustive Search, DOI:10.5281/zenodo.23411921"
  ],
  "new_relative_to": "Cano et al., Theorems 8–9, give the obstructing construction; I prove the matching choosability result for all sufficiently large t relative to a. This proves the eventual form of Ferudun's Conjecture 1.4 for a=3. The recolouring argument also answers Cano et al.'s asymptotic Question 14."
}
```

## Phase 1 — Status as of November 30, 2026

Write \(N_a(t)\) for the least \(b\) for which \(K_{a,b}+K_t\) is not \((t+2)\)-choosable. The paper of Cano, Gutknecht, Kappaganthula, Miller, Mudrock and Thornburgh was published on April 6, 2026. Corollary 11 gives the exact answer for \(a=2\). For \(a\ge3\), Theorems 8–9 give explicit obstructions, stronger than just the \(\Omega(\sqrt b)\) summary in the review. Their Question 14 asks, in particular, whether a matching \(O_a(\sqrt b)\) bound holds. ([link.springer.com](https://link.springer.com/article/10.1007/s00373-026-03039-3))

**There is a post-review advance.** Alper Ferudun's October 16, 2026 AI-assisted, unrefereed preprint reports \(N_3(1)=7\) and \(N_3(2)=9\) by certified exhaustive search (Theorem 1.2). Its Conjecture 1.4 is
\[
N_3(t)=1+(t+2)\left\lceil\frac{t+2}{2}\right\rceil .
\]
I checked the manuscript, not the computation; the proof below does not depend on it. ([eulersolve.org](https://eulersolve.org/papers/opg-59927/))

I searched the problem title, the Cano et al. title and citing papers, and combinations of “Ohba number,” “\(K_{3,b}\),” “Question 14,” and “upper bound.” I also checked the `openai/math` manuscript index. Jun Yue's November preprint citing Cano et al. concerns a distinct-colour-set parameter, and Witold Sikora's preprint concerns the Alon–Tarsi analogue. I found no resolution of the unrestricted list-colouring problem. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/CONTENTS.md))

## Phase 2 — An eventual exact formula

**Theorem.** Let \(a\ge3\), \(r=a-1\), and \(k=t+2\). If \(k\ge100a^7\), then
\[
\boxed{\quad
\chi_\ell(K_{a,b}+K_t)=k
\quad\Longleftrightarrow\quad
b\le k\left\lceil\frac{k}{r}\right\rceil .
\quad} \tag{1}
\]

In particular, put
\[
k_*=\min\{k\ge2:k\lceil k/r\rceil\ge b\}.
\]
Whenever \(k_*\ge100a^7\), the answer to the original question is **\(\phi(a,b)=k_*-2\)**. This is an explicit integer formula: for \(m=\lceil\sqrt{b/r}\rceil\),
\[
k_*=\max\{r(m-1)+1,\lceil b/m\rceil\}.
\]
Thus for each fixed \(a\ge3\),
\[
\phi(a,b)=\sqrt{(a-1)b}+O_a(1),
\]
with (1) determining even the rounding for all sufficiently large \(b\).

The key point of the proof is to show that an obstruction at this threshold must have a common list \(S\) on the clique, and then must also have \(S\) on one vertex of the \(a\)-part. Neither is assumed about the list assignment.

### The obstruction

Let \(q=\lceil k/r\rceil\). Here is the obstruction from the construction of Cano et al., in the form needed below. Take a \(k\)-set \(S\), partition it into \(r\) sets \(D_i\) of size at most \(q\) (allowing empty sets), and take a disjoint \(q\)-set \(Q\). Give the clique and one vertex of the \(a\)-part list \(S\). Give the other \(r\) vertices lists \((S\setminus D_i)\cup Q_i\), where \(Q_i\subseteq Q\) and \(|Q_i|=|D_i|\). On the \(b\)-part use \(S\) and all \(kq\) lists
\[
(S\setminus\{z\})\cup\{c\},\qquad z\in S,\ c\in Q.
\]
The clique and the vertex with list \(S\) use \(S\setminus\{z\}\) for some \(z\). If another vertex uses \(z\), the list \(S\) is blocked. Otherwise, the vertex whose \(D_i\) contains the colour of the \(a\)-part vertex with list \(S\) must use some \(c\in Q\), blocking the displayed list. This direction holds for **every** \(k\ge2\), which also justifies excluding all \(k<k_*\) when inverting (1). ([arxiv.org](https://arxiv.org/html/2403.06291v3))

### Proof of choosability

Write \(W\) for the \(t\)-clique, \(A\) for the \(a\)-part, and \(B\) for the \(b\)-part. Suppose, towards a contradiction, that \(k\ge100a^7\), \(b\le kq\), and there is a bad assignment of \(k\)-element lists. A list \(Y\) on \(B\) **blocks** a colouring of \(W\cup A\) if every colour of \(Y\) is used. Since \(B\) is independent, every proper partial colouring must be blocked. In particular, **if a partial colouring uses exactly \(k\) colours, its colour set must occur as a list on \(B\)**.

The lists on \(A\) have empty common intersection: otherwise use a common colour on \(A\) and greedily colour \(W\) avoiding it. This uses only \(k-1\) colours.

#### 1. All lists on \(W\) are identical

Suppose not. We can colour \(W\) with a \(t\)-set \(X\) that is not contained in **any** clique list. Indeed, cyclically order the distinct clique lists \(S_1,\ldots,S_m\), and choose \(c_i\in S_i\setminus S_{i+1}\). For each distinct chosen colour, precolour one of the vertices that chose it, using one representative vertex per list. Extend greedily to \(W\). The resulting \(X\) contains \(c_{i-1}\notin S_i\) for every \(i\). Consequently, each clique vertex has at least **three** list colours outside \(X\).

Write \(L_i\) for the lists on \(A\). Choose \(x\in X\) belonging to every \(L_i\) for which \(|X\setminus L_i|<t/(2a)\). Such an \(x\) exists because these lists together miss fewer than \(t\) elements of \(X\). Choose a uniform random pair \(Z\subset X\setminus\{x\}\). Recolour the three clique vertices using \(\{x\}\cup Z\) with three distinct colours outside \(X\); call the new colours \(P\). Fix this choice deterministically given \(Z\).

Give \(x\) to every vertex of \(A\) that can use it. Each remaining vertex independently chooses uniformly from \(L_i\setminus(X\cup P)\). It has at least
\[
|X\setminus L_i|+2-3\ \ge\ t/(2a)-1\ \ge\ t/(4a)
\]
choices.

Fix a \(B\)-list \(Y\), and put \(d=|X\setminus Y|\), so \(|Y\setminus X|=d+2\). To block, it needs \(Z\subseteq X\setminus Y\), hence \(d\ge2\). Also \(d\le a+1\), since at most \(3+a\) outside colours are used. Given an eligible \(Z\), there is at least one colour of \(Y\setminus(X\cup P)\), because \(d+2\ge4\). The probability that a particular such colour is chosen on \(A\) is at most \(4a^2/t\). Thus
\[
\Pr(Y\text{ blocks})
\le
\frac{\binom{a+1}{2}}{\binom{t-1}{2}}\frac{4a^2}{t}
\le \frac{32a^4}{t^3}.
\]
As \(b\le k^2\le4t^2\) and \(t>128a^4\), the sum of these probabilities is less than one. This contradicts badness.

#### 2. With a common clique list, only \(O_a(k)\) lists on \(B\) can be inefficient

Let \(S\) now denote the common \(k\)-element clique list. For each vertex of \(A\), write
\[
D_i=S\setminus L_i,\qquad Q_i=L_i\setminus S,\qquad d_i=|D_i|=|Q_i|.
\]
Call a \(B\)-list **efficient** if it has exactly one colour outside \(S\) and that colour belongs to \(r=a-1\) of the \(A\)-lists. No colour belongs to all \(a\) lists.

Set \(D=2a^2\) and \(H=k-aD-1\). Choose \(z\) uniformly in \(S\), then \(x\) uniformly in
\[
S\setminus\left(\{z\}\cup\bigcup_{i:d_i\le D}D_i\right),
\]
a set of size at least \(H\). Use \(S\setminus\{x,z\}\) on \(W\). On \(A\), use \(x\) wherever possible; every vertex missing \(x\) independently chooses uniformly from \(Q_i\). In particular, \(z\) is unused.

For a fixed \(B\)-list \(Y\), let \(j=|Y\setminus S|=|S\setminus Y|\). Blocking requires \(1\le j\le a\) and \(z\notin Y\).

* If \(j=1\), let \(c\) be its outside colour. Given \(z\), vertex \(i\) uses \(c\in Q_i\) with probability at most \((d_i/H)/d_i=1/H\). Since \(z\) must be the unique missing colour of \(S\), the blocking probability is at most \(r/(kH)\), or \((r-1)/(kH)\) if \(Y\) is inefficient.
* If \(2\le j\le a\), fix two of its outside colours. Given \(z\), for prescribed distinct vertices \(i,i'\) to supply them, \(x\) must lie in \(D_i\cap D_{i'}\). The probability is zero unless \(d_i,d_{i'}>D\); otherwise it is at most
  \[
  \frac{\min(d_i,d_{i'})}{H\,d_i d_{i'}}\le\frac1{HD}.
  \]
  Sum over ordered vertex pairs and multiply by \(\Pr(z\notin Y)=j/k\). The result is at most
  \[
  \frac{a^2(a-1)}{kHD}=\frac{r}{2kH}\le\frac{r-1}{kH},
  \]
  using \(r\ge2\).

Let \(e\) be the number of inefficient lists, counted with multiplicity. Every partial colouring is blocked, so the union bound gives
\[
1\le \frac{rb-e}{kH}.
\]
Since \(r\lceil k/r\rceil\le k+r-1\), this yields
\[
e\le Ck,\qquad C=aD+r\le3a^3. \tag{2}
\]

#### 3. Some vertex of \(A\) also has list \(S\)

Otherwise choose one fixed outside colour from every \(A\)-list and use these colours on \(A\). For each of the \(\binom{k}{2}\) pairs of holes in \(S\), let \(W\) use the complement of that pair. A blocking list must have \(2\le j\le a\) outside colours, so is inefficient. Moreover it can block at most \(\binom a2\) pairs: both holes must belong to its \(j\)-element set of missing colours in \(S\).

This would require \(\binom{k}{2}\le Ck\binom a2\), contrary to \(k\ge100a^7\).

#### 4. The remaining \(A\)-lists force at least \(1+kq\) lists on \(B\)

Designate an \(A\)-vertex with list \(S\) as vertex \(0\), index the others by \(1,\ldots,r\), and put
\[
Q=\bigcap_{i=1}^r Q_i.
\]
For every \(c\in Q\) and \(z\in S\), colour \(W\) and vertex \(0\) with \(S\setminus\{z\}\), and all other \(A\)-vertices with \(c\). This forces the \(k\)-element list \((S\setminus\{z\})\cup\{c\}\) on \(B\). In particular,
\[
|Q|\le b/k\le q.
\]
These are precisely the possible efficient lists.

We claim that
\[
|Q_i|\le q+F\quad(1\le i\le r),\qquad F=4a^5. \tag{3}
\]
Suppose \(J=\{i:|Q_i\setminus Q|>F\}\) is nonempty. There are at most \(r-1\) other indices, each with \(d_i\le q+F\). We will use that
\[
k-(r-1)(q+F)\ \ge\ k/r-(r-1)(1+F)\ \ge\ 2, \tag{4}
\]
by the stated cutoff.

Choose \(z\) uniformly in \(S\). By (4) there is an \(x\ne z\) in \(S\) available at every vertex indexed outside \(J\), including vertex \(0\). Give these vertices \(x\), let \(W\) use \(S\setminus\{x,z\}\), and give each vertex in \(J\) a uniform colour from \(Q_i\setminus Q\). No efficient list can block, since no colour of \(Q\) is used. Any other blocking list has \(1\le j\le a\), requires \(z\notin Y\), and requires at least one particular outside colour to be chosen by a vertex in \(J\). Its blocking probability is at most
\[
\frac{a}{k}\frac{a}{F}.
\]
By (2) the total is at most \(Ca^2/F<1\), a contradiction. Thus \(J\) is empty, proving (3).

Finally, \(D_1,\ldots,D_r\) cover \(S\), because \(A\) has no common colour. By (3) and (4), for each \(i\) at least two elements of \(S\) are missed **only** by vertex \(i\): the other \(r-1\) missing sets cannot cover more than \((r-1)(q+F)\) elements.

Fix \(i\), \(c\in Q_i\), and \(z\in S\). Take such a private missing colour \(x\ne z\). Give \(x\) to all of \(A\) except vertex \(i\), give \(i\) colour \(c\), and let \(W\) use \(S\setminus\{x,z\}\). This forces \((S\setminus\{z\})\cup\{c\}\) on \(B\). Consequently \(B\) needs at least
\[
k\left|\bigcup_{i=1}^r Q_i\right|
\ \ge\ k\max_i d_i
\ \ge\ k\left\lceil\frac{k}{r}\right\rceil
\]
distinct lists, the last inequality following from \(\bigcup_iD_i=S\).

It needs **one more list**, namely \(S\). Take private missing colours \(x,y\) for vertices \(1,2\), respectively. Give vertex \(1\) colour \(y\), every other \(A\)-vertex colour \(x\), and \(W\) the colours \(S\setminus\{x,y\}\). The used set is exactly \(S\). Hence \(b\ge kq+1\), the final contradiction. This proves (1).

### Consequence for generalized Ohba numbers

The recolouring in step 1 also answers Question 14 of Cano et al. in its stated generality. Fix \(s\ge0\) and \(a\ge s+2\), and put \(h=s+2\). Here the list size is \(t+h\), and \(\tau_s(a,b)\) is the least \(t\) for which this size suffices. The published lower bound is \(\Omega_{a,s}(b^{1/(2s+2)})\). ([arxiv.org](https://arxiv.org/html/2403.06291v3))

For the upper bound, take any clique colouring with image \(X\), \(|X|=t\). Every clique list now has at least \(h\) colours outside \(X\), without any assumption about identical lists. Choose \(x\) as in step 1 and choose a random \((h-1)\)-set \(Z\subset X\setminus\{x\}\). Free \(\{x\}\cup Z\) by recolouring its \(h\) clique vertices with distinct outside colours \(P\). Use \(x\) wherever possible on \(A\); every remaining vertex has at least \(t/(2a)\) choices outside \(X\cup P\), from which it chooses independently.

For a \(B\)-list \(Y\), write \(d=|X\setminus Y|\). Blocking requires \(Z\subseteq X\setminus Y\) and \(d\le a\), since \(|Y\setminus X|=d+h\). The hole condition has probability \(O_{a,h}(t^{-(h-1)})\) and requires \(d\ge h-1\). Conditional on eligible holes and the resulting \(P\), at least \(h-1\) specified colours of \(Y\setminus(X\cup P)\) must therefore be supplied by distinct vertices of \(A\). Summing over the injections of these colours into \(A\) gives another factor \(O_{a,h}(t^{-(h-1)})\). A union bound over \(B\) proves
\[
\boxed{\tau_s(a,b)=\Theta_{a,s}\!\left(b^{1/(2s+2)}\right).}
\]

For the original exact problem, the remaining gap is the range \(k_*<100a^7\) with both parts of size at least three. It is finite for each fixed smaller part \(a\), but includes balanced graphs of arbitrarily large order.