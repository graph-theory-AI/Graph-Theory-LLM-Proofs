```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The every-cycle conjecture remains open, but I prove that circumference at least n − η n^(3/4) suffices for an absolute η > 0, even with minimum degree three in place of 3-connectivity.",
  "would_publish": true,
  "caveats": "The bound is asymptotic in strength; the constant is not optimized, and the argument does not cover arbitrary circumference.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Carsten Thomassen, Chords in longest cycles in 3-connected graphs, DOI:10.1016/j.jctb.2026.03.001",
    "Haidong Wu and Shunzhe Zhang, Chords of longest cycles in graphs with large circumferences, arXiv:2511.03422",
    "Carsten Thomassen, Chords in longest cycles, DOI:10.1016/j.jctb.2017.09.008",
    "Étienne Birmelé, Every longest circuit of a 3-connected, K_{3,3}-minor free graph has a chord, arXiv:0711.2360"
  ],
  "new_relative_to": "Wu–Zhang, arXiv:2511.03422, Theorem 1.5: the allowable circumference deficit grows from order n^(1/2) to a positive constant times n^(3/4), under the same minimum-degree hypothesis."
}
```

## Phase 1 — Status as of November 30, 2026

**I found a proof for “some,” not for “every.”** The advance missing from the supplied review is Carsten Thomassen’s *Chords in longest cycles in 3-connected graphs*, JCTB **179** (2026), 90–117. Theorem 4 implies that from a chordless cycle \(C\) one can obtain either a longer cycle or a chorded cycle of the same length. For a longest \(C\), the second outcome does not contradict the choice of \(C\). The paper explicitly distinguishes its result from the 1976 conjecture. ([backend.orbit.dtu.dk](https://backend.orbit.dtu.dk/ws/files/433114570/1-s2.0-S0095895626000171-main.pdf))

For the **every-cycle** conclusion, the strongest large-circumference result I found is Wu–Zhang’s Theorem 1.5 in the arXiv version: for \(\delta(G)\ge3\), it suffices that \(n-c(G)\le (1+\sqrt{4n-3})/2\). I also verified the two older results flagged in the review: Birmelé’s Theorem 2 covers \(K_{3,3}\)-minor-free 3-connected graphs, and Thomassen’s 2018 Theorem 3 covers 2-connected cubic graphs. Separately, Collins and Pokrovskiy announced the threshold \(\delta(G)>\sqrt n-1\) for the high-minimum-degree problem; that is a different hypothesis, and I found it in a conference abstract. ([arxiv.org](https://arxiv.org/pdf/2511.03422))

I searched for the conjecture and the titles of the Thomassen and Wu–Zhang papers, including date-restricted arXiv, citing-paper, and language-model searches, and checked the OpenAI manuscript map. I found no verified general resolution. One apparent hit, Theorem 126 in Hideto Ishihara’s 2025 technical report, calls for a contraction but does not specify it or prove that a chord lifts to the chosen longest cycle. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/CONTENTS.md))

## Phase 2 — A component bound for a chordless longest cycle

**Theorem.** Let \(C\) be a chordless longest cycle in a finite simple graph. Suppose every vertex of \(C\) has degree at least three. Let \(k\) be the least number of components of \(G-V(C)\) whose neighborhoods cover \(V(C)\). There is an absolute constant \(K\) such that
\[
                         |C|\le K k^{4/3}.
\]
Consequently, there is an absolute \(\eta>0\) such that every longest cycle of an \(n\)-vertex graph with minimum degree at least three has a chord whenever
\[
                         c(G)\ge n-\eta n^{3/4}.
\]

The proof uses two restrictions on the same cyclic sequence of component labels. A four-edge switch bounds the number of transitions supported on any \(s\) labels by \(O(s^{3/2})\). A parity argument lets us order the labels so the sum of the distances traveled by all transitions is only \(O(k^2)\). Combining the two gives the exponent \(4/3\).

### 1. Encoding the attachments

Choose \(k\) components as in the theorem. Assign each \(v\in V(C)\) a label \(f(v)\) of one chosen component to which it is adjacent. Work in the graph consisting of \(C\), one new vertex \(h_i\) for each label, and the edges \(vh_{f(v)}\). Every cycle in this graph lifts to a cycle at least as long in \(G\): replace its passage through \(h_i\) by a path through the corresponding component. Different such paths have disjoint interiors. Thus \(C\) is still longest in this graph.

Orient \(C\), writing \(v^+\) for the successor of \(v\). A **transition** is the ordered pair \((f(v),f(v^+))\). Its labels are distinct, since otherwise \(h_{f(v)}\) can be inserted into the edge \(vv^+\). Also, no ordered pair occurs twice. Indeed, remove the two corresponding edges and join their tails through their common label vertex and their heads through theirs. This reconnects the two remaining arcs into one cycle gaining two vertices. These are the attachment restrictions in Birmelé’s Lemma 4(iii)–(iv). ([arxiv.org](https://arxiv.org/abs/0711.2360))

### 2. A four-edge switch

For a set \(I\) of \(s\) labels, let \(e(I)\) count the transitions with both labels in \(I\). I claim that, for an absolute \(A\),
\[
                              e(I)\le A s^{3/2}. \tag{1}
\]

Make a bipartite graph with a left and a right copy of \(I\), representing a transition \(a\to b\) by the edge \(a_Lb_R\). It is simple by the two-edge observation. Give its edges the linear order in which the transitions occur from a fixed starting point of \(C\).

Suppose a \(2\times2\) rectangle in this graph has its **first and last edges at opposite corners** of the array. Denote its four original cycle edges, in order on \(C\), by
\[
                         t_1h_1',\ t_2h_2',\ t_3h_3',\ t_4h_4',
\]
with \(t_i\) the tail. The two row labels and the two column labels are four distinct labels: equality across the two sets would give a transition from a label to itself. Hence the four cycle edges are vertex-disjoint.

Remove the four edges. Join tails with the same row label through their label vertex, and heads with the same column label through theirs. The point to check is that the result is **one** cycle. On the indices \(1,2,3,4\), the equal-row and equal-column pairings are, in some order,
\[
                         (12)(34),\qquad (13)(24),
\]
because entries 1 and 4 are opposite corners. Contract the surviving arc from \(h_i'\) to \(t_{i+1}\) to a vertex indexed \(i\), with indices modulo four. The head pairing is unchanged; the tail pairing is shifted by one. The opposite-index pairing \((13)(24)\) remains an opposite-index pairing under a shift, whereas the other pairing still joins adjacent indices. Thus they are distinct perfect matchings on four vertices, and their union is a four-cycle. Before contraction we therefore had a single cycle containing all of \(C\) and four additional vertices. This is impossible.

The forbidden rectangle is precisely the edge-ordered \(C_4^{1243}\): in the notation \(abcd a\) its edge order is \(ab<bc<da<cd\). Janzer, Janzer, Methuku and Tardos, *Tight bounds for intersection-reverse sequences, edge-ordered graphs and applications*, arXiv:2411.07188, Theorem 1.14, prove that its edge-ordered extremal number on \(N\) vertices is \(O(N^{3/2})\). Taking \(N=2s\) proves (1). ([arxiv.org](https://arxiv.org/abs/2411.07188))

### 3. Ordering the labels

For a nonempty set \(S\) of labels, call an occurrence of \(i\in S\) **eligible** if both its neighbors on \(C\) also have labels in \(S\).

**Claim.** Some \(i\in S\) has at most two eligible occurrences.

Suppose otherwise. For every \(i\in S\), choose three eligible occurrences of \(i\). These triples are disjoint. The independent-transversal corollary of the Fleischner–Stiebitz cycle-plus-triangles theorem gives one representative \(r_i\) from each triple such that \(R=\{r_i:i\in S\}\) is independent on \(C\). This is Corollary 1 in Thomassen’s 2026 paper. ([backend.orbit.dtu.dk](https://backend.orbit.dtu.dk/ws/files/433114570/1-s2.0-S0095895626000171-main.pdf))

Form a graph \(J\) on \(V(C)\), keeping the cycle edges, called red. For every \(x\in N_C(R)\), add the green edge \(xr_{f(x)}\). This is defined by eligibility. It is not a red edge, since its ends have the same label. Each such \(x\) has exactly one green edge, and no green edge joins two representatives.

In a Hamiltonian cycle of \(J\), call a representative **mixed** if it uses one red and one green edge. A mixed representative would give a cycle longer than \(C\) in the attachment graph. Indeed, at \(r_i\) replace a single green edge \(xr_i\) by \(xh_ir_i\), gaining one vertex. If the cycle uses two green edges at \(r_i\), replace the segment \(xr_iy\) by \(xh_iy\), losing nothing in length. These replacements can be made simultaneously, since the representatives have distinct labels. It remains to show that some Hamiltonian cycle of \(J\) has a mixed representative.

We use the following parity fact. Suppose \(L\) contains the Hamiltonian cycle \(C\), \(B\ne\varnothing\) is independent in \(L\), \(L-B=C-B\), and every vertex of \(N_C(B)\) has odd degree in \(L\). Then each red edge \(bx\) at \(b\in B\) belongs to a Hamiltonian cycle other than \(C\). To see this, every Hamiltonian path starting with \(bx\) must traverse each of the \(|B|\) path components of \(C-B\) in one piece: it starts in \(B\), so there are at most \(|B|\) pieces to cover those components. Its terminal vertex \(z\) is therefore a component endpoint and has odd degree. In the rotation graph of these paths, rotating the terminal edge to an earlier vertex other than \(b\) gives degree
\[
                         d_L(z)-1-\mathbf 1_{\{zb\in E(L)\}}.
\]
Thus the odd-degree paths are precisely those that close at \(b\). They are in bijection with Hamiltonian cycles through \(bx\), so their number is even, and \(C\) is one of them.

Apply the fact first to \(J,R\); it gives a Hamiltonian cycle \(Q\ne C\). Suppose no Hamiltonian cycle has a mixed representative. Choose \(Q\ne C\) minimizing the number of representatives using green edges, and let \(B\) be that nonempty set. Every \(b\in B\) uses two green edges. In \(L=C\cup Q\) we have \(L-B=C-B\). Each \(x\in N_C(B)\) has lost a red edge in passing from \(C\) to \(Q\), so \(Q\) uses its unique green edge and \(d_L(x)=3\). Apply the parity fact again, now requiring a red edge at one fixed \(b\in B\). The resulting cycle differs from \(C\), can use green edges only at representatives in \(B\), and cannot use one at \(b\) without being mixed. This contradicts minimality. The claim follows.

Now repeatedly remove from the surviving label set a label supplied by the claim, and give the labels ranks \(1,\ldots,k\) in removal order. In the cyclic sequence of ranks, a strict local minimum was eligible when its label was removed. There are therefore at most \(2k\) local minima. Consecutive ranks differ, so the sequence has at most \(4k\) maximal monotone runs. Each run has total variation at most \(k-1\). Writing \(\rho(v)\) for the rank of \(f(v)\), we have proved
\[
                       \sum_{v\in V(C)}|\rho(v^+)-\rho(v)|
                          \le 4k(k-1). \tag{2}
\]

### 4. Combining the bounds

Set \(b=\lceil k^{2/3}\rceil\). By (2), at most \(4k^2/b\) transitions have rank difference greater than \(b\). Partition the ranks into consecutive blocks of size \(b\), except possibly the last. Every remaining transition lies in one block or two consecutive blocks. There are \(O(k/b)\) such block unions to consider, each on at most \(2b\) labels. Applying (1) to each gives
\[
                  |C|
                  \le \frac{4k^2}{b}
                     + O\!\left(\frac{k}{b}\,b^{3/2}\right)
                  = O(k^{4/3}).
\]
This proves the component bound.

Finally, if \(C\) is a chordless longest cycle in a graph of minimum degree three, every vertex of \(C\) has an outside neighbor. With \(t=n-|C|\), we have \(1\le k\le t\). Hence
\[
                         n=|C|+t\le (K+1)t^{4/3}.
\]
Taking, for instance, \(\eta=\tfrac12(K+1)^{-3/4}\) proves the stated circumference criterion.

The improvement over the quadratic component estimate in the earlier attempt is in the exponent, not just the constant. What remains uncontrolled is the case of many outside components: 3-connectivity alone has not been used to exclude a chordless longest cycle once its attachment cover is of order \(|C|^{3/4}\) or larger.