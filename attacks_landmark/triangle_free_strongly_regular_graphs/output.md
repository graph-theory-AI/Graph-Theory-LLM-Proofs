```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The eighth primitive graph remains unknown, but an affine plane gives a 30-branch counterexample to a proposed local obstruction for degree 57, and any full solution must generate a primitive matching group of order at least 40320 even after one branch is deleted.",
  "would_publish": true,
  "caveats": "The 30-branch graph cannot extend to a Moore graph. The group bound concerns permutations describing matchings, not graph automorphisms.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Kay Akiyama, Nonexistence of a Strongly Regular Graph with Parameters (266,45,0,9): A Certificate-Free Lean Proof, arXiv:2609.08319",
    "Anton Kovaľ, The Bannai–Munemasa–Venkov lattice method for strongly regular graphs: a uniform discriminant-form condition and new nonexistence results, DOI:10.5281/zenodo.23281359",
    "Yawara Ishida, No involutions in the missing Moore graph, arXiv:2606.29183v2",
    "Paul Stankovski Wagner, Less is Moore, arXiv:2610.04815",
    "Derek H. Smith and Roberto Montemanni, Potential Subgraphs of the Missing Moore Graph, DOI:10.3390/sym16121563",
    "Derek H. Smith and Roberto Montemanni, The Moore Graph of Diameter 2 and Degree 57 via Cyclic Derangements, DOI:10.3390/axioms15050332",
    "Derek H. Smith and Roberto Montemanni, A Moore Graph of Diameter 2 and Degree 57 Cannot Be Constructed Using a Group of Derangements, DOI:10.3390/math14234318",
    "V. I. Belousova, H. Lee and A. A. Makhnev, Primitive Strongly Regular Triangle-Free Graphs with μ = 3 do not Exist, DOI:10.46698/b1924-8658-8779-p",
    "V. I. Belousova, A. A. Makhnev and A. A. Tokbaeva, A Strongly Regular Graph With Parameters (1666, 105, 0, 7) Does not Exist, DOI:10.17072/1993-0550-2026-1-29-34"
  ],
  "new_relative_to": "Smith–Montemanni reached 20 branches and conjectured that 21 were impossible even without the cyclic restriction. I construct 30 and characterize equality when the leaf graph is bipartite. For a full solution, their November 24, 2026 theorem excludes semiregular matching groups; the primitive-group restriction below is stronger."
}
```

## Phase 1 — Status as of November 30, 2026

