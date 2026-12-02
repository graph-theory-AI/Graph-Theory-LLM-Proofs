```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For some absolute c,C>0 and all sufficiently large r, the conjectured value r+1 holds at girth at least r+C r^(1-c) in degree 2r and at least 2r+C r^(1-c) in degree 2r+1, without a perfect-matching assumption.",
  "would_publish": true,
  "caveats": "These are girth-restricted results, not a resolution for arbitrary regular graphs. The proof does not rely on the disputed flow-to-matching step in Mishra's preprint.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Leandro Aurichi, Rodrigo Santos Monteiro, Caio Fernando Rodrigues, Linear arboricity conjecture for infinite graphs, arXiv:2610.02065",
    "Nemanja Draganić, Michael Krivelevich, Efficient Hamilton covers and linear arboricity of random graphs, arXiv:2607.14881",
    "James Alexander Schreib, A Counterexample to Wormald's Conjecture, arXiv:2610.00086",
    "Micha Christoph, Nemanja Draganić, António Girão, Eoin Hurley, Lukas Michel, Alp Müyesser, New bounds for linear arboricity and related problems, arXiv:2507.20500",
    "Richard Lang, Luke Postle, An Improved Bound for the Linear Arboricity Conjecture, DOI:10.1007/s00493-023-00024-9",
    "Tapas Kumar Mishra, The Linear Arboricity Conjecture for Graphs with Large Girth, arXiv:2512.11240",
    "Noga Alon, The linear arboricity of graphs, DOI:10.1007/BF02783300",
    "Filip Guldan, Note on linear arboricity of graphs with large girth, DOI:10.21136/CMJ.1991.102481",
    "Robert Berke, Colorings and transversals of graphs, Chapter 3, joint work with Thomas Rauber, DOI:10.3929/ethz-a-005664983"
  ],
  "new_relative_to": "The even-degree result lowers the leading sufficient girth from Mishra's claimed 2r to r for large r. In odd degree it removes the perfect-matching or 3-factor hypotheses in prior large-girth work. A separate bound valid at every odd degree d>=3 is g>=4d; in degree seven this gives 28 in place of Berke–Rauber's 253."
}
```

## Phase 1. Status as of November 30, 2026

**I found no proof or disproof of the finite linear arboricity conjecture.** The post-review advance I found is Aurichi, Monteiro and Rodrigues, submitted October 1, 2026. Their Theorem 2.1 proves that the finite and bounded-degree infinite formulations are equivalent; it does not prove either one. Their Theorem 3.6 concerns *topological* linear arboricity at large girth. A finite result omitted from the review, but predating it, is Draganić and Krivelevich’s Theorem 1.3: for every \(p=p(n)\), \(G(n,p)\) satisfies the conjecture with high probability. ([arxiv.org](https://arxiv.org/abs/2610.02065))

I searched for recent arXiv results by conjecture name, for papers citing the logarithmic-error and large-girth papers, and for model-credited proofs. Neither “arboricity” nor “linear forests” appeared in the `openai/math` manuscript map I checked. One genuine AI-assisted result is Schreib’s counterexample to **Wormald’s** conjecture: Theorem 1.1 rules out two **isomorphic** linear forests, not two linear forests. The distinction is explicit in the paper, as is the model disclosure in §8. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/CONTENTS.md))

