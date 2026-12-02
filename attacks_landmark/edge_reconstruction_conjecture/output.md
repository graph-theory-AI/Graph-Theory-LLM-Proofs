```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Every finite simple graph with at least four edges, vertex-cover number k, and more than k(k+5)/2 nonisolated vertices is edge-reconstructible.",
  "would_publish": false,
  "caveats": "This is a sparse-case result, not a resolution. I did not find the vertex-cover bound in the literature checked, but have not established priority exhaustively.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Cogentic (Google Research, using Gemini 4), Unconditional Edge Reconstruction of Simple Graphs of Linear Density, November 25, 2026, repository commit 4a7bc8ab0bc7, Theorem 1.1 and Corollary 1.2; no arXiv ID or DOI found for the graph manuscript.",
    "Joshua A. Grochow and Jacob Urisman, Geometric Complexity Theory and Graph Isomorphism, arXiv:2606.26244v2, Theorem 7.5.",
    "George Tsoukalas et al., Advancing Mathematics Research with AI-Driven Formal Proof Search, arXiv:2605.22763v2, weak bipartite graph reconstruction theorem.",
    "Vladimír Müller, The edge reconstruction hypothesis is true for graphs with more than n · log₂ n edges, DOI 10.1016/0095-8956(77)90074-0."
  ],
  "new_relative_to": "The vertex-cover bound covers graphs below Cogentic's reported m ≥ 1000n threshold without improving that density constant. It also gives a uniform large-order case for every fixed bipartition-side size, whereas Seierstad's small-part results cover all side sizes up to five and some cases for six."
}
```

## Phase 1 — Status as of November 30, 2026

