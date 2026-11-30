```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "A planar orientation is 2-dicolorable if two vertices meet all its directed triangles, or if one vertex meets all but at most two of them.",
  "would_publish": true,
  "caveats": "The unrestricted conjecture remains open. The directed-triangle results do not depend on the 2026 proof of Barnette's conjecture; a separate one-edge corollary does.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Zhentao Li and Bojan Mohar, Planar digraphs of digirth four are 2-colourable, arXiv:1606.06114, Theorem 1.2 and Lemmas 2.2–2.3",
    "Kolja Knauer and Petru Valicov, Cuts in matchings of 3-connected cubic graphs, arXiv:1712.06143, Proposition 4",
    "Raphael Steiner, A Note on Graphs of Dichromatic Number 2, DOI 10.23638/DMTCS-22-4-11",
    "Simon Dreyer, Feedback vertex sets in oriented graphs, arXiv:2607.13895, Corollary 9",
    "OpenAI, Paired states and Hamiltonian cycles in cubic bipartite planar graphs, September 24, 2026 manuscript; exposition by Zhentao Li, A note on the proof of Barnette's conjecture, arXiv:2610.30490, Theorem 2",
    "Jochen Harant, A Note on Barnette's Conjecture, DOI 10.7151/dmgt.1643",
    "Laura Merker, Samuel Schneider and Torsten Ueckerdt, Characterizing Fixed-Treewidth Planar Graphs, arXiv:2611.14327, Theorem 1.4"
  ],
  "new_relative_to": "The directed-triangle criteria extend Li–Mohar's one-common-vertex theorem, not just their digirth-four corollary. The one-edge corollary extends the two-induced-forests consequence of Barnette's theorem from properly 3-colorable planar graphs to graphs that become properly 3-colorable after deleting one edge."
}
```

## Phase 1 — Status as of November 30, 2026

I found **no proof or counterexample for unrestricted planar orientations**. I searched for the Neumann-Lara planar conjecture, planar dichromatic number, digirth, and directed-triangle transversals; checked subsequent papers citing the coloring results; and searched for model-credited results, including the OpenAI math release. There are two post-review advances that give actual classes of 2-dicolorable orientations:

