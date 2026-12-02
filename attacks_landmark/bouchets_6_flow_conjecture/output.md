```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Bouchet's conjecture holds if the maximum number of pairwise vertex-disjoint unbalanced cycles is at most two, or at most five when the graph is 3-edge-connected.",
  "would_publish": true,
  "caveats": "The general conjecture remains open. The obstruction proved here rules out lifting a prescribed modular flow, not the possibility of choosing a different one.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Miaomiao Han, Jiaao Li, Rong Luo, Xiangqian Zhou, Nowhere-zero 9-flows of signed graphs, arXiv:2611.27023",
    "Jing Chen, Genghua Fan, Integral Flows on Bidirected Eulerian Graphs, DOI:10.37236/14075",
    "Kathryn Nurse, Bouchet's conjecture for cyclically 5-edge-connected, cubic signed graphs, arXiv:2601.05692",
    "Matt DeVos, Kathryn Nurse, Robert Šámal, Nowhere-zero 8-flows in 3-edge-connected signed graphs, arXiv:2512.18923",
    "Matt DeVos, Jiaao Li, You Lu, Rong Luo, Cun-Quan Zhang, Zhang Zhang, Flows on flow-admissible signed graphs, arXiv:1908.10853",
    "You Lu, Rong Luo, Michael Schubert, Eckhard Steffen, Cun-Quan Zhang, Flows on signed graphs without long barbells, arXiv:1908.11004",
    "Xiao Wang, You Lu, Cun-Quan Zhang, Shenggui Zhang, Six-flows on almost balanced signed graphs, DOI:10.1002/jgt.22460"
  ],
  "new_relative_to": "The unrestricted-connectivity case extends the no-long-barbell 6-flow theorem and the two-vertex-transversal 6-flow theorem. In the 3-edge-connected class it improves the known 8-flow guarantee to 6 under a packing bound of five. The proof also weakens Nurse's cyclic cut hypothesis and does not require cubicity."
}
```

## Phase 1 — Status as of November 30, 2026

**The best general bound I found is now 9, not 11.** On November 20, 2026, Han, Li, Luo and Zhou posted *Nowhere-zero 9-flows of signed graphs*. Theorem 1.1 applies to every flow-admissible signed graph, without a connectivity assumption. Their Theorem 4.4 uses half-integral rounding, and the declaration on page 8 credits ChatGPT 6 with assistance. This is a preprint, and its conclusion is a 9-flow, not a 6-flow. ([arxiv.org](https://arxiv.org/pdf/2611.27023))

I found no general proof or counterexample in searches for Bouchet's conjecture, bidirected integer flows, and work citing the modular-flow and connectivity results. I also checked the OpenAI mathematics manuscript index for “Bouchet” and “nowhere-zero.” A separate post-review result is Chen and Fan's Theorem 2, published September 25: in the flow-admissible Eulerian case, a 4-flow can be chosen with all edges of absolute value 3 on a single cycle. The previously reported 8-flow theorem for 3-edge-connected graphs and 6-flow theorem for cyclically 5-edge-connected cubic graphs are both verified in their respective papers. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/CONTENTS.md))

## Phase 2 — A cut obstruction to lifting a balanced flow

Call a cycle **unbalanced** if it contains an odd number of negative edges. A negative edge is one whose two half-edges both point in or both point out. Write \(\nu_-(G)\) for the maximum number of pairwise vertex-disjoint unbalanced cycles. Loops and parallel edges are allowed.

**Theorem.** A flow-admissible signed graph \(G\) has a nowhere-zero integer 6-flow under any one of the following hypotheses:

1. \(\nu_-(G)\le 2\).
2. \(G\) is 3-edge-connected and \(\nu_-(G)\le 5\).
3. Every edge cut with an unbalanced cycle on each side has size at least five.

