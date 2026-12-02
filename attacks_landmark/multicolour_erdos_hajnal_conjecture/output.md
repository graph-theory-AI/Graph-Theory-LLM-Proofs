```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For the prescribed rainbow triangle, adding a fourth host colour strictly decreases the guaranteed size of a colour-omitting set: I improve the upper bound from n^(1/3)(log n)^2 to n^(1/3) times less than any fixed positive power of any fixed iterated logarithm.",
  "would_publish": true,
  "caveats": "This is an upper bound from a construction, not the polynomial lower bound asserted by the conjecture; even the four-colour rainbow-triangle case remains open.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Tung H. Nguyen, Erdős–Hajnal for excluding paths, arXiv:2610.24887v2",
    "Shenwei Huang, Yidong Zhou and Yuwen Zhou, The Erdős–Hajnal property for paths, arXiv:2611.01963",
    "Maria Axenovich and Lea Weber, A note on the multicolour version of the Erdős–Hajnal conjecture, DOI:10.1016/j.disc.2025.114437",
    "Jacob Fox, Andrey Grinshpun and János Pach, The Erdős–Hajnal conjecture for rainbow triangles, arXiv:1303.2951",
    "David Conlon, Jacob Fox and Vojtěch Rödl, Hedgehogs are not colour blind, arXiv:1511.00563",
    "Xiaoyu He, Ghaura Mahabaduge, Krishna Pothapragada, Josh Rooney and Jasper Seabold, Ramsey numbers of grid graphs, arXiv:2511.01215"
  ],
  "new_relative_to": "Axenovich–Weber, Proposition 1, gives h_4(n,T)=O(n^(1/3)(log n)^2), also implicit in the concluding remarks of Conlon–Fox–Rödl. The construction below proves h_4(n,T)=o(h_3(n,T)) and improves the corresponding lower bound for their function F(t)."
}
```

## Phase 1. Status as of November 30, 2026

I found **no resolution of the general conjecture**. There has been substantial progress since May 8 in its two-colour case. Nguyen proves the Erdős–Hajnal property for every induced path, and for two families extending paths and subdivided claws, in Theorems 1.2 and 1.3 of arXiv:2610.24887v2. Huang, Zhou and Zhou give another proof for every path in Theorem 1.1 of arXiv:2611.01963. Both papers describe mathematical contributions from language models; there is also a separate Google Research/DeepMind manuscript on paths. None of these results gives the assertion for arbitrary coloured patterns. ([arxiv.org](https://arxiv.org/html/2610.24887v2))

I searched both spellings of *multicolour Erdős–Hajnal*, the Axenovich–Weber and Fox–Grinshpun–Pach papers and work citing them, the four-colour triangle question, and the equivalent polynomial-growth question for three-colour Ramsey numbers of hedgehogs. I also checked the OpenAI manuscript index. One relevant citing paper, *Ramsey numbers of grid graphs*, uses multicolour Erdős–Hajnal as a hypothesis, not as a theorem. For the four-colour extremal function attacked below, the strongest upper bound I found was Proposition 1 of Axenovich–Weber. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/CONTENTS.md))

**Palette convention.** I use the literature's formulation: the host has a fixed palette, and the desired set omits one of its colours. The forbidden pattern need not use the whole palette. If “every colouring” in the question literally allows an unbounded host palette while retaining the conclusion “at most \(m-1\) colours,” that different statement is false: colour every edge differently and forbid a triangle with two red edges and one blue edge. The fixed-palette convention is explicit in Fox–Grinshpun–Pach and Axenovich–Weber. ([arxiv.org](https://arxiv.org/pdf/1303.2951))

## Phase 2. A strict separation for the rainbow triangle

Let \(T\) be the triangle with edge colours \(1,2,3\). For \(s\ge3\), let \(h_s(n,T)\) be the minimum, over all \(T\)-free colourings of \(K_n\) with palette \([s]\), of the largest size of a vertex set omitting some colour of \([s]\). Thus when \(s=4\), a triangle coloured \(1,2,4\) is allowed.

