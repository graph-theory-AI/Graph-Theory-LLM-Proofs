```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "An interlacement criterion gives exact double covers for an unbounded family of cubic graphs, while deciding whether two prescribed perfect matchings extend to such a cover is NP-complete even on Hamiltonian graphs with a fractional completion.",
  "would_publish": false,
  "caveats": "The criterion requires a pair whose symmetric difference is one circuit. I do not prove that every graph has a suitable pair, or claim exhaustive priority for the partial results.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Jan Goedgebeur, Jorik Jooken, Edita Máčajová, Davide Mattiolo, Giuseppe Mazzuoccolo and Nikolay Ulyanov, Disproving the Petersen Coloring Conjecture: Theoretical Analysis and an Infinite Family of Counterexamples, arXiv:2608.10028v4, Section 5.5",
    "Felipe Santibáñez-Leal, Exact Invariants of Five Counterexamples to the Petersen Coloring Conjecture: Covers, Flows, Defect Two and Unbounded Abnormal Edges, DOI 10.5281/zenodo.24239715",
    "Jean Paul Zerafa, A tris of perfect matchings in bridgeless claw-free cubic graphs, arXiv:2609.28118",
    "Huaibin Zhou and Xiumei Wang, Covering Bridgeless Claw-Free Cubic Graphs with Perfect Matchings, arXiv:2610.01137v2",
    "Jingchao Lai, Danyi Li and Weigen Yan, Covering dense r-graphs by perfect matchings, arXiv:2611.24019",
    "Yilun Luo, Rong-Xia Hao, Rong Luo, Cun-Quan Zhang and Wenjuan Zhou, Berge–Fulkerson Conjecture, Perfect Matching Partial Coverings and Odd Dividers, DOI 10.1002/jgt.70097",
    "František Kardoš, Edita Máčajová and Jean Paul Zerafa, Three-Cuts are a Charm: Acyclicity in 3-Connected Cubic Graphs, DOI 10.1007/s00493-024-00126-y"
  ],
  "new_relative_to": "Kardoš–Máčajová–Zerafa obtain pairs whose deletion leaves a forest under connectivity hypotheses. I characterize exact completion when the pair differs on one circuit, give sufficient conditions with no circuit-length bound, and show that completion remains NP-complete even when every component left by deletion is a two-edge path."
}
```

## Phase 1 — Status as of November 30, 2026

**I found no proof or counterexample to the general Berge–Fulkerson conjecture.** I searched for recent arXiv papers under both the six-matching and five-matching formulations, papers citing the odd-circuit and colouring-defect results, and AI-assisted work, including the `openai/math` release index. The OpenAI cycle-double-cover theorem concerns **cycles**, not perfect matchings. A November 18 preprint still states the six-matching assertion as Conjecture 1.2; its new bound concerns ordinary covers of dense simple \(r\)-graphs, not exact covers of arbitrary cubic graphs. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

There are three relevant updates to the supplied review.

