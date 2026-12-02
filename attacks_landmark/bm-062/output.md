```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For either parity of k, a counterexample has at most floor((k-1)/4) cycles of length k+1 and must contain an edge whose endpoints both have degree at least four.",
  "would_publish": true,
  "caveats": "These are necessary conditions. They do not settle any new value of k without restrictions on the graph.",
  "status_check": "open",
  "status_sources": [
    "A. V. Kostochka, The nonexistence of certain generalized friendship graphs, Colloq. Math. Soc. János Bolyai 52 (1988), 341–356, Corollary 6.",
    "K. Xing and B. Hu, On Kotzig's conjecture for graphs with a regular path-connectedness, DOI 10.1016/0012-365X(93)E0106-E.",
    "M. Aigner and G. M. Ziegler, Of friends and politicians, Proofs from THE BOOK, 6th ed., DOI 10.1007/978-3-662-57265-8_44.",
    "M. Winter, Notes on P(k)-graphs and the conjecture of Kotzig, MSc thesis, TU Chemnitz (2016), §2.6 and Chapter 3.",
    "P. S. Wenger and D. B. West, Uniquely Cycle-Saturated Graphs, DOI 10.1002/jgt.22049.",
    "J. Goedgebeur, J. Jooken, M. Provoost and C. T. Zamfirescu, On a conjecture of Faudree and Schelp, arXiv:2506.09667, §1."
  ],
  "new_relative_to": "The bound halves Bondy's upper bound (k-1)/2 for odd k, as recorded by Winter, and gives an explicit quadratic edge bound for even k beyond the fixed-k finiteness result of Wenger and West."
}
```

## Phase 1 — Status as of November 30, 2026

I found **no resolution or advance on the unique-path conjecture after September 10, 2026**. I searched for “Kotzig” with “generalized friendship graphs”, “unique path of length”, and “regular path-connectedness”; searched the titles of the Kostochka and Xing–Hu papers for citing work; and checked arXiv results and the OpenAI mathematics manuscript index. The latter has no match for “Kotzig” or “friendship”. A November arXiv hit, *A hitting-time version of Kotzig’s conjecture in random graphs*, concerns perfect matchings, not unique paths. Goedgebeur et al. explicitly pose the unique-path problem in §1 of their 2025 paper. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/CONTENTS.md))

