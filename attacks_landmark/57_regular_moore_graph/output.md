```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "A potential 30-branch subgraph exists, disproving Smith–Montemanni’s proposed cutoff of 20, but even 56 branches are impossible if all matching permutations lie in one semiregular group.",
  "would_publish": true,
  "caveats": "The 30-branch configuration cannot be extended to a Moore graph. The unrestricted 57-branch existence question and the separate conjectured cutoff for cyclic constructions remain unresolved.",
  "status_check": "partially_advanced",
  "status_sources": [
    "A. A. Makhnev, Moore graph with parameters (3250,57,0,1) does not exist, arXiv:2010.13443",
    "Vance Faber and Jonathan Keegan, Existence of a Moore graph of degree 57 is still open, arXiv:2210.09577v6",
    "Derek H. Smith and Roberto Montemanni, Potential Subgraphs of the Missing Moore Graph, DOI:10.3390/sym16121563",
    "Derek H. Smith and Roberto Montemanni, The Moore Graph of Diameter 2 and Degree 57 via Cyclic Derangements, DOI:10.3390/axioms15050332",
    "Yawara Ishida, No involutions in the missing Moore graph, arXiv:2606.29183v2",
    "Paul Stankovski Wagner, Less is Moore, arXiv:2610.04815",
    "Derek H. Smith and Roberto Montemanni, A Moore Graph of Diameter 2 and Degree 57 Cannot Be Constructed Using a Group of Derangements, DOI:10.3390/math14234318"
  ],
  "new_relative_to": "Smith–Montemanni constructed potential subgraphs through t=20 and conjectured none exist for t>=21. I obtain t=30 and prove it optimal for bipartite leaf graphs. Their November 2026 Theorem 3 excludes t=57 in the semiregular-group model; I exclude t=56 in that model without assuming extendibility."
}
```

## Phase 1 — Status as of November 30, 2026

