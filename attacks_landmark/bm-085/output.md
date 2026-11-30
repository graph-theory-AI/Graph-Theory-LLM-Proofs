```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "A smallest counterexample has no cyclic 3-edge-cut and every cyclic 4-edge-cut isolates a square; independently, every simple planar cubic graph with exactly three Hamilton cycles has automorphism group of order dividing 24.",
  "would_publish": false,
  "caveats": "The cut reduction does not eliminate isolated squares or cyclically 5-edge-connected graphs, and the symmetry bound does not constrain asymmetric graphs.",
  "status_check": "open",
  "status_sources": [
    "Jan Goedgebeur, Barbara Meersman, Carol T. Zamfirescu, Graphs with few Hamiltonian cycles, arXiv:1812.05650, DOI:10.1090/mcom/3465",
    "Jorik Jooken, Carol T. Zamfirescu, On the girth and connectivity of cubic graphs with a unique longest cycle, arXiv:2409.17205, DOI:10.1016/j.disc.2025.114702",
    "John L. Goldwasser, Cun-Quan Zhang, Uniquely Edge-3-Colorable Graphs and Snarks, DOI:10.1007/PL00007221",
    "OpenAI, Paired states and Hamiltonian cycles in cubic bipartite planar graphs, openai/math family 180, September 24, 2026"
  ],
  "new_relative_to": "Goedgebeur–Meersman–Zamfirescu prove 3-connectivity and verify orders through 48, or 68 at girth 5. The four-edge-cut reduction below uses exactly three Hamilton cycles, not unique edge-colourability, and applies at arbitrary order. The symmetry bound also gives an all-orders case for graphs with at most two vertex orbits."
}
```

## Phase 1 — Status

