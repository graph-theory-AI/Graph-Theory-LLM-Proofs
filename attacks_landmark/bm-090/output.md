```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Every projective-planar hypohamiltonian graph has at least two cubic vertices, and in the remaining crossing-number-two case the three vertices of the unique 3-cut must each have degree exactly four.",
  "would_publish": true,
  "caveats": "The unrestricted existence question remains open. In particular, the argument does not rule out a crossing-number-two example with the specified degree-four cut.",
  "status_check": "open",
  "status_sources": [
    "C. Thomassen, Hypohamiltonian graphs and digraphs, DOI 10.1007/BFb0070410",
    "C. T. Zamfirescu, Cubic vertices in planar hypohamiltonian graphs, DOI 10.1002/jgt.22388",
    "K. Ozeki and C. T. Zamfirescu, Every 4-Connected Graph with Crossing Number 2 is Hamiltonian, DOI 10.1137/17M1138443",
    "C. T. Zamfirescu, On the hamiltonicity of a planar graph and its vertex-deleted subgraphs, DOI 10.1002/jgt.22864",
    "J. Goedgebeur, T. Gringore, and C. T. Zamfirescu, On non-hamiltonian polyhedra without cubic vertices and their vertex-deleted subgraphs, DOI 10.7151/dmgt.2514",
    "S. Durias, S. Guerrero, B. Jaiyen, D. Kaplan, A. Lapine, C. Peralta, and A. Shrivastav, Local modifications in planar hypohamiltonian graphs, arXiv:2610.21210",
    "J. Jooken, An infinite family of bipartite hypotraceable graphs, arXiv:2611.23018"
  ],
  "new_relative_to": "Ozeki–Zamfirescu, Corollary 12, gives two cubic vertices at crossing number one; I extend this to all projective-planar graphs. Their Theorem 13 and its following paragraph give a unique 3-cut at crossing number two under the minimum-degree hypothesis; I sharpen this to an exact 2+2 neighbor split at every vertex of the cut."
}
```

## Phase 1 — Status as of November 30, 2026

