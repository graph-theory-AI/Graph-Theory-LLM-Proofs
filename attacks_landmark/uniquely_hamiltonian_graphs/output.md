```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The general conjecture remains open, but a second Hamiltonian cycle through a prescribed cycle edge is guaranteed at degree 16 if deleting that edge leaves no 4-cycle, and at degree 14 if deleting it leaves girth at least 7.",
  "would_publish": false,
  "caveats": "The proof does not settle either degree without a structural hypothesis, or degree 4. A 2007 conference abstract already announced degree 14 for unspecified sufficiently large girth.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Haiyang Liu, Xu Liu, Bo Ning, Every r-regular Hamiltonian graph with r ≥ 17 contains a second Hamilton cycle, arXiv:2611.06985, Theorems 1.3 and 1.4",
    "Penny Haxell, Ben Seamone, Jacques Verstraëte, Independent dominating sets and Hamiltonian cycles, DOI:10.1002/jgt.20205, Theorem 1",
    "A. G. Thomason, Hamiltonian cycles and uniquely edge colourable graphs, DOI:10.1016/S0167-5060(08)70511-9"
  ],
  "new_relative_to": "Liu–Liu–Ning give the unrestricted threshold r ≥ 17. Haxell–Seamone–Verstraëte give r > 14 at girth at least 7. The results below cover degree 16 with only 4-cycles excluded, and degree 14 at explicit girth 7, with the exclusions required only after deleting the prescribed edge."
}
```

## Phase 1 — Status as of November 30, 2026

