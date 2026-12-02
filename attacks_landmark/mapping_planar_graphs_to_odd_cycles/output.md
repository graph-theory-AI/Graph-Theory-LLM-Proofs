```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "At the missing odd girth 4k+1, any planar counterexample must contain k+3 pairwise edge-disjoint cycles of length 4k+1, and not all cycles of that length can be pairwise at distance at least 4k+2.",
  "would_publish": true,
  "caveats": "The unrestricted conjecture remains open. The partial results use a boundary-correction theorem from a November 2026 preprint; no optimality is claimed for the packing or distance thresholds.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Reza Naserasr, Jaeger conjecture and Jaeger-Zhang conjecture, arXiv:2611.08862v1, Corollary 5 and Section 7.2",
    "Amir Jafari, The Modular Nash–Williams Theorem, arXiv:2610.07034v4, Theorem 20",
    "Eun-Kyung Cho, Ilkyoo Choi, Boram Park, Mark Siggers, Obstructions for Homomorphisms to Odd Cycles in Series-Parallel Graphs, DOI:10.1002/jgt.70114",
    "Daniel W. Cranston, Jiaao Li, Zhouningxin Wang, Chunyan Wei, Planar Graphs with Homomorphisms to the 9-cycle, arXiv:2402.02689"
  ],
  "new_relative_to": "Naserasr's Corollary 5 handles odd girth at least 4k+3. The results below allow odd girth 4k+1 under a packing, separation, or transversal condition on just the cycles of length 4k+1, with no restriction on the number of longer odd cycles."
}
```

## Phase 1 — Status as of November 30, 2026