**I found no construction or nonexistence proof for the 57-regular Moore graph.** Makhnev’s claimed contradiction is not a resolution: Faber and Keegan exhibit nonnegative integer solutions to the equation blocks in question. I checked recent arXiv results, searches by the titles of the earlier papers, and the manuscript index of `openai/math`; I found no Moore-graph resolution in that index. ([arxiv.org](https://arxiv.org/abs/2010.13443))

There has been progress since the supplied review:

- **Automorphisms.** Ishida’s preprint, revised July 8, 2026, proves that a hypothetical graph has no involutory automorphism, so its automorphism group has odd order. Theorem 1.2 also restricts displacement counts for odd prime orders. ([arxiv.org](https://arxiv.org/abs/2606.29183v2))
- **Exact search.** Stankovski Wagner’s October 3 preprint gives an AI-assisted exact-search implementation. Degree 57 is a stress test, not a completed enumeration. ([arxiv.org](https://arxiv.org/abs/2610.04815))
- **Matching permutations.** On November 24, Smith and Montemanni published a proof that the full graph cannot be constructed with its normalized branch matchings in a common semiregular permutation group. Their §7, Theorem 3, is a theoretical argument developed with assistance from Gemini, not a conclusion drawn from a failed clique search. It generalizes their May 1 cyclic-group obstruction. ([mdpi.com](https://www.mdpi.com/2227-7390/14/23/4318))

I attack the branch formulation. The distinction that matters is between **satisfying the short-cycle conditions on the branches already present** and **being extendible to all 57 branches**.

## Phase 2 — Potential branch systems

At a root of a Moore graph, let \(F_i\) be the 56 leaves below its \(i\)-th neighbor. Between any two leaf sets there is a perfect matching: a leaf has at most one neighbor in each other branch by the absence of quadrangles, and its degree forces equality. A *potential \(t\)-subgraph* retains \(t\) sets \(F_i\), their branch centers, and a perfect matching between each pair of sets, with no triangles or quadrangles. The common root can be adjoined or omitted. Smith and Montemanni constructed examples through \(t=20\); their **Conjecture 2** says that no such potential subgraph exists for \(t\ge21\), without assuming cyclic matchings. ([mdpi.com](https://www.mdpi.com/2073-8994/16/12/1563))

### 1. A counterexample to the 21-branch obstruction

**Theorem.** There is a potential \(30\)-subgraph. Moreover, \(30\) is the exact maximum when the graph induced by the leaves is bipartite.

**Construction.** In the affine plane \(\mathbb F_{29}^{\,2}\), fix the origin \(O\). For each of the 30 one-dimensional subspaces \(d\), form one branch with leaf set
\[
F_d=P_d\sqcup L_d,\qquad
P_d=d\setminus\{O\},\qquad
L_d=\{\text{affine lines parallel to }d\text{ other than }d\}.
\]
There are 28 points and 28 lines in \(F_d\). Join points to lines by incidence, and add a center adjacent to all 56 leaves of each branch. The underlying incidence graph is the classical elliptic semiplane obtained by deleting a pencil from an affine plane; the step here is to pair its point and line classes into Moore branches. ([pure.uvt.nl](https://pure.uvt.nl/ws/files/3171613/energypvpost.pdf))

For \(d\ne e\), every \(p\in P_d\) lies on exactly one line in \(L_e\), namely \(p+e\). Conversely, every line in \(L_e\) meets \(d\) in one nonzero point. This matches \(P_d\) to \(L_e\); interchanging \(d,e\) completes the perfect matching between \(F_d\) and \(F_e\).

The leaf graph is bipartite and has no quadrangle, since two points determine at most one line. Adding centers creates neither triangles nor quadrangles: leaves in one branch are independent and no outside leaf has two neighbors in that branch. The girth is exactly five even without the root: follow the matchings around three distinct branch indices \(d,e,f,d\). This three-edge path ends in \(F_d\) on the opposite side of the bipartition from its start; the center of \(F_d\) closes a pentagon.

Thus deleting any nine branches gives, in particular, a potential \(21\)-subgraph. This disproves Conjecture 2. ([mdpi.com](https://www.mdpi.com/2075-1680/15/5/332))

**Optimality and the equality case.** In any bipartite leaf graph on \(t\ge3\) branches, each branch has 28 leaves of each color: the matching between branches \(i,j\) equates the red count in \(i\) to the blue count in \(j\). Fix a leaf \(x\in F_i\) and another branch \(F_j\). Following the matchings from \(x\) to \(F_j\) via each of the \(t-2\) intermediate branches gives distinct endpoints, or there would be a quadrangle. All endpoints have the color of \(x\). Hence
\[
t-2\le28.
\]

At equality, any two same-colored leaves in different branches already have a common neighbor. This proves **nonextendibility even if the extension need not be bipartite**: a new leaf would need neighbors in all 30 old branches, two of the same color, creating a quadrangle.

In fact equality recovers the geometry. Regard red leaves as points and blue leaves as lines. Add one point \(O\) and, for each branch \(i\), one line consisting of \(O\) and its 28 red leaves. Any two points now determine exactly one line. The 28 old lines from branch \(i\), together with its new line, partition the points into 29 lines of size 29. A line from another class meets each of these exactly once, since it has 29 points and cannot meet one twice. Thus every equality example comes from an affine plane of order 29 with a distinguished point.

### 2. In the semiregular-group model, \(30\le t_{\max}\le55\)

The lower construction itself fits this model. Write a non-origin line uniquely as \(L_y=\{x:\det(x,y)=1\}\). The permutations
\[
R_a:P_x\mapsto P_{ax},\quad L_y\mapsto L_{a^{-1}y}
\quad(a\in\mathbb F_{29}^{\times}),\qquad
S:P_x\mapsto L_x,\quad L_y\mapsto P_{-y}
\]
preserve incidence and each branch. Since \(S^2=R_{-1}\) and \(SR_aS^{-1}=R_{a^{-1}}\), they generate a group of order 56 acting regularly on each branch. Choose a base leaf in each branch and identify that branch with the group by its action. Every matching is equivariant, hence is a right translation. This gives a **noncyclic** group construction.

For the upper bound, Smith–Montemanni exclude the full \(t=57\) system. The following argument excludes a *standalone* \(t=56\) system. ([mdpi.com](https://www.mdpi.com/2227-7390/14/23/4318))

**Proof.** Suppose \(t=56\) and the matching labels lie in a semiregular group \(G\) on 56 letters. Write \(g_{ij}\) for the oriented matching label, with \(g_{ji}=g_{ij}^{-1}\), composing along paths in written order. For each \(i\ne j\), the 55 elements
\[
g_{ij},\qquad g_{ik}g_{kj}\quad(k\ne i,j)
\]
are distinct, by the triangle and quadrangle conditions. Since \(|G|\) divides 56 by semiregularity, \(|G|=56\). Write \(h_{ij}\) for the single missing element.

There is a quotient \(G\twoheadrightarrow C_p\) for \(p=2\) or \(7\). Indeed, a normal Sylow 7-subgroup gives a quotient of order 8 and hence a quotient of order 2. Otherwise there are eight Sylow 7-subgroups; their 48 nonidentity elements leave room for just one Sylow 2-subgroup, giving a quotient of order 7.

Write the quotient additively, put \(a_{ij}=\overline{g_{ij}}\), \(a_{ii}=0\), and \(s_i=\sum_k a_{ik}\). The sum of the images of all elements of \(G\) is zero for either quotient. Summing the 55 displayed labels therefore gives
\[
\overline{h_{ij}}=a_{ij}-s_i+s_j. \tag{1}
\]

Work in \(K=\mathbb F_{223^2}\), whose multiplicative group contains a copy of \(C_p\); denote the embedding by \(\chi\). Put
\[
H_{ii}=0,\qquad H_{ij}=\chi(a_{ij})\ (i\ne j),\qquad
D=\operatorname{diag}(\chi(s_i)).
\]
The sum of \(\chi(\bar g)\) over \(g\in G\) is zero. Consequently (1), applied off the diagonal, and \((H^2)_{ii}=55\), give
\[
D^{-1}HD=55I-H^2-H.
\]
The choice of characteristic now pays off. For \(Y=-H-\tfrac12 I\), since \(223=4\cdot55+3\),
\[
D^{-1}YD=Y^2,\qquad Y^{2^p}=Y,\qquad \operatorname{tr}Y=-28. \tag{2}
\]
The middle identity follows by iterating conjugation and using \(D^p=I\).

- **If \(p=7\):** every eigenvalue is zero or a 127th root of unity. A nontrivial 127th root has degree 63 over \(K\): the order of \(223^2\equiv72\pmod{127}\) is 63, as \(72^{63}\equiv1\), \(72^9\equiv2\), and \(72^{21}\equiv107\pmod{127}\). Such a root cannot occur in a matrix of size 56. Thus the trace is the multiplicity of 1, an integer from 0 to 56, none congruent to \(-28\bmod 223\).
- **If \(p=2\):** \(Y^4=Y\), so \(Y\) is diagonalizable with possible eigenvalues \(0,1,\omega,\omega^2\), where \(\omega\) is a primitive cube root. Similarity to its square forces the two primitive roots to have equal multiplicity \(b\). If 1 has multiplicity \(c\), the trace is \(c-b\). Since \(-28\le c-b\le56\), (2) forces \(b=28,\ c=0\). Hence \(Y^2+Y+I=0\). Off the diagonal, (2) now requires \(D_{jj}=-D_{ii}\) for every \(i\ne j\), since every \(Y_{ij}\ne0\). This is impossible already on three indices.

Both quotients give contradictions. Deleting branches preserves the group-label condition, so \(t\le55\). \(\square\)

### 3. A nine-branch test for an actual Moore graph

There is also an obstruction that assumes **no group structure**. In any actual degree-57 Moore graph, take the 504 leaves of any nine branches at any root. **Every bisection of those leaves has at least 52 monochromatic leaf edges.** Thus not even nine branches of the bipartite construction above could occur together in a solution.

To see this, let \(A\) be the full adjacency matrix and \(Q=A+8I\). The Moore identity \(A^2+A=56I+J\) gives \(Q^2=15Q+J\). ([iris.unimore.it](https://iris.unimore.it/retrieve/a0c62652-1816-4920-9b6a-6a75ba9bb047/1-s2.0-S2192440623000047-main.pdf)) Let \(f\) be \(+1,-1\) on the two equal parts and zero elsewhere, and let \(m\) count the monochromatic edges. For a selected leaf \(v\), let \(d_v\) count its same-colored neighbors among the eight selected leaves adjacent to it. Then
\[
(Qf)_v=2d_v f_v,\qquad f^\top Qf=4m,\qquad
\|Qf\|^2=60m,
\]
the last identity using \(Jf=0\). The selected leaves contribute \(4\sum_v d_v^2\ge8m\) to this squared norm. Each of the \(48\cdot56\) unselected leaves sees exactly nine signs, so contributes at least one. Therefore
\[
60m\ge8m+48\cdot56,\qquad m\ge52.
\]

The distinction is quantitative: **30 branches can satisfy every local girth condition, while nine of those same branches already fail a necessary completion test.** What remains unresolved is whether 57 branches with unrestricted, non-semiregular matchings can satisfy the conditions simultaneously.