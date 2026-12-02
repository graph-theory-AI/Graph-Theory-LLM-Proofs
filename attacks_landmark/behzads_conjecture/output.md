```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Every prescribed proper vertex four-coloring extends to a total eight-coloring on every maximal planar graph of maximum degree at most six, and also on every four-connected plane graph of maximum degree at most six with at most one nontriangular face.",
  "would_publish": true,
  "caveats": "The unrestricted conjecture remains open. The coloring step uses the subcubic extension theorem in Zhu's October 2026 preprint; the new matching argument does not require its host graph to be maximal planar.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Enqiang Zhu, Total eight-colorings of maximal planar graphs of maximum degree six, arXiv:2610.32717v2",
    "Enqiang Zhu, Yangyang Zhou and Jin Xu, Total-coloring of planar graphs with maximum degree 6 and without prescribed 4-cycles, arXiv:2609.19503",
    "Owen Henderschedt, Jessica McDonald and Songling Shan, Total coloring graphs with large minimum degree, arXiv:2507.05548",
    "Aseem Dalal, Jessica McDonald and Songling Shan, Total coloring graphs with large maximum degree, arXiv:2405.07382",
    "Le Chen and Songling Shan, Total Coloring Lean, v0.2.0, DOI:10.5281/zenodo.23452514",
    "Jonathan A. Noel, The List Total Colouring Conjecture is False, arXiv:2609.38417v2",
    "T. Srinivasa Murthy, A proof of the Total Coloring Conjecture, arXiv:2003.09658"
  ],
  "new_relative_to": "Zhu's arXiv:2610.32717v2 proves ordinary eight-colorability for maximal planar graphs, but Theorem 6.1 preserves an arbitrary vertex four-coloring only for four-connected triangulations with degrees five and six. The argument below answers Question 12.2 for all maximal planar graphs and gives a nonmaximal case of the three-matchings decomposition in Question 12.6."
}
```

## Phase 1 — Status as of November 30, 2026