**I found no eighth primitive triangle-free strongly regular graph, and no proof that there are only seven.** The word *primitive* matters: the stated condition \(\mu\ge 1\) still admits every \(K_{m,m}\), with parameters \((2m,m,0,m)\). This omission was pointed out on the original problem page in 2012. I address the intended question, with \(0<\mu<k\). I checked recent arXiv papers, specific parameter sets against Brouwer’s tables and their cited papers, and the `openai/math` manuscript index. ([openproblemgarden.org](https://www.openproblemgarden.org/op/triangle_free_strongly_regular_graphs))

There has been progress since the May review:

- **Parameter exclusions.** Akiyama’s Theorem 1.1 excludes \((266,45,0,9)\), with a Lean formalization; §8 describes the role of language models. Kovaľ’s October preprint gives a hand proof for \((176,25,0,4)\) in §5.3 and a computational exclusion of \((352,26,0,2)\) in §6, Table 1. These are exclusions of entire parameter sets, not just symmetric realizations. ([arxiv.org](https://arxiv.org/html/2609.08319v1))
- **Degree 57.** Ishida’s Theorem 1.1 excludes involutory automorphisms. Stankovski Wagner improved exact search algorithms, but the degree-57 run was not exhaustive. Most recently, on **November 24, 2026**, Smith and Montemanni’s Theorem 3 excluded constructions whose normalized branch matchings belong to a semiregular permutation group. This strengthens their May exclusion of the cyclic construction; it does not exclude arbitrary matchings. ([arxiv.org](https://arxiv.org/html/2606.29183v2))
- **A caution about order 162.** Belousova, Lee and Makhnev state that \((162,21,0,3)\) does not exist. The implication from their Theorem 1 to Theorem 2 uses an incorrect intersection array for the bipartite double. Their array has \(c_2=3\), \(b_2=9\), hence \(a_2=21-3-9=9\). In a bipartite graph \(a_2=0\): every neighbor of a vertex in layer 2 lies in layer 1 or 3. Thus the actual double would have \(b_2=18\). Their §2 calculations use the former array, so this is not merely a typo in the theorem statement. I do not count the paper as excluding the SRG; Brouwer’s table also retains a question mark. Separately, for the claimed exclusion at order 1666, a public arithmetic audit shows that the two averages asserted to contradict each other are equal after correcting the counts. ([mathnet.ru](https://www.mathnet.ru/links/183649cf3ffa4ed5dc391529daed1699/vmj1020.pdf))

## Phase 2 — Thirty branches exist locally

Root a hypothetical degree-57 Moore graph at \(u\). Each neighbor \(w_i\) has a set \(F_i\) of 56 leaves, its neighbors other than \(u\). Each \(F_i\) is independent, and each pair \(F_i,F_j\) is joined by a perfect matching: a leaf can have at most one neighbor in another branch without making a quadrangle, and it needs one in every other branch to attain degree 57. A **potential \(t\)-subgraph** retains \(t\) centers and their fibers, with these matchings and girth 5, but does **not** require an extension to all 57 branches. The root is omitted, so a retained center has degree 56 and a leaf has degree \(t\). This is Smith and Montemanni’s 2024 Definition 2. Their 2026 Conjecture 2 asserts that no such graph exists for \(t\ge21\). ([mdpi.com](https://www.mdpi.com/2073-8994/16/12/1563))

**Theorem 1.** *A potential \(30\)-subgraph exists. Among potential subgraphs whose graph on the leaves is bipartite, 30 is the exact maximum. Every equality example comes from an affine plane of order 29 with a distinguished point.*

**Construction.** In the affine plane \(\mathbb F_{29}^{\,2}\), distinguish the origin \(O\). For each of the 30 directions \(d\), take a fiber \(F_d\) consisting of two kinds of leaves:

- the 28 nonzero points on the line of direction \(d\) through \(O\);
- the 28 lines of direction \(d\) not through \(O\).

Join a point-leaf to a line-leaf precisely when they are incident. Add a center \(w_d\) adjacent to all 56 members of \(F_d\). The incidence graph on the leaves is classical: it is the elliptic semiplane of type \(L\), whose matching decomposition is recorded, for example, by Abajo, Balbuena, Bendala and Marcote, Proposition 2.1. The application here is to pair the two classes of each direction into **one Moore branch**. ([idus.us.es](https://idus.us.es/server/api/core/bitstreams/89054962-efb0-477b-b075-63fee8b5d5ad/content))

There is no incidence inside \(F_d\). For \(d\ne e\), every point of \(F_d\) lies on exactly one line of \(F_e\), and every such line meets the radial line of direction \(d\) at a nonzero point. Together with the reverse point–line matching, this gives the required perfect matching of the two 56-sets.

The leaf graph is bipartite and has no quadrangle, since two distinct points cannot lie on two common lines. Adding the centers creates neither triangles nor quadrangles: two leaves of one fiber are nonadjacent and have no common leaf neighbor, by the matching property. There **is** a pentagon. Follow the matchings along any three distinct directions \(d,e,f\) in the order \(d,e,f,d\). The endpoints lie in \(F_d\) and are distinct because three steps change the bipartition color. Their common center closes a 5-cycle.

This verifies the construction without search. Keeping any 21 of the 30 branches already disproves **Conjecture 2**. It does not disprove the separate conjecture about *cyclic* matchings. ([mdpi.com](https://www.mdpi.com/2075-1680/15/5/332))

**Upper bound and equality.** Suppose the leaf graph is bipartite, colored red and blue, and \(t\ge3\). If \(a_i\) is the number of red leaves in \(F_i\), a perfect matching implies \(a_i=56-a_j\) for every \(i\ne j\). Thus every fiber has 28 leaves of each color.

Fix a red leaf \(x\in F_i\) and another fiber \(F_j\). For each \(h\notin\{i,j\}\), follow the two matchings \(i\to h\to j\) starting at \(x\). The endpoints are red and distinct, since a repeated endpoint gives a quadrangle. Consequently
\[
t-2\le28.
\]

At equality, any two red leaves in different fibers have exactly one common blue neighbor, and two in the same fiber have none. Regard the red leaves as points and the blue leaves as lines. Adjoin one point \(O\) and, for each \(i\), one line through \(O\) and the 28 red points in \(F_i\). There are now \(841=29^2\) points, 29 points per line, 30 lines through each point, and exactly one line through each pair of points. These are the affine-plane axioms: through a point off a given line, 29 of its 30 lines meet that line, leaving exactly one parallel. The blue lines in \(F_i\) are precisely the other lines parallel to the newly adjoined line of that fiber. This recovers the construction and proves the equality statement. \(\square\)

### Why 30 local branches do not give an eighth graph

There is a much stronger bound **inside an actual Moore graph**: if the leaves of \(t\) branches induce a bipartite graph, then **\(t\le8\)**.

Indeed, the full adjacency matrix satisfies
\[
A^2+A=56I+J,
\]
so its least eigenvalue is at least \(-8\). Put \(+1,-1\) on the two color classes of the selected leaves and zero elsewhere, obtaining a vector \(z\). Its Rayleigh quotient is \(-(t-1)\), since every selected leaf has \(t-1\) selected neighbors of the opposite color. Hence \(t\le9\). Equality would make \(z\) an eigenvector for \(-8\). But a leaf in an omitted branch has exactly nine selected neighbors, so the corresponding coordinate of \(Az\) is a sum of nine signs and cannot be zero. This excludes \(t=9\). The adjacency identity also follows directly from the SRG parameters. ([homepages.cwi.nl](https://homepages.cwi.nl/~aeb/math/srg/rk3/srgw.pdf))

Thus the local and global statements differ substantially: **30** is attainable under the local girth conditions, whereas even **nine** bipartite leaf branches cannot survive completion.

## A restriction on the matching group of any full solution

**Theorem 2.** *At any root of a degree-57 Moore graph, discard any one branch. Label the retained fibers using their matchings to one retained reference fiber. The matching permutations between the retained fibers generate a primitive group on 56 labels of order at least \(40{,}320\).*

This is a group on **labels**, not a subgroup of the graph automorphism group. In particular, it strengthens the November semiregular-group exclusion without conflicting with Ishida’s restriction on automorphisms. ([mdpi.com](https://www.mdpi.com/2227-7390/14/23/4318))

**Proof.** Number the reference fiber 1 and the discarded fiber 57. Normalize the labels on all fibers, including fiber 57, so that \(P_{i1}=P_{1i}=I\), where \(P_{ij}\) is the matching matrix in block \((i,j)\). For \(i\ne j\),
\[
P_{ij}+\sum_{h\ne i,j}P_{ih}P_{hj}=J_{56}. \tag{1}
\]
In each row the 56 possible endpoints, one reached directly and 55 via another fiber, are distinct by the absence of triangles and quadrangles.

Let \(H\) be the group generated using just the 56 retained fibers. If \(W\subseteq\mathbf1^\perp\subset\mathbb R^{56}\) is \(H\)-invariant, it is invariant under the omitted matchings as well. Indeed, setting \(j=1\) in (1) gives, for each retained \(i\ne1\),
\[
P_{i,57}=J_{56}-I-\sum_{\substack{h\le56\\h\ne1,i}}P_{ih}.
\]
The right side preserves \(W\); so does its inverse, since \(P_{i,57}\) is invertible.

Let \(B\) be the full leaf adjacency matrix. On \(W^{57}\), (1) and the diagonal blocks of \(B^2\) give \(B^2+B=56I\). Also \(B|_{W^{57}}\) has trace zero, since its diagonal blocks vanish. If \(a,b\) are the multiplicities of \(7,-8\) on this space, then
\[
7a=8b,\qquad a+b=57\dim W.
\]
In particular, **\(5\mid\dim W\)**. The constituent trace calculation for full distance-regular covers is standard; the missing-block identity is why it still constrains the group after a branch is discarded. ([arxiv.org](https://arxiv.org/abs/2212.12617))

If \(H\) were intransitive, centering an orbit indicator would give an invariant line. If \(H\) preserved a partition into \(m\) equal blocks, the centered block-constant vectors would give \(\dim W=m-1\). No proper divisor \(m>1\) of 56 is \(1\bmod 5\). Thus \(H\) is primitive.

It remains to justify the numerical bound. The degree-56 primitive-group list has only two actions of order below \(40{,}320\): \(A_8\) on triples, and \(\mathrm{PSL}_3(4)\) on an orbit of 56 hyperovals of \(\mathrm{PG}(2,4)\). These are the classified actions in the GAP primitive-group data, not the outcome of a graph search. ([docs.gap-system.org](https://docs.gap-system.org/pkg/primgrp/doc/chap1_mj.html))

- **\(A_8\) on triples.** The functions \(T\mapsto\sum_{i\in T}c_i\), with \(\sum_{i=1}^8c_i=0\), give a 7-dimensional invariant subspace of \(\mathbf1^\perp\). The map is injective by comparing two triples differing in just one element. This contradicts the divisibility by 5.
- **\(\mathrm{PSL}_3(4)\) on hyperovals.** Let \(N\) be the \(56\times21\) hyperoval–point incidence matrix. Each hyperoval has six points. Double transitivity on points and counting incidences give 16 hyperovals per point and four per pair, so \(N^\top N=12I+4J\). ([asankey.ext.unb.ca](https://asankey.ext.unb.ca/papers/REVISE.pdf))

  Fix a retained \(i\ne1\). Equation (1) writes \(J_{56}\) as 55 permutation matrices belonging to \(H\), plus one missing permutation matrix \(P=P_{i,57}\). Fix a plane point \(p\). The 55 elements act as collineations; let \(c\) count their images of \(p\), with multiplicity, so \(\sum c_j=55\). Applying the matrix identity to the incidence column \(Ne_p\) gives
  \[
  z:=PNe_p=16\mathbf1-Nc,\qquad
  N^\top z=36\mathbf1-12c.
  \]
  Since \(z\) indicates 16 distinct hyperovals, each entry of \(N^\top z\) is between 0 and 16. The displayed identity makes every entry either 0 or 12. Their sum is \(16\cdot6=96\), so these 16 hyperovals are supported on only eight points. That is impossible: they contribute \(16\binom62=240\) point-pair incidences, whereas eight points can support at most \(4\binom82=112\). This eliminates the second action. \(\square\)

The two results leave a specific gap. The affine plane supplies more local branches than previously reported, but they fail a necessary spectral test for completion. Conversely, the matching-group theorem restricts every completion, but does not rule out large primitive groups. Neither argument decides whether an eighth primitive triangle-free strongly regular graph exists.