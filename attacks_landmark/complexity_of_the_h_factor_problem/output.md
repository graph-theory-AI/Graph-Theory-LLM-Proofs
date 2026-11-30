```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For H consisting of a copies of P4 and b copies of K2, the problem is NP-complete below c=a/(4a+2b) and polynomial above it; it is also polynomial at equality when b>=100a.",
  "would_publish": true,
  "caveats": "Here a,b are positive integers and the promise is minimum degree at least cn. The general classification remains open, as does equality for b<100a in this argument.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Daniela Kühn and Deryk Osthus, Critical chromatic number and the complexity of perfect packings in graphs, DOI:10.1145/1109557.1109651, Theorem 3.1",
    "Jie Han, The Complexity of Perfect Packings in Dense Graphs, DOI:10.1007/978-3-319-55911-7_21",
    "Jie Han and Andrew Treglown, The complexity of perfect matchings and packings in dense hypergraphs, arXiv:1609.06147, Theorem 1.11",
    "Luyining Gan, Jie Han and Jie Hu, A Parameterized Algorithm for Kr-Factors in Graphs of High Minimum Degree, arXiv:2307.08056, DOI:10.1137/25M1777670",
    "Lirong Deng, Luyining Gan, Jie Han, Jie Hu, Shoichi Tsuchiya, Bin Wang and Feihao Zhan, Finding bipartite graph factors in FPT time below the critical threshold, submitted; authors' abstract verified, no arXiv ID or DOI located",
    "Jie Han, Bin Wang and Jingwen Zhao, On the number of factorable induced subgraphs, arXiv:2607.27870"
  ],
  "new_relative_to": "For these balanced bipartite patterns the Han–Treglown bound is 1/2, and the announced bipartite FPT result handles an additive deficit from n/2. The matching-and-path exchange argument below identifies a strictly smaller, pattern-dependent linear transition and gives an endpoint algorithm for an infinite subfamily."
}
```

## Phase 1 — Status as of November 30, 2026

