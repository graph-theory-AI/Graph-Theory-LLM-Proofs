```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Every connected gluing of copies of Mazák’s 22-vertex block along junction edges between distinct copies has a Hamiltonian line graph; in fact, a longest root cycle using every junction edge can be chosen dominating.",
  "would_publish": false,
  "caveats": "The block decomposition is a genuine restriction. The length formula is for cycles required to use every junction edge, not for unrestricted circumference.",
  "status_check": "open",
  "status_sources": [
    "Adam Kabela, Zdeněk Ryjáček, Petr Vrána, Equivalent Formulation of Thomassen’s Conjecture Using Tutte Paths in Claw-Free Graphs, arXiv:1907.08029, DOI 10.1002/jgt.70113",
    "Kenta Ozeki, Leilei Zhang, A sharp minimum degree condition for Hamiltonicity in line graphs of 3-hypergraphs, arXiv:2611.22507",
    "Ján Mazák, Cubic graphs with circumference ratio 21/22 and cyclic connectivity 5, arXiv:2611.22037",
    "Tomáš Kaiser, Petr Vrána, Hamilton cycles in 5-connected line graphs, arXiv:1009.3754",
    "Tomáš Kaiser, Petr Vrána, The hamiltonicity of essentially 9-connected line graphs, arXiv:2001.00042",
    "Xiaofeng Gu, Runrun Liu, Gexin Yu, Spanning tree packing and 2-essential edge-connectivity, arXiv:2208.12922"
  ],
  "new_relative_to": "Mazák’s Theorem 1 determines the circumference for one periodic wiring, and his Lemma 10 constructs a longest cycle that skips one family of junction edges. The result below allows arbitrary connected inter-block wiring, requires every junction edge, and determines the exact maximum length under that requirement."
}
```

## Phase 1 — Status as of November 30, 2026

