```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Reed's bound holds for every graph obtained by substituting arbitrary nonempty graphs for the vertices of a connected line graph on at least two vertices; in particular, it holds for every odd-hole expansion.",
  "would_publish": true,
  "caveats": "This does not resolve the conjecture for general graphs. The proof of the special case does not rely on either of the 2026 preprint claims discussed below.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Lizhong Chen, The Borodin–Kostochka inequality from degree 750, arXiv:2611.05423v3",
    "OpenAI, Correspondence coloring graphs with a forbidden clique, OpenAI Math Release preprint, October 5, 2026 (no arXiv ID or DOI located)",
    "Ken-ichi Kawarabayashi and Lucas Picasarri-Arrieta, An analogue of Reed's conjecture for digraphs, arXiv:2407.05827v5",
    "Eoin Hurley, Rémi de Joannis de Verclos and Ross J. Kang, An improved procedure for colouring graphs of bounded local density, DOI:10.19086/aic.2022.7",
    "Andrew D. King, Bruce A. Reed and Adrian R. Vetta, An upper bound for the chromatic number of line graphs, DOI:10.1016/j.ejc.2007.04.014",
    "Jean-Luc Fouquet and Jean-Marie Vanherpe, Reed's Conjecture on hole expansions, arXiv:1205.0731"
  ],
  "new_relative_to": "Theorem 26 of Fouquet–Vanherpe gives Reed's bound plus one for arbitrary odd-hole expansions. The proof below removes that extra colour without restrictions on the bags, and extends the result from odd holes to all nontrivial connected line-graph bases."
}
```

## Phase 1 — Status as of November 30, 2026

