```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I prove the Hoàng–Reed conjecture for every bipartite tournament when k ≤ 8, with all k cycles of length four, and for arbitrary k when one part has at most 2k+1 vertices.",
  "would_publish": true,
  "caveats": "This does not settle unrestricted digraphs for k = 4, or all bipartite tournaments for k ≥ 9. The novelty comparison is with the literature I could locate.",
  "status_check": "partially_advanced",
  "status_sources": [
    "C. T. Hoàng and B. Reed, A note on short cycles in digraphs, DOI 10.1016/0012-365X(87)90122-1",
    "F. Havet, S. Thomassé and A. Yeo, Hoàng–Reed conjecture holds for tournaments, DOI 10.1016/j.disc.2007.06.033",
    "M. Welhan, The Hoàng–Reed Conjecture for δ⁺ = 3, DOI 10.1016/j.disc.2010.03.001",
    "C. Balbuena, D. González-Moreno and M. Olsen, Vertex disjoint 4-cycles in bipartite tournaments, DOI 10.1016/j.disc.2017.10.023",
    "R. Steiner, Openly disjoint cycles and directed tree-width of regular digraphs, arXiv:2604.13700v2",
    "J. Bang-Jensen, G. Wang and Y. Wang, An asymptotic bound for the Bermond–Thomassen Conjecture, arXiv:2610.11517v1",
    "B. Chen, W. Wu and M. Chen, New results on openly disjoint cycles in regular digraphs, arXiv:2610.41372v1"
  ],
  "new_relative_to": "Welhan gives the exact conclusion through k = 3 for general digraphs; Havet–Thomassé–Yeo treat ordinary tournaments. The result here gives the exact outdegree-k conclusion for k = 4, 5, 6, 7, 8 in all bipartite tournaments, without regularity, an indegree bound, or a part-size restriction."
}
```

## Phase 1 — Status as of November 30, 2026

