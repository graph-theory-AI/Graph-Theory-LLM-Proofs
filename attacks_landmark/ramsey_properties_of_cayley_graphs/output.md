```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I prove a bound of O(log N + r log log(4N)), where r is the larger of the 2-rank and 3-rank of the abelian group, answering Schildkraut's Question 12.6 affirmatively.",
  "would_publish": true,
  "caveats": "The bound is not O(log N) for all groups; in particular it does not settle the elementary abelian 2- and 3-group cases.",
  "status_check": "partially_advanced",
  "status_sources": [
    "David Conlon, Jacob Fox, Huy Tuan Pham, Liana Yepremyan, On the clique number of random Cayley graphs and related topics, arXiv:2412.21194",
    "Carl Schildkraut, Abelian structure in approximate groups and Alon's conjecture on Ramsey Cayley graphs, arXiv:2512.15125",
    "Noga Alon, Huy Tuan Pham, Random Cayley graphs and random sumsets, arXiv:2509.02561",
    "Nathan Tung, Coloring sparse random Cayley graphs, arXiv:2606.23762"
  ],
  "new_relative_to": "Relative to Schildkraut, arXiv:2512.15125, Theorem 1.9, the abelian result below removes the cyclic-subgroup exclusion and allows both small-prime ranks up to log N / log log N. The family in his Question 12.6 is covered even by the uniform random Cayley graph."
}
```

## Phase 1 — Status as of November 30, 2026

