```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The general conjecture remains open, but I prove that a′(G) = Δ whenever Δ ≥ 100d and the vertices of degree greater than d induce a graph of maximum degree at most d.",
  "would_publish": true,
  "caveats": "This is a sufficient condition, not a bound for arbitrary graphs. The numerical constants are not claimed to be sharp.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Shuyi Chen, Danjun Huang, Qiaojun Shu, Acyclic (Δ + 2)-Edge Coloring of Toroidal Graphs Without Short Cycles, DOI: 10.3390/axioms15100717, Theorems 1 and 2",
    "Lefteris Kirousis, John Livieratos, Alexandros Singh, An improvement on the bound for the acyclic chromatic index, arXiv:2602.14859, Main Theorem",
    "Michelle Delcourt, Lina Li, Luke Postle, The Acyclic Edge Coloring Conjecture holds asymptotically, 2023 seminar announcement; manuscript listed as in preparation, no arXiv ID or DOI located",
    "Lefteris Kirousis, John Livieratos, Improved bounds for acyclic coloring parameters, arXiv:2202.13846v7, withdrawn",
    "Nevil Anto, Manu Basavaraju, Shashanka Kulamarva, Acyclic edge coloring of 3-sparse graphs, arXiv:2501.11281, DOI: 10.1016/j.disc.2026.115135, Theorem 1 and Corollary 1"
  ],
  "new_relative_to": "Anto–Basavaraju–Kulamarva give Δ+2 for all 3-sparse graphs and Δ+1 under an additional hypothesis. I obtain the exact value Δ for every 3-sparse graph with Δ ≥ 80, including the (3,Δ)-biregular case excluded by their Δ+1 theorem. A more general precolouring-extension result allows adjacent high-degree vertices."
}
```

## Phase 1 — Status as of November 30, 2026

