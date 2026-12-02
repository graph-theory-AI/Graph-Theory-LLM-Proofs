```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Norin and Thomas announced the full affirmative answer in 2009; independently of that announcement, I verify the n=7 case for disconnected complements and prove that a planarizing set, if it exists, is unique above order 2(n-5).",
  "would_publish": false,
  "caveats": "I found the precise general theorem announcement but not a public full proof. The results below do not independently prove existence for general graphs.",
  "status_check": "unclear",
  "status_sources": [
    "Robin Thomas, K_t Minors in Large t-Connected Graphs, IWOCA 2009, p. 19, DOI: 10.1007/978-3-642-10217-2_4 (announces joint work with Sergey Norin)",
    "Ken-ichi Kawarabayashi, Serguei Norine, Robin Thomas and Paul Wollan, K_6 minors in large 6-connected graphs, arXiv:1203.2192, Theorem 1.3 and the paragraph following it",
    "Paul Seymour, Hadwiger’s Conjecture, DOI: 10.1007/978-3-319-32162-2_13, Theorem 10.6",
    "Zdeněk Dvořák, Minors in Large Connected Graphs, DOI: 10.1007/978-3-031-87469-7_10, reference 7",
    "On-Hei Solomon Lo, A characterization of graphs with no K_{3,4} minor, arXiv:2603.27973, Theorem 1.3",
    "Ken-ichi Kawarabayashi and Alexandre Simon, A Rooted Structure Theorem for 5-Connected Graphs and K_6^--Minors, arXiv:2611.12172, Theorem 24"
  ],
  "new_relative_to": "The Norin–Thomas announcement asserts existence for sufficiently large order. The refinements here are an all-orders classification for 7-connected joins whose two sides each have at least two vertices, and a sharp uniqueness bound for the planarizing set at every connectivity."
}
```

## Phase 1 — Status as of November 30, 2026

