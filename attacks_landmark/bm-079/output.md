```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The conjecture remains open; I obtain an exact formula for a longest dominating cycle in arbitrary Petersen four-pole substitutions and construct dominating cycles in a recent infinite family of snarks without Petersen colorings.",
  "would_publish": true,
  "caveats": "The exact formula requires a decomposition into Petersen four-poles. The snark application concerns specified constructions, not all snarks without Petersen colorings.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Tomáš Kaiser and Petr Vrána, Hamilton cycles in 5-connected line graphs, arXiv:1009.3754",
    "Adam Kabela, Zdeněk Ryjáček and Petr Vrána, Equivalent Formulation of Thomassen's Conjecture Using Tutte Paths in Claw-Free Graphs, DOI:10.1002/jgt.70113",
    "Lu Wang and Liming Xiong, Hamiltonicity of Claw-free Graphs Involving Domination Number and Clique Covering, DOI:10.11845/sxjz.2024156b",
    "Kenta Ozeki and Leilei Zhang, Hamiltonian Properties of 3-Connected Claw-Free Graphs and Line Graphs of 3-Hypergraphs, arXiv:2603.03361",
    "Kenta Ozeki and Leilei Zhang, A sharp minimum degree condition for Hamiltonicity in line graphs of 3-hypergraphs, arXiv:2611.22507",
    "Ján Mazák, Cubic graphs with circumference ratio 21/22 and cyclic connectivity 5, arXiv:2611.22037",
    "Jan Goedgebeur, Jorik Jooken, Edita Máčajová, Davide Mattiolo, Giuseppe Mazzuoccolo and Nikolay Ulyanov, Disproving the Petersen Coloring Conjecture: Theoretical Analysis and an Infinite Family of Counterexamples, arXiv:2608.10028v4"
  ],
  "new_relative_to": "Máčajová–Mazák, arXiv:1310.1042, Theorem 2, determine the circumference for a ring of Petersen four-poles; Markström, arXiv:1309.3870, Lemma 2.3, lifts Eulerian subgraphs for general substitutions. I give an exact circumference formula for arbitrary wirings of the Petersen four-pole, with the optimum attained by a dominating cycle. I also add a dominating-cycle bound to the coloring constructions of arXiv:2608.10028v4, Sections 3–4."
}
```

## Phase 1 — Status as of November 30, 2026

**I found no proof or counterexample to the full conjecture.** I searched under Matthews–Sumner, Thomassen’s line-graph conjecture, and the dominating-cycle conjecture for cubic graphs and snarks; checked recent papers citing Kaiser–Vrána and Ozeki–Zhang; and searched the `openai/math` research index. Kabela–Ryjáček–Vrána’s Theorem 2 is an **equivalence** involving Tutte paths, not an existence proof. Ozeki–Zhang still list Matthews–Sumner as Conjecture 2(ii) in their November 17 preprint. Their Theorem 4 classifies exceptions for 3-connected line graphs of rank-at-most-three hypergraphs under the additional hypotheses \(n\ge4936\) and \(\delta\ge(n+5)/10\). ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

Two findings affect where to start an attack:

* **Small domination number is already covered further than the review suggests.** Wang–Xiong give a Petersen-contraction alternative for domination number at most **six**, or clique covering number at most **twelve**. At connectivity four this yields Hamiltonicity: if the closure is \(L(H)\) and the core of \(H\) contracts to the Petersen graph \(P\), then so does \(H\). A nonsingleton branch set of that contraction has an internal edge and exactly three edges leaving it, contradicting 4-connectivity of \(L(H)\). Thus \(H=P\), whose 9-cycle dominates every edge. This is a consequence of prior work, not my partial result. ([ccj.pku.edu.cn](https://ccj.pku.edu.cn/article/info?aid=846645447221317))
* **There is a post-review, AI-assisted result on a relevant extremal family.** Mazák’s November 17 preprint constructs cyclically 5-edge-connected cubic graphs of order \(22m\) and circumference \(21m\), and credits language models with assistance on proofs and code. In fact, the cycle in Lemma 10 is dominating: it omits the same one vertex in each identical block, and every interblock edge joins an output vertex to a distinct input-vertex type. Thus no two omitted vertices are adjacent. This settles the line-graph case for that family, not for arbitrary cyclically 5-edge-connected cubic roots. ([arxiv.org](https://arxiv.org/html/2611.22037v1))

## Phase 2 — An exact result for Petersen four-pole substitutions

A cycle is **dominating** here if its omitted vertices are independent. This is the useful certificate: by Harary–Nash-Williams, a dominating cycle in \(H\) gives a Hamilton cycle in \(L(H)\). For cubic \(H\), the dominating-cycle formulation is precisely the one relevant to the conjecture. ([cambridge.org](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/96BA451CF0099F38C1B3FA867EC1A835/S0008439500054989a.pdf/div-class-title-on-eulerian-and-hamiltonian-graphs-and-line-graphs-div.pdf))

### The theorem

Let \(F\) be any connected loopless 4-regular multigraph on \(m\) vertices. Replace each vertex of \(F\) by a copy of the Petersen graph minus two adjacent vertices, attaching the four incident edges bijectively to the four degree-two vertices of the copy. Call the resulting cubic graph \(H\). **The bijections are arbitrary.** This is the Petersen case of Markström’s substitution construction; if \(F\) is 4-edge-connected, \(H\) is cyclically 4-edge-connected and \(L(H)\) is 4-connected. ([arxiv.org](https://arxiv.org/abs/1309.3870))

To state the formula, write the four-pole \(W\) as the 8-cycle \(0,1,\ldots,7,0\) with chords \(15\) and \(37\). The terminals are \(0,2,4,6\). Pair them by the **opposite pairing** \(04\mid26\). Following this pairing at every vertex of \(F\) partitions \(E(F)\) into closed trails. Form a multigraph \(J\) with one vertex per trail and one edge per vertex of \(F\): that edge joins the two trails passing there, and is a loop if the same trail passes twice. Then \(J\) is connected. Write \(\tau_c(J)\) for its minimum connected vertex-cover size, with a loop requiring its vertex to be in the cover.

**Theorem.** The circumference of \(H\) is
\[
\boxed{\operatorname{circ}(H)=8m-\tau_c(J)+1.}
\]
Moreover, **a cycle attaining this length is dominating**. In particular, \(L(H)\) is Hamiltonian. This strengthens a circumference statement to a line-graph Hamiltonicity statement; length alone would not imply domination.

### Proof

**1. The local cost of changing a pairing.** The following paths in \(W\) give the three routings needed for the construction. Rotations by two positions give the symmetric cases.

| Terminals used and paired | Paths | Vertices omitted |
|---|---|---|
| One opposite pair \(04\) | \(0,1,2,3,7,6,5,4\) | none |
| Both opposite pairs \(04\mid26\) | \(0,1,5,4\) and \(2,3,7,6\) | none |
| Changed pairing \(02\mid46\) | \(0,7,3,2\) and \(4,5,6\) | \(1\) |

The converse is important: **any passage between nonopposite terminals costs at least one vertex**, whether the cycle uses two or four external edges of the block. To see this, restore the deleted Petersen vertices \(x,y\), with \(x\) incident to \(0,4\) and \(y\) to \(2,6\). A spanning path between nonopposite terminals closes through \(xy\) to a Hamilton cycle of the Petersen graph. Two spanning disjoint paths with a nonopposite pairing close to a single Hamilton cycle by adjoining \(0x4\) and \(2y6\). Both are impossible. This local obstruction also occurs in the proof of Máčajová–Mazák’s ring construction. ([arxiv.org](https://arxiv.org/abs/1310.1042))

**2. Constructing a dominating cycle from a connected cover.** Take a connected vertex cover \(S\) of \(J\) and select the external edges labeled by its trails. Every block has at least one selected passage because \(S\) is a cover. Use the first row of the table if just one passage is selected, and the second if both are. The result spans \(H\) and consists of exactly \(|S|\) disjoint cycles, one for each selected trail.

Choose a spanning tree of \(J[S]\). At the block corresponding to each tree edge, change the opposite pairing to a nonopposite one. Each change joins two currently distinct cycles: the mergers already performed correspond to a forest in the chosen tree. It loses just one nonterminal vertex. After \(|S|-1\) changes there is a single cycle of length \(8m-|S|+1\). The omitted vertices are in distinct blocks and none is a terminal, so they are independent. Taking a minimum \(S\) proves attainment of the claimed length.

**3. No longer cycle exists.** Let \(C\) be any cycle using an external edge, and let \(S\) now be the set of trail labels of the external edges it uses. Reading the labels in order around \(C\) shows that \(S\) is connected in \(J\). Furthermore, at least \(|S|-1\) **distinct blocks** contain changes between different labels: each such block supplies just one edge of \(J\), and those edges connect \(S\). By the local obstruction, each of these blocks loses a vertex.

Let \(u\) be the number of edges of \(J\) uncovered by \(S\). At each of their blocks, \(C\) uses no external edge, so misses the entire block. These are distinct from the label-change blocks. Hence
\[
8m-|C|\ \ge\ |S|-1+8u.
\]
On the other hand, \(S\) extends to a connected cover by adding at most \(u\) vertices. Indeed, take a component of \(J-S\) containing an uncovered edge and add a vertex of that component adjacent to \(S\). It is incident with an uncovered edge, including in the singleton-with-loop case. Each addition therefore preserves connectivity and reduces \(u\). Consequently
\[
\tau_c(J)-1\le |S|+u-1\le 8m-|C|.
\]

Finally, a cycle with no external edge has length at most eight. There are at most \(m\) trail labels, since the trails partition \(2m\) edges and each has length at least two. Thus the constructed length is at least \(7m+1>8\), as \(m\ge2\). This covers the last case. \(\square\)

### Sharp bound and comparison with prior work

Every graph in this class has a dominating cycle of length **at least \(7m+2\)**. Indeed, if there are at most \(m-1\) labels, the formula gives the bound immediately. If there are \(m\), every trail consists of two parallel edges of \(F\). Then \(J\) is a connected loopless 2-regular multigraph, and \(\tau_c(J)=m-1\).

The bound is sharp. Take \(F\) to be a doubled \(m\)-cycle and pair the two edges to each neighbor. Then \(J=C_m\), giving circumference \(7m+2\). This is the ring in Máčajová–Mazák, Theorem 2. **The extension is from that ring to every wiring**, with an exact optimum and a dominating witness, not an improvement to the universal connectivity threshold of Kaiser–Vrána. ([arxiv.org](https://arxiv.org/abs/1310.1042))

There is also a complexity distinction: **finding a longest dominating cycle is NP-hard even in this affirmative class.** To reduce Vertex Cover, start with a simple graph \(Y\) without isolated vertices and with at least one edge. Join it to two adjacent universal vertices to make \(J\). Then \(\tau_c(J)=\tau(Y)+2\): every cover contains a universal vertex and is connected, and the maximum independent-set size is unchanged. To realize \(J\), make one vertex of \(F\) per edge of \(J\); at each vertex of \(J\), link its incident edges in cyclic order, and use these cycles as the prescribed trails. The resulting \(F\) is 4-edge-connected: in any nontrivial partition of \(E(J)\), at least two vertices of \(J\) have incident edges on both sides, since \(J\) is 2-connected; each contributes at least two crossing edges to the cut of \(F\). The formula therefore recovers \(\tau(Y)\) from the longest dominating-cycle length. This is hardness of **optimization**, not of finding some dominating cycle: the latter construction can just take \(S=V(J)\). ([cgi.di.uoa.gr](https://cgi.di.uoa.gr/~sgk/teaching/grad/handouts/karp.pdf))

### Application to the 2026 Petersen-coloring counterexamples

The local routing table also handles graphs that are **not** made entirely of four-poles.

**Claim.** Both 52-vertex graphs of Goedgebeur et al. have a dominating cycle omitting at most three vertices. Their construction in Theorem 8 can likewise be carried out, for **every even \(n\ge60\)**, to give a cyclically 4-edge-connected cubic graph without a Petersen coloring having a dominating cycle of length at least \(n-3\). The coloring obstruction is theirs; the dominating-cycle conclusion is the addition here. ([arxiv.org](https://arxiv.org/abs/2608.10028v4))

**The 52-vertex graphs.** Delete the central vertex \(v\) in their Figures 7–8. Each of the three remaining pieces \(F_i\) contains two copies of \(W\). Using opposite pairings in both gives two disjoint paths spanning \(F_i\): one joins its two red terminals, the other its two blue terminals. The vertex that was adjacent to \(v\) lies on one of the paths. Because both blue terminals of \(F_i\) join the red terminals of \(F_{i+1}\), these paths make exactly three cycles \(Z_i\), with \(Z_i\) using blue in \(F_i\) and red in \(F_{i+1}\), indices modulo three. This works for either matching of the terminals, which accounts for both graphs. Inside either \(W\) of \(F_i\), the two passages belong to \(Z_{i-1}\) and \(Z_i\). Switch once in \(F_1\) and once in \(F_2\). The three cycles merge into one; the only omissions are \(v\) and two nonterminals in distinct blocks. They are independent. ([arxiv.org](https://arxiv.org/pdf/2608.10028v4))

**Why the bound survives expansion.** Here is a check of all four replacements \(M_1,\ldots,M_4\) in their Figure 9. Each realizes the outer pairing \(13\mid24\) with two spanning disjoint paths, and either other pairing with at most one omitted nonterminal. Label the corners of each displayed \(W\) by \(A,B,C,D\) clockwise from top left, with subscripts \(L,R\) for the left and right copies. In the table, the second column gives the corners reached from the four outer terminals, in order; the last column gives the remaining connections between copies. Degree-two vertices along a retained path are suppressed **only in the table**. ([arxiv.org](https://arxiv.org/pdf/2608.10028v4))

| Replacement | Corners reached from \(1,2,3,4\) | Connections |
|---|---|---|
| \(M_1\) | \(D_L,A_L,C_R,B_R\) | \(B_LA_R,\ C_LD_R\) |
| \(M_2\) | \(D_L,B_R,B_L,A_R\) | \(A_LC_R,\ C_LD_R\) |
| \(M_3\) | \(D_L,A_L,A_R,D_R\) | \(B_LC_R,\ C_LB_R\) |
| \(M_4\) | \(D_R,C_R,B_R,A_R\) | none |

For \(M_2\), omit the vertical edge between the two intermediate vertices; for \(M_3\), omit the edge between the two intermediate vertices in each horizontal row. This retains all vertices. For the less immediate \(M_4\) row, label the left octagon \(a,b,c,d,e,f,g,h\) clockwise from its top left, with chord \(hd\). Label the adjoining hexagon \(i,j,k,\ell,m',p\) in cyclic order, starting with its top horizontal edge \(ij\), left to right. The two paths
\[
a,h,d,c,b,i,p,m'
\qquad\text{and}\qquad
g,f,e,\ell,k,j
\]
cover all fourteen vertices outside \(W_R\) and extend terminals 2 and 4 to \(C_R\) and \(A_R\), respectively. ([arxiv.org](https://arxiv.org/pdf/2608.10028v4))

In every row, following opposite corners gives \(13\mid24\). Both resulting paths pass through the left copy in rows 1–3, and through the right copy in row 4. Changing the pairing at that shared copy therefore realizes either alternative outer pairing at cost one. This argument composes: if a displayed copy is itself expanded, use its spanning routing when the opposite pairing is requested, and pass the single allowed omission down to one constituent copy otherwise. The cost does **not** accumulate with depth.

Thus the two switches in the 52-vertex argument still cost at most two vertices in total after any sequence of these replacements at displayed copies. The central vertex is still the only other omission. Taking one initial replacement \(M_1,M_2,M_3,M_4\) gives orders \(60,62,64,66\), respectively; subsequent \(M_1\) replacements add eight, as in the cited Theorem 8. ([arxiv.org](https://arxiv.org/html/2608.10028v4))

**Remaining gap.** These arguments give Hamilton cycles in genuinely 4-connected, 4-regular line graphs. What makes them work is not 4-connectivity alone: it is the ability to join two cycles inside a specified block while omitting only a nonterminal vertex. A general cubic root need not have even one cyclic 4-edge-cut, let alone a decomposition with that routing property. I have no argument covering those roots, and hence no resolution of Matthews–Sumner. ([ris.utwente.nl](https://ris.utwente.nl/ws/files/6426370/sdarticle.pdf))