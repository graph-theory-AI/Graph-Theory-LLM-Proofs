```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I prove the sharp bound w(C) ≥ w(D)/(n−1) for arbitrary arc weights on Cayley digraphs of finite groups in which every subgroup is normal, including every finite abelian group.",
  "would_publish": false,
  "caveats": "The sharp bound uses symmetry of the digraph, not of its weights; I do not resolve the conjecture for general strongly connected digraphs.",
  "status_check": "open",
  "status_sources": [
    "B. Bollobás and A. D. Scott, A Proof of a Conjecture of Bondy Concerning Paths in Weighted Digraphs, DOI: 10.1006/jctb.1996.0021",
    "C. Knierim, M. Larcher, A. Martinsson and A. Noever, Long Cycles, Heavy Cycles and Cycle Decompositions in Digraphs, arXiv:1911.07778",
    "B. Ning, The Bollobás–Scott Conjecture on Heavy Cycles in Weighted Digraphs, DOI: 10.13140/RG.2.2.21869.76007",
    "Argus Open Research Project, A 26-Vertex Counterexample to the Literal Weak-Inequality Form of AIM Conjecture 6.23, technical report 20001068, August 30, 2026"
  ],
  "new_relative_to": "On the stated Cayley supports, the sharp bound w(D)/(n−1) replaces the Ω(w(D)/(n log Δ)) guarantee from Knierim–Larcher–Martinsson–Noever's Eulerian cycle decomposition, without any local weight hypothesis."
}
```

## Phase 1 — Status as of November 30, 2026

