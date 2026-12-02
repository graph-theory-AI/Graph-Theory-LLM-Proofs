```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The conjecture remains open; I prove a quadratic order bound in terms of vertex-cover number for any counterexample, and construct reconstructible bipartite graphs whose decks differ in only O(n/log n) cards.",
  "would_publish": true,
  "caveats": "The order bound is necessary for a counterexample, not sufficient; the high-overlap construction does not give equal decks. Priority is assessed against the literature located.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Max Zinchenko, Two Types of Cards in Kelly-Ulam Conjecture, arXiv:2611.13728, Theorem 1.1",
    "Sergey Ivanov, Nonisomorphic Graphs Can Share an Arbitrarily Large Fraction of Their Vertex-Deleted Cards, arXiv:2608.11930, Theorem 3.3 and Corollary 3.4",
    "George Tsoukalas et al., Advancing Mathematics Research with AI-Driven Formal Proof Search, arXiv:2605.22763, Appendix B.4",
    "J. Antony Aravind and S. Monikandan, A Reduction of the Reconstruction Conjecture using Domination and Vertex Pair Parameters, arXiv:2601.00620",
    "Irene Heinrich, Masashi Kiyomi, Yota Otachi and Pascal Schweitzer, Interval Graphs are Reconstructible, arXiv:2504.02353v2",
    "Brendan D. McKay, Reconstruction of small graphs and digraphs, arXiv:2102.01942"
  ],
  "new_relative_to": "Alon–Caro–Krasikov–Roditty, Combinatorial reconstruction problems, DOI 10.1016/0095-8956(89)90016-6, §3.1, treat distinct neighborhoods on one side of a bipartite graph. I give a multiplicity-sensitive extension and a bound for arbitrary graphs with small vertex cover. Relative to Ivanov, arXiv:2608.11930, I replace the superexponential selector in Theorem 3.3 by a bipartite O(2^r)-vertex selector and obtain an explicit overlap rate for every sufficiently large order."
}
```

## Phase 1 — Status as of November 30, 2026

**I found no verified proof or disproof for finite simple graphs.** Two post-review results bear directly on the ordinary vertex deck:

- **Zinchenko, November 10:** Theorem 1.1 of arXiv:2611.13728 claims reconstructibility when the deck contains exactly **two isomorphism types** of cards. This is a preprint result, not a claim for arbitrary decks; my argument below does not depend on its proof. ([arxiv.org](https://arxiv.org/abs/2611.13728))
- **Ivanov, August 12:** For every \(\alpha<1\), there are arbitrarily large connected nonisomorphic graphs on \(n\) vertices sharing more than \(\alpha n\) cards, **counting multiplicities**. This disproves the Bowler–Brown–Fenner overlap prediction, not Kelly–Ulam. The distinction matters: the proposed counterexample at order 78 shares **51 of 78** cards. ([arxiv.org](https://arxiv.org/html/2608.11930v1))

I also checked the AI results. Tsoukalas et al. prove a **part-preserving bipartite incidence-deletion** theorem under 2-connectivity and distinct vertex types. Cogentic's linear-density result is for **edge** deletion. I found no ordinary vertex-reconstruction resolution in the `openai/math` results overview. The older O'Shea–Wilkins general proof claim, including its corrigendum, is not a basis for declaring the problem solved: compatibility of the card isomorphisms has been specifically challenged, and subsequent specialist work still states the general problem as open. ([arxiv.org](https://arxiv.org/html/2605.22763v2))

Three details update the starting point. The interval-graph paper was revised on May 12, retaining its interval-graph conclusion. Aravind–Monikandan's January preprint gives a reduction to particular 2-connected graphs, not a solution. And the supplied model attempt's odd-degree-class hypothesis is unnecessary: **Hong's theorem already gives reconstructibility from the existence of a controllable card**, as stated in Wang–Wen–Guo, Theorem 4. I do not count that attempt as progress. ([arxiv.org](https://arxiv.org/abs/2504.02353v2))

## Phase 2 — Results

Write \(\tau(G)\) for the minimum size of a vertex cover. The main positive result is:

**Theorem 1.** If an \(n\)-vertex graph \(G\) with \(\tau(G)=k\ge1\) has a nonisomorphic deck mate, put
\[
d=k+\left\lceil\frac{k}{\log_2(k+1)}\right\rceil .
\]
Then
\[
\boxed{\quad n\le \binom d2+4k\log_2(2n)+3.\quad} \tag{1}
\]
In particular, for every \(\varepsilon>0\) and all sufficiently large \(k\), **every graph with vertex-cover number \(k\) and more than \((\tfrac12+\varepsilon)k^2\) vertices is reconstructible**. The mate is not assumed in advance to have any particular structure.

A more direct bound holds for unbalanced bipartite graphs. In the other direction, I give a quantitative strengthening of Ivanov's overlap construction. The common issue in both arguments is whether multiplicities of identical neighborhoods can conceal a permutation.

### 1. A moment bound for deletion decks

For a nonnegative integer vector \(x\), write \(|x|=\sum_i x_i\). Here is the rank estimate used in the proof.

**Lemma.** Let \(\mu\ne0\) be a finitely supported signed measure on integer vectors \(x\ge0\) with \(|x|=m\). Suppose
\[
L(p):=\sum_x\mu(x)p(x)=0\qquad(\deg p<m).
\]
If \(w\) is the lexicographically largest vector in its support, then
\[
|\operatorname{supp}\mu|\ \ge\ \prod_i(w_i+1). \tag{2}
\]

**Proof.** For any \(q\ge0\) of total degree \(m\),
\[
L(z^q)=\left(\prod_i q_i!\right)\mu(q).
\]
Indeed, replacing each power by its falling factorial changes the monomial only in lower degrees. On the layer \(|x|=m\), the resulting product vanishes except at \(x=q\).

Index a square matrix by \(0\le u,v\le w\), coordinatewise, and put
\[
M_{uv}=L(z^{\,w+u-v}).
\]
Order the indices by increasing total degree, breaking ties by **decreasing** lexicographic order. Above the diagonal, either the exponent has degree less than \(m\), or it has degree \(m\) and is lexicographically larger than \(w\). Thus \(M\) is triangular, with nonzero diagonal \(L(z^w)\). On the other hand,
\[
M_{uv}=\sum_x \mu(x)\,x^u x^{w-v},
\]
a sum of one rank-one matrix per support point. Comparing ranks proves (2). \(\square\)

Now let a finite group \(\Gamma\) permute a finite coordinate set. Regard \(x\) as a multiset of size \(m\), known up to \(\Gamma\). Its deletion deck contains the orbit of \(x-e_i\) with multiplicity \(x_i\).

Let \(\nu_x\) be uniform on the orbit of \(x\). Equality of deletion decks is equivalent to equality of the moments of \(\nu_x\) through degree \(m-1\). To see this, use the polynomial basis
\[
p_q(z)=\prod_i\binom{z_i}{q_i}.
\]
Its orbit average counts submultisets of orbit type \([q]\), divided by the size of that orbit. Counts for \(|q|<m-1\) follow from the deletion deck because each selected submultiset occurs in \(m-|q|\) cards. Conversely, the counts for \(|q|=m-1\) give the deletion deck itself. This is the multiset-deck and moment correspondence used by Radcliffe–Scott. ([math.unl.edu](https://math.unl.edu/faculty/Radcliffe/Group.pdf))

**Orbit bound.** If \(m\ge3\) and \(x\) has an inequivalent deletion-deck mate \(y\), then
\[
\prod_i(1+x_i)\le 2|\Gamma|. \tag{3}
\]
Moreover, if \(R=\max_i x_i\), every positive integer \(1,\ldots,R\) occurs among the multiplicities of \(x\).

For the first assertion, the multiplicity histograms of \(x,y\) agree. Indeed, the moments give \(\sum_i\binom{x_i}{j}\) for \(j<m\). The case of a single occupied coordinate is detected by \(j=2\) and is reconstructible from one card. Otherwise all entries are at most \(m-1\), and descending binomial inversion recovers the histogram. Apply (2) to \(\nu_x-\nu_y\): its two orbits are disjoint, its support has at most \(2|\Gamma|\) elements, and the product in (2) is the same on both orbits.

For the second assertion, suppose \(j\ge2\) occurs but \(j-1\) does not. Take a card decrementing a \(j\). The known histogram identifies the deleted multiplicity, and the card has **exactly one** coordinate of multiplicity \(j-1\). Incrementing it reconstructs \(x\) up to \(\Gamma\), a contradiction.

A useful numerical consequence, including \(m\le2\), is
\[
|\Gamma|\le a!,\quad a\ge2,\quad x\text{ not reconstructible}
\quad\Longrightarrow\quad
m\le\binom a2+1. \tag{4}
\]
Here is the extremal calculation. For a gap-free list of positive multiplicities with sum \(m=\binom{q+1}{2}+h\), \(0\le h\le q\), the product of one plus its entries is at least \((q+1)!(h+1)\). Reserve one entry of each size \(1,\ldots,R\). If the remaining entries sum to at least \(R+1\), transfer units from smaller remaining entries to the largest until it reaches \(R+1\), and reserve it too. Each transfer from \(v\) to \(u\ge v\) replaces \((u+1)(v+1)\) by \((u+2)v\), decreasing the product. When the remainder is less than the next size to reserve, combine it into one entry, again without increasing the product. The final list is \(1,\ldots,q\) and the remainder \(h\). If \(m>\binom a2+1\), its product exceeds \(2a!\), contrary to (3).

### 2. A bipartite case allowing repeated neighborhoods

**Theorem 2.** Let \(G\) be 2-connected and bipartite with sides \(A,B\) of sizes \(a,b\), where \(2\le a\le b-2\). Write
\[
m_T=|\{v\in B:N(v)=T\}|\qquad(T\subseteq A).
\]
Either of the following suffices for ordinary vertex reconstructibility:
\[
\boxed{\quad \prod_{T\subseteq A}(1+m_T)>2a!
\qquad\text{or}\qquad
b>\binom a2+1.\quad} \tag{5}
\]

**Proof.** Every card is connected and bipartite. A nonbipartite mate would have a shortest odd cycle containing every vertex, hence would itself be a chordless odd cycle. Its cards would be paths, inconsistent with the bipartition sizes \(a-1,b\) on a card deleting from \(A\). Thus every mate is also 2-connected and bipartite.

The largest side size appearing in any card is \(b\), determining both original side sizes. The cards deleting from \(B\) are precisely those with side sizes \(a,b-1\); in each, the intact \(a\)-vertex side is identifiable. These cards give exactly the one-deletion deck of \((m_T)_{T\subseteq A}\) under \(S_a\). Its orbit specifies the full bipartite graph. Now apply (3) and (4). \(\square\)

When all neighborhoods on \(B\) are different, the product is \(2^b\), recovering the factorial criterion in Alon–Caro–Krasikov–Roditty, §3.1, p. 158. The point of (5) is that it also treats **arbitrary repetitions**, without supplying colors or vertex labels as additional input. ([web.math.princeton.edu](https://web.math.princeton.edu/~nalon/PDFS/Publications2/Combinatorial%20reconstruction%20problems.pdf))

### 3. Proof of the vertex-cover bound

Fix a labelled graph \(T\) on \(t<n\) vertices. For every induced embedding \(\phi:T\hookrightarrow X\), form the vector \(c_\phi\) indexed by subsets of \(V(T)\): its \(S\)-entry counts outside vertices whose neighborhood on the embedded copy pulls back to \(S\). The ordinary deck determines
\[
\sum_{\phi}p(c_\phi) \qquad\text{for every }\deg p<n-t. \tag{6}
\]
Indeed, for \(p=p_q\) this counts an embedding and a selection of \(|q|\) outside vertices of prescribed types. Every such configuration is counted in exactly \(n-t-|q|\) cards. In particular, (6) does **not** assume a consistent labelling across cards.

Suppose \(G,H\) are nonisomorphic deck mates. We may take \(n>2k+2\), since otherwise (1) is immediate. Let \(\nu\le k\) be the maximum matching size of \(G\). Existence of matchings of sizes \(\nu\) and \(\nu+1\) can be tested on proper subgraphs, so \(H\) has the same maximum matching size. Take for \(T\) the graph induced by the endpoints of a maximum matching of \(G\), with \(t=2\nu\).

For **every** embedding of this \(T\) in either graph, the outside vertices are independent: any outside edge would enlarge the matching. Consequently \(c_\phi\), together with \(T\), determines the original graph. The two graphs therefore have disjoint sets of profile vectors. Subtract their profile counting measures. By (6) the difference annihilates degrees below \(n-t\), and its support size is at most \(2n^t\).

By (2), some profile has at most \(\log_2(2n^t)\) nonzero entries. Outside vertices of any one type in this profile have identical **open** neighborhoods in the entire graph. Hence at least one of \(G,H\) has at most
\[
L=2k+1+2k\log_2 n
\]
distinct open neighborhoods.

It remains to control how many times these neighborhoods repeat. Collapse vertices with equal open neighborhoods to single vertices; call the resulting graph \(F\) the **quotient**. Its classes are independent, adjacency between classes is all or nothing, and \(F\) itself has distinct open neighborhoods. The original graph is specified by \(F\) and its class sizes up to \(\operatorname{Aut}(F)\).

If \(n\le2L+1\), we already have (1). Otherwise both mates must have repeated neighborhoods: a graph with no repetitions has at least \((n-1)/2\) distinct open neighborhoods in every card, since erasing one coordinate of distinct binary rows can merge at most two. Its mate with at most \(L\) classes has at most \(L\) in every card.

For a graph with repetitions, the largest quotient order seen in a card is its original quotient order \(s\). Deleting from a repeated class preserves the quotient; deleting a singleton class reduces its order. Thus both mates have the **same quotient \(F\)**, with \(s\le L\). Write \(x_i\) for the size of class \(i\) minus one. Every induced embedding of \(F\) uses one representative from each class, and every such transversal induces \(F\). Relative to the representatives, the \(x_i\) extra vertices of class \(i\) have type \(N_F(i)\), distinct for distinct \(i\). Each isomorphism to the quotient lifts to exactly \(\prod_i(1+x_i)\) embeddings. Consequently the **normalized** profile measure in (6), for \(T=F\), is uniform on the \(\operatorname{Aut}(F)\)-orbit of \(x\), using these distinct types as coordinates. Equation (6) gives equal normalized moments through degree \(n-s-1\) for the two mates; the normalizing mass is known by taking \(p=1\). Their excess vectors therefore have the same multiset deletion deck.

Finally, \(F\) is an induced subgraph of \(G\), so \(j=\tau(F)\le k\). There are at most \(2^j\) minimum covers: branch on the two endpoints of an uncovered edge and stop after at most \(j\) choices. The pointwise stabilizer of a minimum cover is trivial, since outside vertices are independent and have distinct neighborhoods on the cover. It follows that
\[
|\operatorname{Aut}(F)|\le 2^j j!\le 2^k k!\le d!.
\]
The last inequality follows from \((k+1)^{d-k}\ge2^k\). Since the two excess vectors are inequivalent, (4) gives
\[
n-s\le\binom d2+1.
\]
Combining \(n\le2L+1\) or \(n\le L+\binom d2+1\) proves (1). That inequality first gives \(n=O(k^2)\), since \(n/\log(2n)\) is increasing for \(n\ge2\); substituting back gives \(n\le \tfrac12 k^2+O(k^2/\log k)\). This proves Theorem 1.

### 4. How close the decks can get

**Theorem 3.** For every sufficiently large \(n\), there are nonisomorphic, individually reconstructible, 2-connected bipartite graphs \(G,H\) on \(n\) vertices with
\[
|\mathcal D(G)\cap\mathcal D(H)|
\ \ge\ n-(1+o(1))\,\frac{n}{\log_2 n}.
\]
The intersection is a multiset intersection.

I use Ivanov's idea of consecutive class sizes and an odd swap. The change is to enforce parity using **orientations of subsets**. Ivanov's Theorem 3.3 uses \(\binom r2+r!/(2(r/2)!)\) nonport vertices for even \(r\); the construction below uses \(O(2^r)\). This is what permits \(r\sim\log_2 n\). ([arxiv.org](https://arxiv.org/html/2608.11930v1))

**Construction.** Start with \(r\ge4\) positions, called ports, at layer zero. Use the following other vertices, with only the edges specified between consecutive layers.

1. At layer one put \(s_i\) adjacent to port \(i\), and \(q_{\{i,j\}}\) adjacent to ports \(i,j\).
2. At layer two put the ordered pair \((i,j)\) for each \(i\ne j\), adjacent downwards to \(s_i\) and \(q_{\{i,j\}}\). These are the two orientations of each two-element set.
3. At layer \(\ell\), \(3\le\ell<r\), put both orientations of every \(\ell\)-subset \(S\) of \([r]\). An orientation is an ordering modulo even permutations. Connect \((S,o)\) downwards, for each \(x\in S\), to the unique orientation of \(S-\{x\}\) which gives \(o\) upon appending \(x\).
4. At layer \(r\) retain just the orientation of \((1,\ldots,r)\), with the same downward rule.

Let \(C_r\) count the nonport vertices. Then
\[
C_r=r+\binom r2+2\sum_{\ell=2}^{r-1}\binom r\ell+1=O(2^r).
\]
Allow \(h<r\) extra copies of the top vertex, with identical neighborhoods. Replace port \(i\) by an independent class of size \(t+i\), retaining its layer-one neighbors. This gives \(G\). Interchange the sizes of ports 1 and 2 to obtain \(H\).

Suppose \(t>C_r+r+1\). The port classes are recognizable as the only open-neighborhood classes of size greater than \(C_r+h\). No nonport can join a port class: only a layer-two vertex could have the same layer-one neighborhood, and it has just two downward neighbors instead of \(r\). The layers are now determined by distance from the union of ports. A permutation of ports forces the action on layer one, then on ordered pairs. Inductively it forces the action on all oriented subsets: the downward neighbors specify the underlying set by their union and distinguish its two orientations. The retained top orientation thus allows exactly the even port permutations. Conversely, every even permutation respects all the incidence rules and lifts whenever class sizes match. Since the unique size-matching permutation of the intact graphs is odd, \(G\not\cong H\).

These graphs are bipartite by layer parity. They are 2-connected: one representative per port together with the \(q_{\{i,j\}}\) gives the subdivision of \(K_r\). Add the other port copies, then the \(s_i\), then the higher layers in order. Each added vertex has at least two distinct neighbors already present.

Let \(\sigma=(1\,2)\). For \(2\le j\le r\), delete from class \(j\) of \(G\) and class \(\sigma(j)\) of \(H\). The reduced sizes of \(j-1,j\) in the first graph are equal, so the **even** permutation \(\sigma\circ(j-1\ j)\) matches the reduced sizes. This pairs all \(t+j\) deletion occurrences from that class, using disjoint occurrences for different \(j\). The number of unpaired cards on either side is therefore at most
\[
C_r+h+t+1. \tag{7}
\]

For a prescribed large \(n\), take
\[
r=\left\lfloor\log_2 n-2\log_2\log_2 n\right\rfloor,\qquad
n=C_r+\binom{r+1}{2}+rt+h,\quad 0\le h<r.
\]
Then \(C_r=O(n/\log^2 n)\) and \(t\sim n/\log_2 n\), so (7) proves the asserted rate.

Finally, each graph has quotient order at most \(r+C_r+h=o(n)\). The quotient argument in Theorem 1 therefore applies to any putative deck mate. In its excess vector the value \(t\) occurs, but \(t-1\) does not: the smallest port class has size \(t+1\), and all nonport classes have size less than \(t\). The gap criterion following (3) reconstructs the graph. Thus **near equality here coexists with uniqueness from the full deck**.

The unresolved case is exact equality outside the positive criteria above. In particular, (1) does not exclude graphs with vertex-cover number proportional to their order, and (7) does not remove the unmatched cards.