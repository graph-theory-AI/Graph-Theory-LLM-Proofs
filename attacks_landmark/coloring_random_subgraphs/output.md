```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I prove a universal lower bound of order χ(G)/log(2+Δ(G)), and show that the k-chromatic iterated Mycielski graph retains at least k−3 log₂ k−8 colors with high probability.",
  "would_publish": true,
  "caveats": "The maximum-degree bound gives the conjectured order when Δ(G) is polynomial in χ(G), not for every graph; the near-preservation theorem is specific to the Mycielski family.",
  "status_check": "open",
  "status_sources": [
    "Boris Bukh, Michael Krivelevich and Bhargav Narayanan, Colouring random subgraphs, arXiv:2312.08340, DOI:10.1017/S0963548325000069",
    "Igor Shinkar, On Coloring Random Subgraphs of a Fixed Graph, arXiv:1612.04319",
    "Bojan Mohar and Hehui Wu, Fractional chromatic number of a random subgraph, arXiv:1807.06285",
    "Ross Berkowitz, Pat Devlin, Catherine Lee, Henry Reichard and David Townley, Expected Chromatic Number of Random Subgraphs, arXiv:1811.02018",
    "Eric Li, The Erdős-Hajnal High-Girth Subgraph Conjecture Holds in the Polynomial Chromatic-Sparsity Regime, arXiv:2606.17901",
    "Tung Nguyen and Bartosz Walczak, On the solution to the Erdős-Hajnal problem on high-girth high-chromatic subgraphs, arXiv:2609.40192"
  ],
  "new_relative_to": "Theorem 1 replaces the log |V(G)| denominator in Bukh–Krivelevich–Narayanan, Proposition 3.1, by log(2+Δ(G)), with an exponential lower-tail bound in χ(G). Theorem 2 gives an asymptotic theorem for the Mycielski family tested numerically by Berkowitz et al. in Section 4."
}
```

## Phase 1 — Status as of November 30, 2026