- **Properly 3-colorable underlying graphs.** The September 24 OpenAI manuscript proves Barnette’s Hamiltonicity theorem; Zhentao Li’s October 21 preprint gives a further exposition. By the Król–Stein equivalence recorded by Harant, this implies that every properly 3-colorable simple planar graph partitions into two **induced forests**. The same partition therefore works for every orientation. The proper 3-colorability hypothesis is important. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/preprints/Paired-states-and-Hamiltonian-cycles-in-cubic-bipartite-planar-graphs-September-24-2026/build/paper.tex))
- **Underlying treewidth at most four.** Merker, Schneider and Ueckerdt, posted November 10, prove the two-induced-forests conclusion for all planar graphs of treewidth at most four, again independently of the orientation. ([arxiv.org](https://arxiv.org/abs/2611.14327))

There was also progress on a weaker problem: Dreyer’s July 15 preprint bounds the minimum feedback vertex set of a planar orientation with \(n\) vertices and \(m\) arcs by \((2n+m)/9\). Its complement is acyclic, but the feedback vertex set itself need not be. The paper explicitly distinguishes this from the open partition conjecture. ([arxiv.org](https://arxiv.org/abs/2607.13895))

For the attack below, the relevant earlier benchmark is stronger than the supplied review suggests: **Li–Mohar’s Theorem 1.2 already permits arbitrarily many directed triangles, provided they all contain one vertex.** Knauer–Valicov also verified the conjecture through 26 vertices; Steiner’s \(K_5\)-minor-free result is an equivalence, not an unrestricted proof. ([arxiv.org](https://arxiv.org/pdf/1606.06114))

## Phase 2 — Directed-triangle extensions

Write \(\mathcal T(D)\) for the set of **directed** triangles of \(D\). A *2-dicoloring* is a vertex coloring with two colors and no monochromatic directed cycle.

**Theorem.** Let \(D\) be an orientation of a finite simple planar graph. Either of the following suffices for a 2-dicoloring:

1. There is a set \(S\) of at most two vertices such that \(\mathcal T(D-S)=\varnothing\).
2. There is a vertex \(x\) such that \(\lvert\mathcal T(D-x)\rvert\le 2\).

The two vertices in the first condition need not be adjacent or cofacial. The second condition covers, in particular, **three vertex-disjoint directed triangles if they are the only directed triangles**. Neither condition bounds the number of undirected triangles. I did not find either extension stated in the literature searched.

### A dual-cycle lemma

Let \(T\) be a simple sphere triangulation on at least four vertices, with oriented edges, and let \(H=T^*\) be its **undirected** plane dual. Recall that \(H\) is cubic and 3-connected. Draw primal and dual simultaneously, each dual edge crossing just its corresponding primal edge. ([pageperso.lis-lab.fr](https://pageperso.lis-lab.fr/kolja.knauer/NL_extensionsubmit.pdf))

**Lemma.** Suppose \(H\) has a simple cycle \(C\) such that:

- every component of \(H-V(C)\) has at most three neighbors on \(C\);
- \(C\) crosses an edge of every directed triangle of \(T\), including every separating directed triangle.

Then \(T\) is 2-dicolorable.

**Proof.** Consider a component \(B\) of \(H-V(C)\). Every vertex of \(C\) has at most one incident edge leaving \(C\), by cubicity. Thus at most three edges leave \(B\), and exactly three do, by 3-edge-connectivity. Moreover \(H-B\) is connected: it contains \(C\), and every other off-cycle component attaches to \(C\). Hence \(\delta(B)\) is a three-edge bond. Its primal edges form a triangle \(K_B\), bounding a closed triangular disk whose faces are precisely those indexed by the vertices of \(B\). The curve \(C\) is disjoint from this closed disk: it uses none of the three dual cut edges and lies on the other side of \(K_B\).

Erase the interiors of all these disks, leaving each \(K_B\) as a face of a smaller triangulation \(T_0\). The disks have disjoint interiors, and no two resulting disk faces share an edge, since that would give an edge between distinct components of \(H-V(C)\).

Color the vertices of \(T_0\) according to their side of \(C\). If a simple primal cycle \(Q\) is monochromatic, it is disjoint from \(C\): any primal edge crossed by \(C\) is crossed exactly once and has oppositely colored ends. Look at the side of \(Q\) not containing \(C\). All faces there must be disk faces, since every other face has its dual vertex on \(C\). The faces on that side are connected by edge adjacency, so there is **exactly one**: no two disk faces share an edge. Consequently \(Q=K_B\) for some \(B\). It cannot be directed, by the crossing hypothesis. This proves that the coloring of \(T_0\) is a 2-dicoloring.

It remains to fill the disks; merely coloring everything by its side of \(C\) would not justify this step. Each closed disk is disjoint from \(C\), so its triangulation contains **no directed triangle**. Li–Mohar’s Lemma 2.3 therefore extends the coloring of its boundary to a 2-dicoloring of the disk, even when the three boundary colors are identical. The extensions glue: two dicolorings agreeing on a common oriented clique give a dicoloring of the union, by Li–Mohar’s Lemma 2.2. Here each gluing clique is exactly \(K_B\). ([arxiv.org](https://arxiv.org/pdf/1606.06114)) \(\square\)

### Finding the cycle

For a primal vertex \(s\), let \(F_s\) be the facial cycle in \(H\) surrounding \(s\). A useful observation is that if \(C\) is a Tutte cycle **with respect to** \(F_s\), it visits every vertex of \(F_s\). Indeed, every off-cycle component has exactly three attachments by the cubicity argument above, whereas a bridge containing an edge of \(F_s\) is allowed at most two. An omitted vertex of \(F_s\) would put such an edge in its component’s bridge. This uses the usual facial Tutte-cycle definition. ([thomas.math.gatech.edu](https://thomas.math.gatech.edu/PAP/ham.pdf))

It follows that **\(C\) crosses every primal cycle through \(s\)**: on each side of that primal cycle there is a triangular face incident with \(s\), and \(C\) visits both face centers. In particular the observation is not limited to facial triangles.

For **condition 1**, name the two marked vertices \(x,y\), padding the set if necessary. Apply Thomas–Yu, *4-connected projective-planar graphs are Hamiltonian*, statement (3.2), to \(H\) with \(F_x\) as outer face and \(F_y\) as the second face. It supplies a Tutte cycle with respect to \(F_x\cup F_y\). By the observation, it crosses every triangle through either mark. The lemma applies. ([thomas.math.gatech.edu](https://thomas.math.gatech.edu/PAP/ham.pdf))

For **condition 2**, take \(F_x\) as outer face. For each exceptional directed triangle \(Q\) avoiding \(x\), choose a dual vertex \(r_Q\) on the side of \(Q\) away from \(x\). Jackson–Yu, *Hamilton Cycles in Plane Triangulations*, Lemma 6, gives an \(F_x\)-Tutte cycle through two prescribed vertices and a prescribed edge of \(F_x\): its circuit-graph hypothesis holds because \(H\) is 3-connected. Prescribe the at most two chosen vertices, padding if necessary. The cycle crosses every triangle through \(x\). It also crosses each exceptional \(Q\), because it visits \(r_Q\) on one side and the face centers incident with \(x\) on the other. Again the lemma applies. ([yu.math.gatech.edu](https://yu.math.gatech.edu/Papers/triang7.pdf))

Finally, the restriction to triangulations costs nothing. Work block by block; the colors of a new block can be interchanged at its attachment vertex, and every directed cycle lies in one block. In a 2-connected plane block, cone each nontriangular face to a new **sink**. This gives a simple triangulation and creates no directed cycle. The triangle hypotheses persist within each block; in condition 2, a block missing \(x\) has at most two directed triangles in total. Blocks on at most three vertices are immediate. Restricting the resulting colorings proves the theorem. \(\square\)

### A packing consequence

**Corollary.** Every counterexample contains two vertex-disjoint directed triangles.

Here is the point that does not follow just by negating Li–Mohar’s common-vertex condition: **any pairwise vertex-intersecting family of triangles in a planar graph has a transversal of size at most two.** To prove it, suppose not and pick a family member \(abc\). There must be members \(A,B,C\) meeting \(abc\) in just \(a,b,c\), respectively; otherwise two vertices of \(abc\) suffice. Their three outside pairs \(A-a,B-b,C-c\) intersect pairwise.

If the outside pairs have no common element, they are \(pq,qr,rp\) for distinct \(p,q,r\). The four selected triangles form an octahedron. Each core vertex belongs to two of the four triangles, and the only pairs of core vertices together meeting all four are the opposite pairs of the octahedron. No opposite pair is adjacent in the planar graph: the octahedron already has the maximum twelve edges on its six vertices. Thus no triangle using an outside vertex can meet all four selected triangles. All family members lie in the octahedron, where any opposite pair meets every triangle, a contradiction.

Otherwise write \(A=azp,\ B=bzq,\ C=czr\) with common outside vertex \(z\). There is a family member \(U\) avoiding \(a,z\). It contains \(p\) to meet \(A\). It cannot contain both \(b,c\), since then \(a,b,c,z,p\) span \(K_5\). By symmetry suppose it contains \(b\) but not \(c\). It must contain \(r\) to meet \(C\). If \(p=r\) we again obtain \(K_5\); otherwise \(A,U,C\) have outside pairs \(zp,pr,rz\), the octahedral case just settled. This proves the transversal claim. Applying condition 1 to the family of directed triangles gives the corollary. \(\square\)

### A separate consequence of the 2026 Barnette result

**Proposition.** If \(G\) is simple and planar and \(G-e\) is properly 3-colorable for some edge \(e\), then \(G\) partitions into two induced forests. In particular, this holds for every 4-critical planar graph and gives a single partition valid for all its orientations.

**Proof.** Write \(e=uv\) and \(P=G-e\). Glue two copies of \(P\) together at \(u\) and \(v\), and nowhere else. The result is simple and planar: deleting the drawn edge \(uv\) allows each copy to be drawn in a disk meeting its boundary only at \(u,v\). It is properly 3-colorable by using the same coloring on both copies. By the two-forest form of Barnette’s theorem, it has a partition into two induced forests. ([arxiv.org](https://arxiv.org/abs/2610.30490))

If restoring \(uv\) spoiled the partition in **both** copies, each copy would already contain a monochromatic \(u\)-\(v\) path. The two paths have the same color and disjoint interiors, so their union would be a monochromatic cycle in the glued graph. Thus the partition on at least one copy survives restoration of \(e\). \(\square\)

The remaining gap is specific: an unrestricted orientation need not have a two-vertex triangle transversal or a vertex missing only two directed triangles, and the Tutte-cycle theorems used here do not guarantee a cycle crossing all directed triangles in that situation. In particular, if a counterexample has exactly four directed triangles, the theorem forces those four to be pairwise vertex-disjoint; the argument does not exclude that case.