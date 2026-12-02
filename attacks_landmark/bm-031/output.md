```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I prove that an outerplanarly drawn cycle is the only cycle in its radius-one neighborhood in a thrackle, and that radius two works if it is drawn as a standard odd musquash.",
  "would_publish": true,
  "caveats": "The neighborhoods are measured in graph distance, and the hypothesis concerns the drawing of the cycle. This does not improve the general edge bound or settle the even-cycle case.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Dániel Gábor Simon, Conway's thrackle conjecture: a new upper bound of 4n/3, arXiv:2610.31589v2",
    "Tejasvi Singh Tomar, A thrackle on n vertices has fewer than 4n/3 edges, DOI:10.5281/zenodo.23549048",
    "Truman Scoppetto, Another Brick in the Wall: A Computationally Assisted Proof of an Improved Upper Bound for Thrackles, arXiv:2610.17508",
    "Eric Hanchen Jiang et al., Continual Graph Memory and Community Infrastructure for AI-Assisted Mathematical Discovery, arXiv:2610.02945v2",
    "Jürgen Pammer, Rotation Systems and Good Drawings, DOI:10.3217/7hsbt-14135"
  ],
  "new_relative_to": "Cairns and Nikolayevsky, Outerplanar Thrackles, DOI:10.1007/s00373-010-1010-1, exclude a one-edge chord and ask about a two-edge path in Section 6, Problem 2. I exclude two- and three-edge paths for every outerplanarly drawn cycle. For a standard odd musquash I extend this to five-edge paths, using Misereh and Nikolayevsky, arXiv:1601.05562, and Pammer's small-case theorem."
}
```

## Phase 1 — Status as of November 30, 2026