The first conclusion extends two earlier results: Lu et al. exclude **two** disjoint unbalanced cycles in a connected graph, and Wang et al. assume that two vertices meet all unbalanced cycles. The third conclusion requires neither cubicity nor a restriction on small cuts separating only balanced cycles. I did not find the packing criterion below in the literature searched. ([arxiv.org](https://arxiv.org/pdf/1908.11004))

### The lifting lemma

The starting point is the same modular flow used in the new 9-flow theorem. By DeVos et al., Theorem 1.3, a connected flow-admissible signed graph has a nowhere-zero \(\mathbb Z_6\)-flow \(r\) such that an even number of negative edges have odd residue. Call such an \(r\) **balanced**. Instead of correcting a half-integral rounding, we ask when \(r\) itself has an integer 6-flow lift. ([arxiv.org](https://arxiv.org/pdf/1908.10853))

Use representatives \(r(e)\in\{1,2,3,4,5\}\), and put
\[
m(e)=\min\{r(e),6-r(e)\},\qquad
m(\delta X)=\sum_{e\in\delta_G(X)}m(e).
\]

**Lemma.** Let \(G\) be connected. If a balanced nowhere-zero \(\mathbb Z_6\)-flow \(r\) has no congruent integer 6-flow lift, then there are pairwise disjoint nonempty proper vertex sets \(X_1,\ldots,X_s\) such that each \(G[X_i]\) is connected and contains an unbalanced cycle, and
\[
m(\delta X_i)\in\{2,4\},
\qquad
\sum_{i=1}^{s}\bigl(6-m(\delta X_i)\bigr)\ge 12. \tag{1}
\]

**Proof.** Reorient every negative edge to point out at both ends, negating its residue when necessary. This preserves both balance and \(m\). Form an ordinary multigraph \(H\) with edge labels \(a\) as follows:

- Retain each negative edge \(e\) with label \(a(e)=r(e)\).
- Replace each positive edge \(u\to v\) by \(u\,t_e\,v\), with labels \(r(e)\) and \(6-r(e)\), respectively.

Set \(b(v)=\frac16\sum_{e\ni v}a(e)\), counting loops twice. These are integers by modular conservation, and \(b(t_e)=1\). The total demand is even: writing \(b(W)=\sum_{v\in W}b(v)\),
\[
3b(V(H))=\sum_{e\in E(H)}a(e)
        =6|E^+(G)|+\sum_{e\in E^-(G)}r(e),
\]
whose right side is even by balance.

A **\(b\)-factor** is a spanning subgraph \(F\) with \(d_F(v)=b(v)\) at each vertex. It is exactly what the lift requires: assign \(a(e)-6\mathbf1_F(e)\) on \(H\). The incident values sum to zero at every vertex, and the two values at each \(t_e\) are opposite. Suppressing the subdivision vertices therefore gives the required signed flow on \(G\). Conversely, the only representatives of \(a(e)\bmod 6\) with absolute value at most five are \(a(e)\) and \(a(e)-6\), so a congruent lift gives a \(b\)-factor.

Suppose there is no \(b\)-factor. By Tutte's factor theorem there are disjoint \(S,T\subseteq V(H)\) such that, with \(U=V(H)\setminus(S\cup T)\),
\[
L:=b(S)-b(T)+\sum_{v\in T}d_{H-S}(v)<q,
\]
where \(q\) counts the components \(C\) of \(H[U]\) for which \(b(C)+|E(C,T)|\) is odd. Call those components *marked*. This form of the theorem allows multigraphs, with loops counted twice in degrees. ([web.eecs.umich.edu](https://web.eecs.umich.edu/~pettie/matching/Tutte-graph-factor-survey-Combinatorica-1981.pdf))

In fact \(q-L\ge2\): modulo two, subtracting \(L\) from \(q\) gives \(b(V(H))\), which is even. For disjoint sets \(P,Q\), write \(a(P,Q)\) for the sum of labels between them, and write \(\bar a(e)=6-a(e)\). Define
\[
d(C)=a(C,S)+\bar a(C,T).
\]
Expanding \(6L\) by edges gives
\[
6L=2a(E(H[S]))+2\bar a(E(H[T]))+\sum_C d(C).
\]
Consequently the family \(\mathcal D\) of marked components with \(d(C)<6\) satisfies
\[
\sum_{C\in\mathcal D}(6-d(C))\ge12. \tag{2}
\]

The key point is that **every component in \(\mathcal D\) contains an odd cycle**. Otherwise let \(A,B\) be its bipartition. The integer
\[
I=b(A)-b(B)-|E(A,T)|+|E(B,T)|
\]
is odd because \(C\) is marked. Internal edges cancel in the difference of the two degree sums, giving
\[
6I=a(A,S)-a(B,S)-\bar a(A,T)+\bar a(B,T).
\]
Thus \(6\le 6|I|\le d(C)<6\), a contradiction.

Since \(H\) is connected and \(S\cup T\ne\varnothing\) for a violating pair, each \(d(C)>0\). Hence (2) requires at least three components. For each of them take \(X=V(C)\cap V(G)\). An odd cycle of \(H[C]\) projects to an unbalanced cycle in \(G[X]\): positive edges were replaced by paths of even length, while negative edges retained length one. The projected sets are disjoint and connected, and each is proper because the others contain original vertices.

Every edge of \(\delta_G(X)\) contributes at least \(m(e)\) to \(d(C)\): its edge or replacement path crosses the boundary of \(C\), and either boundary label \(a\) or \(\bar a\) is at least \(m(e)\). Thus \(0<m(\delta X)\le d(C)<6\). Moreover \(m(\delta X)\) is even, since \(m(e)\equiv r(e)\pmod2\) and the odd-residue edges of a modular flow meet each cut evenly. This proves \(m(\delta X)\in\{2,4\}\); summing and using (2) proves (1). \(\square\)

### Consequences

Each summand in (1) is at most four, so a failed lift requires **at least three disjoint unbalanced cycles**. If \(G\) is 3-edge-connected, every cut in (1) has weight at least three and hence exactly four. Now every summand is two, so **at least six** such cycles are required. Finally, each \(X_i\) and its complement contain unbalanced cycles, yet \(|\delta_G(X_i)|\le4\). These observations prove all three parts of the theorem, applying the modular existence theorem separately to connected components when needed.

There is also an **8-flow consequence beyond 3-edge-connectivity**. A connected bridgeless flow-admissible signed graph has an 8-flow unless it has six pairwise disjoint vertex sets, each containing an unbalanced cycle and each with boundary of size two. To see this, replace every residue-1 edge by two identically oriented parallel copies with residues \(3,4\); replace every residue-5 edge by copies with residues \(2,3\). The new modular flow is still balanced. A congruent 6-flow lift on the expanded graph sums back to an 8-flow: the possible sums are \(7,1,-5\) or \(5,-1,-7\), respectively. If the lift fails, apply (1). Each original edge now contributes weight at least two to a cut, and bridgelessness supplies at least two original edges per cut. Thus each cut in (1) has weight four and consists of exactly two original edges. At least six sets are needed. Their unbalanced cycles project back to unbalanced cycles, since a two-cycle made solely of copies of one edge is balanced.

### Why this does not prove the full conjecture

The six-set obstruction can occur even in a graph with a much smaller integer flow. Take all-negative \(K_{4,6}\), add one negative loop at each of the six vertices on the larger side, and orient everything outwards. The constant residue \(r=1\) is a balanced modular 6-flow: every degree is six and there are 30 negative edges. A congruent lift would require a \(b\)-factor with \(b\equiv1\). It cannot use a loop, and \(K_{4,6}\) has no perfect matching. The six looped singleton sets attain equality in (1).

Nevertheless, give the edges to three of the looped vertices value \(1\), those to the other three value \(-1\), and the corresponding loops values \(-2\) and \(2\). This is an integer 3-flow. Thus the remaining issue is not whether an arbitrary balanced residue lifts—it need not—but whether one can always **choose** a balanced residue that lifts. The packing argument settles that question under the stated hypotheses, not in general.