**I found no resolution or direct advance between September 10 and November 30, 2026.** I searched for “Cantoni’s conjecture,” “planar cubic 3H,” and “exactly three Hamiltonian cycles,” including date-restricted arXiv searches, searches for papers citing Goedgebeur–Meersman–Zamfirescu, and searches for AI-produced results. The original computational result is stronger than the supplied review states: Observation 3.13 covers **48 vertices in general and 68 at girth five**. Theorem 3.12 gives 3-connectivity. Jooken–Zamfirescu’s later paper explicitly distinguishes its unique-*longest*-cycle result from Cantoni’s conjecture. ([arxiv.org](https://arxiv.org/pdf/1812.05650))

I checked two apparent hits. Cahit’s *On Unique Coloring of Planar Graphs* claims a counterexample, but its proposed graph is dual to a triangulation on nine vertices, so has only fourteen vertices and falls within the exhaustive verification. Exhibiting three bicoloured Hamilton cycles in one colouring does not show there are no others. The `openai/math` overview has no Cantoni entry; its September 24 manuscript concerns Barnette’s conjecture, whereas a cubic bipartite graph of order at least four already has an even number of Hamilton cycles. ([academia.edu](https://www.academia.edu/442977/On_Unique_Coloring_of_Planar_Graphs))

## Phase 2 — A four-edge-cut reduction

Write \(h(G)\) for the number of Hamilton cycles, counted as edge sets, and call \(G\) **3H** if \(h(G)=3\). Graphs are finite and simple, except for auxiliary parity calculations where parallel edges are explicitly allowed. A cut is **cyclic** if its two shores are connected and both contain a cycle.

**Theorem 1.** If \(G\) is a minimum-order counterexample to Cantoni’s conjecture, it has no cyclic cut of size at most three, and one shore of every cyclic cut of size four is a 4-cycle.

The distinction from the cut results of Goldwasser and Zhang is the hypothesis: their results concern *uniquely edge-3-colourable* cubic graphs. The proof below counts spanning paths and does not assume uniqueness of an edge-colouring. ([researchgate.net](https://www.researchgate.net/publication/225176021_Uniquely_Edge-3-Colorable_Graphs_and_Snarks))

### Preliminaries

In a cubic 3H graph every edge belongs to exactly two Hamilton cycles: Smith’s theorem makes each edge count zero or two, and the three counts at a vertex sum to six. In particular there is no 2-edge-cut, since both edges of such a cut would belong to all three cycles. We also use Thomason’s parity identity
\[
h(J-v)\equiv h(J)\pmod 2
\]
for cubic graphs. ([dpmms.cam.ac.uk](https://www.dpmms.cam.ac.uk/~agt2/HC.pdf))

Two consequences concerning triangles will be useful.

* If \(T\) is a triangle in a simple cubic 3H graph \(J\ne K_4\), contracting \(T\) gives a simple cubic 3H graph. Indeed, two vertices of \(T\) cannot share an external neighbour: the resulting four-vertex set would have a cut of size two. A Hamilton cycle uses two edges leaving \(T\), and for those two edges there is exactly one spanning traversal of \(T\). In particular, **\(J-V(T)\) is Hamiltonian**: apply Thomason’s identity to the contracted graph at the contracted vertex.
* By minimality of \(G\), every smaller simple planar cubic 3H graph can be reduced to \(K_4\) by triangle contractions. Each such graph therefore has a triangle avoiding any prescribed vertex. This holds for \(K_4\) and survives expanding a vertex \(w\) to a triangle: the new triangle avoids every vertex outside it, and an old triangle avoiding \(w\) avoids every vertex inside it.

Now suppose \(G\) has a cyclic 3-edge-cut. Its edges have distinct ends on either shore; otherwise moving a leaf of one shore to the other produces a 2-edge-cut. Each Hamilton cycle uses two cut edges, and each of the three pairs is used exactly once. For a given pair, the number of such cycles is the product of the numbers of spanning paths with the specified ends in the two shores. Hence each factor is one. Capping either shore by one new vertex adjacent to its three terminals thus gives a smaller simple planar cubic 3H graph. It must have a triangle avoiding the cap vertex, contrary to the triangle-freeness of \(G\).

### Counting across four cut edges

Consider a cyclic 4-edge-cut with shores \(A,B\). Its edges form a matching: if two meet at a vertex, that vertex is a leaf of its shore, and moving it produces a cyclic 3-edge-cut. Label the cut edges \(1,2,3,4\) in cyclic order along a separating Jordan curve. Such a curve exists because the cut is a bond, hence its dual is a cycle.

For a shore \(F\), let \(p^F_{ij}\) count its spanning paths between terminals \(i,j\). Let \(q^F_X,q^F_Y\) count its spanning unions of two vertex-disjoint paths with terminal pairings
\[
X=12\mid34,\qquad Y=14\mid23.
\]
The third pairing \(Z=13\mid24\) is impossible for two disjoint paths in the shore disk. Individual spanning paths from \(1\) to \(3\), or from \(2\) to \(4\), are still possible.

The useful parity relations are
\[
p^F_{12}\equiv p^F_{34}\equiv q^F_Y,\qquad
p^F_{14}\equiv p^F_{23}\equiv q^F_X\pmod 2. \tag{1}
\]
For example, add the two edges \(12,34\) to \(F\), allowing a parallel edge if necessary. A Hamilton cycle through the added edge \(12\) either avoids the added \(34\), giving one of the \(p^F_{12}\) paths, or uses it, giving one of the \(q^F_Y\) path pairs. Smith parity in the resulting cubic multigraph proves the first congruence; the others follow by relabelling. ([dpmms.cam.ac.uk](https://www.dpmms.cam.ac.uk/~agt2/HC.pdf))

The three Hamilton cycles make eight cut-edge traversals altogether. Thus one uses four cut edges and the other two use complementary pairs. Counting the unique four-crossing cycle gives
\[
q^A_Xq^B_Y+q^A_Yq^B_X=1.
\]
Interchanging the shores and the names of the noncrossing pairings as necessary, we may arrange that
\[
q^A_X=q^B_Y=1,\qquad q^B_X=0. \tag{2}
\]
Indeed, the nonzero product has both factors one, and at least one factor in the other product is zero.

By (1), \(p^A_{14},p^A_{23}\) are odd, whereas \(p^B_{14},p^B_{23}\) are even. But \(p^A_{ij}p^B_{ij}\le1\) for each pair: the two cycles crossing twice use different pairs. Consequently
\[
p^B_{14}=p^B_{23}=0. \tag{3}
\]
The complementary pairs used by the two-crossing cycles are therefore either \(X\) or \(Z\). For each used pair, its spanning-path count is exactly one in **each** shore.

**Case \(X\).** Replace \(A\) by a square with its four attachment vertices in boundary order. A spanning path of the square exists exactly for an adjacent pair of ends, and is then unique. By (3) and \(p^B_{12}=p^B_{34}=1\), the replacement has exactly two Hamilton cycles crossing twice. It has exactly one crossing four times, by (2): the square supplies one path pair of type \(X\), to join the one of type \(Y\) in \(B\).

The replacement is simple, planar, cubic and triangle-free. In particular, a triangle cannot cross its matching cut. Minimality now gives \(|A|\le4\). Since \(A\) has four distinct terminals, equality holds, and each terminal has degree two in \(A\). Thus \(A\) is a square.

**Case \(Z\).** Replace \(A\) by two adjacent vertices \(u,v\), attaching \(u\) to terminals \(1,2\) of \(B\) and \(v\) to \(3,4\). This cap is planar. In the resulting graph \(J\), the cycles using \(uv\) are counted by
\[
p^B_{13}+p^B_{14}+p^B_{23}+p^B_{24}=1+0+0+1=2.
\]
Those avoiding \(uv\) are counted by \(q^B_Y=1\). Hence \(J\) is a smaller simple planar cubic 3H graph and must contain a triangle \(T\).

Here the zero in (2) is decisive. Since \(B\) is triangle-free and the four terminals are distinct, \(T\) contains exactly one of \(u,v\). By the triangle-complement consequence above, \(J-V(T)\) has a Hamilton cycle. Together with \(T\), this gives two disjoint cycles spanning \(J\), one through \(u\) and the other through \(v\). Deleting \(u,v\) leaves a spanning path pair in \(B\) of type \(12\mid34=X\). This contradicts \(q^B_X=0\), completing the proof. \(\square\)

### An all-orders consequence of the same count

**Corollary.** A plane cubic graph with a four-edge bond that is a matching and has two bipartite shores cannot be 3H.

Indeed, the derivation of (1)–(3) for a matching bond did not use minimality. Complete the normalized shore \(B\) first by \(Y\), that is, by adding \(14,23\). By (2)–(3), no Hamilton cycle uses either added edge. Thus \(t=h(B)\) is even: every Hamilton cycle of this completion uses both original edges at terminal \(1\), so Smith parity applied to either gives the assertion.

Completing \(B\) by \(X\) instead gives
\[
t+p^B_{12}+p^B_{34}+q^B_Y
\]
Hamilton cycles, an **odd** number by (1)–(2). But \(B\) has even order by the degree sum, and both \(p^B_{12}\) and \(p^B_{34}\) are positive. If \(B\) were bipartite, each of these spanning paths would have ends in opposite parts, so the \(X\)-completion would itself be cubic and bipartite. This contradicts bipartite Hamilton-cycle parity. Parallel edges in a completion cause no exception here: on more than two vertices, interchanging a parallel pair pairs off its Hamilton cycles. ([dpmms.cam.ac.uk](https://www.dpmms.cam.ac.uk/~agt2/HC.pdf))

In particular, this excludes the case where **all odd faces lie on an induced 4-cycle of the dual**. The corresponding primal bond is a matching because a dual facial triangle containing two edges of that 4-cycle would give it a chord. Each shore is bipartite because every cycle in it bounds, on the side away from the dual 4-cycle, only even faces.

## An independent symmetry bound

**Theorem 2.** If \(G\) is simple, planar, cubic and 3H, then
\[
|\operatorname{Aut}(G)|\mid24.
\]
The bound is attained by \(K_4\).

The graph is 3-connected by Goedgebeur–Meersman–Zamfirescu, so Mani’s theorem gives a polyhedral realization of all its automorphisms. Project radially from a symmetry-fixed interior point to obtain a spherical embedding. ([arxiv.org](https://arxiv.org/pdf/1812.05650))

Suppose a rotation has order \(m\ge4\), with poles \(P,Q\). Both poles are off the graph: at a vertex the rotation acts faithfully on three incident edge germs, and at an interior point of an edge it acts faithfully on two. The number of Hamilton cycles separating \(P\) from \(Q\) is even. To see this, draw a transverse arc from \(P\) to \(Q\) avoiding vertices and count crossings modulo two: every crossed edge belongs to exactly two Hamilton cycles.

There is therefore a Hamilton cycle that does **not** separate the poles. Its orbit under the rotation has size \(m\). Otherwise a nonidentity power would preserve the closed disk bounded by that cycle and containing neither pole. By the disk fixed-point theorem it would have a fixed point there, although its only fixed points are \(P,Q\). An orbit of size \(m\ge4\) contradicts \(h(G)=3\).

Finally let the rotation subgroup have order \(r\). The stabilizer of a pole is cyclic, hence has order \(s=2\) or \(3\). Double-counting pairs consisting of a nonidentity rotation and one of its fixed points gives
\[
2(r-1)=r\sum_i(1-1/s_i),
\]
where \(i\) runs over the pole orbits. Multiplication by \(6/r\) shows that \(12/r\) is an integer. Thus \(r\mid12\), and the full group has order \(r\) or \(2r\), proving the claim.

This proves Cantoni’s conjecture for graphs with **at most two vertex orbits**: if such a graph is 3H, it has at most \(2\cdot24=48\) vertices, exactly within the published verification. What remains unresolved includes asymmetric, cyclically 5-edge-connected graphs and graphs whose only cyclic 4-edge-cuts isolate squares. ([arxiv.org](https://arxiv.org/pdf/1812.05650))