**I found no proof or disproof for general digraphs; \(k=4\) is still the first unrestricted case I could not verify.** The conjecture appeared in Hoàng and Reed’s 1987 paper; March 11, 2013 is the Open Problem Garden posting date. Welhan did prove \(k=3\), following Thomassen’s \(k=2\) theorem. Havet, Thomassé and Yeo proved the stronger existence of a directed triangle-tree for ordinary tournaments. The rooted vertex-transitive case in the earlier model attempt is also already in the literature: see Theorem 9 of Mader’s 2007 Oberwolfach report. ([academia.edu](https://www.academia.edu/104147252/A_note_on_short_cycles_in_diagraphs))

There are two relevant advances since the supplied review:

- Bang-Jensen, Wang and Wang, Theorem 1.2, report that minimum outdegree \(2t+O(t^{3/4}\sqrt{\log t})\) suffices for \(t\) **vertex-disjoint** directed cycles for sufficiently large \(t\). This also gives a Hoàng–Reed family at that larger degree threshold. Their paper identifies where AI assistance entered the argument. ([arxiv.org](https://arxiv.org/abs/2610.11517v1))
- Chen, Wu and Chen, Theorem 1.6, improve Steiner’s \(\lceil3r/22\rceil\) lower bound to \(\lceil r/6\rceil\) cycles meeting only at a common root in an \(r\)-regular digraph. They also construct counterexamples to the **common-root strengthening** at \(r=6,7\), not to Hoàng–Reed. Their October 30 preprint explicitly records Hoàng–Reed as open and discloses AI assistance with the lower bound. ([arxiv.org](https://arxiv.org/html/2604.13700v2))

I searched the conjecture name, “circuit-forest,” the papers citing Hoàng–Reed and Welhan, rooted-cycle and bipartite-tournament variants, and the OpenAI math overview. Gil Fernández and Carenini’s 2026 conference abstract describes work in progress but states no new case. I also checked an apparent general proof: Ishihara’s Theorem 145 assumes that deleting the first \(k-1\) cycles leaves positive minimum outdegree. Already in the bidirected \(K_3\) at \(k=2\), deleting a first digon leaves an isolated vertex. Thus that induction does not prove the conjecture. ([github.com](https://github.com/openai/math/blob/main/overview.tex))

## Phase 2 — Bipartite tournaments

A **bipartite tournament** is an orientation of a complete bipartite graph. Call an ordered family of cycles a **circuit-forest** if each cycle after the first meets the union of its predecessors in at most one vertex.

**Theorem.** Let \(D\) be a finite bipartite tournament of minimum outdegree at least \(k\).

1. If \(1\le k\le8\), then \(D\) contains a circuit-forest of \(k\) directed \(4\)-cycles.
2. For arbitrary \(k\), if one part \(X\) has at most \(2k+1\) vertices, then there are \(k\) directed \(4\)-cycles meeting pairwise only at \(x\), where \(x\) can be **any** vertex of minimum outdegree within \(X\).

In particular, the second assertion gives the full \(k\) cycles through **every** prescribed vertex in a \(k\)-regular bipartite tournament. This is not an application of the ordinary tournament theorem: a bipartite tournament has no triangles. The bipartite packing results of Balbuena, González-Moreno and Olsen concern vertex-disjoint cycles and use larger degree thresholds. ([perso.ens-lyon.fr](https://perso.ens-lyon.fr/stephan.thomasse/liste/hoang.pdf))

### 1. A separator at a proposed root

Write \(X,Y\) for the parts, with sizes \(m,n\). Choose \(x\) of minimum outdegree within \(X\), and set
\[
R=N^+(x),\qquad T=N^-(x).
\]
Use the three-layer digraph
\[
R\longrightarrow X\setminus\{x\}\longrightarrow T
\]
with the indicated arcs inherited from \(D\). Vertex-disjoint paths from \(R\) to \(T\), including disjoint endpoints, close through \(x\) to give the required rooted \(4\)-cycles. If there are fewer than \(k\), Menger’s theorem gives a separator consisting of sets \(A,B,C\) in the three respective layers, with sizes \(a,b,c\) summing to at most \(k-1\). ([arxiv.org](https://arxiv.org/abs/math/0509397))

Let \(U\) be the middle-layer vertices outside \(B\) reached by an arc from \(R\setminus A\). All their outneighbors in \(T\) lie in \(C\). The key use of the choice of root is that, for every \(u\in U\),
\[
|N^-(u)\cap R|
=|R|-|N^+(u)\cap R|
\le |N^+(u)\cap T|,
\]
since \(d^+(u)\ge |R|\). Each vertex of \(R\setminus A\) sends at least \(k-b\) arcs to \(U\), whereas every vertex of \(C\) receives at most \(m-k\) arcs. Summing the displayed inequality gives
\[
(k-a)(k-b)\le (|R|-a)(k-b)\le c(m-k).
\]
Using \(k-a-b\ge c+1\), we obtain
\[
\boxed{k+ab\le (m-2k)c.} \tag{1}
\]
Since \(c\le k-1\), this forces \(m\ge2k+2\). This proves assertion 2.

### 2. Why every pair in a minimal counterexample must be covered

Suppose assertion 1 fails. Choose the least failing \(k\), then a counterexample of minimum order at that \(k\). We have \(k\ge4\) by the known cases: in a bipartite tournament every directed cycle contains a directed \(4\)-cycle on a subset of its vertices, so shortening the cycles preserves the circuit-forest condition. The shortening follows by taking a shortest cycle on the given vertex set: an alternating cycle longer than four has a chord that gives a shorter directed cycle. ([mcccc.sites.unlv.edu](https://mcccc.sites.unlv.edu/22/Abstract-Welhan.pdf))

Call a vertex **tight** if its outdegree is exactly \(k\). Every vertex has a tight predecessor: otherwise deleting that vertex preserves minimum outdegree \(k\). By assertion 2,
\[
m,n\ge 2k+2.
\]

**Pair-covering claim.** Every two vertices in the same part have a common tight predecessor.

To see this, take \(y_1,y_2\in Y\). If their inneighborhoods are comparable by inclusion, a tight predecessor in the smaller one works. If they are incomparable, there is a directed \(4\)-cycle
\[
u\to y_1\to v\to y_2\to u.
\]
Suppose no tight vertex sends arcs to both \(y_1,y_2\). Delete \(y_1,y_2,u\). A remaining tight vertex in \(X\) loses at most one outneighbor; a nontight one can afford to lose two. Each remaining vertex in \(Y\) loses at most one. The residual minimum outdegree is therefore at least \(k-1\). Its \((k-1)\)-circuit-forest can be followed by the displayed \(4\)-cycle, since only \(v\) remains from that cycle. This contradicts the choice of \(D\). Interchanging the parts proves the claim for \(X\).

Let \(p,q\) count the tight vertices in \(X,Y\), respectively. Each \(y\in Y\) has at least
\[
\left\lceil\frac{n-1}{k-1}\right\rceil
\]
tight predecessors: one such predecessor covers at most \(k-1\) pairs involving \(y\). This number is at least three, and likewise on the other side. Consequently
\[
kp\ge3n,\qquad kq\ge3m.
\]
Of the \(k(p+q)\) arcs leaving tight vertices, exactly \(pq\) go between tight vertices, and at least \(3(m+n-p-q)\) go to nontight vertices. Thus
\[
\boxed{(p-k-3)(q-k-3)\le (k+3)^2-3(m+n).} \tag{2}
\]

These inequalities already settle \(k=4,5\). For \(k=4\), both part sizes are at least \(10\), so \(p,q\ge8\); for \(k=5\), both sizes are at least \(12\), so again \(p,q\ge8\). In both cases the left side of (2) is nonnegative and the right side is negative.

For the other cases, take \(m\) to be the smaller part size. The only possibilities are
\[
\begin{array}{c|c}
k&m\\ \hline
6&14\\
7&16,17,18\\
8&18,19,20,21,22 .
\end{array} \tag{3}
\]
Here are the upper-bound checks:

- If \(k=6\) and both sizes are at least \(15\), then \(p,q\ge8\) and \((p-9)(q-9)\le-9\). One tight count is \(8\) and the other is at least \(18\). If \(p=8\), then \(3n\le6p\) gives \(n\le16\), impossible since \(q\le n\); the other case is symmetric.
- If \(k=7\) and both sizes are at least \(19\), the same argument gives one tight count equal to \(9\) and the other at least \(24\), whereas \(p=9\) implies \(n\le21\).
- If \(k=8\) and both sizes are at least \(23\), each vertex has at least \(\lceil22/7\rceil=4\) tight predecessors. Hence \(p,q\ge12\), contradicting (2).

### 3. Eliminating the remaining part sizes

Choose a tight \(x\in X\), so \(|R|=k\). Use the separator from Section 1, padding \(C\) so \(a+b+c=k-1\); there is room since \(|T|=n-k\ge k+2\). Choose
\[
Z\subseteq T\setminus C,\qquad |Z|=z=m-k-c,
\]
which is possible since \(n\ge m\). Put \(L=Z\cup A\cup C\) and \(w=a+c\), so \(|L|=z+w\).

Consider a tight vertex \(u\notin B\) sending an arc to \(Z\). It must send arcs to **every** vertex of \(R\setminus A\), or there would be a path avoiding the separator. It therefore sends at most \(a\) arcs to \(L\). There are at most \(m-k-1\) such tight vertices: all send an arc to a fixed member of \(R\setminus A\), whose indegree is at most \(m-k\), and \(x\) is one further predecessor.

The pair-covering claim applied to pairs in \(L\) meeting \(Z\) now gives
\[
\binom z2+zw\le b\binom k2+(m-k-1)\binom a2. \tag{4}
\]
Two refinements handle small \(a\):

- If \(a=0\), all tight predecessors of \(Z\) lie in \(B\). Each vertex of \(Z\) has at least three of them. Each of the \(m-z\) vertices in \((R\cup C\cup Z)\setminus Z\) needs at least \(\lceil z/(k-1)\rceil\) tight predecessors in \(B\) to cover its pairs with \(Z\). Hence
  \[
  3z+(m-z)\left\lceil z/(k-1)\right\rceil\le bk. \tag{5}
  \]
- If \(a=1\), a tight vertex outside \(B\) cannot cover a pair in \(L\) meeting \(Z\). Counting the necessary tight predecessors in \(B\) separately for the two parts of \(L\) gives
  \[
  z\left\lceil (z+w-1)/(k-1)\right\rceil+
  w\left\lceil z/(k-1)\right\rceil\le bk. \tag{6}
  \]

For (3), the only tuple \((k,m,a,b,c)\) surviving (1), (4), (5), and (6), with the latter two used when applicable, is
\[
(8,22,1,4,2).
\]
Here is the complete arithmetic check; it does not enumerate digraphs or rely on a solver.

```python
def pairs(t):
    return t * (t - 1) // 2

def ceildiv(t, d):
    return (t + d - 1) // d

survivors = []
for k, sizes in [(6, [14]), (7, range(16, 19)), (8, range(18, 23))]:
    for m in sizes:
        for a in range(k):
            for b in range(k - a):
                c = k - 1 - a - b
                z, w = m - k - c, a + c
                if k + a*b > (m - 2*k)*c:
                    continue
                if pairs(z) + z*w > b*pairs(k) + (m-k-1)*pairs(a):
                    continue
                if a == 0 and 3*z + (m-z)*ceildiv(z, k-1) > b*k:
                    continue
                if a == 1 and (z*ceildiv(z+w-1, k-1)
                               + w*ceildiv(z, k-1)) > b*k:
                    continue
                survivors.append((k, m, a, b, c))
assert survivors == [(8, 22, 1, 4, 2)]
```

In this last case, \(|Z|=12\) and \(|L|=15\). All pairs in \(L\) meeting \(Z\) must be covered by at most four tight vertices in \(B\). Every vertex of \(L\) has at least two of these predecessors, by the counts in (6).

Suppose \(z_1\in Z\) has exactly two, \(u,v\). Their outneighborhoods must together cover all 15 vertices of \(L\), since every pair involving \(z_1\) must be covered. Each outneighborhood has size eight, so their intersection within \(L\) has size at most one. Thus the same pair \(u,v\) cannot serve another vertex of \(Z\) with exactly two predecessors. At most \(\binom42=6\) vertices of \(Z\) have exactly two, and at least six have three or more. This requires at least
\[
2\cdot15+6=36
\]
arcs from tight vertices of \(B\) to \(L\), but only \(4\cdot8=32\) are available. This final contradiction proves the theorem.

**What remains.** Completeness between the parts is essential to both the separator count and the pair-covering argument; neither proves the unrestricted \(k=4\) case. For bipartite tournaments, however, the reduction gives a finite next target: at the first failing \(k\), if the larger part has size \(N\), its pairs must be covered by at most \(N\) tight vertices on the other side. Hence \(\binom N2\le N\binom k2\), or \(N\le k(k-1)+1\). In particular, a bipartite-tournament counterexample at \(k=9\), if one exists, has a minimum-order example with **both part sizes between 20 and 73**.