I found **no general classification**. I use the minimum-degree promise \(\delta(G)\ge c|G|\), as in Kühn and Osthus's definition of \(\operatorname{Pack}(H,c)\). Their SODA 2006 Theorem 3.1 proves hardness below \(1-1/\chi_{\rm cr}(H)\) for cliques of order at least three and for complete multipartite graphs whose second smallest class has size at least two. They explicitly ask after the proof whether this hardness extends to every \(H\) having a component of order at least three. The supplied review misattributes the TAMC 2017 paper: it is by **Jie Han**, not Kühn and Osthus. Han–Treglown's JCTB Theorem 1.11 gives the general polynomial-time result strictly above \(1-1/\chi_{\rm cr}(H)\). ([web.mat.bham.ac.uk](https://web.mat.bham.ac.uk/D.Kuehn/sodafinal.pdf))

There is relevant progress missing from the review. Gan, Han and Hu give an FPT algorithm for clique factors parameterized by the additive deficit below \((1-1/r)n\); the preprint dates to 2023 and the journal paper appeared online on October 5, 2026. More importantly for this attack, Deng, Gan, Han, Hu, Tsuchiya, Wang and Zhan announce an FPT algorithm for **bipartite** \(H\) at minimum degree \((1-1/\chi_{\rm cr}(H))n-d\), parameterized by \(d\). I verified the statement in Gan's posted abstract and the authorship on Han's page; I did not locate a public full proof or establish the announcement date. An additive-deficit FPT bound does not give polynomial time at a fixed linear deficit. ([arxiv.org](https://arxiv.org/abs/2307.08056))

I searched for the paper titles and citing work, for hardness below the critical chromatic threshold, and for mixed path-and-edge factors. I also searched for language-model-credited results and checked the `openai/math` overview. A post-review paper I checked, Han–Wang–Zhao, arXiv:2607.27870, concerns factors in **random induced subgraphs**, not the decision problem on the input graph itself. I found no source giving the transition proved below. ([arxiv.org](https://arxiv.org/html/2607.27870v1))

## Phase 2 — A family whose complexity threshold is not the critical chromatic threshold

Let \(P_4\) denote the path on four vertices. Copies are not required to be induced.

**Theorem.** Fix positive integers \(a,b\), and put
\[
H=aP_4\sqcup bK_2,\qquad h=4a+2b,\qquad \rho=\frac{a}{h}.
\]
Then:

1. \(\operatorname{Pack}(H,c)\) is NP-complete for every fixed \(0<c<\rho\).
2. \(\operatorname{Pack}(H,c)\) is in P for every fixed \(c>\rho\). In fact, when \(n=hL\) and
   \[
   \delta(G)\ge aL+\left\lceil a/b\right\rceil,
   \]
   \(G\) has an \(H\)-factor **if and only if it has a perfect matching**.
3. If \(b\ge100a\), then \(\operatorname{Pack}(H,\rho)\) is also in P.

Every proper two-colouring of \(H\) is balanced, so \(\chi_{\rm cr}(H)=2\). Yet the transition \(\rho=1/(4+2b/a)\) can be **any rational number in \((0,1/4)\)**. Thus, unless \(\mathrm P=\mathrm{NP}\), the proposed extension of Kühn–Osthus hardness to every \(c<1-1/\chi_{\rm cr}(H)\) fails. For example, \(P_4\sqcup K_2\) already has its transition at \(1/6\), not \(1/2\). The main new ingredient is the polynomial side, not the padding on the hardness side. ([web.mat.bham.ac.uk](https://web.mat.bham.ac.uk/D.Kuehn/sodafinal.pdf))

### 1. The hardness reduction

Reduce from unrestricted \(P_4\)-factor, which is NP-complete by Kirkpatrick and Hell. We may restrict to inputs \(X\) on \(4t\) vertices, since other orders are automatically no-instances. ([epubs.siam.org](https://epubs.siam.org/doi/abs/10.1137/0212040?journalCode=smjcat))

Choose \(L\) to be a sufficiently large constant multiple of \(t\) that \(R:=aL-t\ge chL\). Take the disjoint union of:

- \(X\);
- \(R\) blocks, each consisting of an edge and an isolated vertex;
- \(bL\) additional independent matching edges.

Adjoin a clique \(A\) of order \(R\), complete to this whole union. The resulting graph has \(hL\) vertices and minimum degree at least \(R\).

An \(H\)-factor is exactly a spanning collection of \(aL\) paths \(P_4\) and \(bL\) edges: these components can be grouped into \(L\) copies of \(H\) arbitrarily. Every \(P_4\) not contained in \(X\) must meet \(A\), since the other components of \(G-A\) have at most two vertices. Thus at least \(aL-R=t\) of the paths must lie in \(X\), forcing a \(P_4\)-factor there. Conversely, given such a factor in \(X\), each of the \(R\) blocks forms a \(P_4\) with its own vertex of \(A\), leaving exactly the prescribed \(bL\) edges. This is a polynomial reduction, and a factor is a polynomial certificate.

### 2. The exchange bound

Write \(n=4p+2q\), where the goal is a spanning collection of \(p\) paths \(P_4\) and \(q\) edges. Assume \(q\ge1\) and \(G\) has a perfect matching. Among all spanning partitions into \(P_4\)'s and edges, choose one maximizing the number \(k\) of paths. Call its remaining \(m=n/2-2k\) edges **free edges**, and denote their vertex set by \(U\).

If \(k\ge p\), split \(k-p\) paths into their two end-edges and we are done. Suppose \(k<p\). Then \(m=q+2(p-k)\ge3\). No two free edges have a joining edge: such a join would make another \(P_4\).

The key bound, for each packed path \(T\), is
\[
e(T,U)\le 2m+2. \tag{1}
\]
Say that a vertex or a set *sees* a free edge if it has a neighbour on that edge. If the two end-edges of \(T\) see distinct free edges, we can replace \(T\) and those two free edges by two \(P_4\)'s. Hence, if both end-edges see anything, all their neighbours in \(U\) lie on a single free edge, giving \(e(T,U)\le8\le2m+2\).

It remains to consider the case in which all links to \(U\) come from a single end-edge \(xy\) of \(T\). If each free edge receives at most two links, we are done. Otherwise let \(f\) receive at least three. Its endpoints can then be matched to \(x,y\). If \(x,y\) see distinct free edges \(f_x,f_y\) other than \(f\), we can form two paths: one uses \(f_x,x\) and the endpoint of \(f\) matched to \(x\); the other uses \(f_y,y\) and the other endpoint. The unused end-edge of \(T\) stays as an edge. This increases \(k\).

Thus either one of \(x,y\) sees no free edge other than \(f\), giving at most \(4+2(m-1)\) links, or all their neighbours outside \(f\) lie on one further free edge, giving at most eight links. This proves (1).

Every vertex of \(U\) has exactly one neighbour in \(U\). Summing (1) gives
\[
2m(\delta(G)-1)\le k(2m+2),\qquad
\delta(G)\le k+1+\frac{k}{m}. \tag{2}
\]
In particular, failure to get \(p\) paths implies
\[
\delta(G)\le p+\frac{p-1}{q+2}. \tag{3}
\]
Taking \(p=aL,\ q=bL\), the right-hand side is strictly less than \(aL+a/b\). This proves the perfect-matching criterion in part 2. For fixed \(c>\rho\), the criterion applies at all sufficiently large orders; the finitely many smaller orders can be handled by exhaustive search. Testing for a perfect matching is polynomial. ([cambridge.org](https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/paths-trees-and-flowers/08B492B72322C4130AE800C0610E0E21))

### 3. Deciding the endpoint when \(q\ge100p\)

The extra work at equality is necessary. At \(\delta(G)=p\), a perfect matching alone need not suffice: take a clique of order \(p-1\) complete to a disjoint union of edges, using one triangle as well if the order outside the clique is odd. Choose the total order to be \(4p+2q\). The graph has a perfect matching, pairing one clique vertex into the triangle when necessary. But every \(P_4\) meets the clique, so there are at most \(p-1\) disjoint \(P_4\)'s.

Assume now that \(q\ge100p\) and \(\delta(G)\ge p\). Call a vertex **high** if its degree is at least \(n/2+8p\). We prove the following obstruction statement:
\[
\begin{split}
&G\text{ has a perfect matching but no spanning partition into }
pP_4\sqcup qK_2\\
&\hspace{35mm}\Longrightarrow\quad G\text{ has at least }p-2\text{ high vertices}. \tag{4}
\end{split}
\]

For \(p\le2\) the assertion is vacuous. Otherwise use the maximizing partition above. Since \(m\ge100p\), (2) and integrality force \(k=p-1\). The total number of links from the paths to \(U\) is at least \(2mk\). By (1), every individual path \(T\) therefore satisfies
\[
e(T,U)\ge 2m-2(k-1)>8. \tag{5}
\]
The proof of (1) shows that exactly one end-edge of \(T\), called its *active pair*, supplies all these links.

Call \(T\) *strong* if both active vertices see at least six free edges. If it is not strong, one active vertex supplies at most ten links, so the other has degree at least
\[
2m-2(k-1)-10\ge m+2k+8p=n/2+8p.
\]
Thus every non-strong path has a high vertex. Mark all free edges seen by the chosen weaker vertex of each non-strong path; this marks at most \(5k\) edges.

For the strong paths we use one exchange observation. For \(r=1\) or \(2\), the \(2r\) active vertices of \(r\) strong paths **cannot** be matched to the endpoints of \(r\) free edges. Otherwise give each active vertex a further, distinct free edge that it sees. This can be done greedily: at most \(r+(2r-1)\le5\) edges are forbidden at any choice. Each active vertex now makes a \(P_4\) with its assigned endpoint and its further edge. Keeping the inactive end-edges gives \(2r\) paths in place of \(r\), a contradiction.

Fix a strong path \(T\). By the \(r=1\) observation, the links between its active pair and a free edge \(e\) contain no matching of size two. When there are two links, there are just two possibilities:

- **Row:** one active vertex sees both ends of \(e\).
- **Column:** both active vertices see the same end of \(e\).

There are at most \(2(k-1)\) free edges receiving fewer than two links, by (5). There are also at most \(6k\) columns for \(T\). Indeed, on an unmarked column, the end of \(e\) missed by \(T\) needs at least \(p-1=k\) neighbours among the other \(k-1\) paths. Some other path \(T'\) supplies two. It must be strong, since \(e\) is unmarked, and its column points to the opposite end of \(e\). For fixed \(T,T'\), this can happen on at most one free edge: two such edges would match the four active vertices to their four endpoints, contrary to the \(r=2\) observation. Adding the at most \(5k\) marked edges proves the column bound. Consequently **all but at most \(8k\) free edges are rows for \(T\)**.

Suppose two packed paths \(T,T'\) have no high vertex. Both are strong. For each path, neither active vertex can supply more than \(m/2+5p\) rows, since each such row contributes two to its degree and \(n/2=m+2k\). As there are at least \(m-8k\) rows, each active vertex supplies at least \(m/2-13p\) rows. Even after restricting to free edges that are rows for **both** paths, each of the two row choices on each path still occurs: \(m/2-21p>0\).

Label each common row by the active vertex supplying it on \(T\) and the one supplying it on \(T'\). The realized labels form a subgraph of \(K_{2,2}\) with no isolated vertex, so two labels differ in both coordinates. On the corresponding two free edges we can match all four active vertices to the four endpoints. This again contradicts the \(r=2\) observation. At most one packed path, therefore, lacks a high vertex. The paths are disjoint, so there are at least \(k-1=p-2\) high vertices, proving (4).

**The endpoint algorithm.** Reject if there is no perfect matching. If there are fewer than \(p-2\) high vertices, accept by (4). Otherwise choose a set \(A\) of high vertices of size
\[
s=\min\{p,\ \text{number of high vertices}\},\qquad d=p-s\le2.
\]
Enumerate all collections of \(d\) disjoint \(P_4\)'s avoiding \(A\). Accept if deleting one such collection leaves a graph \(G'\) with a perfect matching. This test is necessary: in any desired partition at most \(s\) paths meet \(A\), and deleting any of the other paths preserves a perfect matching on the remainder.

For sufficiency, fix a passing collection and a perfect matching \(M\) of \(G'\). Write \(n'=n-4d\). Each \(x\in A\) has degree in \(G'\) at least \(n'/2+6p\). First modify \(M\) so that no edge pairs two vertices of \(A\). For any such edge \(xy\), writing \(z^*\) for the mate of \(z\), there are at least
\[
d_{G'}(x)+d_{G'}(y)-n'\ge12p
\]
choices of \(z\) with \(xz,yz^*\in E(G')\). At most \(2s\) vertices belong to matching edges meeting \(A\). Choose \(zz^*\) outside those edges and replace \(xy,zz^*\) by \(xz,yz^*\). Repetition gives the required matching.

Now assign to each \(x\in A\) a fresh matching edge that it sees, avoiding all matching edges meeting \(A\) and all previously assigned edges. Fewer than \(4s\) vertices are forbidden at each choice, so its degree suffices. The edge assigned to \(x\), together with \(x\) and its mate, makes a \(P_4\). These \(s\) paths and the \(d\) enumerated paths give exactly \(p\); the remaining matching gives exactly \(q\) edges. The enumeration uses at most eight vertices and all matching tests are polynomial. This proves part 3.

The argument thus gives a full fixed-\(c\) classification for \(b\ge100a\), and both strict sides for every \(a,b\ge1\). It does not classify arbitrary connected patterns, or decide the endpoint \(c=\rho\) for the remaining ratios \(b/a\).