**I found no proof or disproof for general graphs.** I searched for the conjecture by name and by its three parameters, for papers citing the sparse-neighbourhood bounds, for the odd-hole expansion case, and for AI-produced results in `openai/math` and on arXiv. A recent citing paper, the November 19 revision of Kawarabayashi–Picasarri-Arrieta, still states the undirected problem as Conjecture 1.1; its new theorem concerns a directed analogue. ([arxiv.org](https://arxiv.org/pdf/2407.05827v5))

Two post-review results are relevant:

- **Near the maximum degree:** Theorem 1.1 of Lizhong Chen’s preprint, revised November 23, states that \(\chi\le\max\{\omega,\Delta-1\}\) for \(\Delta\ge750\). This implies the requested bound when \(\Delta\ge750\) and \(\omega\ge\Delta-4\), but not for unrestricted \(\omega\). The paper credits GPT-6 Astra for assistance. ([arxiv.org](https://arxiv.org/abs/2611.05423v3))
- **For fixed forbidden cliques:** Theorem 1.1 of OpenAI’s October 5 manuscript claims \(\chi_{\mathrm{DP}}=O_r(\Delta/\log\Delta)\) for \(K_r\)-free graphs, for each fixed \(r\ge4\). This improves the rate in a regime where earlier \(o(\Delta)\) bounds already implied Reed’s inequality for sufficiently large \(\Delta\). The constants depend on \(r\); this is not a uniform result for Reed’s conjecture. ([github.com](https://github.com/openai/math/tree/main/preprints/Correspondence-Coloring-Graphs-with-a-Forbidden-Clique-October-5-2026))

The review’s \(0.119\) coefficient is indeed the one in Hurley–de Joannis de Verclos–Kang, Theorem 1.10. Their Remark 3.1 records a qualification: the proof uses a claimed Delcourt–Postle result, and the alternative input from Kelly–Postle gives \(0.113\). ([arxiv.org](https://arxiv.org/pdf/2007.07874v3))

## Phase 2 — Reed’s bound for expansions of line graphs

Write \(R(X)=(\Delta(X)+1+\omega(X))/2\), **without** rounding. An *expansion* of \(H\) replaces each vertex \(x\) by a nonempty graph \(B_x\), its *bag*. Two distinct bags are completely joined if their indices are adjacent in \(H\), and anticomplete otherwise.

**Theorem.** If \(H\) is a connected line graph of a loopless multigraph and \(|V(H)|\ge2\), then every expansion \(G\) of \(H\) satisfies
\[
\chi(G)\le \lceil R(G)\rceil.
\]
There is no hypothesis on the chromatic numbers, clique numbers, or internal structure of the bags.

In particular, take \(H=L(C_{2s+1})=C_{2s+1}\), \(s\ge2\). This gives the exact conjectured bound for **all odd-hole expansions**. Fouquet–Vanherpe proved the exact bound in several cases, including \(C_5\), but their unrestricted Theorem 26 has an additive one. The distinction from the known line-graph theorem also matters: a bag containing three independent vertices, together with any vertex of a neighbouring bag, already gives an induced claw. ([arxiv.org](https://arxiv.org/abs/1205.0731))

### Proof

We use Rabern’s **unrounded join bound**: if \(J\) is the join of two nonempty graphs, then \(\chi(J)\le R(J)\). The absence of a ceiling here will supply one extra colour at the end of the proof. ([landon.github.io](https://landon.github.io/graphdata/Papers/A%20Note%20On%20Reed%27s%20Conjecture.pdf))

We may work with a connected **simple** root graph \(F\): if the original root has parallel edges, merge their bags into a single bag, taking their join. This does not change \(G\). If only one root edge remains, \(G\) itself was a nontrivial join and Rabern’s bound finishes the proof. Thus assume \(F\) has at least two edges.

For \(e\in E(F)\), put
\[
a_e=\chi(B_e),\qquad n_e=|V(B_e)|,\qquad
w_e=\omega(B_e),\qquad d_e=\Delta(B_e).
\]
Replace \(e\) by \(a_e\) parallel edges to form a multigraph \(M\). Then
\[
\chi(G)=\chi'(M).
\]
Indeed, edge-colouring \(M\) assigns each bag a palette of the required size, disjoint from the palettes of incident bags. Conversely, from any colouring of \(G\), choose \(a_e\) of the colours used on each \(B_e\) and assign them to the copies of \(e\).

Set \(r=R(G)\) and \(k=\lceil r\rceil\). We will bound the degree and odd-set obstructions to edge-colouring \(M\) in terms of \(r\), the parameter of the **original expansion**.

**1. Cliques and stars.** If \(S\) is a set of at least two pairwise incident edges of \(F\), its bags induce a nontrivial join \(J\). Hence
\[
\sum_{e\in S}a_e=\chi(J)\le R(J)\le r.
\]
For a singleton \(S\), extend it by one incident edge; this is possible because \(F\) is connected and has at least two edges. Every clique of \(L(M)\) is supported on a pairwise incident set of root edges. Consequently
\[
\omega(L(M))\le r,\qquad \Delta(M)\le r. \tag{1}
\]

**2. The cycle estimate.** The key inequality is that every simple cycle \(C\) of \(F\) of length \(\ell\ge5\) satisfies
\[
\sum_{v\in V(C)}d_M(v)\le \frac{4\ell}{5}r\le(\ell-1)r. \tag{2}
\]
Thus, compared with applying (1) at every vertex of the cycle, we save at least one full \(r\).

To prove it, note that \(d_e+1\ge a_e\) and \(n_e+w_e\ge2a_e\). For the latter, the singleton colour classes in an optimal colouring form a clique, and all other classes have at least two vertices.

For each \(f\notin E(C)\), let \(b_f\) be the number of its endpoints on \(C\). Sum the closed-neighbourhood sizes of one maximum-internal-degree vertex from each cycle bag. Also, at each cycle vertex, take the clique obtained by joining a maximum clique from every incident bag. These two counts give
\[
\begin{aligned}
\ell(\Delta(G)+1)
&\ge \sum_{e\in E(C)}(d_e+1+2n_e)
   +2\sum_{f\notin E(C)}b_fn_f,\\
\ell\omega(G)
&\ge 2\sum_{e\in E(C)}w_e
   +\sum_{f\notin E(C)}b_fw_f .
\end{aligned}
\]
In the first count, an off-cycle edge meets two cycle edges per endpoint on \(C\); for a chord these four cycle edges are distinct because \(F\) is simple.

Each cycle bag contributes at least \(5a_e\) to the sum of the two bounds. Each off-cycle bag contributes at least \(3b_fa_f\), since \(2n_f+w_f\ge3a_f\). Therefore
\[
2\ell r
\ge 5\sum_{e\in E(C)}a_e+3\sum_{f\notin E(C)}b_fa_f
\ge \frac52\sum_{v\in V(C)}d_M(v).
\]
This proves (2).

**3. Odd sets.** For every odd \(U\subseteq V(M)\) with \(|U|\ge3\), we claim
\[
2|E(M[U])|\le (|U|-1)r, \tag{3}
\]
where edges are counted with multiplicity.

If \(F[U]\) contains an odd cycle \(C\) of length at least five, apply (2) to its vertices and (1) to the remaining vertices of \(U\). Their total degree in \(M\) is at most \((|U|-1)r\), which proves (3).

Otherwise \(M[U]\) has no odd cycle of length at least five. By the line-perfect graph characterization, \(L(M[U])\) is perfect. Its clique number is at most \(r\) by (1), so \(M[U]\) is the union of at most \(\lfloor r\rfloor\) matchings. Each has at most \((|U|-1)/2\) edges. This proves (3) in the other case as well. ([link.springer.com](https://link.springer.com/article/10.1007/BF01593791))

**4. The extra colour in Goldberg–Seymour.** The Goldberg–Seymour theorem bounds the chromatic index by the maximum of the rounded-up odd-set density and the maximum degree **plus one**. Equation (3) controls the first term. For the second, (1) alone is one colour short when \(\Delta(M)=k\). ([link.springer.com](https://link.springer.com/article/10.1007/s10878-025-01348-6))

Repeatedly remove vertices with at most one distinct neighbour, deleting the entire incident parallel bundle when there is one. Any \(k\)-edge-colouring after such a removal extends back: at the other endpoint there are enough unused colours for the bundle because its degree before removal was at most \(k\).

Let \(N\) be the remaining multigraph. If it is empty we are done. Otherwise every vertex of \(N\) has at least two distinct neighbours. For \(v\in V(N)\), let \(J_v\) be the subgraph of \(G\) induced by the bags of the surviving root edges incident with \(v\). It is a nontrivial join, and
\[
\chi(J_v)=d_N(v).
\]
Moreover, every vertex of \(J_v\) has a neighbour in \(G-J_v\): for a bag indexed by \(vu\), use another surviving edge at \(u\). Thus \(\Delta(J_v)\le\Delta(G)-1\). Rabern’s unrounded bound now gives
\[
d_N(v)\le R(J_v)\le r-\tfrac12<k.
\]
Hence \(\Delta(N)+1\le k\). The odd-set bounds (3) are inherited by \(N\), so Goldberg–Seymour gives a \(k\)-edge-colouring of \(N\). Extending it back through the removed bundles proves \(\chi(G)=\chi'(M)\le k\). \(\square\)

The cycle estimate is sharp already for \(C_5\) with every bag \(K_t\): here \(r=5t/2\), and every colour class has at most two of the \(5t\) vertices. The restriction on the base is substantive. For an arbitrary base the palettes need not correspond to matchings, and the odd-set and degree inequalities used above no longer suffice.