I found **no resolution of the full conjecture**. The substantive omission from the supplied review is Carl Schildkraut’s paper, posted **December 17, 2025**, so it predates the May 8, 2026 review. His Corollary 1.8 covers all groups of almost all orders, not just abelian groups. More relevant here, his Theorem 1.9 gives a sufficient condition excluding large elementary abelian subgroups at 2 and 3 **and** a cyclic subgroup of a specified highly divisible order. In §12.2 he singles out an abelian family testing the last restriction; this is Question 12.6 below. ([arxiv.org](https://arxiv.org/abs/2512.15125v1))

Conlon–Fox–Pham–Yepremyan (CFPY) prove the almost-all-orders abelian result, the \((2+o(1))\log_2 N\) result for vector spaces of characteristic at least 5, and its self-complementary version in characteristic \(1\bmod 4\). Their general uniform-random bound is \(O(\log N\log\log N)\). They explicitly leave open even a necessary subspace-coloring consequence for \(\mathbb F_2^n\). ([arxiv.org](https://arxiv.org/abs/2412.21194))

I searched for post-review work by the two arXiv identifiers, “Ramsey Cayley graphs,” Schildkraut’s “Question 12.6,” and the binary subspace-coloring formulation, including searches for AI-assisted proofs. I found no relevant entry in the November 24, 2026 OpenAI mathematics overview. Alon–Pham study sparse independence bounds, and Tung’s June 2026 result concerns proper 3-colorability, a different conjecture of Alon. I also checked a purported “Theorem 117” restating the problem: its entire argument suggests an implication from Erdős–Hajnal without establishing one. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

## Phase 2 — A bound in terms of the 2- and 3-ranks

Write \(d(B)\) for the minimum number of generators of an abelian group \(B\), and use base-two logarithms. A *homogeneous set* is a clique or an independent set.

**Theorem.** Let \(G\) be a finite abelian group of order \(N\ge2\), and put
\[
r=\max\bigl\{\dim_{\mathbb F_2}G[2],\ \dim_{\mathbb F_3}G[3]\bigr\}.
\]
There is an absolute \(C\) and a symmetric connection set \(S\subseteq G\setminus\{0\}\) such that every homogeneous set in \(\operatorname{Cay}(G,S)\) has size at most
\[
C\bigl(\log N+r\log\log(4N)\bigr). \tag{1}
\]
Moreover, for a **uniformly random** symmetric connection set, the same conclusion holds with high probability with \(d(G)\) in place of \(r\).

In particular, the conjectured bound holds with an absolute constant whenever \(r\le \log N/\log\log(4N)\), **without any restriction on cyclic subgroup orders**.

**Application to Schildkraut’s Question 12.6.** Let
\[
L_n=\operatorname{lcm}(1,\ldots,2^{2^n}),\qquad
G_n=(\mathbb Z/L_n\mathbb Z)^n.
\]
Here \(d(G_n)=n\), whereas \(\log |G_n|=n\log L_n\) and \(\log L_n\ge 2^n\). Consequently
\[
\frac{n\log\log(4|G_n|)}{\log |G_n|}\longrightarrow 0.
\]
Thus even the uniform model gives Ramsey Cayley graphs for this family. This is the family asked about in the paper, not just its bounded-rank counterpart. ([arxiv.org](https://arxiv.org/html/2512.15125v1))

The key to the proof is to count **where a small-difference set can be embedded**, not only how many abstract additive configurations there are. A finite subgroup inside its second difference set accounts for all but \(O(K)\) generators, where \(K=|A-A|/|A|\). The coloring controls the part of this subgroup coprime to 6; only the rest incurs the rank cost in (1).

### 1. A subgroup lemma

We use the Plünnecke–Ruzsa inequality in the form
\[
|iA-jA|\le K^{i+j}|A|,\qquad K=|A-A|/|A|,\quad i+j\ge2.
\]
This follows by taking the initial set to be \(-A\) and the summand to be \(A\). ([arxiv.org](https://arxiv.org/pdf/1101.3507))

**Lemma.** Suppose \(A\) is a nonempty finite set generating an abelian group \(U\), not necessarily finite. Write \(t=|A|\) and \(K=|A-A|/t\). There exists a finite subgroup \(H\le U\) such that
\[
H\subseteq 2A-2A,\qquad |H|\le K^4t,\qquad d(U/H)=O(K). \tag{2}
\]

**Proof.** Apply Sanders’s Bogolyubov–Ruzsa lemma, Theorem 1.1, to \(A,-A\). It gives a symmetric coset progression \(M=H+P\subseteq2A-2A\), with
\[
|M|\ge t\exp[-O(\log^{O(1)}(2K))],\qquad
\operatorname{rank}P=O(\log^{O(1)}(2K)).
\]
Here \(P\) is centered, so \(H\subseteq M\), and the asserted bound on \(|H|\) follows. ([msp.org](https://msp.org/apde/2012/5-3/apde-v5-n3-p05-p.pdf))

Let \(V=\langle M\rangle\), and let \(B\) be the image of \(A\) in \(U/V\). Choosing one representative in \(A\) for each point of \(B\) gives \(|B|\) disjoint translates of \(M\) in \(A+M\). Thus
\[
|B||M|\le |3A-2A|\le K^5t,
\qquad \log(2|B|)=O(\log^{O(1)}(2K))=O(K). \tag{3}
\]
One cannot simply assume that \(B\) has difference ratio \(K\), since the fibers of \(A\to B\) may be unequal. Instead, let \(w(b)\) be their sizes and put \(Y_j=\{b:w(b)\ge j\}\). Then
\[
\sum_{j\ge1}|Y_j-B|\le |A-A|,\qquad
\sum_{j\ge1}|Y_j|=t.
\]
Indeed, the multiplicity with which \(\delta\in B-B\) is counted on the left is \(\max_{b-b'=\delta}w(b)\). The fiber of \(A-A\) above \(\delta\) has at least this size, by fixing a representative of \(b'\). Hence some nonempty level \(Y\) satisfies
\[
|Y-Y|\le |Y-B|\le K|Y|. \tag{4}
\]

Color the edges of the complete graph on \(Y\) by their differences up to sign. Each color has maximum degree two, so it can be split into at most three matchings. This gives a proper edge-coloring with at most \(3K|Y|\) colors. By CFPY Lemma 3.9, there is a tree on at least \(|Y|/4\) vertices using \(O(K+\log(2|Y|))\) colors. The singleton case is immediate. Let \(W\) be the subgroup generated by the underlying differences of those colors. One coset of \(W\) contains a set \(Y_0\subseteq Y\) of size at least \(|Y|/4\). ([arxiv.org](https://arxiv.org/html/2412.21194v1))

For representatives \(b\) of distinct \(W\)-cosets meeting \(B\), the sets \(Y_0-b\) are disjoint in \(Y-B\). By (4), there are at most \(4K\) such cosets. Their representatives together with the generators of \(W\) generate \(\langle B\rangle=U/V\). By (3), this takes \(O(K)\) generators. Finally \(V/H\) is generated by the directions of \(P\), also \(O(K)\) in number. This proves (2). \(\square\)

### 2. What the coloring forces in \(2X-2X\)

Decompose \(G=B_0\oplus J\), where \(B_0\) is the product of the Sylow 2- and 3-subgroups and \(\gcd(|J|,6)=1\). Thus \(d(B_0)=r\).

Use the CFPY coloring on \(J\): on the nonzero sign classes \([x]=\{x,-x\}\), doubling is a permutation without fixed points. On each cycle take a maximal matching of consecutive classes and give the endpoints of each matched edge opposite colors, with a fair random orientation. Give every unmatched class, and every sign class outside \(J\), an independent fair color. Take \(S\) to be the union of the red classes. This is the construction used in CFPY’s large-subgroup argument; the analysis below does not require \(J\) to have small index. ([arxiv.org](https://arxiv.org/html/2412.21194v1))

For any fixed \(X\subseteq G\), writing \(m=|X-X|\), we have
\[
\Pr(X\text{ is homogeneous})\le 2^{(3-m)/2}. \tag{5}
\]
Indeed, there are at least \((m-1)/2\) nonzero sign classes of differences. If they include both ends of a matched edge, homogeneity is impossible. Otherwise their colors are independent.

If \(F\) is homogeneous in a coset of \(J\), then
\[
|F-F|\ge |F|^{1+1/144}. \tag{6}
\]
In fact, for nonzero \(y\in J\), the four successive classes of \(y,2y,4y,8y\) contain a matched edge, including when the cycle has length two or three. So these four elements cannot all lie in \(F-F\). Now apply CFPY Lemma 4.5 to a translate of \(F\) in \(J\), with multipliers \(1,2,4,8\). ([arxiv.org](https://arxiv.org/html/2412.21194v1))

Here is the further consequence we need. Suppose \(X\) is homogeneous, \(|X|=t\), and \(|X-X|=Kt\). Let \(s\) be the number of \(J\)-cosets met by \(X\), and take a largest fiber \(F\), of size \(u\). Translating \(F-F\) by one point from each occupied coset gives
\[
s|F-F|\le |2X-X|\le K^3t.
\]
Since \(t/s\le u\), (6) gives \(u\le K^{432}\). Apply the disjoint-translates argument again, this time to \(D=(2X-2X)\cap J\). It yields
\[
s|D|\le |3X-2X|\le K^5t,
\qquad\boxed{|(2X-2X)\cap J|\le K^{437}.} \tag{7}
\]
In particular, (7) is a **deterministic necessary condition** for homogeneity. It will be applied before taking a union bound.

### 3. Counting realizations of a small-difference set

Fix \(t\) and \(m=Kt\). Call a \(t\)-set *eligible* if it has \(m\) differences and satisfies (7). I claim that for \(1\le K\le\log t\), the number of eligible sets in \(G\) is at most
\[
2^{o(t)}(C_0K)^t\,N^{C_0K}(K^4t)^r, \tag{8}
\]
where \(C_0\) is absolute and the error is uniform in this range of \(K\).

First count Freiman isomorphism types, where an isomorphism preserves and reflects all equalities between two-term sums. Since \(|X+X|\le K^2t\), Green–Ruzsa’s finite-model proposition gives each type a representative in a finite abelian group of order at most \(M\) with \(\log M=(\log(2t))^{O(1)}\). There are at most \(2^{O((\log M)^2)}\) isomorphism types of such groups, by listing cyclic factors. In each group, CFPY Theorem 1.2 bounds the number of representatives by \(M^{O(K+\log t)}(CK)^t\), since Freiman isomorphism preserves \(|X-X|\). Thus the number of types is at most \(2^{o(t)}(CK)^t\): all factors other than \((CK)^t\) have logarithm polynomial in \(\log(2t)\). ([arxiv.org](https://arxiv.org/pdf/math/0505198))

For a fixed type, take its universal Freiman group \(U\). Explicitly, take one free abelian generator per point and impose the relations \(e_a+e_b=e_c+e_d\) for all true two-term sum equalities. Let \(A\subseteq U\) be the images of the generators. Then \(A\) has the original type, and every realization \(X\subseteq G\) of this type is the image of \(A\) under a homomorphism \(\phi:U\to G\) restricting to a Freiman isomorphism. This presentation also accounts for translates; we have not fixed any point to be zero. ([cs.umd.edu](https://www.cs.umd.edu/~gasarch/COURSES/752/S25/BOOKS/AddComb.pdf))

Choose \(H\) from (2) **once for this type**. The restriction \(\phi|_H\) is injective: if \(h=a+b-c-d\in H\) maps to zero, reflection of the corresponding two-term equality gives \(h=0\). Decompose \(H=H_{23}\oplus H'\) into its \(\{2,3\}\)-primary part and its part coprime to 6. For an eligible realization,
\[
\phi(H')\subseteq (2X-2X)\cap J.
\]
Consequently \(|H'|\le K^{437}\); if not, this type has no eligible realizations. In particular \(H'\) has \(O(K)\) generators. There are at most \(N^{O(K)}\) choices for its image map.

On the other hand, \(H_{23}\) maps into \(B_0\), a product of \(r\) cyclic groups. A finite abelian group \(E\) has at most \(|E|\) homomorphisms to any one cyclic group, as follows by decomposing \(E\) into cyclic factors. Hence there are at most
\[
|H_{23}|^r\le (K^4t)^r
\]
choices for this restriction. Once \(\phi|_H\) is fixed, \(\phi\) is determined by the images of lifts of generators of \(U/H\). By (2) this costs at most another \(N^{O(K)}\). Multiplying by the number of types proves (8).

### 4. The probability estimate

For \(K>\log t\), CFPY Theorem 1.2 directly bounds the number of **all** \(t\)-sets with \(Kt\) differences by \(N^{O(K)}(CK)^t\). Together with (8), this gives, over the full range \(1\le K\le t\),
\[
\log\#\{\text{eligible sets}\}
\le bK\log N+t\log(bK)+r\log(K^4t)+o(t) \tag{9}
\]
for an absolute \(b\). ([arxiv.org](https://arxiv.org/html/2412.21194v1))

Set \(L=\log N\) and \(t=\lceil a(L+r\log(2+L))\rceil\), with \(a\) a sufficiently large absolute constant. Since \(r\le L\), for all sufficiently large \(N\) we have \(\log t\le2\log(2+L)\). In particular,
\[
bK\log N\le bKt/a,\qquad r\log(K^4t)\le 10t/a.
\]
Fix an integer \(K_0\) large enough that \(\log(bK)\le K/16\) for \(K\ge K_0\). Increasing \(a\) if needed, (9) is at most \(Kt/4\) for \(K\ge K_0\) and sufficiently large \(N\). By (5), the probability of a homogeneous \(t\)-set with at least \(K_0t\) differences is at most
\[
\sum_{m=\lceil K_0t\rceil}^{t^2} 2^{m/4}2^{(3-m)/2}=o(1). \tag{10}
\]

It remains to account for homogeneous sets of *very small* difference ratio; directly summing (9) for those would not work. If there were a homogeneous set of size \(k=40K_0t\), color the edges on its vertices by differences up to sign. Every color has maximum degree at most two. CFPY Lemma 2.7 gives a \(t\)-subset spanning at least \(k/40=K_0t\) distinct colors, since \(t\ge\sqrt{k/2}\) for sufficiently large \(t\). This subset is still homogeneous and has at least \(K_0t\) differences, the event excluded by (10). This proves (1), after enlarging the constant for bounded \(N\). ([arxiv.org](https://arxiv.org/html/2412.21194v1))

For the uniform-model assertion, omit all pairing. Inequality (5) still holds. In the counting step, dispense with eligibility and bound **all** homomorphisms \(H\to G\) by \(|H|^{d(G)}\le(K^4t)^{d(G)}\). Everything else in (8)–(10) is unchanged.

The remaining gap is visible in this last count. For \(G=\mathbb F_2^n\), the rank cost is \(n\log t\), and the bound is still \(O(n\log n)\), not \(O(n)\). The argument removes the highly divisible cyclic obstruction in the abelian problem; it does not remove the high-rank elementary abelian obstruction.