Two corrections to the starting point matter. The classical exact degrees include \(4,5,6,8,10\), not just the cubic case. And the unrestricted bounds to compare are Christoph et al.’s \(\Delta/2+O(\log n)\), Theorem 1.2, and Lang–Postle’s degree-only \(\Delta/2+O(\sqrt{\Delta}\log^4\Delta)\). Neither gives the conjectured additive constant. ([cs.tau.ac.il](https://www.cs.tau.ac.il/~nogaa/PDFS/Publications/The%20linear%20arboricity%20of%20graphs.pdf))

**There is a gap in the cited large-girth proof.** In Mishra’s §3.1, a selected edge \(uv\) receives one unit of flow and may send it to **either** \(u\) or \(v\). Theorem 3 then charges the selection to **both** endpoints when concluding that the selected edges form a matching. For a concrete failure, decompose \(K_{4,4}\) into two Hamilton cycles and select one edge from each at the same vertex \(x\). Sending the two units to the two opposite endpoints satisfies every capacity-one constraint. The selected edges are not a matching. This refutes the inference, not the numerical theorem. The October paper invokes the matching conclusion as Lemma 3.3, so its large-girth argument does not independently repair the gap. ([arxiv.org](https://arxiv.org/html/2512.11240v1))

## Phase 2. Improved girth bounds

**Theorem.** There are absolute constants \(c,C>0\) such that, for all sufficiently large \(r\), each of the following finite simple graphs has linear arboricity \(r+1\):

1. a \(2r\)-regular graph of girth at least \(r+Cr^{1-c}\);
2. a \((2r+1)\)-regular graph of girth at least \(2r+Cr^{1-c}\).

There is also a bound with **no sufficiently-large-degree qualification**: every \(d\)-regular graph of odd degree \(d\ge3\) and girth at least \(4d\) has linear arboricity \((d+1)/2\). In particular, **girth \(28\) suffices in degree seven**.

For comparison, Guldan’s odd-degree bound \(g\ge32d\) assumes a perfect matching. Berke–Rauber allow a 3-factor at \(g\ge4d(d-1)\), and give the factor-free bound \(253\) in degree seven. In even degree, Wdowinski already observed that a rainbow-*matching* theorem gives leading girth threshold \(2r\) asymptotically. The improvement below comes from asking the representatives to form a **linear forest rather than a matching**. ([dml.cz](https://www.dml.cz/bitstream/handle/10338.dmlcz/102481/CzechMathJ_41-1991-3_11.pdf))

### 1. Choosing representatives that extend a path forest

Let \(\mathcal P\) be a family of vertex-disjoint paths. Consider two cases:

- \(s=1\): all paths are single vertices, each with one designated terminal;
- \(s=2\): all paths are nontrivial, with their two endpoints as terminals.

Let \(H\) be a simple edge-colored graph on the terminals. Its edges must join different paths of \(\mathcal P\). Suppose \(\Delta(H)\le D\), and at each terminal there are at most two incident edges of any one color.

**Transversal lemma.** For an absolute \(c>0\) and sufficiently large \(D\), if every color occurs on at least
\[
m=\left\lceil (1+8D^{-c})\,\frac{sD}{2}\right\rceil
\]
edges, one can choose exactly one edge of each color so that the chosen edges together with \(\mathcal P\) form a linear forest.

**Proof.** The matching input is Delcourt–Postle, Theorem 2.11. In the graph case, with their codegree parameter \(\beta=1/2\), it supplies an absolute \(\alpha>0\): for sufficiently large integer \(K\), maximum degree at most \(K\) and color-class sizes at least \((1+K^{-\alpha})K\) suffice for a full rainbow matching, provided pair multiplicities and same-color degrees are at most \(K^{1/2}\). The number of colors is unrestricted. ([londmathsoc.onlinelibrary.wiley.com](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/jlms.70660))

Fix
\[
0<c<\min\{1/4,\alpha/(1+\alpha)\},\qquad
\xi=D^{-c},\qquad t=\lceil D^c\rceil,\qquad b=\frac{D}{st}.
\]
Truncate each color to exactly \(m\) edges. Independently for each path \(P\), choose a uniform level in \(\{1,\ldots,t\}\). For \(s=2\), independently order its terminals as entrance and exit, uniformly; for \(s=1\), the unique terminal serves both roles.

Make a bipartite graph with an exit copy \(P^+\) and an entrance copy \(P^-\) of every path. Keep an edge as \(P^+Q^-\) if it joins the exit of \(P\) to the entrance of \(Q\) and the level of \(Q\) is exactly one greater than that of \(P\). There is **no wraparound**. Either direction is allowed before the levels are chosen. Consequently each original edge survives with probability
\[
\frac{2(t-1)}{s^2t^2}.
\]
Thus the expected surviving size of each color is at least
\[
b(1+8\xi)(1-1/t)\ \ge\ (1+6\xi)b
\]
for large \(D\). On the other hand, conditional on the level and terminal order of \(P\), each copy of \(P\) has expected degree at most \(b\): at most \(D\) edges meet its assigned terminal, and the other end has the required role and level with probability at most \(1/(st)\).

We need these estimates simultaneously, even if the graph is arbitrarily large compared with \(D\). A color count depends on at most \(2m\) independent path choices, and changing one choice affects at most four of its edges. A copy-degree, after conditioning on its own path choice, depends on at most \(D\) other path choices, each changing the count by at most two. The bounded-differences inequality therefore gives probability at most
\[
\exp\bigl(-\Omega((\xi b)^2/D)\bigr)
=\exp\bigl(-\Omega(D^{1-4c})\bigr)
\]
for a specified color to fall below \((1+4\xi)b\), or a specified degree to exceed \((1+\xi)b\). The degree estimate is uniform in the conditioning. ([cambridge.org](https://www.cambridge.org/core/books/abs/surveys-in-combinatorics-1989/on-the-method-of-bounded-differences/AABA597B562BDA7D89C6077E302694FB))

Each bad event uses \(O(D)\) path variables. A variable occurs in at most \(sD\) color events and at most \(2(1+sD)\) degree events, since the latter belong to its own path or a neighboring path. The dependency degree is \(O(D^2)\), so the symmetric Lovász local lemma gives an outcome with no bad event. ([cs.tau.ac.il](https://www.cs.tau.ac.il/~nogaa/PDFS/Publications/The%20linear%20arboricity%20of%20graphs.pdf))

Set \(K=\lceil(1+\xi)b\rceil\). Since \(K=\Theta(D^{1-c})\), we have \(K^{-\alpha}=o(\xi)\), and \(\xi b\to\infty\). Every color therefore has at least \((1+K^{-\alpha})K\) surviving edges. The auxiliary graph is simple: there is just one fixed exit terminal and one fixed entrance terminal for any ordered pair of paths. Its same-color degrees are at most two. Delcourt–Postle now gives a matching containing one edge of every color. ([londmathsoc.onlinelibrary.wiley.com](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/jlms.70660))

Contract the paths of \(\mathcal P\). The selected edges have indegree and outdegree at most one at each contracted vertex. They cannot form a cycle, since levels strictly increase. They consequently form directed paths, each using at most \(t-1\) selected edges. Expanding the original paths, from entrance to exit, preserves the path structure. \(\square\)

### 2. Even degree

Take a 2-factorization of the \(2r\)-regular graph, and give **each cycle**, not each factor, its own temporary color. Use singleton paths in the lemma, with \(s=1\) and \(D=2r\). Each temporary color has local degree two. It suffices, therefore, that every factor cycle have length at least
\[
\left\lceil (1+8(2r)^{-c})r\right\rceil.
\]
The representatives form one linear forest. Removing them breaks every cycle in each of the \(r\) factors, leaving \(r\) more linear forests. This proves part 1, and shows that the length condition need only hold in **one specified 2-factorization**, not on all cycles of the graph. The existence of the initial factorization is Petersen’s theorem. ([arxiv.org](https://arxiv.org/abs/2610.10424))

There is also a consequence for the October infinite-graph result. Write \(h=\lceil(1+8(2r)^{-c})r\rceil\). In any finite graph of maximum degree at most \(2r\), first partition the edges into \(r\) subgraphs of maximum degree two: complete to a \(2r\)-regular graph by repeatedly doubling and joining corresponding deficient vertices, factorize, and restrict back. If the original graph has girth at least \(h\), partition every path or cycle of length at least \(h\) in these subgraphs into consecutive intervals of lengths between \(h\) and \(2h-1\). Use each interval as a temporary color. The same lemma breaks every interval, so every remaining component has length at most \(4h\); shorter paths need no cut. The representative forest itself has paths of length at most \(t-1\). These bounds are independent of the order of the graph. By compactness the same bounded-path decomposition exists for infinite graphs of maximum degree at most \(2r\) and girth at least \(h\): a monochromatic cycle, three-star, or path exceeding the bound is a finite obstruction. In particular this gives **topological** linear arboricity at most \(r+1\) in this range, without a matching-transversal assumption. ([arxiv.org](https://arxiv.org/html/2610.02065v1))

### 3. Odd degree: replacing a missing perfect matching

The obstacle in odd degree is that the extra forest cannot start empty: it must first cover at least one edge at every vertex. The following lemma gives a replacement for a perfect matching and controls where that replacement uses both available degrees.

**Spacing lemma.** Let \(G\) be finite, simple, \(d\)-regular, \(d\ge3\), and let \(q\ge2\) be an integer. If \(g(G)\ge4q\), then \(G\) has a spanning forest \(P\) whose components are paths on two or three vertices, with the middle vertices of distinct three-vertex paths at distance at least \(2q\) in \(G\).

**Proof.** Use the Gallai–Edmonds partition \(U,A,W\): the components of \(G[U]\) are factor-critical, all edges leaving these components go to \(A\), \(G[W]\) has a perfect matching, and \(A\) can be matched into distinct components of \(G[U]\). Here factor-critical means that deleting any prescribed vertex leaves a perfect matching. ([link.springer.com](https://link.springer.com/article/10.1007/s00373-020-02266-6))

In the incidence bipartite graph between \(A\) and the components of \(G[U]\), call a component *large-boundary* if at least \(d\) edges leave it in \(G\). Any family of \(j\) large-boundary components sends at least \(dj\) edges to its neighbors in \(A\), and each such neighbor receives at most \(d\). Hall’s theorem gives a matching covering all large-boundary components. Augment it to maximum size. Augmentation preserves every previously matched vertex, and the maximum size is \(|A|\). We have thus covered both \(A\) and every large-boundary component.

Consider a component \(J\) not matched to \(A\). Fewer than \(d\) edges leave it. Root a ball of radius \(2q-1\) in \(G\) at any vertex of \(J\). It is a tree, since \(2(2q-1)+1<g(G)\). Of the \(d\) branches at its root, at least one contains no edge of the cut of \(J\), counting the first edge as part of the branch. That entire branch lies in \(J\). Choose \(y\) in it at depth \(q\). Then
\[
B_G(y,q-1)\subseteq J:
\]
a path of length at most \(q-1\) from \(y\) can neither reach the root nor leave the rooted ball.

Choose a neighbor \(z\) of \(y\) in \(J\). Match \(J-z\) perfectly and then add \(zy\). This covers \(J\) by matched pairs and one three-vertex path centered at \(y\). For a component matched to \(a\in A\), use its designated edge \(au\) and a perfect matching after deleting \(u\). Finally use a perfect matching on \(W\).

The radius-\((q-1)\) balls of different centers lie in different components of \(G[U]\). These balls are disjoint **and have no edge between them**, so their centers have distance at least \(2q\). \(\square\)

Now let \(d=2r+1\), and take \(P\) from the spacing lemma. In \(G-E(P)\), the degrees are \(2r\) at path endpoints and \(2r-1\) at the three-vertex-path centers. Take two copies of this residual graph and join corresponding centers. The resulting graph is \(2r\)-regular. Applying Petersen’s theorem and restricting to the first copy partitions the residual edges into \(r\) subgraphs of maximum degree two. No girth assumption is needed on the auxiliary doubled graph. ([arxiv.org](https://arxiv.org/abs/2610.10424))

Give each cycle in these residual subgraphs its own temporary color. Call an edge *usable* if it joins terminals of different paths of \(P\). On a residual cycle of length \(\ell\), at most \(\ell/(2q)\) vertices are centers, by their cyclic spacing; this also holds if there is just one, since \(\ell\ge4q\). A residual edge between the endpoints of the same three-vertex path would make a triangle. Hence the cycle has at least
\[
\ell\left(1-\frac1q\right) \tag{1}
\]
usable edges.

For the large-degree result take \(q=\lfloor g(G)/4\rfloor\). When \(g(G)\ge16\), the integer in question is at least \(g(G)-4\): writing \(g(G)=4q+a\), \(0\le a\le3\), the right side of (1) is at least \(g(G)-4-a/q>g(G)-5\). Apply the transversal lemma to the usable edges with \(s=2\), \(D=2r\), and initial paths \(P\). It is enough that
\[
g(G)-4\ \ge\ (1+8(2r)^{-c})\,2r.
\]
The representatives extend \(P\) to one linear forest, and deleting them leaves all \(r\) residual subgraphs acyclic. This proves part 2.

**The explicit bound for every odd degree.** If \(g(G)\ge4d\), instead take \(q=d\). Contract each path of \(P\) to one vertex in the multigraph of usable cycle edges. Its maximum degree is at most \(2(d-1)\), because each path has two terminals. By (1), each temporary color has at least
\[
4d(1-1/d)=4(d-1)
\]
edges. The Aharoni–Berger–Meshulam rainbow-matching bound for multigraphs says that color-class size at least twice the maximum degree suffices for a full rainbow matching; the precise degree formulation is also Theorem 1 of Wdowinski, arXiv:2401.06029. Apply it **on the contracted paths**. Now each path of \(P\) participates in at most one chosen edge, so their union with \(P\) is a linear forest. Again every residual cycle is broken. ([arxiv.org](https://arxiv.org/pdf/math/0312482))

In odd degree the matching lower bound on the **number of forests** follows directly from degree: \(r\) linear forests cannot cover \(2r+1\) edges at a vertex. In positive even degree, \(r\) linear forests on \(n\) vertices contain at most \(r(n-1)<rn=|E(G)|\) edges. Thus all the asserted arboricities are equalities.

### What remains open

The leading constant in the even-degree **specified-factorization** result cannot be lowered below \(1\). For \(r\ge3\), take the Cartesian product of \(r\) copies of \(C_r\), with its coordinate 2-factorization. On \(n=r^r\) vertices this factorization has exactly \(r(n/r)=n\) cycles. A forest meeting every factor cycle in an edge would need at least \(n\) edges.

This is an obstruction to the method, not to the conjecture: a linear-arboricity decomposition need not preserve the factors from which one starts. The missing step for unrestricted graphs is how to handle many short cycles without putting a distinct edge from every one of them into the same extra forest.