**I found advances, but no proof or counterexample to the planar conjecture.** The strongest general bound for which I located a mathematical proof is
\[
m\le \left\lfloor\frac{4(n-1)}3\right\rfloor \qquad(n\ge4).
\]
It is Theorem 1 of Simon’s preprint, submitted October 22 and revised November 4, 2026, and Theorem 1.1 of Tomar’s independent preprint. Simon uses Pammer’s verification through 12 vertices. Tomar uses separate searches excluding, in particular, a 6-cycle and an 8-cycle sharing one edge, and a 6-cycle and a 10-cycle sharing a three-edge path. ([arxiv.org](https://arxiv.org/abs/2610.31589v2))

Two corrections to the supplied review matter. The \(1.3984n\) bound is Fulek–Pach’s; \(1.393(n-1)\) is Xu’s. An intermediate bound of \(18(n-1)/13\) for \(n\ge4\) appears in work of Matúš Tóth and, independently, in Scoppetto’s October preprint, Theorem 1.1. Both Scoppetto and Simon describe how they used ChatGPT. ([arxiv.org](https://arxiv.org/abs/1708.08037))

There is also a **stronger AI-proposed coefficient, \(29/22\)**. Jiang et al., Table 1 and Supplementary Note 9, report \(22m\le29(n-1)\) except for a triangle or a triangle with one pendant edge. They distinguish model-based acceptance from formal verification, list this result in the former category, and report no thrackle manuscript at the date of the project snapshot. I did not find a proof establishing that coefficient, and do not use it. I also checked the `openai/math` manuscript map for “thrackle”; it had no match. ([arxiv.org](https://arxiv.org/html/2610.02945v2))

Simon’s Proposition 7 gives a reason to try a different approach: subdivided square grids approach the coefficient \(4/3\) while satisfying the local graph conditions used in his proof. They are not claimed to be thrackles. The attack below instead uses information about where an edge can end **in the original drawing**. ([arxiv.org](https://arxiv.org/pdf/2610.31589))

## Phase 2 — A local unicyclicity theorem

Let \(C\) be a cycle in a thrackle drawing of \(G\). Call the drawing of \(C\) **outerplanar** if its vertices lie on the boundary of a disk \(D\) and its open edges lie in the interior of \(D\). **No restriction is placed on the other edges of \(G\)**: they can enter and leave \(D\). A *standard odd musquash* is, up to a homeomorphism of the sphere, the star polygon on \(2k+1\) equally spaced points obtained by taking steps of size \(k\). These are the drawing conventions of Cairns–Nikolayevsky and Misereh–Nikolayevsky. ([link.springer.com](https://link.springer.com/article/10.1007/s00373-010-1010-1))

Write \(B_d(C)\) for the subgraph **induced** by all vertices at graph distance at most \(d\) from \(C\).

**Theorem.**
1. If \(C\) is drawn outerplanarly, then \(C\) is the only cycle of \(B_1(C)\).
2. If \(C\) is drawn as a standard odd musquash, then \(C\) is the only cycle of \(B_2(C)\).

In particular, Conway’s bound holds, with \(m=n\), for a connected thrackle with a dominating outerplanarly drawn cycle, or with a standard odd musquash within distance two of every vertex. The first assertion answers the two-edge-path question in §6, Problem 2 of *Outerplanar Thrackles*: two distinct vertices of the cycle cannot be joined through a new vertex, even if the added edges leave the disk. The paper’s Theorem 3 establishes the one-edge case. ([researchgate.net](https://www.researchgate.net/publication/220398059_Outerplanar_Thrackles))

### 1. A height function for an outerplanarly drawn cycle

Write \(N=|C|\). For an edge \(uv\) of \(C\), the path left after deleting \(u,v\) alternates between the two sides of \(uv\) in \(D\): each of its edges crosses \(uv\). If \(N\) were even, every edge would therefore join opposite vertices in the circular order, leaving each vertex only one possible neighbor. Thus \(N=2k+1\). The same alternation shows that every edge spans \(k\) boundary gaps on its shorter side. Orient \(C\) to take steps \(+k\) in counterclockwise boundary order. This identifies the endpoint order, **not** the order of crossings along the edges; we do not straighten the drawing. ([researchgate.net](https://www.researchgate.net/publication/220398059_Outerplanar_Thrackles))

Index the edges \(e_i\) in **cycle order**, modulo \(N\). The *cap* of \(e_i\) is the side of \(D\setminus e_i\) adjoining its shorter boundary interval. For \(p\in D\setminus C\), let
\[
Z(p)=\{i:p\text{ is on the cap side of }e_i\},\qquad
h(p)=k-|Z(p)|.
\]
Consecutive caps have disjoint interiors: their boundary intervals have disjoint interiors and their defining edges meet only at their common endpoint. Hence \(Z(p)\) is an independent set in the cyclic order of the edge indices, so \(|Z(p)|\le k\). At every nonvertex point of \(\partial D\), exactly \(k\) caps are present. Set \(h=0\) outside \(D\). This height is also the winding number of the oriented cycle: it is zero outside, and crossing an oriented edge from right to left increases it by one.

**Unit-step lemma.** If a simple arc from \(x\) to \(y\) misses the vertices of \(C\) and crosses every edge of \(C\) exactly once, then
\[
|h(x)-h(y)|=1.
\]
Misereh–Nikolayevsky prove this for the standard musquash in Lemma 2.1. The following argument works for arbitrary outerplanar crossing orders. ([ajc.maths.uq.edu.au](https://ajc.maths.uq.edu.au/pdf/70/ajc_v70_p168.pdf))

**Proof.** Take the arc in general position with \(\partial D\). An endpoint outside \(D\) can be trimmed to its first boundary hit without losing a crossing or changing its height. The arc cannot stay in \(D\) throughout: crossing every edge would make \(Z(x)\) and \(Z(y)\) complementary, whereas each has size at most \(k\).

Let \(a\) be the first exit point, \(b\) the last entry point, and \(W_x,W_y\) the index sets crossed on the initial and final pieces in \(D\). Separation by the individual edges gives
\[
W_x=Z(x)\mathbin{\triangle} Z(a),\qquad
W_y=Z(y)\mathbin{\triangle} Z(b).
\]
Every intervening boundary-to-boundary piece in \(D\) crosses a set partitionable into pairs of consecutive cycle edges. Indeed, the smaller boundary interval between its endpoints contains at most \(k\) consecutive boundary vertices, no two of which are adjacent in \(C\). The edges crossed are exactly the two edges incident to each of these vertices. All these crossed sets are disjoint because no edge is crossed twice.

Consider the cyclic indicator word of \(Z(x)\). It has no consecutive ones, so it has exactly \(N-2|Z(x)|=2h(x)+1\) positions where consecutive bits agree. The word of \(Z(a)\) has just one such position. Their exclusive-or, the word of \(W_x\), therefore has at most \(2h(x)+2\) changes: a change requires agreement in one word and disagreement in the other. Consequently \(W_x\) is a union of at most \(h(x)+1\) runs. It cannot be the whole index set. Pairing indices within each run leaves at most \(h(x)+1\) singletons.

Now \(U=\{0,\ldots,N-1\}\setminus W_y\) consists of \(W_x\) and the intervening crossed sets. Thus \(U\) is partitioned into consecutive pairs and at most \(h(x)+1\) singletons. Each pair contains exactly one member of \(Z(b)\), with at most one exception: the unique consecutive zero-zero pair at \(b\). Hence
\[
|U|-2|U\cap Z(b)|\le 2+h(x)+1.
\]
The word of \(Z(y)\) agrees with that of \(Z(b)\) on \(U\) and is its complement elsewhere. Since \(|Z(b)|=k\), this gives
\[
h(y)=|U|-2|U\cap Z(b)|-1\le h(x)+2.
\]
The endpoint heights have opposite parity, since the arc crosses \(2k+1\) edges. Thus \(h(y)\le h(x)+1\); reversing the arc proves the lemma. \(\square\)

We also need the **first step from the cycle**. If \(vx\) is an edge with \(v\in C\) and \(x\notin C\), then \(h(x)\in\{0,1\}\). More precisely:

* If \(vx\) starts in the local sector at \(v\) adjoining the exterior, detach its start from \(v\) by a small arc around \(v\) that crosses both incident cycle edges once. This gives a transversal starting at height zero. The unit-step lemma gives \(h(x)=1\).
* Otherwise \(vx\) starts in the sector between the incident edges inside \(D\). Number the boundary positions so \(v=0\); its neighbors are \(k,k+1\). The only boundary gap accessible from this sector without crossing an incident edge is the gap \((k,k+1)\). Every nonincident cycle edge separates \(v\) from that gap: one of its endpoints is in \(\{1,\ldots,k\}\) and the other in \(\{k+1,\ldots,2k\}\). Thus by its first exit \(vx\) has already used all its crossings, and ends at height zero. If it never exits, its endpoint is on the same side of every cycle edge as the gap, again giving height zero.

### 2. How many cycle shortenings can one vertex prevent?

For \(N\ge5\), let \(\Delta_i\) be the open triangular region bounded by \(e_i\) and the portions of \(e_{i-1},e_{i+1}\) from the ends of \(e_i\) to their mutual crossing. It contains no cycle vertex. If the ends of \(e_i\) have degree two in the subgraph under consideration and \(\Delta_i\) contains no other vertex, the edge-removal lemma of Cairns–Nikolayevsky replaces the three-edge path by one edge, preserving the thrackle. The shortened cycle remains outerplanar in the same disk. ([researchgate.net](https://www.researchgate.net/publication/220398059_Outerplanar_Thrackles))

**Blocker bound.** A point \(p\notin C\) of height \(h(p)<k\) belongs to at most \(2h(p)\) of the regions \(\Delta_i\).

**Proof.** An exterior point belongs to none. Inside \(D\), membership in \(\Delta_i\) requires three consecutive zeros at \(i-1,i,i+1\) in the word of \(Z(p)\). Indeed, the triangle is on the non-cap side of \(e_i\), since both neighboring edges leave its endpoints on that side. It is also on the non-cap side of each neighbor: \(e_i\) lies there, and the opposite side of the triangle stays there until it reaches the crossing.

Put \(t=|Z(p)|=k-h(p)>0\). Its \(t\) isolated ones delimit zero runs of lengths \(a_1,\ldots,a_t\ge1\). At least one run has length at least two, since \(N\) is odd. The number of zero triples is therefore
\[
\sum_j\max(0,a_j-2)
=\sum_j(a_j-1)-\#\{j:a_j\ge2\}
\le N-2t-1=2h(p).
\]
This proves the bound. \(\square\)

### 3. Short ears are impossible

An *ear* here is a path of edges outside \(C\) with distinct endpoints on \(C\) and all internal vertices off \(C\). Its edges can of course cross the drawing of \(C\).

There is a quantitative reduction for any ear length \(r\ge2\): **if an outerplanarly drawn cycle with an \(r\)-edge ear is possible, it is possible with**
\[
N\le 2\lfloor r/2\rfloor^2+3. \tag{1}
\]

To prove this, discard everything except the cycle and the ear, and minimize \(N\) for that \(r\). Write the ear as \(p_0p_1\cdots p_r\), and put \(s=\lfloor r/2\rfloor\). The first-step bound at both ends and the unit-step lemma imply
\[
\max_{0<i<r}h(p_i)\le s,\qquad
\sum_{i=1}^{r-1}h(p_i)\le s^2.
\]
For \(r=2s\), sum the upper bounds \(\min(i,2s-i)\). For \(r=2s+1\), the heights at \(p_1,p_{r-1}\) have opposite parity and are both at most one. Reverse the ear so the latter height is zero; the upper bounds are again \(\min(i,2s-i)\), now through \(i=2s\).

If \(N>4+2s^2\), all the internal heights are strictly below \(k\). The ear vertices block at most \(2s^2\) removal triangles, and at most four further edges are incident to the two attachment vertices. Some cycle edge can therefore be removed. The two attachments survive, the ear still has length \(r\), and the cycle is shorter, contrary to minimality. Since \(N\) is odd, (1) follows.

For \(r=2,3\), (1) gives \(N\le5\). The resulting cycle-plus-ear has at most seven vertices and one more edge than vertices, contradicting Pammer’s Observation 5.16. **Thus neither a two-edge nor a three-edge ear is possible.** No new computer enumeration is needed. ([diglib.tugraz.at](https://diglib.tugraz.at/download.php?id=576a7385e723c&location=browse))

For a **standard odd musquash**, we can also exclude \(r=4,5\). From either end of the ear, the first two internal vertices have heights \(0,1\) in some order. For an inward start this follows from the first-step and unit-step results; for an outward start it is precisely Misereh–Nikolayevsky’s Lemma 2.2. Every internal vertex of an ear of length four or five is within two steps of an end. Their heights consequently alternate between zero and one, with at most two ones. At most four triangles are blocked, in addition to the at most four edges incident to attachments. If \(N\ge9\) a shortening is possible, and Misereh–Nikolayevsky’s Lemma 2.4 guarantees that the shortened cycle is **still standard**. Iterating gives \(N\le7\), hence at most \(7+5-1=11\) vertices in the cycle-plus-ear, again impossible by Pammer. ([ajc.maths.uq.edu.au](https://ajc.maths.uq.edu.au/pdf/70/ajc_v70_p168.pdf))

### 4. From ears to induced neighborhoods

One more configuration matters at radius one: a triangle \(vxyv\) meeting an outerplanarly drawn \(C\) only at \(v\). The heights of \(x,y\) are at most one and differ by one. For \(N\ge5\), they therefore block at most two triangles in total; only two cycle edges are incident to \(v\). We can shorten \(C\) until it too is a triangle. The resulting graph has five vertices and six edges, impossible by the same small-case theorem. ([diglib.tugraz.at](https://diglib.tugraz.at/download.php?id=576a7385e723c&location=browse))

Now choose a shortest-path forest rooted at \(V(C)\) in \(B_d(C)\), with one root per tree, and add the edges of \(C\). This gives a spanning unicyclic subgraph. Consider any extra edge.

* If its ends have different roots, it gives an ear of length at most \(2d+1\), by following the two tree paths to their roots.
* If its ends have the same root, it gives a second simple cycle of length at most \(2d+1\), by taking the tree path between its ends.

For \(d=1\), the first possibility is excluded by the known no-chord theorem and the two- and three-edge ear exclusions above. The second possibility is exactly the triangle at one root just excluded. This proves assertion 1. ([researchgate.net](https://www.researchgate.net/publication/220398059_Outerplanar_Thrackles))

For \(d=2\) and a standard odd musquash, all ears through length five have been excluded. In the same-root case the second cycle would have length three, four, or five. Four-cycles are not thrackleable, and Misereh–Nikolayevsky’s main theorem excludes any other three- or five-cycle in a thrackle containing a standard musquash. This proves assertion 2. ([ajc.maths.uq.edu.au](https://ajc.maths.uq.edu.au/pdf/70/ajc_v70_p168.pdf))

**Limit of the result.** The disk containing the cycle, with all its vertices on the boundary, is essential to the pairing argument. In particular it provides no such height function for an even cycle. Fulek–Pach show that any counterexample could be **transformed** into two even cycles sharing one vertex; this is a sufficiency reduction, not an assertion that every smallest counterexample already has that form. That even-cycle obstruction remains untouched. ([arxiv.org](https://arxiv.org/abs/1002.3904))