**I found no proof or counterexample to the unrestricted conjecture.** The Open Problem Garden date, July 24, 2007, is the posting date; the entry identifies Thomassen’s 1986 paper as the original source. Kabela, Ryjáček and Vrána’s journal article, published online August 28, 2026, explicitly lists the problem as open. Its Theorem 2 is the Tutte-path equivalence already in the supplied review, not a new resolution. ([openproblemgarden.org](https://www.openproblemgarden.org/op/hamiltonian_cycles_in_line_graphs))

I searched for the line-graph statement, the Matthews–Sumner formulation, and the dominating-cycle formulation for cubic graphs; for recent papers citing Kaiser–Vrána; and for those formulations together with language-model terms. I also checked the `openai/math` research overview. Its Barnette entry concerns Hamilton cycles in **planar bipartite** cubic graphs, not dominating cycles in arbitrary cyclically 4-edge-connected cubic graphs. The distinction matters: the latter conjecture is equivalent to Thomassen’s. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

Two November 17 preprints are relevant:

- **Ozeki–Zhang, Theorem 4:** for 3-connected line graphs of rank-at-most-3 hypergraphs, order \(n\ge4936\), and minimum degree at least \((n+5)/10\), they characterize the nonhamiltonian exceptions. This extends a degree theorem to a larger graph class; it does not remove the degree hypothesis for ordinary line graphs. Other applicable connectivity results include Kaiser–Vrána’s 3-connected, essentially 9-connected theorem and Gu–Liu–Yu’s 5-connected, essentially 8-connected theorem. ([arxiv.org](https://arxiv.org/abs/2611.22507))
- **Mazák, Theorem 1:** for each \(m\ge3\), he constructs a cyclically 5-edge-connected cubic graph \(G_m\) on \(22m\) vertices with circumference exactly \(21m\). These are useful test cases: the roots miss a linear number of vertices on every cycle. In fact, the cycle drawn in his Figure 1(b,d) already **is dominating**: the one missed vertex in each block is not a boundary vertex. So merely observing that \(L(G_m)\) is Hamiltonian would not be a new result. ([arxiv.org](https://arxiv.org/abs/2611.22037))

## Phase 2 — Arbitrary wirings of the circumference blocks

The new point is that **the wiring need not be periodic, and the dominating cycle can be required to use every inter-block edge**. There is an exact formula for how many vertices this requirement costs. I give the result for the two pieces that make up Mazák’s block, since the proof works even when their types are mixed arbitrarily.

A cycle is *dominating* if its omitted vertices form an independent set. Such a cycle in a root \(G\) certifies that \(L(G)\) is Hamiltonian, by Harary–Nash-Williams, Proposition 8. Concretely, assign each edge off the cycle to an endpoint on the cycle, then insert the edges assigned to each vertex between its two consecutive cycle edges. ([cambridge.org](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/96BA451CF0099F38C1B3FA867EC1A835/S0008439500054989a.pdf/div-class-title-on-eulerian-and-hamiltonian-graphs-and-line-graphs-div.pdf))

### Construction and theorem

A *port* below is a degree-two vertex to which one exterior edge will be attached. Use the following two pieces; these are the Petersen negator \(D\) and the 15-vertex piece \(Q\) of Mazák’s construction, relabeled here. ([arxiv.org](https://arxiv.org/pdf/2611.22037))

- \(D\) consists of the three internally disjoint \(u,v\)-paths
  \[
  u\,a\,a'\,v,\qquad u\,b'\,b\,v,\qquad u\,r\,v.
  \]
  Its **inner** ports are \(a,b\); its **outer** ports are \(a',b',r\), with \(r\) distinguished.
- \(Q\) consists of copies \(D_1,D_2\) and a vertex \(w\). Add the edges
  \[
  a'_1a_2,\qquad b'_1b_2,\qquad r_1w,\qquad r_2w.
  \]
  Its inner ports are \(a_1,b_1\); its outer ports are \(a'_2,b'_2,w\), with \(w\) distinguished.

Let \(S\) be any finite connected loopless 4-regular multigraph with a specified perfect matching \(M\). Replace each vertex \(s\) by either piece. Attach the three incident edges outside \(M\) bijectively to its three outer ports, in any order. Replace each edge of \(M\) by two edges joining the inner-port pairs at its ends, using either bijection. Write \(G\) for the resulting simple cubic graph and \(J\) for the edges corresponding to \(E(S)\setminus M\).

At each vertex of \(S\), prescribe a pairing of its four incident edges: pair its matching edge with the edge at the distinguished outer port, and pair the other two edges together. Following these pairings partitions \(E(S)\) into \(k\) closed trails.

**Theorem.** Among the cycles of \(G\) containing every edge of \(J\), the maximum length is
\[
\boxed{|V(G)|-k+1.}
\]
A cycle attaining this maximum can be chosen dominating. In particular, \(L(G)\) is Hamiltonian.

Joining a \(D\) and a \(Q\) along their inner pairs gives Mazák’s 22-vertex block with six outer ports. Thus the theorem includes every connected wiring of copies of that block in which each junction joins distinct copies. ([arxiv.org](https://arxiv.org/pdf/2611.22037))

### Proof: the cost of changing a pairing

Suppose a cycle uses all three outer edges of a piece. It must use **exactly one** of the two inner edges, since a cycle crosses a cut an even number of times. Inside the piece it therefore consists of two vertex-disjoint paths pairing four ports. Call the pairing *preferred* if the active inner port is paired with the distinguished outer port.

Here is the complete local calculation for \(D\) when \(a\) is the active inner port. The case of \(b\) follows by the symmetry interchanging \(a,b\), \(a',b'\), and \(u,v\).

| Mate of \(a\) | First path | Second path | Omitted vertex |
|---|---|---|---|
| \(r\) | \(a\,u\,r\) | \(a'\,v\,b\,b'\) | none |
| \(a'\) | \(a\,a'\) | \(r\,v\,b\,b'\) | \(u\) |
| \(b'\) | \(a\,u\,b'\) | \(r\,v\,a'\) | \(b\) |

Only the preferred pairing can span \(D\). Indeed, if \(b\) is covered, its inactive exterior edge forces both \(vb\) and \(bb'\) into the path system. Since \(b'\) is an endpoint, \(ub'\) is then unavailable. Covering \(u\) forces \(au\) and \(ur\), pairing \(a\) with \(r\).

**The same costs hold for \(Q\).** For attainability, use the table in \(D_1\). Extend its two short outer ports through \(D_2\) by the disjoint paths
\[
a_2\,u_2\,r_2\,v_2\,a'_2,\qquad b_2\,b'_2,
\]
and extend \(r_1\) to \(w\). These extensions cover every added vertex without changing the pairing.

For necessity, suppose a two-path system spans \(Q\). Since \(w\) is an endpoint, it uses exactly one of \(wr_1,wr_2\).

- If it uses \(wr_1\), it uses zero or two links from \(D_1\) to \(D_2\), by parity. With zero links, the active inner port of \(D_1\) must be paired with \(r_1\). With two links, the spanning necessity just proved for \(D\) forces the same pairing. Either way, the active inner port is paired with \(w\).
- If it uses \(wr_2\), it uses exactly one link from \(D_1\) to \(D_2\). Thus \(D_1\) would have a spanning path from an inner port to a short outer port. By symmetry start at \(a\). If the other endpoint is \(a'\), the internal vertices \(b',b,r\) force the cycle \(u\,b'\,b\,v\,r\,u\). If it is \(b'\), the internal vertices \(a',b,r\) force three edges at \(v\). Both are impossible.

So in either piece a nonpreferred pairing costs at least one vertex, and exactly one suffices.

### Proof: merging the closed trails

A cycle containing \(J\) projects to an Euler tour of \(S\): it uses all ordinary edges and one representative of every matching edge. If its pairings differ from the preferred ones at \(t\) vertices, the local calculation shows that it misses at least \(t\) vertices of \(G\).

Changing the pairing at one 4-valent vertex reduces the number of closed trails by at most one. Hence \(t\ge k-1\). Conversely, while two distinct trails meet at a vertex, switching their pairing there merges them. As \(S\) is connected, such a vertex exists until only one trail remains. A vertex already switched never needs switching again: its two visits now belong to the same trail, and subsequent operations only merge trails. We obtain an Euler tour with **exactly \(k-1\)** nonpreferred pairings.

It remains to ensure **domination**, not just length. For each matching edge, select one of its ends. At that end choose the active inner port so that the *inactive* inner port is nevertheless covered. The table permits this: for mate \(a'\) choose \(a\), for mate \(b'\) choose \(b\), and for the distinguished mate either choice works. The extension to \(Q\) preserves this property. At the other end, the chosen link determines the active port, and the table works for either choice.

Lifting the Euler tour now gives a single cycle: the two local paths are vertex-disjoint and realize its prescribed visits. Exactly \(k-1\) vertices are omitted. No piece omits two vertices; every outer port is covered; and each unused inner link has a covered endpoint by construction. Thus no two omitted vertices are adjacent. This proves the theorem.

### Which examples are at the conjectured connectivity?

There is also an exact test. Let \(T\) be obtained from \(S\) by doubling every matching edge. Then
\[
L(G)\text{ is 4-connected}\quad\Longleftrightarrow\quad T\text{ is 4-edge-connected}.
\]

Indeed, a cut of at most three edges in \(T\) separates whole pieces in \(G\), each containing edges. For the converse, two facts about each piece suffice: it is bridgeless, and any set contained in it that contains an edge has at least four edges leaving the set in \(G\). For the second fact, the boundary size is unchanged if the piece is viewed inside Mazák’s \(G_3\). That graph is cyclically 5-edge-connected and cubic, hence has no cut of size at most three separating two edge-containing sides. ([arxiv.org](https://arxiv.org/pdf/2611.22037))

Assume \(T\) is 4-edge-connected and delete at most three edges of \(G\). At most one piece can be internally disconnected. If none is, connectivity follows from \(T\). If the piece at \(s\) is split, at most one exterior edge has been lost. All other pieces remain joined: for any partition \(X,Y\) of \(V(T)\setminus\{s\}\) into nonempty sets,
\[
2|E_T(X,Y)|=|\delta_T(X)|+|\delta_T(Y)|-5\ge3.
\]
Thus deleting one edge cannot disconnect \(T-s\). Any component apart from this joined exterior lies inside the split piece and, by the boundary fact, contains no edge. This rules out exactly the deletions that would disconnect \(L(G)\). In particular, any 4-edge-connected choice of \(S\) produces examples at the requested threshold: their line graphs are 4-connected and 4-regular. ([ris.utwente.nl](https://ris.utwente.nl/ws/files/6426370/sdarticle.pdf))

**Specialization to Mazák’s \(G_m\).** The preferred pairings give \(m\) two-edge trails from the parallel short junctions. The remaining trails follow the long junctions, advancing the block index by two modulo \(m\), and hence number \(\gcd(m,2)\). The longest cycle using **all** inter-block edges therefore has length
\[
21m+1-\gcd(m,2),
\]
and one such cycle dominates. For odd \(m\) this attains Mazák’s unrestricted circumference; for even \(m\) the all-junction requirement costs exactly one vertex. His Lemma 10 uses only two of the three junction types. ([arxiv.org](https://arxiv.org/pdf/2611.22037))

The limitation is structural: nothing in 4-connectivity forces a cubic root to decompose into these pieces. The argument rules out counterexamples throughout this wiring class, not among arbitrary cyclically 4-edge-connected cubic roots.