The published range I verified is \(3\le k\le20\), Kostochka’s Corollary 6. His paper remarks that the method reaches 30; Aigner and Ziegler report a later communication giving 33. I did not find a published proof through 33. The gap in Xing–Hu occurs immediately after their Theorem 1.2: existence of an even cycle of **some** length in a range is used to assert existence at the specific length \(2k-8\). The later Yang–Lin–Wang–Li paper treats \(k=9,10,11\), not that gap. ([kostochk.web.illinois.edu](https://kostochk.web.illinois.edu/docs/old/Friendship.pdf))

Two older results matter for the attack. Wenger and West already obtained **finiteness for every fixed \(k\ge3\)**. For odd \(k\), Winter records Bondy’s explicit bound \(c_{k+1}\le (k-1)/2\), where \(c_j\) counts \(j\)-cycles. Thus finiteness alone is not new. The improvement below is the bound \(4c_{k+1}\le k-1\) for **both** parities. ([onlinelibrary.wiley.com](https://onlinelibrary.wiley.com/doi/abs/10.1002/jgt.22049))

## Phase 2 — A bound from a longest cycle

**Theorem.** Let \(G\) be a finite simple graph on at least two vertices in which each pair of distinct vertices is joined by exactly one path of length \(k\), where \(k\ge3\). Write \(h=c_{k+1}(G)\). Then
\[
\boxed{\,4h\le k-1\,},\qquad
|E(G)|=(k+1)h,\qquad
|V(G)|\le (k-2)h+3.
\]
Moreover, the vertices of degree at least four do not form an independent set.

The counting idea is to fix a **longest** cycle \(C\), not a \((k+1)\)-cycle. An excursion off \(C\) can be completed in several ways to a \(k\)-path with both endpoints on \(C\). All such excursions compete for the same \(\binom{|C|}{2}\) endpoint pairs.

### 1. Partition the edges outside \(C\)

Every edge \(xy\) belongs to exactly one \((k+1)\)-cycle: delete \(xy\) from such a cycle to obtain the unique \(k\)-path from \(x\) to \(y\). Call these cycles *blocks* for this proof. They partition \(E(G)\), so \(m:=|E(G)|=(k+1)h\).

Write \(L=|C|=k+d\). Kostochka’s Proposition 4 and Theorem 5 give
\[
5\le d\le (k-6)/3.
\tag{1}
\]
In particular \(k\ge21\). His Lemma 10 says that two cycles meeting in at most one vertex have total length at most \(2k-2\). Hence every block meets \(C\) in at least two vertices. Split each block at its successive visits to \(C\), discarding the individual edges of \(C\). The resulting paths form a family \(\mathcal P\) partitioning \(E(G)\setminus E(C)\). Each has distinct endpoints on \(C\) and no internal vertex on \(C\); a single chord is allowed. ([kostochk.web.illinois.edu](https://kostochk.web.illinois.edu/docs/old/Friendship.pdf))

For \(P\in\mathcal P\), let \(p=|P|\), and let \(a\le b\) be the lengths of the two arcs of \(C\) between its endpoints. Maximality of \(C\) gives \(p+b\le L\), hence \(p\le a\). We also need
\[
p\le \frac{k-d}{2}.
\tag{2}
\]

To see this, suppose an even cycle of length \(2u\le2k\) has a path of length \(v\) between two of its vertices, internally disjoint from the cycle and using no cycle edge. Then \(u+v\le k\): otherwise the first \(k-u\le v-1\) edges of the path, together with either half of the cycle from its attachment to the opposite vertex, give two \(k\)-paths with the same endpoints.

If \(L\) is even, apply this observation to \(C\) and \(P\). If \(L\) is odd, choose the arc of length \(z\in\{a,b\}\) for which \(p+z\) is even. Apply the observation to the cycle of length \(p+z\) and the complementary arc of length \(L-z\). This gives
\[
(p+z)/2+L-z\le k,\qquad\text{so}\qquad z\ge p+2d.
\]
The other arc has length at least \(p\). Thus \(L\ge2p+2d\), proving (2) also in this case.

### 2. Count the paths contributed by one excursion

Fix \(P\) with endpoints \(x,y\), and orient it from \(x\) to \(y\) to avoid counting reversals. Put
\[
s=p+d,\qquad q=k-p=L-s.
\]
By (2), \(s\le L/2\le b\). Count only \(k\)-paths whose edges outside \(C\) are exactly \(E(P)\) and whose endpoints are **not consecutive on \(C\)**.

For positive \(i,j\) with \(i+j=s,\ i<a,\ j<b\), take a segment of length \(a-i\) ending at \(x\) on the \(a\)-arc, traverse \(P\), and take a segment of length \(b-j\) starting at \(y\) on the \(b\)-arc. The length is
\[
(a-i)+p+(b-j)=k.
\]
There is a second choice using the \(b\)-arc at \(x\) and the \(a\)-arc at \(y\). These paths are simple and distinct: their endpoints lie in the interiors of different arcs, and the orientation through \(P\) distinguishes the two choices.

- If \(a\ge s\), this gives \(2(s-1)\) paths.
- If \(a=s-1\), it gives \(2(s-2)\) paths.
- If \(a\le s-2\), it gives \(2(a-1)\) paths. In addition, split \(q\) edges in any of \(q+1\) ways between the two ends of the \(b\)-arc and connect the resulting segments by \(P\). The unused gap on that arc is \(b-q=s-a\ge2\); the other way around \(C\) between the endpoints has length \(k+a-p\ge k\). These paths therefore also have nonconsecutive endpoints. The total is at least
  \[
  q+1+2(a-1)\ge k+p-1\ge 2(s-1),
  \]
  where the last inequality follows from \(p\le(k-d)/2\) and \(3d\le k-6\).

Crucially, the exceptional case \(a=s-1\) occurs for **at most one** \(P\). In that case \(b+p=k+1\) and \(b>L/2\). Thus \(P\) together with the \(b\)-arc is a block containing more than half the edges of \(C\). Two such blocks would share an edge, so would be the same block; its edges off \(C\) determine \(P\).

### 3. Apply the endpoint-pair bound

Let \(r=|\mathcal P|\). Paths counted for different \(P\)’s are distinct because their off-cycle edge sets differ. Of the \(\binom L2\) pairs on \(C\), we have excluded its \(L\) consecutive pairs. Another \(L\) pairs are already used by the \(k\)-edge arcs of \(C\); these are nonconsecutive pairs since \(d\ge5\). Uniqueness therefore gives
\[
2L+2\sum_{P\in\mathcal P}(|P|+d-1)-2\le\binom L2.
\]
Using \(\sum |P|=m-L\), this becomes
\[
2m+2(d-1)r\le\binom L2+2.
\tag{3}
\]
By (2), \(r\ge 2(m-L)/(k-d)\). Substitution in (3) yields
\[
\begin{aligned}
4m
&\le 4L+\frac{L^2-5L+4}{L-2}(k-d)\\
&<4L+(L-3)(k-d)
 =k(k+1)+7d-d^2.
\end{aligned}
\tag{4}
\]
Since \(d\ge5\), the last two terms \(7d-d^2\) contribute at most \(10\). Dividing by \(k+1>10\) gives \(4h\le k\).

It remains to exclude equality. If \(4h=k\), then \(k\) is even, \(m=k(k+1)/4\), and (4) forces \(d\in\{5,6\}\). By (2) and integrality, every \(p\le(k-6)/2\). Meanwhile (3) gives
\[
r\le \frac{k}{2}+\frac d4+\frac1{d-1}<\frac{k}{2}+2.
\]
Consequently
\[
m-L=\sum p\le \left(\frac{k}{2}+1\right)\frac{k-6}{2}.
\]
But \(k(k+1)/4-(k+d)\) exceeds this right-hand side by \((k+12-4d)/4>0\). This contradiction proves \(4h\le k-1\).

For the vertex bound, fix one block. Every other block meets it in at least three vertices, so adds at most \(k-2\) vertices. The blocks cover \(G\), giving \(|V(G)|\le(k+1)+(h-1)(k-2)\). ([kostochk.web.illinois.edu](https://kostochk.web.illinois.edu/docs/old/Friendship.pdf))

### 4. A class excluded for every \(k\)

Suppose the vertices of degree at least four were independent. All degrees are positive and even by the block decomposition, so every edge would touch a degree-two vertex. If \(v\) has degree two and neighbors \(x,y\), the unique \(k\)-path from \(x\) to \(y\) avoids \(v\): the only simple \(x\)-\(y\) path through \(v\) is \(xvy\). Thus **exactly one** \((k+2)\)-cycle contains \(v\). Both its incident edges belong to that cycle and to no other \((k+2)\)-cycle.

It follows that the \((k+2)\)-cycles also partition \(E(G)\). Hence \(k+2\mid (k+1)h\), so \(k+2\mid h\), contradicting \(0<h\le(k-1)/4\). In particular, subdividing every edge of a graph at least once cannot produce a counterexample, even when the subdivision lengths vary.

For a concrete remaining case, at \(k=34\) the theorem gives \(h\le8\). The known congruence \(35h\equiv36c_{36}\pmod4\) then leaves **only 140 or 280 edges**. Neither possibility is excluded by the argument above. ([kostochk.web.illinois.edu](https://kostochk.web.illinois.edu/docs/old/Friendship.pdf))