**The conjecture has advanced, but I found no resolution.** On November 6, 2026, Reza Naserasr posted *Jaeger conjecture and Jaeger-Zhang conjecture*. Corollary 5 proves that **odd girth at least \(4k+3\)** suffices for a planar graph to map to \(C_{2k+1}\). Section 7.2 explicitly leaves odd girth \(4k+1\) open for \(k\ge2\). Thus ordinary girth \(4k+2\) now suffices, and every counterexample to the question as posed would have odd girth **exactly** \(4k+1\). For \(C_7\) and \(C_9\), the new sufficient odd girths are 15 and 19, respectively, versus the previous 17 and 23. ([arxiv.org](https://arxiv.org/abs/2611.08862v1))

The underlying flow advance is Amir Jafari’s *The Modular Nash–Williams Theorem*, arXiv:2610.07034v4, Theorem 20: edge-connectivity \(4k+2\) suffices even for a circular flow number **strictly below** \(2+1/k\). Both Jafari and Naserasr acknowledge ChatGPT assistance. The nonplanar counterexamples to the unrestricted flow conjecture do not settle the planar question. ([arxiv.org](https://arxiv.org/pdf/2610.07034))

I searched under both the homomorphism and modular-orientation formulations, the titles and authors of the earlier density papers, and the November preprints. I also checked the `openai/math` overview. A separate 2026 result by Cho, Choi, Park and Siggers characterizes critical **series-parallel** graphs; it is not a resolution for planar graphs. I did not find the packing or separation statements below in these sources. ([onlinelibrary.wiley.com](https://onlinelibrary.wiley.com/doi/10.1002/jgt.70114))

## Phase 2 — A partial result at the missing girth

Write
\[
p=2k+1,\qquad g=2p-1=4k+1.
\]

**Theorem.** Let \(k\ge2\), and let \(G\) be a finite planar graph of odd girth at least \(g\). Each of the following conditions suffices for \(G\to C_p\):

1. \(G\) has no \(k+3\) pairwise **edge-disjoint** \(g\)-cycles.
2. Every two distinct \(g\)-cycles are at graph distance at least \(g+1\).
3. Some set of at most two vertices meets every \(g\)-cycle.

The third condition requires only that deleting the two vertices **raise the odd girth**, not that it make the graph bipartite. The second condition allows an unbounded packing of \(g\)-cycles. A further consequence of the proof is that any counterexample has at least
\[
\boxed{8k^2+18k-3\text{ vertices}.}
\]
In particular, a girth-eight counterexample for \(C_5\) needs at least **65 vertices** and **five edge-disjoint 9-cycles**.

### 1. A marked-cut lemma

For a multigraph \(H\), write \(d(X)=|\delta_H(X)|\). A cut *splits* \(R\subseteq V(H)\) if both shores meet \(R\). The boundary of an orientation is outdegree minus indegree.

**Lemma.** Let \(p\ge3\) be odd. Suppose every odd cut of \(H\) has size at least \(2p-1\), and there is a set \(R\) of at most \(2p+7\) vertices such that every cut of size \(2p-1\) splits \(R\). Then \(H\) has an orientation with boundary zero modulo \(p\).

The point of marking vertices is that cuts of the exceptional size can then be tracked through splittings and contractions. The proof does not require \(H\) to be planar.

**Two orientation facts.** Let \(F\) be connected and loopless with at least two vertices, and let \(\tau(F)\) be its fractional spanning-tree packing number. For any \(\beta:V(F)\to\mathbb Z_p\) of sum zero, there is a real assignment \(u\) on reference-oriented edges whose boundary \(b=\partial u\) satisfies
\[
 b(v)\equiv\beta(v)\pmod p,\qquad
 b(v)\equiv\deg_F(v)\pmod 2,\qquad
 |u(e)|\le \frac p{\tau(F)}. \tag{1}
\]
Indeed, choose an integer \(a(v)\) in the two indicated residue classes. Then \(\sum_v a(v)\) is divisible by \(2p\). Apply Naserasr’s Corollary 13 to the boundary prescription \(a/(2p)\) modulo one, using a normalized maximum fractional tree packing, and multiply the resulting assignment by \(2p\). In particular \(b\) is integral and has sum zero. ([arxiv.org](https://arxiv.org/pdf/2611.08862))

The second fact is the boundary cut criterion: such an integral \(b\) is the **exact** boundary of an orientation if \(|b(X)|\le d_F(X)\) for every bond, that is, every cut with both shores connected. This is Jafari’s Lemma 16. The useful rounding observation is that \(b(X)\equiv d_F(X)\pmod2\), so a strict bound \(|b(X)|<d_F(X)+2\) suffices. ([arxiv.org](https://arxiv.org/pdf/2610.07034))

**Proof of the marked-cut lemma.** Take a counterexample minimizing \(|V(H)|+|E(H)|\). Delete loops, which have no effect. We may assume \(H\) connected: the hypotheses pass to a component with its inherited marks. In particular, if a cut in that component does not split its marks, take the shore containing no marks as a vertex set of the full graph.

Put
\[
 s(X)=\mathbf1_{\{\delta(X)\text{ splits }R\}},\qquad D(X)=d(X)+2s(X).
\]
The cut hypothesis is precisely
\[
 D(X)\ge 2p+1\quad\text{whenever }d(X)\text{ is odd}. \tag{2}
\]
Here \(s\) is symmetric and submodular: it is the cut indicator of the single hyperedge \(R\). In particular it also satisfies
\[
 s(A)+s(B)\ge s(A\setminus B)+s(B\setminus A).
\]

**Eliminating even-degree vertices.** A degree-two vertex \(z\) can be suppressed, transferring its mark, if any, to one neighbor. The new cuts lift to old cuts of the same size and mark status by putting \(z\) with that neighbor. An orientation lifts by directing the suppressed path consistently; two parallel edges to the same neighbor can instead be directed oppositely.

Now suppose \(z\) has even degree at least four. Call \(A\) tight if \(d(A)\) is odd and \(D(A)=2p+1\). Splitting \(zx,zy\) into \(xy\) preserves all cut parities and reduces a cut size by two only when it separates \(z\) from both \(x,y\). Thus the split is admissible unless a tight set avoiding \(z\) contains both neighbors.

Fix an incident edge \(zx\). If tight sets \(A,B\) both contain \(x\) and avoid \(z\), then \(A\cup B\) is tight. To see this, if \(d(A\cap B)\) were even, both differences would be odd cuts, and
\[
 D(A)+D(B)\ \ge\ D(A\setminus B)+D(B\setminus A)+2.
\]
The extra two comes from the edge \(xz\) in the ordinary cut identity. This contradicts (2). Hence the intersection and union are both odd, and submodularity and (2) force equality for the union.

If there is no tight set containing \(x\) and avoiding \(z\), pair \(zx\) with any other incident edge. Otherwise take a maximal such set \(A\). It cannot contain all neighbors of \(z\): then \(A\cup\{z\}\) would still define an odd cut, but
\[
 D(A\cup\{z\})\le D(A)-\deg(z)+2<D(A).
\]
Choose a neighbor \(y\notin A\). The union property proves that \(zx,zy\) is admissible. The smaller graph has an orientation by minimality, which lifts along \(xzy\); a loop formed in the split is harmless. This contradiction eliminates every positive even degree.

**Finding a dense subgraph.** Write \(n=|V(H)|\), \(m=|E(H)|\), \(r=|R|\). All degrees are now odd, so \(n\) is even. The two-vertex case is immediate: at least \(2p-1\) parallel edges are available, and their directions can realize any residue at one endpoint. Thus \(n\ge4\).

Every vertex has degree at least \(2p-1\); an unmarked vertex has degree at least \(2p+1\). Consequently the integer deficit \(L=p(n-1)-m\) satisfies
\[
 L\le n/2-p,\qquad L\le r-p-n/2,\qquad
 2L\le r-2p\le7.
\]
In particular \(L\le3\).

Choose a vertex set \(S\), \(|S|=h\ge2\), maximizing
\[
 \rho=\frac{|E(H[S])|}{h-1},
\]
and put \(F=H[S]\), \(M=|E(F)|\). For every partition of \(S\) into \(j\) parts, at most \(\rho(h-j)\) edges are internal to the parts. Thus at least \(\rho(j-1)\) cross, and the fractional tree-packing partition formula gives \(\tau(F)=\rho\), with equality witnessed by the singleton partition. In particular \(F\) is connected. ([arxiv.org](https://arxiv.org/pdf/2610.07034))

If \(F\) can realize **every** sum-zero boundary modulo \(p\), it is reducible: contract it, carrying the marks to their images. Condition (2) survives contraction. An orientation of the quotient prescribes residual boundaries on \(F\) whose sum is zero modulo \(p\), so it extends. This also works when \(F=H\), with zero prescription.

If \(h=2\), then \(M\ge m/(n-1)\ge p-1\), and \(M\) parallel edges realize all residues since \(2\) is invertible modulo \(p\). For \(h\ge3\), observe that
\[
 p(h-1)-M\le 3\,\frac{h-1}{n-1}.
\]
Unless \(h=n\) and \(L=3\), the integer on the left is at most two. Apply (1) to any prescribed \(\beta\) on \(F\). We get \(|u(e)|\le1+2/M\). Every bond of \(F\) has size \(c<M\), since at least one of its two connected shores contains an edge. Hence on each such cut
\[
 |b(X)|\le c(1+2/M)<c+2 .
\]
The boundary cut criterion gives the required orientation. This is the density-and-parity argument of Jafari’s Lemma 17, here with odd modulus \(p\). ([arxiv.org](https://arxiv.org/pdf/2610.07034))

**The deficit-three case.** It remains that \(F=H\) and \(L=3\). The two deficit bounds give
\[
 2p+6\le n\le 2p+8,\qquad
 2m-(2p-1)n=n-2p-6\le2 .
\]
Thus every degree is at most \(2p+1\). Apply (1) with \(\beta=0\) and put
\[
 \lambda=\frac{p(n-1)}m=1+\frac3m.
\]
Every \(b(v)\) is an odd multiple of \(p\), and
\[
 |b(v)|\le\lambda(2p+1)<3p
\]
since \(m>12\) and \(p\ge3\). Therefore \(b(v)\in\{-p,p\}\). As the total is zero, \(|b(X)|\le pn/2\) for every \(X\). Combining this with \(|b(X)|\le\lambda d(X)\) gives
\[
 |b(X)|-d(X)
 \le (1-\lambda^{-1})|b(X)|
 \le \frac{3n}{2(n-1)}<2.
\]
Parity again gives all the orientation inequalities. This disposes of the last case and proves the lemma. \(\square\)

### 2. From marked cuts to edge-disjoint shortest cycles

Fix a plane embedding of a connected \(G\), and let \(H=G^*\). Odd girth at least \(g\) means every odd cut of \(H\) has size at least \(g\): its primal edges form an even subgraph and therefore contain an odd cycle if their total number is odd. At size exactly \(g\), the cut consists of the dual edges of a **single** \(g\)-cycle. A zero-boundary orientation modulo \(p\) in \(H\) gives a homomorphism \(G\to C_p\) by plane duality. ([arxiv.org](https://arxiv.org/pdf/2402.02689))

It follows from the lemma that **\(4k+9\) marked faces suffice** if every \(g\)-cycle has a marked face on each side. To deduce the packing assertion, consider the inclusion-minimal vertex sets \(A\subset V(H)\) with \(d(A)=g\), considering shores on both sides of cuts. Call these sets *minimal shores*.

Distinct minimal shores are disjoint. Indeed, if \(A,B\) overlap, neither contains the other. If \(d(A\cap B)\) is odd, then \(d(A\cup B)\) is odd, and submodularity forces \(d(A\cap B)=g\), contradicting minimality. If it is even, both differences are odd and
\[
 2g=d(A)+d(B)\ge d(A\setminus B)+d(B\setminus A)\ge2g,
\]
again contradicting minimality.

One vertex from each minimal shore therefore gives a set of marks splitting every size-\(g\) cut: each of its two shores contains a minimal shore. So a counterexample has at least \(4k+10\) minimal shores. Each is connected, since a disconnected shore of an odd cut of minimum odd size would have an odd component cut already using all \(g\) edges, leaving no edge for its other components.

Contract each minimal shore and consider the simple planar adjacency graph on the contracted vertices. By the Four-Colour Theorem it has an independent set of size at least
\[
 \left\lceil\frac{4k+10}{4}\right\rceil=k+3.
\]
The cuts of these independent shores are pairwise edge-disjoint: a shared edge would join two of the shores. Their primal \(g\)-cycles give the claimed packing. This proves condition 1. ([lix.polytechnique.fr](https://www.lix.polytechnique.fr/~werner/PI-4C/robertson.pdf))

There is also a size consequence without using four-colouring. All odd-degree vertices of \(H\) together split every odd cut, by the degree-sum identity on each shore. Thus a connected counterexample must have at least \(4k+10\) odd faces in **every** embedding. Every odd facial walk has length at least \(4k+1\), and every other face has length at least two. Euler’s formula now gives
\[
 |V(G)|=2+\frac12\sum_f\bigl(|\partial f|-2\bigr)
 \ge 2+\frac{(4k-1)(4k+10)}2
 =8k^2+18k-3.
\]

### 3. Separated cycles and two-vertex transversals

For the other two cases, the useful feature of Naserasr’s signed boundary theorem is that it permits **nonuniform edge lengths**. The following criterion makes the rounding step explicit.

**Weighted criterion.** Suppose a connected plane graph has positive rational edge weights \(w\) such that
\[
 \begin{aligned}
  w(C)&\ge 2p &&\text{for every odd cycle }C,\\
  w(C)&\le |C|+2 &&\text{for every simple cycle }C.
 \end{aligned} \tag{3}
\]
Then \(G\to C_p\).

To prove this, discard loops in the dual \(H\), choose a common denominator \(N\), and replace each dual edge \(e\) by \(Nw(e)\) parallel copies, precisely one of them negative. A negative cut of this signed graph comes from an odd cut in \(H\). Its primal edges contain an odd cycle, so its size after replacement is at least \(2pN\). By Naserasr’s Theorem 16 there is a real assignment on the copies with absolute values **strictly** below \(1/(2pN)\) and boundary congruent modulo one to half the negative degree at each vertex. Orient the copies consistently for reference, sum their assignments in each bundle, and multiply by \(2p\). This gives an assignment \(u\) on \(H\) with
\[
 |u(e)|<w(e),\qquad b(v):=\partial u(v)\equiv p\deg_H(v)\pmod{2p}.
\]
On a dual bond corresponding to \(C\), we have \(|b(X)|<w(C)\le |C|+2\). The parity of \(b(X)\) is that of \(|C|\). The boundary cut criterion thus realizes \(b\) by an orientation, and \(b\) is zero modulo \(p\). This proves (3). ([arxiv.org](https://arxiv.org/pdf/2611.08862))

**Separated \(g\)-cycles.** Give edges on a \(g\)-cycle weight \((g+1)/g\), and all other edges weight \((g+1)/(g+2)\). Every odd cycle has weight at least \(g+1=2p\): it either has length \(g\) or length at least \(g+2\).

Consider a simple cycle \(C\) using edges from \(t\) distinct \(g\)-cycles. If \(t\le1\), its total weight exceeds its length by at most one. If \(t\ge2\), it uses at most \(t(g-1)\) edges of the larger weight, since it cannot contain an entire \(g\)-cycle. In the cyclic order along \(C\), there are at least \(t\) transitions between edges belonging to different \(g\)-cycles. Each intervening segment uses only the smaller weight and has length at least \(g+1\) by separation. Consequently
\[
 w(C)-|C|
 \le t\left(\frac{g-1}{g}-\frac{g+1}{g+2}\right)<0.
\]
This verifies (3) and proves condition 2.

**Two-vertex transversal.** If \(S\) meets every \(g\)-cycle and \(|S|\le2\), set
\[
 w(uv)=1+\tfrac12\bigl(\mathbf1_{u\in S}+\mathbf1_{v\in S}\bigr).
\]
For every simple cycle, \(w(C)=|C|+|V(C)\cap S|\). A \(g\)-cycle therefore gains at least one, every longer odd cycle already has length at least \(2p\), and no cycle gains more than two. Again (3) applies. Disconnected graphs are handled componentwise. \(\square\)

The remaining gap is the case of many interacting shortest odd cycles. The argument shows that they must be numerous enough to yield a large edge-disjoint packing, yet some must be close together; it does not rule out that combination.