**The May review missed an announcement of the exact conjecture, not just a related result.** On page 19 of the IWOCA 2009 proceedings, Robin Thomas explicitly credits joint work with Sergey Norin and states that for each \(t\), every sufficiently large \(t\)-connected \(K_t\)-minor-free graph can be made planar by deleting at most \(t-5\) vertices. For \(t\ge5\), “at most” gives the requested “exactly” by deleting additional vertices if necessary. Norin also stated the result in both directions in his January 26, 2010 Georgia Tech seminar abstract. ([link.springer.com](https://link.springer.com/chapter/10.1007/978-3-642-10217-2_4))

**What I could verify is the announcement, not a full general proof.** The paragraph after Theorem 1.3 of arXiv:1203.2192 distinguishes the proved \(t=6\) theorem from the announced generalization. Seymour records the latter as Theorem 10.6 and says the proof was being written. As late as 2025, reference 7 of Dvořák’s *Minors in Large Connected Graphs* still lists the general manuscript as “in preparation.” That is why I use `unclear` rather than either calling the problem simply open or certifying a complete proof. ([arxiv.org](https://arxiv.org/abs/1203.2192))

I searched for the general theorem by title and by the terms “\(t\)-connected,” “\(t-5\) apex,” and “7-connected \(K_7\) minor”; checked the citation trail of the \(K_6\) papers, Norin’s publication list, and the OpenAI mathematics manuscript map. I found no later full proof or counterexample. One relevant recent input is Kawarabayashi–Simon’s November 9, 2026 preprint: its Theorem 24 gives a \(K_6^-\) minor in every nonplanar 5-connected graph, also a consequence of Lo’s Theorem 1.3. This is useful below, but is not itself the Thomas theorem. The AI-assisted linear Hadwiger result concerns coloring, not planar deletion. ([sergey-norin.github.io](https://sergey-norin.github.io/publications.html))

## Phase 2 — Two refinements

### 1. The \(n=7\) case for disconnected complements

A *join partition* \(A,B\) is a partition into two nonempty sets with every edge between \(A\) and \(B\) present. Such a partition exists exactly when the complement is disconnected.

**Theorem.** Let \(G\) be a 7-connected graph with a join partition \(A,B\), where \(2\le |A|\le |B|\). Then
\[
K_7\not\preccurlyeq G
\quad\Longleftrightarrow\quad
|A|=2\ \text{and}\ G[B]\ \text{is planar}.
\]
There is **no lower bound on the order** in this classification. Allowing also \(|A|=1\), Thomas’s conclusion holds for every such \(G\) of order at least \(N_6+1\), where \(N_6\) is any threshold from the proved large 6-connected theorem. ([arxiv.org](https://arxiv.org/abs/1203.2192))

**Proof.** Put \(a=|A|\), \(b=|B|\), and \(H=G[B]\). The following construction will be used repeatedly. If \(G[A]\) has a clique of order \(c\), and a \(K_{7-a}\)-model in \(H\) leaves at least \(a-c\) vertices unused, then \(G\) has a \(K_7\) minor. Keep the \(c\) clique vertices as singleton branch sets. Pair each remaining vertex of \(A\) with a different unused vertex of \(B\). The join edges make all these branch sets connected and pairwise adjacent, and make each adjacent to every branch set in \(H\).

* **\(a=2\).** Here \(H\) is 5-connected. If it is nonplanar, take a \(K_6^-\)-model in \(H\). Discard the branch set of one endpoint of the missing edge. This leaves a \(K_5\)-model and at least one unused vertex, so the construction works even if the two vertices of \(A\) are nonadjacent. Conversely, if \(H\) is planar, at least five branch sets of any purported \(K_7\)-model avoid \(A\), giving a \(K_5\) minor in \(H\). ([arxiv.org](https://arxiv.org/pdf/2603.27973))
* **\(a=3\).** We have \(\delta(H)\ge4\). We use the fact that every \(K_4\)-minor-free graph on at least two vertices has two vertices of degree at most two. If \(G[A]\) has an edge, delete any one vertex of \(H\); the remainder has minimum degree at least three and thus has a \(K_4\) minor. One unused vertex suffices. ([perso.limos.fr](https://perso.limos.fr/ffoucaud/Publications/Papers/J46_Connected_greedy_colorings_perfect_DMTCS_2023.pdf))

  If \(A\) is independent, then \(b\ge7\). I claim that some two vertices \(x,y\) can be deleted from \(H\) while retaining a \(K_4\) minor. Otherwise, for **every** pair \(x,y\), the two low-degree vertices in \(H-\{x,y\}\) must both have degree exactly four in \(H\) and be adjacent to both \(x\) and \(y\). Counting witnesses gives
  \[
  2\binom b2\le \binom42\,|\{v:d_H(v)=4\}|\le 6b.
  \]
  Thus \(b=7\) and equality holds throughout. Now \(H\) is 4-regular and every pair has exactly two common neighbors. Each of its 14 edges therefore belongs to exactly two triangles, impossible since \(3\) does not divide \(28\). This proves the claim and supplies the two unused vertices.
* **\(a=4\).** Now \(\delta(H)\ge3\). If \(b\ge7\), a shortest cycle leaves at least three vertices unused. Indeed, this is immediate for cycle length at most four. For length \(g\ge5\), the cycle is chordless, each cycle vertex needs an outside neighbor, and no outside vertex can serve two cycle vertices without creating a shorter cycle. Thus there are at least \(g\) outside vertices. Contract the cycle to a \(K_3\)-model. If \(b=5\) or \(6\), \(G[A]\) has an edge. The connected graph \(H\) has a \(K_4\)-model by its minimum degree; extend its branch sets to cover \(H\), then discard the largest. This gives a \(K_3\)-model leaving at least two unused vertices, as needed. If \(b=4\), then \(G=K_8\). ([perso.limos.fr](https://perso.limos.fr/ffoucaud/Publications/Papers/J46_Connected_greedy_colorings_perfect_DMTCS_2023.pdf))
* **\(a=5\).** An edge of \(H\) gives the required \(K_2\). It leaves four unused vertices if \(b\ge6\); if \(b=5\), it leaves three and \(G[A]\) has an edge.
* **\(a\ge6\).** The join contains \(K_{6,6}\), which has a \(K_7\)-model consisting of five matching edges and the two unmatched vertices.

This proves the all-orders assertion. Finally, if \(A=\{v\}\), then \(v\) is universal and \(H\) is 6-connected. A \(K_6\) minor in \(H\) would extend to a \(K_7\) minor in \(G\). Thus, for \(b\ge N_6\), the proved \(n=6\) theorem gives a vertex \(w\) such that \(G-\{v,w\}\) is planar. In particular, any family of unbounded order violating the \(n=7\) assertion would have to contain graphs of unbounded order **with connected complement**. ([arxiv.org](https://arxiv.org/abs/1203.2192))

### 2. A sharp uniqueness bound for every \(n\)

**Theorem.** Suppose \(G\) is \(n\)-connected, \(n\ge5\), and \(S,T\) are distinct sets of \(n-5\) vertices such that \(G-S\) and \(G-T\) are planar. Then their planar remainders are vertex-disjoint. In particular, if
\[
|V(G)|>2(n-5),
\]
there is **at most one** such deletion set. No minor exclusion is needed for this implication.

**Proof.** First, a 5-connected planar graph \(P\) on \(p\) vertices has maximum degree at most \((p-1)/2\). Indeed, it cannot contain a \(K_{2,3}\) subgraph: every face of a plane \(K_{2,3}\) is bounded by a 4-cycle, and that boundary would separate any additional vertex in the face from the fifth vertex of the \(K_{2,3}\). Thus two distinct vertices of \(P\) have at most two common neighbors. Counting paths of length two from \(v\), and using \(\delta(P)\ge5\), gives
\[
4d_P(v)\le \sum_{u\in N_P(v)}(d_P(u)-1)\le 2(p-1).
\]

Now let \(P=G-S\) and \(Q=G-T\). Both are 5-connected and planar. Write \(h=|V(P)\cap V(Q)|\) and \(s=|S\setminus T|\ge1\), so both remainders have order \(p=h+s\). Delete \(S\cap T\) from \(G\), obtaining \(G'\) of minimum degree at least \(s+5\).

If \(h>0\), a common vertex \(v\) has
\[
s+5\le d_{G'}(v)\le d_P(v)+d_Q(v)\le p-1,
\]
so \(h\ge6\). But summing over the common vertices and applying the planar edge bound twice yields
\[
(s+5)h
\le \sum_{v\in V(P)\cap V(Q)}d_{G'}(v)
\le |E(P)|+|E(Q)|
\le 6(h+s)-12.
\]
Equivalently, \((s-1)(h-6)\le-6\), contradicting \(s\ge1\) and \(h\ge6\). Hence \(h=0\).

The strict order bound cannot generally be relaxed: take the join of two copies of any \(r\)-vertex 5-connected planar graph and put \(n=r+5\). The join is \(n\)-connected, and deleting either entire copy leaves a planar graph at order exactly \(2(n-5)\). Thus the difficulty in Thomas’s question is **existence**, not choosing between competing planar remainders in a sufficiently large graph.