**I found a new density result, but no proof or disproof of the full conjecture.** On November 25, 2026, Google Research released *Unconditional Edge Reconstruction of Simple Graphs of Linear Density*, credited to Cogentic using Gemini 4. Theorem 1.1 claims edge reconstruction for \(m\ge 1000n\); Corollary 1.2 gives the sufficient condition \(\delta(G)\ge 2000\). This changes the asymptotic form of the general density bound from Müller's \(O(n\log n)\) to \(O(n)\). I verified the statement against the primary release, not the correctness of its full proof. The repository announces a separate Lean formalization; Eriksson's subsequent certificate paper explicitly excludes several parts of the argument from its own formalization. **arXiv:2609.40324 is the Cogentic framework paper, not the edge-reconstruction paper.** ([github.com](https://github.com/google-research/google-research/blob/master/cogentic_research_papers/README.md))

I searched for post-review arXiv work on Harary's conjecture and edge decks, citations to the three works in the supplied review, and results in the OpenAI mathematics repository. Grochow–Urisman, Theorem 7.5, gives an invariant-polynomial characterization, not a resolution. The formal result of Tsoukalas et al. concerns a **part-preserving incidence-deletion deck** of a bipartite graph with distinct vertex types, not the ordinary edge deck. I found no full resolution in the OpenAI research overview. One correction to the starting point: for the multiset problem at issue here, **all connected unicyclic graphs** with at least four edges were already covered by the vertex reconstruction of cacti and Greenwell's edge-to-vertex-deck theorem. ([arxiv.org](https://arxiv.org/html/2606.26244v2))

## Phase 2 — A quadratic bound in terms of a vertex cover

**Theorem.** Let \(G\) be a finite simple graph with \(m\ge4\) edges. Write \(k=\tau(G)\) for its minimum vertex-cover size and \(n_+\) for its number of nonisolated vertices. If
\[
                         n_+>\frac{k(k+5)}2,
\]
then \(G\) is determined up to isomorphism by its edge deck.

For example, this covers **every connected bipartite graph with parts of sizes \(6\) and \(b\ge28\)**: its vertex-cover number is at most six, and its order exceeds \(33\). None of these graphs meets \(m\ge1000n\), since \(m\le6b\). Seierstad's thesis proves reconstruction for all bipartite graphs with smaller part at most five and treats some cases with smaller part six. The bound here requires neither bipartiteness nor a supplied vertex cover. ([studylib.net](https://studylib.net/doc/11527016/ulam%E2%80%99s-reconstruction-problem-for-graphs-cand.-scient.-th...))

The difficulty is that choosing a minimum cover independently in each card need not give compatible choices. Instead, the proof finds a **family of small covers that stays exactly the same on an identifiable subdeck**. What remains to reconstruct is a multiset of neighborhoods, up to the symmetries of a known graph.

### 1. Finding a common core without labeling the cards

We may remove the isolated vertices first. Indeed, a star together with isolates is recognizable by the absence of a two-edge matching: with at least four edges, pairwise intersecting edges must have a common endpoint. Otherwise \(\Delta(G)<m\), and for \(2\le j<m\) the deck determines
\(\sum_v\binom{\deg v}{j}\) by counting \(j\)-edge stars, each of which survives in \(m-j\) cards. Together with the order and \(2m\), these sums determine the degree multiset by binomial inversion. Thus we can remove the known number of isolates from every card. Greenwell's theorem now gives the vertex deck of the resulting isolate-free graph. Write \(n=n_+\) and work with this vertex deck. ([arxiv.org](https://arxiv.org/pdf/2210.00338))

For a graph \(X\), let \(c_i(X)\) count its vertex covers of size \(i\), **including nonminimal ones**, with \(c_{-1}(X)=0\). For \(i\ge1\),
\[
                  i\,c_i(G)=\sum_{v\in V(G)}c_{i-1}(G-v).
\]
Thus the deck determines all \(c_i(G)\), and in particular \(k\).

Let \(\mathcal C_j\) be the family of **inclusion-minimal** vertex covers of \(G\) of size at most \(j\), and put \(U_j=\bigcup\mathcal C_j\). There is a test on the individual card \(G-v\) for whether \(v\in U_j\). Namely, define
\[
        b_i(v)=c_i(G-v)+c_{i-1}(G-v)-c_i(G).
\]
This is the number of \(i\)-sets that cover \(G-v\) but do not cover \(G\): of the \(c_i(G)\) covers, exactly \(c_{i-1}(G-v)\) contain \(v\). Consequently,
\[
              v\in U_j \quad\Longleftrightarrow\quad
              b_i(v)>0\text{ for some }0\le i<j.                 \tag{1}
\]
Indeed, adjoining \(v\) to a set counted by \(b_i(v)\) gives a cover in which \(v\) is indispensable, so a minimal subcover still contains \(v\). Conversely, removing \(v\) from any minimal cover containing it gives a set counted on the right. This uses the distinction between minimum and inclusion-minimal covers; their behavior under vertex deletion is also studied by Dalili–Faridi–Traves, Lemma 3.3. ([usna.edu](https://www.usna.edu/Users/math/traves/_files/documents/reconstruction.pdf))

Choose the **first** \(q\ge k\) for which \(U_q=U_{q+1}\). This is detectable by (1): the sets are nested, so it suffices to compare their cardinalities. Put
\[
        B=U_q,\qquad D=\bigcap_{C'\in\mathcal C_q}C',
        \qquad P=V(G)\setminus B,\qquad h=|D|.
\]
Retain the cards deleting a vertex of \(P\). For every retained card \(G-v\), (1) says that all covers of \(G-v\) of size at most \(q\) also cover \(G\), since \(v\notin U_{q+1}\). Moreover, all members of \(\mathcal C_q\) avoid \(v\). It follows that **the minimal covers of size at most \(q\) in the retained card are exactly \(\mathcal C_q\)**. In particular, both \(B\) and \(D\) can be marked inside each retained card.

Every neighbor of a vertex of \(P\) belongs to \(D\): the other endpoint of such an edge must be in every cover in \(\mathcal C_q\). Thus \(P\) is independent. If \(P\ne\varnothing\), a retained card reveals the marked graph \(F=(G[B],D)\). Fix a representative of \(F\), and let \(\Gamma\) be the permutation group on \(D\) induced by its automorphisms. Then \(|\Gamma|\le h!\).

It remains to find the multiset
\[
                         M=\{\!\{N(v):v\in P\}\!\}
\]
on \(2^D\), up to \(\Gamma\). The retained cards give **precisely its one-element-deletion deck up to \(\Gamma\)**: choosing a different identification of the marked core changes a card's neighborhoods by an element of \(\Gamma\), and each occurrence in \(M\) is deleted once. Conversely, the orbit of \(M\), together with \(F\), determines \(G\). All these steps apply to any graph with the same deck, not just to a competitor promised to have a particular core.

### 2. A bound for multiset deletion under a group action

**Lemma.** Let a finite group \(\Gamma\) act on a finite set \(\Omega\), with \(|\Gamma|\le h!\). If two inequivalent multisets of size \(t\) on \(\Omega\) have the same one-element-deletion deck up to \(\Gamma\), then
\[
                              t\le \binom h2+1.                    \tag{2}
\]

**Proof.** For \(h\le1\) the group is trivial, and summing the multiplicity vectors of all cards recovers \((t-1)\) times the original vector. For \(h\ge2\) the assertion is automatic when \(t\le2\), so assume \(t\ge3\).

View a multiset as a vector \(z\in\mathbb N^\Omega\) with coordinate sum \(t\). Let \(L\) be the difference of the uniform probability measures on the two distinct orbits, acting on polynomial functions of \(z\); let \(S\) be the union of the orbits. For a multi-index \(\beta\), put
\[
                        B_\beta(z)=\prod_i\binom{z_i}{\beta_i}.
\]
Deleting a uniformly random occurrence leaves, in expectation, \((t-|\beta|)B_\beta(z)/t\) choices counted by \(B_\beta\). The distributions of the randomly relabeled deletion cards coincide, so \(L(B_\beta)=0\) for \(|\beta|<t\). These polynomials span all polynomials of degree less than \(t\).

Choose the lexicographically first \(\alpha\in S\), for any fixed coordinate order. At total degree \(t\), \(B_\beta(z)\) is exactly the indicator of \(z=\beta\) on the integer simplex of weight \(t\). Since the lower-degree terms vanish under \(L\), this implies \(L(z^\alpha)\ne0\), whereas \(L\) kills every monomial preceding \(z^\alpha\) in degree-then-lexicographic order. It follows that the monomials
\[
                            \{z^\gamma:0\le\gamma\le\alpha\}
\]
are linearly independent as functions on \(S\). Otherwise, take the leading monomial \(z^\gamma\) of a relation and multiply by \(z^{\alpha-\gamma}\). Applying \(L\) gives a contradiction, because only the leading term survives. Hence
\[
                        \prod_i(\alpha_i+1)\le |S|\le 2h!.         \tag{3}
\]

There is a second restriction: **the positive coordinate values of \(\alpha\) have no gaps**. To see this, the two parents have the same multiplicity histogram. Indeed, the symmetric sums \(\sum_i\binom{z_i}{j}\) agree for \(1\le j<t\). The sum for \(j=2\) detects concentration on a single coordinate, in which case any card already determines the orbit. Otherwise every coordinate is at most \(t-1\), and binomial inversion gives the histogram. Now if a value \(s\ge2\) occurs but \(s-1\) does not, delete from an \(s\)-coordinate. The known histogram identifies the deleted level, and the card has a unique \((s-1)\)-coordinate to increment. The parent orbit would be determined, a contradiction.

Write \(T_j=j(j+1)/2\). For a gap-free list of positive integers with sum \(t=T_j+b\), \(0\le b\le j\), the minimum possible product of one plus its entries is
\[
                                (j+1)!(b+1).                      \tag{4}
\]
To prove this, reserve one entry of each value from \(1\) through the maximum. If two extra entries \(u\le v\) remain, replace them by \(u-1,v+1\), discarding a zero. There is still no gap, but the product strictly decreases, since \(u(v+2)<(u+1)(v+1)\). A minimizer therefore consists of \(1,\ldots,j\) and at most one extra entry \(b\), proving (4).

The minimum in (4) increases strictly with \(t\). At \(t=T_{h-1}+2\) it exceeds \(2h!\): it is \(3h!\) for \(h\ge3\), and \(6\) for \(h=2\). This contradicts (3) for every \(t\ge T_{h-1}+2\), proving (2). \(\square\)

The lemma is sharp for general actions. Let \(S_h\) act on \(h\) ordinary coordinates and two extra coordinates \(+,-\), interchanging the latter exactly for odd permutations. Give the ordinary coordinates multiplicities \(0,1,\ldots,h-1\), and put one occurrence at \(+\) in one parent and at \(-\) in the other. The parents are inequivalent. Deleting the extra occurrence makes them identical; deleting an ordinary occurrence makes two consecutive coordinates equal, so their transposition matches the cards. This is an obstruction for the **auxiliary multiset problem**, not a graph counterexample.

### 3. Bounding the size of the core

It remains to relate \(|B|\) and \(h\) to \(k\). Fix a minimum cover \(C\), and set \(I=V(G)\setminus C\). For independent \(A\subseteq C\), write
\[
                   N_I(A)=N(A)\cap I,\qquad
                   s(A)=|N_I(A)|-|A|.
\]
We have \(s(A)\ge0\), since \((C\setminus A)\cup N_I(A)\) is a cover and \(C\) is minimum.

Let \(W_j\) be the union of all independent \(A\subseteq C\) with \(s(A)\le j\). Then
\[
 U_{k+j}=C\cup N_I(W_j),\qquad
 \bigcap_{C'\in\mathcal C_{k+j}}C'=C\setminus W_j.                 \tag{5}
\]
Indeed, for a minimal cover \(C'\) in this family, \(A=C\setminus C'\) is independent and \(C'\setminus C=N_I(A)\): each member of \(C'\setminus C\) needs a neighbor in \(A\) to be indispensable. Conversely, the cover \((C\setminus A)\cup N_I(A)\) has a minimal subcover still containing **all** of \(N_I(A)\), because it omits \(A\). This proves both identities.

Put \(r=q-k\) and \(a=|W_r|\), so \(h=k-a\). Build \(W_r\) in stages \(j=0,\ldots,r\). At stage \(j\), add independent sets of surplus \(s(A)\le j\), each introducing at least one new vertex, until their cumulative union is \(W_j\). There are at most \(a\) additions. By the choice of the *first* equality \(U_q=U_{q+1}\), every stage \(1,\ldots,r\) strictly enlarged the union in (5) and hence enlarges \(W_j\). Thus the \(i\)-th set added has surplus at most \(i\), numbering additions from one.

For a cumulative union \(W\) and the next set \(A\),
\[
       |N_I(W)\cap N_I(A)|\ge |N_I(W\cap A)|\ge |W\cap A|,
\]
where the last inequality uses the independence of \(W\cap A\), not of \(W\). Consequently, adding \(A\) increases \(|N_I(W)|-|W|\) by at most \(s(A)\). Summing gives
\[
                       |N_I(W_r)|\le a+T_a,\qquad
                       |B|\le k+a+T_a.                            \tag{6}
\]

If reconstruction fails, Section 1 and the lemma give \(|P|\le\binom h2+1\); this inequality also holds if there were no retained cards. When \(h\ge1\), (6) gives
\[
\begin{aligned}
 n&\le k+a+T_a+\binom h2+1\\
  &=2k+T_k+1-h(a+2)
   \le 2k+T_k .
\end{aligned}
\]
When \(h=0\), every vertex of \(P\) would be isolated, so \(P=\varnothing\) and (6) gives the same bound. Therefore any failure requires \(n\le 2k+T_k=k(k+5)/2\). This proves the theorem.

**Remaining gap.** After isolates are removed, the cover bound restricts a counterexample to \(n\le k(k+5)/2\). If Cogentic's density claim holds, it must also have \(m<1000n\). These restrictions are compatible: neither argument rules out sparse graphs whose minimum vertex cover is a substantial fraction of their order.