- **Exact covers on counterexamples to a stronger conjecture.** Goedgebeur et al., in §5.5 of their September 30 revision, report that the five tested counterexamples to Petersen colouring, of orders \(52,52,68,112,112\), **all have Berge–Fulkerson covers**. Santibáñez-Leal’s November 15 preprint reports explicit witnesses for all five. Thus these graphs separate two conjectures; they do not disprove the one asked here. ([arxiv.org](https://arxiv.org/html/2608.10028v4))
- **Claw-free cubic graphs.** Zerafa proves the existence of three perfect matchings with empty intersection. Zhou and Wang prove that five perfect matchings cover all edges, and that four cover at least \(299/315\) of them. Neither result gives six matchings covering each edge exactly twice. Mazzuoccolo’s equivalence is between the *universal conjectures*, not a procedure for turning a five-cover on one graph into an exact double cover on that graph. ([arxiv.org](https://arxiv.org/abs/2609.28118))
- **Permutation and two-circuit cases.** For the exact conjecture, Luo et al. prove the short alternating-circuit result through length \(16\); the public `bf-c24` project reports a Lean-checked extension through length \(24\), including two prescribed matchings in the non-3-edge-colourable case. This latter result is dated September 5, just **before** the review cutoff; I inspected its statement and proof description but did not replay it. Separately, Ulyanov’s AI-credited October 6 manuscript reports that, for a non-Petersen snark with a two-circuit 2-factor, the complementary matching belongs to an ordinary four-cover. That is again different from an exact double cover. ([onlinelibrary.wiley.com](https://onlinelibrary.wiley.com/doi/10.1002/jgt.70097))

## Phase 2 — Completing two prescribed matchings

The starting point is that one can already choose two perfect matchings \(A,B\) with substantial control over \(G-(A\cup B)\). Kardoš, Máčajová and Zerafa obtain a bipartite remainder in every bridgeless cubic graph, and an acyclic remainder for a suitable pair in every cyclically 3-edge-connected cubic graph. The question below is what it takes to **keep** such a pair in an exact cover. ([arxiv.org](https://arxiv.org/abs/2204.10021))

### 1. An exact criterion when \(A\triangle B\) is one circuit

Let \(G\) be a finite loopless cubic graph and suppose \(Q=A\triangle B\) is a single circuit. Put
\[
U=G-(A\cup B),
\]
where deletion is of edges only. Every vertex of \(Q\) has degree one in \(U\); every other vertex has degree two. Thus the path components of \(U\) pair the vertices of \(Q\). Draw one chord for each such path, joining its endpoints in the cyclic order of \(Q\).

Let \(I\) be the **interlacement graph**: its vertices are the paths, and \(p,q\) are adjacent if their endpoints alternate on \(Q\). Mark \(p\) if its length in \(G\) is even, and let \(\epsilon_p\) be its mark, either zero or one.

**Theorem 1.** The pair \(A,B\) extends to a Berge–Fulkerson cover if and only if:

1. every circuit component of \(U\) has even length; and
2. the vertices of \(I\) can be assigned three labels, not necessarily properly, so that
   \[
   \#\{q\in N_I(p):\operatorname{label}(q)\ne\operatorname{label}(p)\}
   \equiv \epsilon_p\pmod 2
   \qquad\text{for every }p.
   \tag{1}
   \]

**Proof.** Name the four remaining matching colours by the four elements of \(F=\mathbb F_2^2\). An edge of \(Q\) needs one colour, an edge of \(U\) needs two, and an edge of \(A\cap B\) needs none. The requirement is that each vertex see each of the four colours once.

At an internal vertex of a path of \(U\), the colour pairs on its two edges must be complements. This immediately gives condition 1 for circuit components, and also suffices to colour those components. For a path \(p\), let \(S,S'\) be the unordered pairs of colours on the two \(Q\)-edges at its respective endpoints. Alternation of complementary pairs along the path gives exactly
\[
 S'=S\quad\text{if \(p\) has odd length},\qquad
 S'=F\setminus S\quad\text{if \(p\) has even length}.
 \tag{2}
\]

Every two-element subset of \(F\) is a coset of a unique subgroup \(\{0,d\}\), where \(d\ne0\). A pair and its complement have the same \(d\). Thus at both endpoints of \(p\), the difference between the incoming and outgoing \(Q\)-edge colours must be the same nonzero vector \(d_p\). These are the three labels in the theorem.

Conversely, assign a nonzero \(d_p\) to every path. Starting with colour \(0\) on one edge of \(Q\), traverse \(Q\), adding \(d_p\) whenever an endpoint of \(p\) is passed. This gives a consistent colouring of \(Q\): every increment occurs twice. Adjacent edges have different colours.

It remains to check (2). If \(x,x'\) are the colours just before the two endpoints of \(p\), then
\[
 x+x'=d_p+\sum_{q\in N_I(p)}d_q.
\]
Indeed, a noninterlacing chord contributes either twice or not at all between the endpoints. The two endpoint pairs are equal precisely when \(x+x'\in\{0,d_p\}\); otherwise they are complements. Taking the determinant with \(d_p\) distinguishes the two cases. Over \(F\), \(\det(d_p,d_q)=1\) precisely when the two nonzero vectors differ. Consequently (2) is exactly (1).

Once (1) holds, propagate the complementary pairs along each path. Each of the four colours now occurs once at every vertex and so gives a perfect matching. Together with \(A,B\) these cover every edge twice. \(\square\)

### 2. Two positive cases with no length bound

**An explicit family.** Start with a cycle \(Q=C_{2k}\), \(k\ge3\), and join each pair of opposite vertices by a chord. Subdivide the chords arbitrarily, subject only to the total number of new vertices being even. Add **any perfect matching \(D\) on the new vertices**. The resulting cubic graph has a Berge–Fulkerson cover containing both
\[
 D\cup\{\text{alternate edges of }Q\}
 \quad\text{and}\quad
 D\cup\{\text{the other edges of }Q\}.
\]

To prove this, apply Theorem 1. Here \(I=K_k\), since all the chords interlace. The number of marked chords is even: a chord is marked exactly when it received an odd number of subdivision vertices. In a label class of size \(s\), the left side of (1) is \(k-s\bmod 2\).

- If \(k\) is odd, give the marked chords one label and the unmarked chords another. Their class sizes are even and odd, respectively.
- If \(k\) is even, put all unmarked chords in one even-sized class. If there are marked chords, split them into two odd-sized classes.

This proves (1) independently of how \(D\) pairs the subdivision vertices. The family includes a non-3-edge-colourable example: on \(C_8\) numbered cyclically from \(0\), subdivide \(0\,4\) and \(2\,6\) once each and join the two new vertices. This is the Petersen graph.

**A minor condition.** More generally, if \(I\) has no \(K_4\) minor, then condition 2 of Theorem 1 is equivalent simply to **each component of \(I\) having an even number of marks**.

Necessity follows by summing (1) in a component. For sufficiency, choose an edge set \(J\subseteq E(I)\) whose odd-degree vertices are precisely the marked vertices. Such a set exists by pairing the marks in each component and taking the symmetric difference of paths joining the pairs. Choose \(J\) of maximum cardinality with that boundary.

No edge of \(J\) has its ends in the same component of \(I-J\). Otherwise, replacing that edge by a path between its ends in \(I-J\) preserves the boundary and increases \(|J|\): the path has length at least two because \(I\) is simple. Contract the components of \(I-J\). The resulting loopless graph, after parallel edges are simplified, is still \(K_4\)-minor-free, hence is 3-colourable: such graphs are partial 2-trees and are 2-degenerate. Pull the colouring back. The edges with differently labelled ends are **exactly** \(J\), proving (1). ([perso.limos.fr](https://perso.limos.fr/ffoucaud/Publications/Papers/J23_K4minorfree_JCTB_2017.pdf))

### 3. A complexity barrier, even for two-edge paths

The preceding conditions cannot be replaced just by acyclicity, short path lengths, and fractional feasibility.

**Theorem 2.** Deciding whether two given perfect matchings \(A,B\) extend to a Berge–Fulkerson cover is NP-complete, even on instances satisfying **all** of the following:

- \(G\) is simple and a Hamiltonian cycle can be supplied;
- \(A\triangle B\) is a single circuit;
- every component of \(G-(A\cup B)\) is a two-edge path;
- \(2\mathbf1-\chi_A-\chi_B\) is a nonnegative rational combination of perfect-matching vectors.

In particular, every graph in the reduction has an *unrestricted* Berge–Fulkerson cover, whether the answer for the prescribed pair is yes or no. This differs from the known NP-completeness of deciding whether four perfect matchings cover an input graph at least once. ([arxiv.org](https://arxiv.org/abs/1301.6926))

**Proof.** The source problem is 4-edge-colourability of a 4-regular graph, NP-complete by Leven and Galil, Theorem 1. First consider a connected loopless 4-regular source \(H\) with a perfect matching \(D\); the preprocessing that ensures fractional feasibility is given below. ([lirmm.fr](https://www.lirmm.fr/~bessy/GraphesStructM1/DM3/Papers/LevenGalil.pdf))

Take an Euler tour of \(H\) and write its vertex visits around a cycle \(Q\), one edge of \(Q\) per edge of \(H\). Each vertex \(v\) of \(H\) occurs twice. Introduce a vertex \(z_v\) and join it to both occurrences. Finally add the matching
\[
 D'=\{z_vz_w:vw\in D\}.
\]
Let \(A,B\) each contain \(D'\) and take opposite alternating halves of \(Q\). The constructed graph is simple, and its uncovered components are precisely the two-edge paths through the \(z_v\). It is Hamiltonian: for each \(vw\in D\), replace the corresponding edge of \(Q\) by the detour through \(z_v,z_w\). These detours insert every new vertex exactly once.

The key is a bijection:
\[
 \{\text{perfect matchings of \(G\) avoiding \(D'\)}\}
 \longleftrightarrow
 \{\text{perfect matchings of \(H\)}\}.
\]
At \(z_v\), a matching avoiding \(D'\) must use the edge to one occurrence of \(v\). The other occurrence must therefore use a \(Q\)-edge. Projecting the selected \(Q\)-edges to \(H\) selects exactly one incident edge at each \(v\). Conversely, that choice uniquely determines the lift.

Any four completing matchings must avoid \(D'\), already covered twice, and must cover every \(Q\)-edge once. Under the bijection they therefore give a 4-edge-colouring of \(H\). Conversely, lift the four colour classes of any 4-edge-colouring of \(H\). At each occurrence of \(v\), two classes use its two \(Q\)-edges, so the other two use its edge to \(z_v\). This gives exactly the required multiplicities.

**Ensuring the fractional promise.** We may restrict the source to connected even-order \(H\) with every odd cut of size at least four. Here are the details so that no promised version of the hardness theorem is needed.

1. Join separate 4-regular components by deleting an edge in each and reconnecting their ends across a two-edge cut. This preserves 4-edge-colourability in both directions: colour permutations align the deleted edges in the forward direction; in the reverse direction, the two cut edges must have the same colour, by perfect-matching parity on either shore. An odd shore would require all four colours to cross and so is impossible in a colouring.
2. Reject odd order or an odd cut of size less than four by substituting a fixed no-instance satisfying the promise. The test is polynomial: cuts in a 4-regular graph have even size, so it suffices, after checking order and connectivity, to try all deletions of two edges and test component orders. A fixed no-instance is the Petersen graph with one perfect matching doubled. Every odd cut originally has size at least three and meets the doubled matching. A 4-edge-colouring would project to four perfect matchings covering the Petersen graph, whose perfect matching index is five. Parallel edges in this auxiliary \(H\) cause no parallel edges in \(G\). ([arxiv.org](https://arxiv.org/abs/1301.6926))
3. On this restricted source, Edmonds’ perfect matching polytope theorem gives a rational distribution on perfect matchings of \(H\) with marginal \(1/4\) on each edge. In particular a perfect matching \(D\) exists and can be found in polynomial time. Lift the distribution by the bijection. Each \(Q\)-edge has marginal \(1/4\), each edge to a \(z_v\) has marginal \(1/2\), and each edge of \(D'\) has marginal zero. Multiplication by four is exactly \(2\mathbf1-\chi_A-\chi_B\). ([nvlpubs.nist.gov](https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn1-2p125_A1b.pdf))

This is a polynomial reduction, and four completing matchings are a polynomially checkable certificate. Finally, alternating two colours on the supplied Hamiltonian cycle and using a third on its complement gives an unrestricted cover by doubling those three colour classes. \(\square\)

**What remains open.** The positive result is the construction of six actual matchings for the chord families above; it is not a rounding of the earlier seven- or eight-term certificates. The hardness result isolates the limitation of the prescribed-pair approach: even when an unrestricted cover is in hand, the uncovered edges are as simple as possible apart from single edges, and all fractional constraints hold, the chosen pair can still be wrong. Neither result supplies a way to choose an extendible pair in every bridgeless cubic graph.