I found no resolution or post-review improvement of the general integral bound. Bukh still lists the question on his problem page. Bukh–Krivelevich–Narayanan state it as Problem 1.1; their Theorem 1.2 concerns the lower tail up to the square-root scale, while their counterexample concerns **degeneracy**, not chromatic number. Shinkar’s independence-number case and Mohar–Wu’s fractional theorem do not require the integral and fractional chromatic numbers to be comparable in general, and so do not settle the question. ([borisbukh.org](https://www.borisbukh.org/problems.html))

I searched both spellings of “coloring random subgraphs,” the cited paper titles and authors, and combinations with “Bukh,” “maximum degree,” “Mycielski,” “language model,” and “GPT,” including searches restricted to results after May 8, 2026. I also checked the OpenAI math manuscript overview for “Bukh” and “random subgraph.” One relevant citing preprint was Li’s arXiv:2606.17901: its main theorem concerns extracting a high-girth subgraph, and its fractional percolation estimate is explicitly identified as Mohar–Wu preservation. Neither it nor the subsequent negative solution of the high-girth problem answers Bukh’s percolation question. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

## Phase 2 — Two partial results

### 1. A maximum-degree bound independent of the number of vertices

**Theorem 1.** Let \(G\) be a finite nonempty graph, \(k=\chi(G)\), \(D=\max\{1,\Delta(G)\}\), and
\[
t=\left\lceil 2\log_2(32D)\right\rceil .
\]
Then
\[
\mathbb E\chi(G_{1/2})\ge \frac{k}{2t}.
\]
In fact, for \(0<\varepsilon<1/2\),
\[
\Pr\!\left(\chi(G_{1/2})<\frac{(1/2-\varepsilon)k}{t}\right)
\le e^{-2\varepsilon^2 k}.
\]
In particular, for every fixed \(A\), Bukh’s bound holds on the class \(\Delta(G)\le k^A\), with no restriction on \(|V(G)|\) or \(\chi_f(G)\).

The starting point is the witness in the Alon–Krivelevich–Sudakov argument: a connected set inducing large minimum degree in \(G\) that becomes independent after percolation. A global union bound on such witnesses costs \(\log |V(G)|\). Instead, we will couple the percolated graph to a random half of the **vertices** on which there is no witness. The vertex set need not be independent of the percolated graph; what matters is that its own law is product measure. ([people.math.ethz.ch](https://people.math.ethz.ch/~sudakovb/cochrom.pdf))

**Proof.** Write \(H=G_{1/2}\). Let \(\mathcal A\) be the family of nonempty sets \(A\) for which \(G[A]\) is connected and has minimum degree at least \(t\). Call \(A\) *erased* if \(H[A]\) is edgeless. Its erasure probability is
\[
w_A=2^{-|E(G[A])|}\le u^{|A|},\qquad u=2^{-t/2}\le\frac1{32D}.
\]

**Packing the erased sets.** In a fixed order, inspect the members of \(\mathcal A\), skipping any that intersect a previously selected set. Select an inspected set exactly when it is erased. Let \(B\) be the union of the selected sets. Every erased set meets \(B\).

Conditional on any possible past history, the probability of selecting \(A\) is at most \(w_A\). To see this, consider an unskipped \(A\). The previous selections fix their internal edge indicators to zero, leaving the other indicators under product measure before one conditions on the failed inspections. Under that measure, \(A\) still has erasure probability \(w_A\), since it is disjoint from the selected sets. The previous failed inspections impose an increasing event in the retained edges: every inspected but unselected set had at least one retained edge. Fixing the internal edges of \(A\) to zero can only decrease the probability of this increasing event. Bayes’ rule gives the claim. Skipped sets impose no inspection outcome.

Sequential coupling with independent uniforms now gives
\[
B\subseteq U:=\bigcup_{A:X_A=1} A
\]
in a coupling where the \(X_A\) are **independent** Bernoulli variables of parameters \(w_A\).

**Dominating \(U\) by a random half-set.** Use the finite-set form of Spinka’s independent-union domination lemma, with noise parameter \(1/4\). It says that \(U\) is stochastically dominated by a product vertex set with inclusion probabilities at most
\[
\delta_v=\frac14+\frac34\sum_{A\ni v}w_A4^{|A|-1}.
\]
The noise factor is useful here: adding independent \(1/4\)-noise at the vertices means that observing all the other vertices of \(A\) covered can increase the conditional probability of \(X_A=1\) by a factor of at most \(4^{|A|-1}\). This is Lemma 2.2 of *Finitary codings and stochastic domination for Poisson representable processes*. ([arxiv.org](https://arxiv.org/pdf/2506.04797))

There are at most \((4D)^{s-1}\) connected \(s\)-vertex sets through \(v\): encode a depth-first traversal of a rooted spanning tree by its forward/backward word and the neighbor chosen on each forward step. Thus
\[
\sum_{A\ni v}w_A4^{|A|-1}
\le \sum_{s\ge1}(16D)^{s-1}u^s
=\frac{u}{1-16Du}\le \frac1{16D}.
\]
In particular \(\delta_v<1/2\). Combining the couplings, there is an iid Bernoulli-\(1/2\) vertex set \(Z\) with \(B\subseteq Z\). We can keep the original joint law of \(H\) and its packing by sampling \(H\) conditionally on that packing.

Put \(T=V(G)\setminus Z\). No erased member of \(\mathcal A\) lies inside \(T\). Consequently, **every independent set \(I\) of \(H[T]\) induces a \((t-1)\)-degenerate graph in \(G\)**. Otherwise a connected component of a subgraph of \(G[I]\) of minimum degree at least \(t\) would supply an erased witness. Refining each color class of \(H[T]\) with at most \(t\) colors therefore gives
\[
\chi(G[T])\le t\,\chi(H).
\]
But \(T\) and its complement have the same law, and their chromatic numbers in \(G\) sum to at least \(k\). Hence \(\mathbb E\chi(G[T])\ge k/2\), proving the expectation bound.

For the tail, expose the vertex indicators of \(T\) in \(k\) independent blocks given by a fixed optimal coloring of \(G\). Changing one block changes \(\chi(G[T])\) by at most one, since the block is independent in \(G\). The bounded-differences inequality gives the claimed tail. \(\square\)

The proof also works at retention \(p\in(0,1)\): it suffices to choose \(t\) so that \((1-p)^{t/2}\le 1/(32D)\).

### 2. Near-preservation for the iterated Mycielski graphs

Let \(M_2=K_2\), and obtain \(M_{j+1}\) from \(M_j\) by the ordinary Mycielski construction. Thus \(\chi(M_k)=k\). This is a useful test outside the fractional regime: the Larsen–Propp–Ullman recurrence \(a_{j+1}=a_j+1/a_j\) gives \(\chi_f(M_k)=\Theta(\sqrt{k})\). Berkowitz et al. singled out this family and plotted the percolated expectations for \(k=4,5,6\). ([onlinelibrary.wiley.com](https://onlinelibrary.wiley.com/doi/10.1002/jgt.3190190313))

**Theorem 2.** For all sufficiently large \(k\),
\[
\Pr\!\left(\chi((M_k)_{1/2})\ge k-3\log_2 k-8\right)
\ge 1-2^{-\Omega(k)}.
\]
In particular, \(\mathbb E\chi((M_k)_{1/2})=k-O(\log k)\).

The proof constructs a family of vertex sets indexed by a sphere. Nearly antipodal points index completely joined sets, and each set is large enough that its most frequent color survives the percolation argument. The most-frequent-color step has a precedent in work on random Kneser graphs; the construction below is for Mycielski graphs. ([arxiv.org](https://arxiv.org/pdf/1612.03868))

**Proof.** Write \(r=k-2\) for the number of construction steps. At each step, old vertices are kept, their clones are added, and a new apex is joined to all the clones. A descendant of the apex born at step \(i\) has a label
\[
(i,S),\qquad S\subseteq\{i+1,\ldots,r\},
\]
where \(S\) records the steps at which the clone was taken. For \(i<j\), the adjacency rule is exactly
\[
(i,S)\sim(j,T)\quad\Longleftrightarrow\quad j\in S\ \text{ and }\ S\cap T=\varnothing. \tag{1}
\]
Indeed, adjacency to the new apex at step \(j\) requires taking the clone at that step; subsequently, an existing adjacency persists unless both clones are taken. We use only descendants of apices.

Set
\[
\ell=\left\lceil\log_2(4k^{3/2})\right\rceil,\qquad m=2^\ell.
\]
Consider the subspace
\[
L=\left\{x\in\mathbb R^r:\ \sum_{i=1}^r P(i)x_i=0
\text{ for every polynomial }P\text{ of degree at most }2\ell\right\}.
\]
Its unit sphere has dimension \(d=r-2\ell-2\), by the rank of the polynomial evaluation matrix.

Every nonzero \(x\in L\) has an alternating subsequence of at least \(2\ell+2\) nonzero coordinates. Otherwise its nonzero coordinate sequence has at most \(2\ell\) sign changes. A polynomial with one root strictly between the indices at each sign change, and a suitable overall sign, would satisfy \(P(i)x_i>0\) at every nonzero coordinate, contradicting \(x\in L\). By compactness, there is an \(\eta>0\) such that every unit \(x\in L\) has such an alternating subsequence with all magnitudes at least \(4\eta\).

Let \(i_x\) be the first index with \(x_{i_x}\ge2\eta\), and \(h_x\) the first with \(x_{h_x}\le-4\eta\). There are at least \(\ell\) indices **after both** \(i_x,h_x\) at which \(x_j\le-4\eta\): the first two entries of the alternating subsequence account for both signs, and the next \(2\ell\) contain \(\ell\) negative entries. Choose \(\ell\) such indices as \(F_x\), and put
\[
D_x=\{j>i_x:x_j\le-\eta\},\qquad
C_x=\{(i_x,S):D_x\setminus F_x\subseteq S\subseteq D_x\}.
\]
Thus \(C_x\) has \(m\) vertices. There are at most \(3^r\) different sets \(C_x\), because after the birth index each coordinate is required, optional, or forbidden, and \(\sum_{i=1}^r3^{r-i}<3^r\).

The key property is
\[
\|x+y\|_2<\eta
\quad\Longrightarrow\quad
C_x\text{ and }C_y\text{ are completely joined in }M_k. \tag{2}
\]
Indeed, \(D_x\cap D_y=\varnothing\), and \(i_x\ne i_y\). Suppose \(i_x<i_y\). Since \(y_{i_y}\ge2\eta\), we have \(x_{i_y}<-\eta\), so \(i_y\in D_x\). Also \(y_{h_x}>3\eta\), whence \(i_y\le h_x\). All optional indices in \(F_x\) are later than \(h_x\); hence \(i_y\) is **required** in every label in \(C_x\). Equation (1) proves (2). The other ordering is symmetric.

Now let \(s=\lceil m/k\rceil\). For any fixed completely joined pair of these sets, the probability that some \(s\) vertices on each side have no retained edge between them is at most \(\binom ms^2 2^{-s^2}\). A union bound over all pairs gives failure probability at most
\[
3^{2r}\binom ms^2 2^{-s^2}
\le 3^{2r}(ek)^{2s}2^{-s^2}
=2^{-\Omega(k)},
\]
since \(4\sqrt{k}\le s\le 8\sqrt{k}+1\).

On the complementary event, take an optimal coloring of \((M_k)_{1/2}\) with \(q\le k\) colors. Assign to each unit \(x\in L\) a most frequent color on \(C_x\); it occurs at least \(s\) times. By (2) and the event just proved, points \(x,y\) with \(\|x+y\|_2<\eta\) get different colors. The closures of the resulting \(q\) color classes therefore cover \(S^d\), with none containing an antipodal pair. The closed-cover form of the Borsuk–Ulam theorem gives \(q\ge d+2\). ([renyi.hu](https://www.renyi.hu/~tardos/simonyi.pdf))

Thus
\[
q\ge r-2\ell\ge k-3\log_2 k-8,
\]
as claimed. \(\square\)

**What remains.** Theorem 1 can be applied to any subgraph of the host, but one cannot always extract a polynomial-maximum-degree subgraph retaining a constant fraction of its chromatic number. Nguyen–Walczak’s Theorem 2.1 gives, for any \(q\) and any prescribed degree cap, a graph of chromatic number greater than \(q\), with degeneracy bounded in terms of \(q\) alone, whose subgraphs under that cap are all 2-degenerate. The cap can thus be chosen larger than any fixed power of the resulting chromatic number. This is an obstruction to extending Theorem 1 by extraction, **not** a counterexample to Bukh’s conjecture. The general \(k/\log k\) bound remains unresolved. ([arxiv.org](https://arxiv.org/pdf/2609.40192))