I found **no verified resolution of the unrestricted Total Colouring Conjecture**. Murthy’s 2020 manuscript claims one, but later primary papers continue to treat the general conjecture as open. There has, however, been progress since the May 8 review. ([arxiv.org](https://arxiv.org/abs/2003.09658))

- **Planar graphs of maximum degree six.** On September 16, Zhu, Zhou and Xu gave a seven-color theorem under restrictions on 4-cycles, stated precisely in their Theorem 1.1. On October 23, Zhu posted a different advance: **every maximal planar graph of maximum degree at most six has a total eight-coloring**. Theorem 1.1 of the October 27 revision is the ordinary coloring result; Theorem 6.1 preserves prescribed vertex colors on a more restricted class. The distinction matters for the attack below. ([arxiv.org](https://arxiv.org/abs/2609.19503))
- **Dense graphs.** The review missed an improvement that actually *predates* it: Henderschedt, McDonald and Shan, Theorem 1, remove the regularity assumption from the sufficiently-large, large-minimum-degree result. For every fixed \(\varepsilon>0\), \(\delta(G)\ge (1+\varepsilon)n/2\) suffices for all sufficiently large \(n\). Separately, Chen and Shan’s 2026 Lean release reports the unconditional bound \(\Delta+3\) for \(n\le 2\Delta\), not \(\Delta+2\). ([arxiv.org](https://arxiv.org/abs/2507.05548))
- **AI-produced results.** Noel’s AI-discovered cubic example has ordinary total chromatic number **four** and list total chromatic number **five**. It disproves equality of those two parameters, not Behzad’s conjecture. I also checked the `openai/math` index and Tyler B. Hughes’s November 29 AI-assisted manuscript on special families and fractional total coloring; neither reports a general resolution. ([arxiv.org](https://arxiv.org/abs/2609.38417))

## Phase 2 — Preserving the vertex colors

Call a 2-connected simple plane graph a **near-triangulation** if every face except possibly the outer face is triangular. Write \([k]=\{1,\ldots,k\}\).

**Theorem.** Let \(G\) have maximum degree at most six. Every proper coloring \(\phi:V(G)\to[4]\) extends, without changing any vertex color, to a total coloring with palette \([8]\) in either of the following cases:

1. \(G\) is a near-triangulation with a spanning path whose two ends have degree at most five. In particular, this holds for every **four-connected near-triangulation**.
2. \(G\) is **maximal planar**, without a connectivity or minimum-degree hypothesis beyond maximal planarity.

Part 1 gives the ordinary \(\Delta+2\) bound for the indicated nonmaximal graphs when \(\Delta=6\), by the Four Color Theorem. Part 2 answers Zhu’s Question 12.2: the answer to “for which maximal planar graphs?” is **all of them**. ([thomas.math.gatech.edu](https://thomas.math.gatech.edu/PAP/fc.pdf))

The main issue in Part 1 is that deleting the spanning path can disconnect a near-triangulation. The proof does **not** assume the remainder is connected. Instead, the outer face supplies a root in each component, and the matching count can tolerate one exception at that root.

### 1. A rooted matching lemma

For a graph \(D\), let \(\partial_D S\) be the set of edges with exactly one end in \(S\).

**Lemma.** Let \(D\) be connected with maximum degree at most four, and let \(U\) be its set of degree-four vertices. Suppose \(U\ne V(D)\). Suppose also that there is a vertex \(r\) such that
\[
\left.
\begin{array}{l}
\varnothing\ne S\subseteq U,\\
D[S]\text{ and }D-S\text{ are connected},\\
|\partial_D S|=2
\end{array}
\right\}
\quad\Longrightarrow\quad r\in S .
\tag{1}
\]
Then \(D\) has a matching covering \(U\).

**Proof.** Use the prescribed-vertex version of Tutte’s criterion: for every \(X\subseteq V(D)\), the number \(q\) of odd components of \(D-X\) contained wholly in \(U\) must be at most \(|X|\). This form, including its derivation from the perfect-matching theorem, is Zhu’s Lemma 4.1. ([arxiv.org](https://arxiv.org/html/2610.32717v2))

For \(X=\varnothing\), we have \(q=0\). Fix nonempty \(X\). Each counted component \(C\) has a positive even number of edges to \(X\), since
\[
|\partial_D V(C)|=4|V(C)|-2|E(C)|.
\]
If this number is two and \(D-V(C)\) is connected, then \(C\) contains \(r\) by (1). There is at most one such exceptional component. If the number is two and \(D-V(C)\) is disconnected, the two cut edges are both bridges: there are exactly two complementary components, with one edge to each.

Delete the \(t\) counted components of this latter, two-bridge kind. There are \(t+1\) remaining pieces. Indeed, contracting each deleted component and each remaining connected piece gives a tree: all its edges are bridges, each deleted component has degree two, and no two deleted components are adjacent.

Root this tree at the remaining piece containing the exceptional component, if there is one; otherwise choose any remaining piece. For a remaining piece \(B\), put \(x_B=|X\cap V(B)|\), and let \(q_B\) count the undeleted counted components in \(B\).

- In a nonroot piece, all \(q_B\) components use at least four incidences each at \(X\cap V(B)\). At least one more incidence there leads to a deleted component. Thus \(4q_B+1\le4x_B\), so \(q_B\le x_B-1\).
- In the root piece, at most one component uses only two incidences, so \(4q_B-2\le4x_B\), giving \(q_B\le x_B\).

There are exactly \(t\) nonroot pieces. Consequently
\[
q=t+\sum_B q_B\le t+\sum_B x_B-t=|X|.
\]
Tutte’s criterion proves the lemma. \(\square\)

### 2. Deleting a path when one face need not be triangular

Let \(P\) be the path in Part 1, let \(K=G-E(P)\), and put \(U=\{v:d_K(v)=4\}\). Then \(\Delta(K)\le4\). For \(S\subseteq V(G)\), define
\[
p(S)=\sum_{v\in S}(6-d_G(v)).
\]
An internal vertex of \(P\) belonging to \(U\) had degree six in \(G\); an end belonging to \(U\) had degree five. Hence
\[
p(S)\le 2\qquad(S\subseteq U).
\tag{2}
\]
This is why vertices of degree four in the original graph cause no difficulty: they need not be covered by the third matching.

We use the following boundary count, in the spirit of Zhu’s equation (12.3). The precise hypothesis we need is **cofaciality**, not graph-theoretic connectivity of the complement. ([arxiv.org](https://arxiv.org/html/2610.32717v2))

If \(|S|\ge2\), \(G[S]\) is connected, and all vertices outside \(S\) lie in one face of \(G[S]\), then
\[
p(S)+|\partial_K S|\ge6.
\tag{3}
\]
Indeed, let \(\ell\) be the length of that face’s boundary walk, counting repeated edge traversals. Euler’s formula, with every other face of length at least three, gives
\[
|E(G[S])|\le3|S|-3-\ell.
\]
Therefore \(|\partial_G S|\ge6+2\ell-p(S)\). Every path edge leaving \(S\) leaves from a boundary vertex. At most \(\ell\) distinct vertices occur on the walk, and each has path degree at most two. Subtracting at most \(2\ell\) edges proves (3).

Now put an auxiliary vertex \(z\) in the outer face and join it to every vertex of the outer boundary cycle. The resulting \(T\) is a simple sphere triangulation. **We impose no degree bound on \(T\)** and will not total-color it. By Zhu’s Lemma 6.3, deleting a linear forest from a sphere triangulation leaves it connected. Applied to \(P\), this says \(T-E(P)\) is connected. Since its only new edges are incident with \(z\), **every component of \(K\) meets the outer boundary**. ([arxiv.org](https://arxiv.org/html/2610.32717v2))

Fix a component \(D\) of \(K\), and choose a boundary vertex \(r\in V(D)\). We check the rooted lemma.

First, \(D\) is not entirely in \(U\). If it were and \(D=G\) as a vertex set, (2) would contradict \(p(V(G))\ge12\), the simple planar edge bound. If \(D\) is a proper component, every other component can be joined to \(z\) without meeting the drawing of \(G[V(D)]\). All outside vertices therefore lie in one face of that drawing. Equation (3) would imply \(p(V(D))\ge6\), again contradicting (2). Here an all-degree-four component has at least five vertices, so (3) applies.

Next suppose \(S\subseteq U\cap V(D)\), both \(D[S]\) and \(D-S\) are connected, and \(r\notin S\). The drawing of \(D-S\) connects to \(z\) via \(r\); every other component of \(K\) connects to \(z\) via its own boundary vertex. These connections all avoid \(G[S]\). Thus all vertices outside \(S\) lie in one face of \(G[S]\). For \(|S|\ge2\), (2) and (3) give
\[
|\partial_D S|=|\partial_K S|\ge4.
\]
For a singleton in \(U\), its cut already has size four. This proves (1).

The rooted lemma now supplies a matching in each \(D\) covering its degree-four vertices. Their union is a matching \(M_3\) in \(K\). Alternating along \(P\) gives two more matchings \(M_1,M_2\), and we have proved
\[
\Delta\bigl(G-(M_1\cup M_2\cup M_3)\bigr)\le3.
\tag{4}
\]

To finish, give the three matchings colors \(6,7,8\). Zhu’s Theorem 5.1 extends the restriction of \(\phi\) on the subcubic remainder to a total coloring with \([5]\). The palettes for the two sets of edges are disjoint, and the vertex colors remain proper across the removed edges because they were proper on \(G\) from the start. ([arxiv.org](https://arxiv.org/html/2610.32717v2))

Finally, a four-connected near-triangulation has at least two vertices of degree at most five: \(p(V(G))\ge12\) and its minimum degree is at least four. Thomassen’s Hamiltonian-connectedness theorem gives a spanning path between any two such vertices. This proves Part 1. ([onlinelibrary.wiley.com](https://onlinelibrary.wiley.com/doi/abs/10.1002/jgt.3190070205))

### 3. Restoring a degree-three vertex with its color prescribed

The local step for Part 2 is stronger than simply restoring an uncolored vertex.

Let \(v\) have three pairwise adjacent neighbors \(u_1,u_2,u_3\) in a graph of maximum degree at most six. Suppose \(G-v\) already has a total coloring with \([8]\), and \(v\) must receive a specified color \(s\) different from its neighbors’ vertex colors. I claim that it suffices to recolor edges of the neighbor triangle.

Let \(B_i\) be the colors absent from both \(u_i\) and its incident edges in \(G-v\), and set \(A_i=B_i\setminus\{s\}\). Since \(|B_i|=8-d_G(u_i)\ge2\), each \(A_i\) is nonempty. We need distinct representatives of the three \(A_i\) for the three spokes.

If two lists are singletons, then \(s\) is missing at both corresponding neighbors. Recolor the triangle edge between them with \(s\). Its old color becomes available at both ends, enlarging both spoke lists to size two. There is now at most one singleton.

If distinct representatives still do not exist, Hall’s theorem forces the union of all three lists to be a two-set \(\{a,b\}\). Every nonsingleton list equals that set.

- If there is a singleton, name it \(\{a\}\). Recolor the edge joining its vertex to either nonsingleton vertex with \(a\). Its old color \(c\) is not \(a\) or \(b\), since both were missing at the nonsingleton end, and is not \(s\), since \(s\) was missing at the singleton end. Give the corresponding spokes \(c\) and \(b\), respectively, and the third spoke \(a\).
- If there is no singleton, choose a triangle edge whose old color \(c\ne s\); the three triangle edges have distinct colors. Recolor it with \(a\). Its two ends now admit \(b,c\) on their spokes, and the third neighbor still admits \(a\).

All recolorings use colors missing at both ends of the recolored edge. This restores \(v\) with color \(s\) and preserves **every** old vertex color.

### 4. All maximal planar graphs

Induct on the order of a maximal planar \(G\) with \(\Delta(G)\le6\), keeping the given \(\phi\) fixed. Orders at most four are subcubic. If \(G\) has a degree-three vertex, its neighbors form a triangle and deleting it leaves a smaller triangulation. Apply induction, then the restoration step with \(s=\phi(v)\).

It remains to treat minimum degree at least four. If \(G\) is four-connected, Part 1 applies. Otherwise \(G\) has a separating triangle. Zhu’s Proposition 7.3 and Lemma 7.5 identify this case: \(G\) is an octahedral chain. Its layers are triangles indexed in order; one can label each layer \(0,1,2\) so that consecutive layers are joined exactly at pairs of **unequal** labels. ([arxiv.org](https://arxiv.org/html/2610.32717v2))

Traverse each layer in the order \(0,1,2\), then pass from \(2\) to \(0\) in the next layer. This gives a spanning path whose ends are in the two end layers and both have degree four. Part 1 again applies. This completes the proof of Part 2. \(\square\)

**Remaining gap.** The auxiliary vertex works because a *single face* gives access to every component left after the path deletion. With several nontriangular faces, the proof gives no common root controlling the exceptional two-edge cuts. Nor does an arbitrary planar graph supply the required spanning path. Thus (4) settles a case of Zhu’s matching-decomposition question, not the full planar degree-six case or the unrestricted conjecture. ([arxiv.org](https://arxiv.org/html/2610.32717v2))