**I found no proof, counterexample, or post–September 10 advance for the stated strongly connected problem.** I searched recent arXiv and web results for “heavy cycles in weighted digraphs,” “inweight and outweight,” and “doubly stochastic” with Bollobás–Scott; searched for work citing the original paper and the Knierim–Larcher–Martinsson–Noever paper; and checked AI-result searches, including Hexagon and the `openai/math` manuscript overview. The precise problem is the assertion **immediately after Conjecture 5** in Bollobás–Scott; numbered Conjecture 5 itself assumes equality of all local weights. ([people.maths.ox.ac.uk](https://people.maths.ox.ac.uk/~scott/Papers/digraphs.pdf))

Two close matches do not settle it:

- Bo Ning’s August 21, 2026 preprint, Theorem 1.2 and Corollary 1.5, gives \(2/\log_2 n\) from minimum outweight one. This is a different Bollobás–Scott conjecture: the bound falls below one for \(n>4\). Knierim–Larcher–Martinsson–Noever, Theorem 1.10, give the asymptotic one-sided bound \(\Omega(\log\log\Delta/\log\Delta)\), where \(\Delta\) is the maximum degree. ([researchgate.net](https://www.researchgate.net/publication/413440625_THE_BOLLOBAS-SCOTT_CONJECTURE_ON_HEAVY_CYCLES_IN_WEIGHTED_DIGRAPHS))
- The Argus report dated August 30, 2026 does attain both local inequalities with maximum cycle weight \(19/20\). But its 26 vertices form **two** strong components, with all ten cross-arcs going in one direction. Those arcs repair the local weight deficits without belonging to any cycle. Thus it refutes the formulation omitting strong connectivity, not the problem here. ([raw.githubusercontent.com](https://raw.githubusercontent.com/Argus-AiTeam/argus-mathematics/main/open-problems/20001068/ARGUS_RESULT_20001068_TECHNICAL_REPORT.tex))

## Phase 2 — A sharp bound for Cayley digraphs

**Theorem.** Let \(G\) be a finite group of order \(n\ge2\) in which every subgroup is normal. Let \(S\subseteq G\setminus\{e\}\) generate \(G\), and let \(D\) have arcs \(x\to xs\) for \(x\in G,\ s\in S\). For every nonnegative arc-weighting, some simple directed cycle satisfies
\[
                         w(C)\ \ge\ \frac{w(D)}{n-1}.
\]
In particular, **minimum outweight one alone** gives a cycle of weight at least \(n/(n-1)\) on these supports. The bound is sharp: take \(S=G\setminus\{e\}\) and give each arc weight \(1/(n-1)\).

For comparison, the general Eulerian decomposition into \(O(n\log\Delta)\) cycles only guarantees \(\Omega(w(D)/(n\log\Delta))\) by averaging. The ingredient below is not just the existence of a Hamilton path, which is classical in the abelian case: it is the choice of the order in which the path visits cosets, followed by closing it at the **last in-neighbor of its start**. ([arxiv.org](https://arxiv.org/abs/1911.07778))

**Proof.** First average the weights over left translations. Put
\[
 a_s=\frac1n\sum_{x\in G}w(x,xs),\qquad
 T=\sum_{s\in S}a_s=\frac{w(D)}n.
\]
Give every \(s\)-arc weight \(a_s\). The weight of any fixed cycle in this weighting is the average of the original weights of its translates. Thus it suffices to find a cycle of averaged weight at least \(nT/(n-1)\). Write \(w_a\) for this weighting.

**Build a path using the heavier generators first.** Start with \(H_0=\{e\}\). While \(H_{i-1}\ne G\), choose a maximum-weight \(g_i\in S\setminus H_{i-1}\) and put \(H_i=\langle H_{i-1},g_i\rangle\). Stop at \(H_r=G\), and write \(M=a_{g_1}=\max_{s\in S}a_s\).

Construct a Hamilton path \(P_i\) of \(H_i\) starting at \(e\), with \(P_{i-1}\) as its initial segment. Start with the one-vertex path \(P_0\). Since \(H_{i-1}\) is normal in \(H_i\), the quotient is cyclic, generated by \(g_iH_{i-1}\). Traverse \(P_{i-1}\), take one \(g_i\)-arc, traverse a left translate of \(P_{i-1}\) starting at the new vertex, and repeat until all cosets have been traversed. Each coset is visited once and each vertex in it once.

Every step added after the initial \(P_{i-1}\) has weight at least \(a_{g_i}\). There are \(|H_i|-|H_{i-1}|\) such steps, while each generator in \(S\cap(H_i\setminus H_{i-1})\) weighs at most \(a_{g_i}\). Induction therefore gives
\[
                    w_a(P_i)\ \ge\ \sum_{s\in S\cap H_i}a_s. \tag{1}
\]
Also, every nontrivial \(P_i\) starts with a step of weight \(M\).

**Close the path.** We prove the cycle bound by induction on \(n\). If \(r=1\), the \(g_1\)-arcs alone form a Hamilton cycle of weight \(nM\ge nT/(n-1)\). This includes \(n=2\).

Suppose \(r\ge2\). Set
\[
 H=H_{r-1},\quad h=|H|\ge2,\quad g=g_r,\quad a=a_g,\qquad
 A=\sum_{s\in S\cap H}a_s,\quad B=T-A .
\]
Let \(z\) be the last vertex on \(P_r\) with an arc to \(e\). Since \(g^{-1}\notin H\) is such a vertex and \(H\) is traversed first, \(z\notin H\). Close the prefix ending at \(z\) by \(z\to e\), obtaining a simple cycle \(C\).

Let \(L\) be the number of vertices outside \(H\) on this prefix, \(k=|S\setminus H|\), and \(b=a_{z^{-1}}\). The prefix contains all \(k\) outside in-neighbors \(s^{-1}\) of \(e\), so \(L\ge k\). All their return arcs except the one at \(z\) weigh at most \(a\); hence
\[
                              B\le (k-1)a+b. \tag{2}
\]

If \(L\ge2\), the first step outside \(H\) enters the next coset and the second starts a translate of \(P_{r-1}\), so the second weighs \(M\). All other steps entering outside vertices weigh at least \(a\). By (1) and (2),
\[
 w_a(C)\ \ge\ A+(L-1)a+M+b
          \ \ge\ T+M
          \ \ge\ \frac{n}{n-1}T .
\]

If \(L=1\), then \(k=1\), so \(g\) is the only outside generator and \(z=g^{-1}\). The first outside vertex lies in \(gH\), so \(g^{-1}H=gH\). As \(gH\) generates \(G/H\) and is nontrivial, the quotient has order two. Thus \(n=2h\), \(T=A+a\), and the cycle just constructed weighs at least \(A+2a\). On the other hand, \(S\cap H\) generates \(H\), so induction gives a cycle inside \(H\) of weight at least \(hA/(h-1)\). The heavier of these two cycles weighs at least
\[
 \frac{h}{2h-1}(A+2a)
 +\frac{h-1}{2h-1}\frac{hA}{h-1}
 =\frac{2h}{2h-1}(A+a)
 =\frac{n}{n-1}T .
\]
This completes the induction and, by translation averaging, the proof for the original weights. \(\square\)

### A restriction on counterexamples without any symmetry assumption

If deleting a set \(X\) of at most two vertices leaves a **nonempty acyclic weak component** \(K\), then the original conjecture holds for \(D\).

Indeed, assume every arc weighs less than one; otherwise strong connectivity puts an arc of weight at least one on a cycle. In \(K\), take a directed path \(P\) from a source \(u\) to a sink \(v\), allowing \(u=v\). All arcs entering \(u\) come from \(X\), and all arcs leaving \(v\) go to \(X\). Since their respective totals are at least one and no single arc weighs one, \(X\) must have two vertices, and **both** \(x\to u\) and \(v\to x\) exist for each \(x\in X\). The two cycles \(x\to uPv\to x\) have combined weight
\[
                        w^-(u)+2w(P)+w^+(v)\ \ge\ 2.
\]
One therefore weighs at least one.

This last argument uses both local hypotheses but needs a small separator. The Cayley argument needs no inweight hypothesis but uses translations and a normal subgroup chain. Neither restriction is available for an arbitrary strongly connected digraph; that case remains unresolved here.