**I found a post-review advance, but no general proof or counterexample.** On September 29, 2026, Chen, Huang and Shu published two new cases: every \(C_4\)-free toroidal graph satisfies the conjecture, as does every toroidal graph that is both \(C_5\)-free and \(K_4\)-free. These are Theorems 1 and 2 of their paper; neither requires large maximum degree. The conjecture itself dates to Remark 2 on p. 145 of Fiamčík’s **1978** paper. March 7, 2007 was the Open Problem Garden posting date. ([mdpi.com](https://www.mdpi.com/2075-1680/15/10/717))

For general graphs, the explicit bound in the Main Theorem of Kirousis–Livieratos–Singh is \(\lceil3.142(\Delta-1)\rceil+1\). The seemingly stronger \(2\Delta-1\) paper by Kirousis and Livieratos was **withdrawn on October 14, 2024**; the withdrawal identifies incorrect proofs of Lemmas 5 and 14. Delcourt–Li–Postle announced \((1+o(1))\Delta\), but Li’s publication list still describes the manuscript as in preparation. Even as announced, that result does not give the additive constant two. ([arxiv.org](https://arxiv.org/abs/2602.14859))

I searched both spellings of “acyclic edge colouring,” “acyclic chromatic index,” the key paper titles and arXiv IDs, and post-May-8 results citing the earlier work. I also searched for model-credited proofs and checked the `openai/math` overview. A November 12 formal-conjectures pull request adds the conjecture statement and the known subcubic case, not a proof of the general case. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

## Phase 2 — An optimal colouring when high-degree vertices have few high-degree neighbours

Let \(X_d=\{v:\deg_G(v)>d\}\). My partial result is
\[
\boxed{\qquad \Delta\ge100d,\quad \Delta(G[X_d])\le d
       \quad\Longrightarrow\quad a'(G)=\Delta.\qquad} \tag{1}
\]
There is no surface or girth assumption. If \(X_d\) is independent—that is, every edge has an endpoint of degree at most \(d\)—the argument gives the better threshold \(\Delta\ge40(d-1)\) for \(d\ge2\).

In particular, **every 3-sparse graph with \(\Delta\ge80\) has acyclic chromatic index exactly \(\Delta\)**. Anto–Basavaraju–Kulamarva’s Theorem 1 gives \(\Delta+1\) for connected 3-sparse graphs having an edge \(uv\) with \(\deg(u)+\deg(v)<\Delta+3\); their Corollary 1 gives \(\Delta+2\) without this hypothesis. The improvement here includes all the \((3,\Delta)\)-biregular graphs, not just a particular complete bipartite graph. For comparison, the exact result for **2**-sparse graphs with \(\Delta\ge3\) was already known by Wang–Zhang, Theorem 5.1. ([arxiv.org](https://arxiv.org/abs/2501.11281))

### Extension theorem

Let \(G\) be a finite simple graph, \(V(G)=X\mathbin{\dot\cup}Y\), and \(H=G[X]\). Let \(d\ge1\) and \(q\ge\max\{\Delta(G),100d\}\) be integers. Suppose that

1. \(\deg_G(y)\le d\) for every \(y\in Y\);
2. \(\deg_H(x)\le d\) for every \(x\in X\) having a neighbour in \(Y\).

Then **every** acyclic edge-colouring of \(H\) from the palette \([q]\) extends to an acyclic edge-colouring of \(G\) from the same palette. In particular, the colours on \(H\) never need to be changed. There is no degree restriction within \(H\) on vertices not touching \(Y\), apart from \(\Delta(G)\le q\).

To deduce (1), take \(q=\Delta\) and \(X=X_d\). Since \(\Delta(H)\le d\), an initial colouring of \(H\) exists by the Esperet–Parreau \(4\Delta(H)-4\) bound when \(\Delta(H)\ge2\); a matching or an edgeless graph is immediate. The reverse inequality \(a'(G)\ge\Delta\) follows at a vertex of degree \(\Delta\). ([arxiv.org](https://arxiv.org/abs/1206.1535v3))

### Proof of the extension theorem

Call the edges outside \(H\) **new edges**. At each \(x\in X\) touching \(Y\), assign colours to its new edges by a uniform random injection into the colours not used at \(x\) in \(H\). This is possible because \(q\ge\deg_G(x)\). Give each edge of \(G[Y]\) an independent uniform colour from \([q]\). All these choices are independent across blocks: one block for each such \(x\), and one singleton block for each edge of \(G[Y]\). Properness at \(X\) is automatic.

An injection can be padded with dummy positions to make a uniform permutation. In a block, a **row** means a position and a **column** means a colour; columns in different blocks are distinct. We use the permutation form of the lopsided local lemma: for events specifying individual permutation entries, join two events if they share a row or a column in the same block. It suffices to find \(0<w_B<1\) with
\[
\Pr(B)\le w_B\prod_{F\sim B,\ F\ne B}(1-w_F).
\tag{2}
\]
This is the criterion in Harris–Srinivasan, Theorem 1.1. Random injections at vertices have previously been used for acyclic edge-colouring; the point here is to count a cycle by its **number of new edges**, irrespective of the lengths of its precoloured portions. ([cims.nyu.edu](https://cims.nyu.edu/~regev/toc/articles/v013a017/v013a017.pdf))

Use the following bad events, discarding impossible specifications:

- two specified edges at a vertex of \(Y\) both receive a specified colour;
- a specified simple even cycle meeting \(Y\) receives a specified alternating pattern in two distinct colours, consistent with the colouring of \(H\).

Avoiding these events suffices. Write \(m=m(B)\) for the number of new edges specified by \(B\). It is two for a collision and at least two for a cycle, since both cycle edges at any vertex of \(Y\) are new. An event specifies at most two entries in each block. Each nonsingleton block has at least \(q-d\) available colours, so, even for the second prescribed entry, the probability factor is at most \(1/(q-d-1)\). Set
\[
D=q-d-1,\qquad a=\frac43,\qquad b=\frac{aq}{D},\qquad r=\frac dq.
\]
Then \(r\le1/100\), \(b^2<2\), and
\[
w_B:=a^m\Pr(B)\le (b/q)^m.
\]

**Counting cycles through a new edge.** Fix a new edge \(e\), its proposed colour \(\alpha\), and the other colour \(\beta\). Orient \(e\) towards an endpoint in \(Y\), choosing one direction once and for all if both endpoints belong to \(Y\).

In tracing a proposed alternating cycle, whenever the next required colour is present on an \(H\)-edge at the current vertex, that edge is forced: no new edge there can use that colour. The forced traversal ends, since the \(\alpha,\beta\) subgraph of \(H\) is a linear forest. Thus there is no choice of where to leave a precoloured alternating path.

After \(e\), only the next \(m-2\) new edges need to be chosen. Indeed, tracing backwards from the tail of \(e\) through its forced precoloured segment determines one endpoint of the last new edge. The forward trace determines its other endpoint, and simplicity gives at most one edge between them.

The first free choice starts in \(Y\), with at most \(d\) options. Any two consecutive free choices have at most \(dq\) options together: if the first starts in \(Y\), its branching is at most \(d\); if it starts in \(X\), the chosen new edge ends in \(Y\), so the *second* branching is at most \(d\). The other branching is at most \(q\). Consequently the number \(N_m\) of completions for the fixed \(e,\alpha,\beta\) satisfies
\[
N_{2k}\le(dq)^{k-1},\qquad
N_{2k+1}\le d(dq)^{k-1}\qquad(k\ge1).
\tag{3}
\]

**Weight at a row or column.** Fix one row or one column. At most \(2dq\) collision events use it: for a row there are at most \(2d\) other edges at its \(Y\)-endpoints and \(q\) colours; for a column there are at most \(q\) possible rows and \(2d\) choices of the other edge.

For cycles there are at most \(q^2\) initial choices of \(e,\alpha,\beta\) using the fixed row or column. A row fixes \(e\); a column fixes \(\alpha\) and allows at most \(q\) choices of \(e\). There is an essential saving for \(m=2\). Such a cycle has just one vertex in \(Y\), and the two new edges join it to \(X\). At the \(X\)-endpoint of \(e\), the other colour \(\beta\) must already occur in \(H\), so it has at most \(d\) choices. Thus at most \(qd\) events with \(m=2\) of cycle type use the fixed row or column, by \(N_2\le1\).

It follows from (3) that the sum \(S\) of bad-event weights at any one row or column satisfies
\[
\begin{aligned}
S
&\le 2b^2r+b^2r
   +\sum_{k\ge2}b^{2k}r^{k-1}
   +\sum_{k\ge1}b^{2k+1}r^k\\
&=3b^2r+\frac{(b^4+b^3)r}{1-b^2r}
 <\frac6{100}+\frac7{98}<\frac2{15}.
\end{aligned}
\]
An event \(B\) uses at most \(2m\) rows and columns in total. Assign each neighbour of \(B\) to one row or column it shares with \(B\). The product of \(1-w_F\) in any one group is at least \(1-\sum_F w_F\ge1-S\). Therefore
\[
\prod_{F\sim B,\ F\ne B}(1-w_F)
\ge(1-S)^{2m}
>\left(\frac{13}{15}\right)^{2m}
>\left(\frac34\right)^m.
\]
This proves (2) and hence proves the extension theorem. \(\square\)

### Sharper threshold when \(X_d\) is independent

Take \(X=X_d\), \(q=\Delta\ge40(d-1)\), \(d\ge2\), and put \(s=(d-1)/q\). Now \(H\) has no edges. There are no cycle events with \(m=2\) or with odd \(m\). For a cycle of length \(2k\), the paired branching bound improves to \(((d-1)(q-1))^{k-1}\), since the trace cannot immediately reverse an edge. Each alternating assignment has probability at most \([q(q-1)]^{-k}\): two entries at one block contribute \(1/[q(q-1)]\), and two entries in distinct singleton occurrences contribute \(1/q^2\). There are at most \(q(q-1)\) initial choices at a fixed row or column. The total **cycle** weight there is consequently at most
\[
T=\sum_{k\ge2}a^{2k}s^{k-1}
  =\frac{a^4s}{1-a^2s}.
\]

For an \(X\)-block, each edge has only one \(Y\)-endpoint, so collision events add at most \(a^2s\) at each row or column. For a \(Y\!-\!Y\) edge they add at most \(2a^2s\) at its row, and its column need not be counted: every event using that singleton block already shares its one real row. At \(s\le1/40\) and \(a=4/3\),
\[
T+a^2s<\frac2{15},\qquad T+2a^2s<\frac14.
\]
Thus each \(X\!-\!Y\) edge contributes a lower bound \((1-2/15)^2>3/4\) to the neighbourhood product, and each \(Y\!-\!Y\) edge contributes at least \(3/4\). This again gives (2), proving the threshold \(40(d-1)\) and, at \(d=3\), the asserted threshold **80**.

The proof also gives an expected-polynomial-time construction for \(q=\Delta\). Harris–Srinivasan’s swapping algorithm resamples an event \(B\) at most \(w_B/(1-w_B)\) times in expectation. The row-weight bounds above give \(\sum_B w_B=O(|E(G)|)\), with every weight below \(1/4\). A violated event can be found without listing cycles: first check for a collision, and, if the colouring is proper, test each two-colour subgraph for a cycle. ([cims.nyu.edu](https://cims.nyu.edu/~regev/toc/articles/v013a017/v013a017.pdf))

**What remains open.** For \(\Delta\ge100\), (1) implies that any counterexample must have a vertex with more than \(\lfloor\Delta/100\rfloor\) neighbours that themselves have degree greater than \(\lfloor\Delta/100\rfloor\). The argument does not handle a graph in which all vertices have degree \(\Delta\): there is then no low-degree endpoint to supply the factor \(d\) in (3). It therefore yields an exact result for the stated classes, but no general \(\Delta+2\) bound.