**There has been a degree-bound improvement since the May 8 review, not a resolution.** On November 4, 2026, Haiyang Liu, Xu Liu and Bo Ning posted arXiv:2611.06985. Theorem 1.3 gives a second Hamiltonian cycle for every Hamiltonian \(r\)-regular graph with \(r\ge17\). The new even degrees are **18, 20 and 22**; degree 17 itself follows from Thomason’s odd-degree theorem. Their Theorem 1.4 proves the stronger auxiliary statement that a family of \(k\)-sets on a cycle, with each vertex in at most \(k\) sets, has an independent transversal when \(k\ge17\). Here “transversal” means a set meeting every member of the family. ([arxiv.org](https://arxiv.org/abs/2611.06985))

I found no resolution for finite simple graphs at \(r=4\) in searches by conjecture name, by the titles of the symmetry and degree-set papers, or for follow-ups to arXiv:2611.06985. I also searched the `openai/math` manuscript overview for “Sheehan,” “uniquely Hamilton,” and “second Hamilton,” without a match. Two nearby results are not resolutions: Wang–Yang–Yu’s July 2026 theorem guarantees a second cycle of length \(n-O(n^{2/3})\), not necessarily \(n\); the model-credited manuscript by Qiyue Tang concerns Hilton’s conjecture under a quadratic edge-density hypothesis. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

For comparison with the attack below, Haxell–Seamone–Verstraëte’s Theorem 1 gives \(r>14\) at girth at least seven. There is also an important priority qualification: Jacques Verstraëte’s CanaDAM 2007 abstract announced \(r>12\) for sufficiently large girth, without specifying the girth or giving the proof there. I therefore do **not** claim that degree 14 at some large girth is new. The distinctions below are the explicit hypotheses, particularly the degree-16 result allowing triangles, and a transversal criterion stated directly on the Hamiltonian cycle. ([mathweb.ucsd.edu](https://mathweb.ucsd.edu/~jverstra/PAPERS/independent-final.pdf))

## Phase 2 — Two cases below the unrestricted threshold

**Theorem.** Let \(C\) be a Hamiltonian cycle of a finite simple \(r\)-regular graph \(G\), and prescribe an edge \(e\in E(C)\). There is a Hamiltonian cycle different from \(C\) **containing \(e\)** in either of the following cases:

1. \(r=16\) and \(G-e\) contains no cycle of length four;
2. \(r=14\) and \(G-e\) has girth at least seven.

In particular, a Hamiltonian 16-regular graph without a 4-cycle has **at least three** Hamiltonian cycles. The same holds for a Hamiltonian 14-regular graph of girth at least seven: if there were just two cycles, prescribing an edge in the first but not the second would contradict the theorem.

The starting point is Thomassen’s criterion: writing \(H=G-E(C)\), it suffices for a second cycle to find a set independent on \(C\) that dominates \(H\). Liu–Liu–Ning apply this to the closed neighborhoods in \(H\). The change here is to use **short windows of independent random bits** and exploit the absence of particular even spacings *within* a neighborhood. At degree 16 the estimate is strong enough to use **open** neighborhoods, which is why triangles need not be excluded. ([arxiv.org](https://arxiv.org/html/2611.06985v1))

### A transversal lemma on an even cycle

Let \(C\) have length \(2N\), and let \(\mathcal D\) be a family of \(k\)-element vertex sets, with each vertex in at most \(k\) members. Suppose no two vertices in the same member are the endpoints of a \(C\)-arc of length in \(\{2,4,\ldots,2m\}\). Then \(\mathcal D\) has a transversal independent on \(C\) for each of the parameter pairs
\[
(m,k)=(1,14),\qquad (m,k)=(2,13).
\]

**Proof.** Write the vertices in cycle order as
\[
B_0,A_0,B_1,A_1,\ldots,B_{N-1},A_{N-1},
\]
with indices modulo \(N\). We can assume the family is nonempty, so \(2N\ge k\) and the windows below do not repeat an index. Take independent Bernoulli bits \(X_i\) with \(\Pr(X_i=1)=p\). Construct \(S\) as follows:

- Select \(B_i\) if at least one bit in \(W_i=[i,i+m-1]\) is 1.
- Select \(A_i\) if neither \(B_i\) nor \(B_{i+1}\) was selected, equivalently if all bits in \(U_i=[i,i+m]\) are 0.

Thus \(S\) is always independent on \(C\). We need to avoid missing every vertex of any one \(D\in\mathcal D\).

Fix \(D\). By the even-spacing hypothesis the \(W_i\) for \(B_i\in D\) are pairwise disjoint, and the \(U_i\) for \(A_i\in D\) are pairwise disjoint. **A \(W\)-window can still overlap a \(U\)-window.** To account for this, put
\[
Z=\bigcup_{B_i\in D}W_i,\qquad T_i=U_i\setminus Z\quad(A_i\in D).
\]
Missing \(D\) requires all bits in \(Z\) to be 0 and at least one bit in each \(T_i\) to be 1. If some \(T_i\) is empty the miss is impossible. Otherwise partition the miss event by specifying the **first 1** in each \(T_i\), in its forward window order. Each resulting event prescribes zeros in \(Z\), zeros before each specified 1 in its \(T_i\), and the specified ones. These prescriptions use disjoint coordinates across the different \(T_i\) and \(Z\).

For \(0<a<1\) set
\[
t=a^m,\qquad s=\sum_{j=0}^m a^j,\qquad b=t/s.
\]
Give an event prescribing \(z\) zeros and \(u\) ones weight \(a^z b^u\). A \(B\)-window contributes exactly \(t\); the sum of the possible first-1 weights for an \(A\)-window is at most \(bs=t\). Consequently the total event weight from any one \(D\) is at most \(t^k\).

Let \(L_1,L_0\) bound, respectively, the total weights of events prescribing 1 and 0 at any particular bit. The bounds we need are
\[
L_1=k t^k\frac{m+1}{s},\qquad
L_0=k t^k\left(m+\frac{\sum_{\ell=1}^{m}(m+1-\ell)a^\ell}{s}\right). \tag{1}
\]
Indeed, a bit is in \(m+1\) possible \(A\)-windows. For each such window and each \(D\) containing its vertex, choosing that bit as first 1 contributes at most \(bt^{k-1}\). This gives \(L_1\).

For \(L_0\), the bit belongs to \(m\) possible \(B\)-windows, giving at most \(mk t^k\) from forced zeros in \(Z\). Otherwise it is a prefix zero in an \(A\)-window. If it is at position \(j\), numbered from 0 in the original window, at most \(m-j\) possible first ones follow it. Their total local weight is at most
\[
b(a+a^2+\cdots+a^{m-j}).
\]
This remains valid after deleting positions in \(Z\): the bit under consideration is itself a required prefix zero, and each successive available first-1 position adds another prefix zero. Summing over \(j=0,\ldots,m\) and multiplying by \(kt^{k-1}\) gives the second bound in (1).

It now suffices that
\[
1-p\le a(1-L_1),\qquad p\le b(1-L_0). \tag{2}
\]
To see this, use the asymmetric lopsided local lemma, joining two prescription events when they require opposite values at a common bit. This is a lopsidependency graph for atomic events in independent variables. For an event \(E\) prescribing \(z\) zeros and \(u\) ones, the product of \(1-w(F)\) over its neighbors \(F\) is at least
\[
(1-L_1)^z(1-L_0)^u:
\]
group factors by a conflicting coordinate, allowing repetitions, and use \(\prod_j(1-w_j)\ge1-\sum_j w_j\) in each group. Hence (2) gives \(\Pr(E)\le w(E)\prod_{F\sim E}(1-w(F))\). Avoidance of all the events follows. ([arxiv.org](https://arxiv.org/abs/1610.02420))

Here are rational certificates for (2); the displayed load bounds are rounded **up** from (1).

| \(m\) | \(k\) | \(a\) | \(b\) | \(p\) | \(L_1<\) | \(L_0<\) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 14 | \(2/3\) | \(2/5\) | \(0.372\) | \(0.05755\) | \(0.06714\) |
| 2 | 13 | \(157/200\) | \(24649/96049\) | \(0.2386\) | \(0.03001\) | \(0.06991\) |

For example, in the tighter second row,
\[
0.785(1-0.03001)>0.7614,\qquad
(24649/96049)(1-0.06991)>0.2386.
\]
This proves the lemma. \(\square\)

### Applying the lemma and preserving the prescribed edge

First suppose \(G\) has even order, and impose the short-cycle exclusions on \(G\) itself. Put \(H=G-E(C)\).

At **degree 16**, take \(D_v=N_H(v)\). Each set has size 14 and each vertex belongs to 14 indexed sets. If \(x,y\in D_v\) were joined by a two-edge arc \(xzy\) of \(C\), then \(z\ne v\), since \(vx,vy\) are not cycle edges. Thus \(xzyvx\) would be a 4-cycle. The first row of the lemma therefore gives an independent transversal. It even totally dominates \(H\).

At **degree 14**, take \(D_v=N_H[v]\). Size and incidence are both 13. Suppose \(x,y\in D_v\) bound a cycle arc of length 2 or 4. If one endpoint is \(v\), the arc and a chord form a cycle of length at most 5. If neither is \(v\) and the arc avoids \(v\), closing it by \(yvx\) gives a cycle of length at most 6. If \(v\) is internal to the arc, a subarc from \(v\) to an endpoint, together with their chord, already gives a shorter cycle. All cases contradict girth at least 7. The second row gives an independent transversal of the closed neighborhoods, hence a dominating set of \(H\).

Thomassen’s criterion now gives a second Hamiltonian cycle in both even-order cases. To remove the order restriction **and** retain \(e=xy\), take four disjoint copies of \(G-e\) and add the edges \(y_i x_{i+1}\), cyclically modulo four. The resulting graph is simple, \(r\)-regular, of even order, and Hamiltonian via the four copies of \(C-e\). A cycle using a joining edge must go around all four copies: it uses either both or neither of the two edges leaving each copy. Such a cycle has length at least eight. Thus the required short-cycle exclusion on \(G-e\) holds on the entire new graph.

By the even-order result, the new graph has a second Hamiltonian cycle. Every Hamiltonian cycle in it restricts to a spanning \(x_i y_i\)-path in each copy. At least one of the four paths in the second cycle must differ from the copy of \(C-e\); otherwise the two cycles are identical. Returning that path to \(G\) and adjoining \(e\) proves the theorem. \(\square\)

The limitation is specific: when a chord neighborhood contains vertices at the forbidden even spacings, multiple \(A\)-windows can require the **same** first 1. Their weights then need not multiply, invalidating the \(t^k\) estimate. Thus the argument gives short-cycle restrictions on potential counterexamples, not an unrestricted improvement of the \(r\ge17\) threshold or a resolution at \(r=4\).