I found **no resolution of the unrestricted problem**. Goedgebeur, Gringore, and Zamfirescu explicitly identify it as open on p. 1637. I searched for “hypohamiltonian” with “minimum degree four,” “without cubic vertices,” “4-connected,” “projective plane,” and “crossing number 2,” including date-restricted arXiv searches after September 10, 2026 and searches for papers citing Thomassen and Zamfirescu. I also checked the `openai/math` manuscript index for “hypohamilton” and “Thomassen”; neither occurred. ([backoffice.biblio.ugent.be](https://backoffice.biblio.ugent.be/download/01J7X27J133GE0EFNFYQX3AJNJ/01J7X294FNJ9YDTFXBN2CDBB61))

Two post-review results are worth distinguishing from the question. Durias et al., Theorem 1.2, obtain **planar** hypohamiltonian graphs of every order \(n\ge36\); their AI disclosure describes assistance with literature searches and code. Those graphs necessarily have cubic vertices. Jooken’s November 17 preprint resolves Grötschel’s **bipartite hypotraceability** question, about spanning paths rather than cycles. Neither gives an example here. ([arxiv.org](https://arxiv.org/html/2610.21210v1))

The supplied review omits a stronger starting point. Ozeki and Zamfirescu, §4.3, prove that a hypohamiltonian graph of crossing number one has **at least two** cubic vertices. At crossing number two, their Theorem 13 and the paragraph following it say that a hypothetical example of minimum degree at least four has a **unique 3-cut**, with a crossing-number-one fragment on each side. Zamfirescu also gives a local obstruction involving a planar 3-fragment in a graph that need not itself be planar. ([backoffice.biblio.ugent.be](https://backoffice.biblio.ugent.be/download/8585100/8585101))

## Phase 2 — The projective plane and the remaining two-crossing case

I obtain the following two conclusions, neither of which I found stated in the literature searched:

1. **Every hypohamiltonian graph embeddable in the projective plane has at least two cubic vertices.**
2. **If \(G\) is hypohamiltonian, \(\delta(G)\ge4\), and \(\operatorname{cr}(G)=2\), then every vertex of its unique 3-cut has exactly two neighbors in each component off the cut.** In particular, crossing number two is impossible for \(\delta(G)\ge5\).

The distinction between a fragment being *abstractly planar* and being drawable in a disk *with its three attachments on the boundary* matters in the proof.

### Paths in a 3-fragment

Let \(G\) be hypohamiltonian. It is 3-connected: deleting any two vertices leaves a spanning path. If \(S=\{a,b,c\}\) is a 3-cut, then \(G-S\) has exactly two components, with vertex sets \(A,B\). Indeed, removing \(a,b\) from a Hamiltonian cycle of \(G-c\) leaves at most two paths. Write \(F_A=G[A\cup S]\), and similarly for \(B\).

For distinct \(p,q,r\in S\), the two portions of a Hamiltonian cycle of \(G-r\) give spanning \(p\)-\(q\) paths in \(F_A-r\) and \(F_B-r\). Two consequences are useful:

- \(S\) is independent. For instance, an edge \(ab\) would join the spanning \(a\)-\(c\) path in \(F_A-b\) and the spanning \(c\)-\(b\) path in \(F_B-a\) into a Hamiltonian cycle.
- Neither fragment has a spanning path with both ends in \(S\): a spanning \(p\)-\(q\) path in \(F_A\) could be closed using the spanning \(p\)-\(q\) path in \(F_B-r\).

If \(|A|>1\), then for **every** \(x\in A\), the graph \(F_A-x\) does have a spanning path with both ends in \(S\). To see this, color the edges of a Hamiltonian cycle of \(G-x\) according to their side of the cut. Both colors occur, and changes of color occur only at \(S\). Their number is positive and even, hence exactly two. The third vertex of \(S\) must lie internally on the \(A\)-portion: otherwise the \(B\)-portion would be a forbidden spanning path in \(F_B\). In particular \(F_A-x\) is connected for every \(x\in V(F_A)\), so \(F_A\) is 2-connected. These are the path properties underlying Thomassen’s fragment-gluing method. ([backoffice.biblio.ugent.be](https://backoffice.biblio.ugent.be/download/8749768/8756642))

We need two planar consequences.

**(i) If \(F_A\) is abstractly planar, then \(A\) contains a vertex cubic in \(G\).** Here is a direct descent proof of the hypohamiltonian fragment obstruction, without any cofaciality assumption. Choose a planar fragment violating the assertion with \(|A|\) least. A singleton \(A\) is cubic, so \(F_A\) is 2-connected. By Sanders’ planar Tutte-path theorem, \(F_A\) has an \(a\)-\(b\) path \(P\) through a prescribed edge incident with \(c\), such that every component off \(P\) has at most three neighbors on \(P\). To apply the facial-edge formulation, take a face incident with the prescribed edge as outer face. ([onlinelibrary.wiley.com](https://onlinelibrary.wiley.com/doi/abs/10.1002/(SICI)1097-0118(199704)24:4%3C341::AID-JGT6%3E3.0.CO;2-O))

The path contains all of \(S\), but cannot span \(F_A\). Let \(D\) be a component off \(P\). All its neighbors in \(G\) are in \(F_A\), so \(N_G(D)\) has size exactly three by 3-connectivity. Now \(G[D\cup N_G(D)]\) is another planar fragment. Its interior \(D\) is strictly smaller than \(A\), since \(P\) visits \(A\), and still contains no cubic vertex of \(G\). This is the contradiction. Compare Zamfirescu’s Corollary 1 for the prior planar-fragment criterion. ([backoffice.biblio.ugent.be](https://backoffice.biblio.ugent.be/download/01GQ0AM8QAQFDDQ14D9HKADFT3/01GQ0APDKJ02AMMESTWSA8Y90V))

**(ii) If \(|A|>1\) and \(F_A\) is drawable in a disk with \(S\) on the boundary, then \(A\) contains at least two vertices cubic in \(G\).** Glue two copies of this disk fragment along the three corresponding terminals. The resulting graph is planar and hypohamiltonian. Indeed, a Hamiltonian cycle would switch copies exactly twice and would give a spanning terminal-to-terminal path in one copy. After deletion of a terminal, use the two spanning paths between the remaining terminals. After deletion of an interior vertex, use the spanning path in the affected copy and the path omitting the third terminal in the intact copy.

Each glued terminal has degree \(2d_{F_A}(s)\ge4\), since \(F_A\) is 2-connected and \(S\) is independent. Thus the cubic vertices of the double are precisely the two copies of the cubic vertices in \(A\). Zamfirescu’s four-cubic-vertices theorem for planar hypohamiltonian graphs gives (ii). ([onlinelibrary.wiley.com](https://onlinelibrary.wiley.com/doi/abs/10.1002/jgt.22388))

### Proof of the projective-plane result

Suppose \(G\) embeds in the projective plane and has at most one cubic vertex. It cannot be 4-connected, by Thomas and Yu’s Theorem (1.2), so it has a 3-cut. ([thomas.math.gatech.edu](https://thomas.math.gatech.edu/PAP/ham.pdf))

First suppose there is a 3-cut with \(|A|,|B|>1\). Choose the notation so that \(A\) contains no cubic vertex. By (i), \(F_A\) is nonplanar. It is also 2-connected.

Here the surface gives the decisive restriction: **every face of this embedded \(F_A\) has closure a disk bounded by a simple cycle**. Indeed, an essential simple closed curve meeting \(F_A\) in at most one vertex would, upon cutting the projective plane along it, give a disk drawing. If a vertex was split, its two boundary copies could be joined outside the disk and that edge contracted, giving a planar drawing of \(F_A\). Thus the embedding has face-width at least two; for a 2-connected nonplanar graph in the projective plane this gives the asserted closed-disk faces. This is the closed-2-cell criterion of Mohar, Proposition 3.8. ([users.fmf.uni-lj.si](https://users.fmf.uni-lj.si/mohar/Reprints/1997/BM97_MS47_Mohar_FaceWidth.pdf))

The connected component \(B\) lies in one such face. Its edges to \(S\) lie in that same face up to their endpoints, and all three terminals have neighbors in \(B\) by 3-connectivity. Consequently \(F_B\) is drawn in a disk with \(S\) on the boundary. By (ii), \(B\) alone contains at least two cubic vertices, a contradiction.

It remains to handle the case where every 3-cut isolates a single vertex. Since there is at most one cubic vertex, there is then exactly one 3-cut, \(S=N(v)\), where \(v\) is that cubic vertex. Thomas and Yu’s projective-plane Tutte-cycle theorem (4.1) gives a Tutte cycle \(C\) through a chosen edge at \(v\). Since \(S\) is independent, \(C\) meets both \(\{v\}\) and the other component of \(G-S\), and has length at least four. If a component \(D\) were omitted by \(C\), its at most three attachments would be a cut, hence would equal \(S\). But \(D\) would then be a component of \(G-S\) disjoint from \(C\), and neither component is. Thus \(C\) is Hamiltonian, the final contradiction. ([thomas.math.gatech.edu](https://thomas.math.gatech.edu/PAP/ham.pdf))

### Proof of the \(2+2\) degree split

Now suppose \(\delta(G)\ge4\) and \(\operatorname{cr}(G)=2\). Let \(S\) be the unique 3-cut from the Ozeki–Zamfirescu reduction. In particular, for either side \(A\),
\[
\varnothing\ne X\subsetneq A \quad\Longrightarrow\quad |N_G(X)|\ge4,
\tag{1}
\]
where \(N_G(X)\) is the external neighborhood. Otherwise \(N_G(X)\) separates \(X\) from \(B\) and must equal \(S\), which is impossible because \(A\) is connected. ([backoffice.biblio.ugent.be](https://backoffice.biblio.ugent.be/download/8585100/8585101))

Let \(H\) be \(F_A\) with a new vertex \(z\) adjacent precisely to \(S\). This graph is 3-connected: if \(z\) is deleted, use 2-connectivity of \(F_A\); if \(z\) remains, every component after deleting at most two vertices from \(F_A\) meets a surviving terminal, by 3-connectivity of \(G\). Also, \(H\) is non-Hamiltonian, since a Hamiltonian cycle through \(z\) would give a spanning terminal-to-terminal path in \(F_A\).

Both \(F_A\) and \(F_B\) are nonplanar by (i), and their edge sets are disjoint. A two-crossing drawing therefore uses exactly one crossing inside each fragment and none between fragments. In the planarization of the drawing of \(F_A\), the connected opposite side meets all three terminals from a single face. We can insert the star at \(z\) in that face. Thus \(H\) has a one-crossing drawing and embeds in the projective plane.

Fix \(s\in S\), and write \(S-\{s\}=\{p,q\}\). In the projective embedding of \(H\), take the face at the corner between \(zp\) and \(zq\); such a corner exists because \(z\) is cubic. Thomas and Yu’s theorem (4.1) gives a facial Tutte cycle \(C\) through \(zp\): every component off \(C\) has at most three attachments, and a bridge containing an edge of the specified face has at most two. In a 3-connected graph the latter condition forces every vertex of that face onto \(C\). In particular \(z,p,q\in V(C)\). ([thomas.math.gatech.edu](https://thomas.math.gatech.edu/PAP/ham.pdf))

Since \(H\) is not Hamiltonian, there is a component \(D\) off \(C\). The cycle visits \(A\), because \(H[S\cup\{z\}]\) is a star. If \(D\) misses \(s\), then \(D\subsetneq A\) and \(|N_G(D)|\le3\), contrary to (1). If \(s\in D\) and \(X=D-\{s\}\ne\varnothing\), then \(X\subsetneq A\) and
\[
N_G(X)\subseteq \{s\}\cup\bigl(N_H(D)-\{z\}\bigr).
\]
The right-hand side has size at most three, because \(z\) is an attachment of \(D\). This again contradicts (1).

Hence \(D=\{s\}\). Its degree in \(H\) is exactly three, by the Tutte bound and 3-connectivity. One neighbor is \(z\), so **exactly two neighbors of \(s\) lie in \(A\)**. Applying the same argument to \(B\), for each choice of \(s\), proves the claimed split.

### A minor obstruction without any surface hypothesis

The fragment argument also gives a search restriction: **any hypohamiltonian graph of minimum degree at least four must contain a \(K_{3,4}\) minor.** For 4-connected graphs this is already Lo’s theorem. The additional case is connectivity exactly three, where the minor can be located across **any specified 3-cut** \(S\). ([arxiv.org](https://arxiv.org/abs/2506.20087))

Indeed, cap each fragment by its own cubic vertex \(z\) as above. Each capped graph is 3-connected and nonplanar by (i). The rooted subdivision lemma stated as Lemma 5.3 in Lo’s *A characterization of graphs with no \(K_{3,4}\) minor* gives a subdivision of \(K_{3,3}\) having \(z\) as a branch vertex. Its three branches at \(z\) start through the three distinct terminals. Delete \(z\) and contract the remainder of each of these three branches toward its terminal. This gives a \(K_{2,3}\) minor in the fragment with the three terminals in distinct branch sets on the size-three side. Combining the two models along corresponding terminals yields the \(K_{3,4}\) minor in \(G\). ([arxiv.org](https://arxiv.org/abs/2603.27973))

Thus the projective plane is excluded altogether, while two crossings force three specifically located vertices of degree four. Neither obstruction settles whether a graph satisfying all the remaining conditions exists.