Fox–Grinshpun–Pach proved
\[
h_3(n,T)=\Theta\!\left(n^{1/3}(\log n)^2\right).
\]
The known construction for four colours gave the same **upper** bound, leaving open whether the fourth colour causes a strict asymptotic loss. ([arxiv.org](https://arxiv.org/pdf/1303.2951))

Write \(L_1(x)=\log x\) and \(L_{j+1}(x)=\log L_j(x)\), for \(x\) sufficiently large.

**Theorem.** For every fixed \(s\ge4\), integer \(r\ge1\), and \(\eta>0\),
\[
\boxed{\displaystyle
h_s(n,T)=o\!\left(n^{1/3}L_r(n)^\eta\right).}
\]
In particular, \(h_4(n,T)=o(h_3(n,T))\). The theorem does not assert \(h_4(n,T)=O(n^{1/3})\).

The construction changes one feature of the earlier lexicographic product: edges between two blocks need not have a common colour. Instead, each vertex offers a colour to an entire other block. An edge gets a primary colour only when its endpoints agree. This still prevents \(T\), but now a set omitting a colour must satisfy many independent restrictions if it occupies several blocks heavily.

### A covering lemma

Call \(1,2,3\) the *primary* colours and \(4,\ldots,s\) the *neutral* colours. An \(i\)-container family is a family of vertex sets such that every set omitting \(i\) is contained in a member. The containers themselves need not omit \(i\).

We prove the following stronger statement. Fix \(s\ge4\), \(k\ge1\), and \(A\ge3\). There exists a constant \(B\) such that, for all sufficiently large \(n\), there is a \(T\)-free colouring on \(n\) vertices with these properties:

1. Every set omitting a neutral colour has size at most \(n^{1/3}\).
2. For each primary \(i\) and each \(1\le j\le k\), there is an \(i\)-container family \(\mathcal C_j^i\) satisfying
   \[
   \max_{C\in\mathcal C_j^i}|C|
      =O\!\left(n^{1/3}L_j(n)^B\right),
   \qquad
   \log|\mathcal C_j^i|
      =O\!\left(\frac{n^{1/3}}{L_j(n)^A}\right).
   \tag{1}
   \]

The second bound matters: it allows random restrictions to control **all** the containers at the next step.

### Construction and two probabilistic estimates

We induct on \(k\), proving the statement for every \(A\) at each step. Choose a constant \(P>3(A+6)\) and put
\[
q=\lceil(\log n)^P\rceil,\qquad
a=\left\lceil(n/q)^{1/3}\right\rceil,\qquad N=a^3q.
\]
We construct on \(N\) vertices and restrict to \(n\); for large \(n\), \(n\le N\le8n\).

Make three successive partitions, each into \(a\) children per part. The \(a^3\) terminal parts, called *cells*, have size \(q\). For \(k=1\), colour each cell entirely with colour 4. For \(k>1\), put in each cell a fixed copy of the inductive colouring for parameters \(k-1,A+4\).

At split level \(j\in\{1,2,3\}\), suppress colour \(j\). For each vertex \(x\) and each sibling \(D\) of the child containing \(x\), independently choose a label
\[
\lambda(x,D)\ \text{uniformly from }\{1,2,3\}\setminus\{j\}.
\]
For vertices \(x,y\) first separated at this split, in children \(C,D\) respectively, give \(xy\) the common label if \(\lambda(x,D)=\lambda(y,C)\). Otherwise give \(xy\) an independent uniform neutral colour.

**There is no \(T\).** Consider the first split separating the vertices of a triangle. If they occupy three children, all three edges omit the suppressed colour. If two occupy one child, the outside vertex offers just one primary colour to that child, so the two crossing edges cannot have distinct primary colours. Triangles inside a terminal cell are covered by the choice of the cell colouring.

Set \(L=\lceil C_s\log N\rceil\), with \(C_s\) sufficiently large. We can fix the labels so that both of the following estimates hold.

* **Transversals.** At any split, every \(L\) vertices in distinct children see both unsuppressed primary colours and every neutral colour. Indeed, on a fixed transversal the edge colours are independent: no vertex-to-child label is used twice. Each colour in question has probability at least \(p_s=\min\{1/4,1/(2(s-3))\}\) on an edge. The failure probability is at most
  \[
  sN^{L+1}(1-p_s)^{\binom L2}=o(1).
  \tag{2}
  \]

* **Restrictions inside a cell.** Fix a cell, an ancestor split where \(i\) is unsuppressed, and a list of \(d\le L\) sibling children other than the one leading to the cell. Retain those vertices of the cell that do not offer \(i\) to **any** child on the list. For an inner container family of log-cardinality \(E\), every member \(C\) has at most
  \[
  2|C|\,2^{-d}+E+O_s(L^2)
  \tag{3}
  \]
  retained vertices, simultaneously for all these choices. We also use (3) with the singleton family consisting of the whole cell, so \(E=0\). To verify it, for fixed choices the retained count \(X\) is binomial with mean \(\mu=|C|2^{-d}\). Since \(\mathbb E e^X\le e^{(e-1)\mu}\), we have \(\Pr(X>2\mu+t)\le e^{-t}\). There are at most \(N^{L+O(1)}\) choices of cell, ancestor and list, and \(e^E\) members of the given family. Taking \(t=E+C'_sL^2\) gives the claim by a union bound, also over the fixed number of families.

A set omitting a neutral colour meets at most \(L\) children at each split by (2), so its size is at most \(qL^3=o(n^{1/3})\). It remains to treat a primary colour \(i\).

### The constraint imposed by an occupied child

Let \(S\) omit \(i\). At its suppressed level it may occupy all \(a\) children; at either other level it occupies at most \(L\). Thus it meets at most \(aL^2\) cells.

At a split where \(i\) is unsuppressed, orient each pair of occupied children \(C,D\) **from** a child none of whose \(S\)-vertices offers \(i\) to the other. Such a direction always exists: offers of \(i\) in both directions would give an \(i\)-edge in \(S\). Break ties arbitrarily. This defines a tournament on the occupied children.

For an occupied terminal cell \(Q\), let \(d(Q)\) be the larger of the two outdegrees of its ancestor children at the unsuppressed levels. Then
\[
\#\{Q:d(Q)\le t\}\le a(2t+1)^2
\quad(t\text{ a nonnegative integer}).
\tag{4}
\]
Indeed, a tournament has at most \(2t+1\) vertices of outdegree at most \(t\): the subtournament on \(b\) such vertices has \(\binom b2\le bt\) edges. Apply this at both unsuppressed levels; the remaining level contributes at most \(a\).

Record the occupied children and the tournaments. The logarithm of the number of possible records is
\[
O_s(aL^4).
\tag{5}
\]
At an unsuppressed split, listing at most \(L\) children and orienting their pairs costs \(O_s(L^2)\) bits, and there are \(O(aL^2)\) occupied internal nodes in total. At the suppressed level there are at most \(L^2\) occupied parents, each requiring at most \(a\) bits to specify its occupied children.

A record determines, for each occupied cell \(Q\), a list of \(d(Q)\) outward neighbours at one ancestor split. All of \(S\cap Q\) survives the restriction for this list. This is where it is important that (3) holds simultaneously, before \(S\) is chosen.

### Building the container families

For the first family, simply take the union of all occupied cells in each record. Its size is at most \(aL^2q=n^{1/3}(\log n)^{O(1)}\). Its log-cardinality is at most (5), which is \(O(n^{1/3}/(\log n)^A)\) by the choice of \(P\). This proves (1) for \(j=1\) and completes the base case \(k=1\).

For \(k>1\), fix \(2\le j\le k\). Write \(U_\ell=L_\ell(q)\). By induction, an inner family at level \(\ell\le k-1\) has maximum member size and log-cardinality bounded respectively by
\[
M_\ell=O(q^{1/3}U_\ell^{B'}),\qquad
E_\ell=O(q^{1/3}/U_\ell^{A+4})
\tag{6}
\]
for a fixed \(B'\). Choose thresholds \(t_\ell=\lceil cU_\ell\rceil\), with \(c\) large enough that
\[
q2^{-t_1}\le1,\qquad
M_\ell 2^{-t_{\ell+1}}\le q^{1/3}/t_\ell^2
\quad(1\le\ell<k-1).
\tag{7}
\]
Such a constant exists because \(U_{\ell+1}=\log U_\ell\). For large \(n\) the thresholds are decreasing.

For each record we form an outer container by taking the following pieces. In each cell where an inner container is called for, allow all choices from the indicated family. One of those choices covers \(S\cap Q\).

| Cells | Piece taken in \(Q\) | Total size over these cells |
|---|---|---|
| \(d(Q)>t_1\) | The whole cell after the record's restriction | \(O_s(aL^4)\) |
| \(t_{\ell+1}<d(Q)\le t_\ell\), \(1\le\ell\le j-2\) | A level-\(\ell\) inner container after restriction | \(O_s(aq^{1/3})\) for each \(\ell\) |
| \(d(Q)\le t_{j-1}\) | A level-\((j-1)\) inner container | \(O(aq^{1/3}U_{j-1}^{B'+2})\) |

For the first row, (3) and (7) leave \(O_s(L^2)\) vertices per cell. For the middle row, (3), (6) and (7) leave \(O_s(q^{1/3}/t_\ell^2)\) per cell: here \(L^2t_1^2=O(q^{1/3})\). There are \(O(at_\ell^2)\) such cells by (4). The last row follows directly from (4) and (6).

It remains to count the containers, not just to bound their sizes. In addition to the record, using the level-\(\ell\) inner family costs at most
\[
O(at_\ell^2 E_\ell)
   =O\!\left(aq^{1/3}/U_\ell^{A+2}\right)
\]
in log-cardinality. This applies also to the last row with \(\ell=j-1\). There is no inner choice in the first row. Since \(aq^{1/3}=\Theta(n^{1/3})\) and \(U_{j-1}=\Theta(L_j(n))\), summing these costs and (5) proves the cardinality bound in (1). The size bounds in the table prove its other bound after increasing \(B\). Restricting all sets and the colouring to \(n\) vertices preserves the conclusions. This completes the induction.

Finally, apply the lemma with \(k=r+1\) and \(A=3\). For a primary colour, every avoiding set has size \(O(n^{1/3}L_{r+1}(n)^B)\); neutral colours already satisfy the stronger \(n^{1/3}\) bound. Since \(L_{r+1}(n)^B=o(L_r(n)^\eta)\), the theorem follows.

### Consequence and remaining gap

Let \(F(t)\) be the four-colour threshold of Conlon–Fox–Rödl: the least \(n\) forcing \(T\) or a \(t\)-vertex set omitting a colour. Their construction gave \(F(t)=\Omega(t^3/\log^6t)\), and their Theorem 2(ii) bounds the three-colour Ramsey number of the 3-uniform hedgehog \(H_t\) from below by \(F(t)\). Inverting the theorem above gives, for every fixed \(r\ge1\) and \(\eta>0\), for all sufficiently large \(t\),
\[
r_3(H_t;3)\ \ge\ F(t)\ \ge\ \frac{t^3}{L_r(t)^\eta}.
\]
Indeed, taking \(n=\lfloor t^3/L_r(t)^\eta\rfloor\) in the theorem with exponent \(\eta/3\) gives \(h_4(n,T)<t\). ([arxiv.org](https://arxiv.org/pdf/1511.00563))

Thus the fourth colour causes a **strict asymptotic loss** compared with the sharp three-colour theorem, not merely a possibility of loss. What remains unknown is in the opposite direction: whether some fixed \(\varepsilon>0\) guarantees \(h_4(n,T)\ge n^\varepsilon\). That is precisely Axenovich–Weber's Question 2, and the construction does not settle it. ([arxiv.org](https://arxiv.org/pdf/1303.2951))