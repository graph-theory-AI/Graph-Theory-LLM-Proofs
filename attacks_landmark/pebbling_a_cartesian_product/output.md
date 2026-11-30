```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For every fixed finite connected graph G, Graham’s inequality holds with every sufficiently long path or cycle, without a two-pebbling hypothesis; for paths and even cycles there is also an exact criterion for attaining the diameter lower bound.",
  "would_publish": true,
  "caveats": "The length threshold depends on G and is not optimized. The result does not settle arbitrary pairs or determine the pebbling number of the unextended Lemke square.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Lluis Eriksson, The 2-Pebbling Property, Sharp t-Pebbling Numbers, and Graham’s Conjecture for Split Graphs, DOI 10.5281/zenodo.24641968, v1, Theorem 1.3",
    "David S. Herscovici, Pebbling Cartesian products of C5, DOI 10.1016/j.disc.2025.114943",
    "Jonad Pulaj, Kenan Wood and Carl Yerger, Bilevel Programming for Pebbling Numbers of Lemke Graph Products, arXiv:2411.19314, Theorem 1",
    "David Moews, Pebbling Graphs, expanded manuscript dated December 17, 1995, Lemmas 10–11; journal version DOI 10.1016/0095-8956(92)90043-W",
    "John Asplund, Glenn Hurlbert and Franklin Kenter, Pebbling on Graph Products and other Binary Graph Constructions, arXiv:1801.07808",
    "Nopparat Pleanmani, Nuttawoot Nupo and Somnuek Worawiset, Bounds for the pebbling number of product graphs, DOI 10.22108/TOC.2021.128705.1855"
  ],
  "new_relative_to": "Moews’s long-path estimate leaves an additive O_G(k) error, which matters when p(G)=2^diam(G). I remove that error exactly when every diametral interval covers G, extend the criterion to even cycles, and prove the eventual product inequality for odd cycles as well. The path and cycle product theorems I found do not give this arbitrary-factor conclusion."
}
```

## Phase 1 — Status as of November 30, 2026

I found no proof or counterexample for the general conjecture. The clearest development **since May 8** is Lluis Eriksson’s November 28 AI-assisted preprint. Its Theorem 1.3 claims Graham’s inequality when one factor is a connected split graph and the other is a tree, clique, hypercube, complete bipartite graph, or complete multipartite graph. I checked the theorem in the manuscript; I do not rely on its proof below. ([airr.science](https://airr.science/papers/ARR-2026-0744Q5DQQJ8AV8QC/ARR-2026-0744Q5DQQJ8AV8QC-v1.pdf))

Two results omitted from the supplied review are relevant. Herscovici’s May 2026 paper proves \(p(C_5\Box G)\le 5p(G)\) under the odd two-pebbling hypothesis and gives \(p(C_5^{\Box 3})=125\). Pulaj, Wood and Yerger’s Theorem 1 verifies the conjectured bound for products of eight-vertex Lemke graphs **when the initial support has size at most four**. That restriction is on the configuration, not on the target. I searched recent arXiv results, citation trails for the named product papers, and AI-assisted work; the `openai/math` manuscript index had no match for “pebbling.” Hurlbert’s November 3 talk also described special cases rather than a general resolution. ([api.openalex.org](https://api.openalex.org/works/doi:10.1016/J.DISC.2025.114943))

## Phase 2 — Long paths and cycles

Write
\[
I_X(a,b)=\{v:\operatorname{dist}(a,v)+\operatorname{dist}(v,b)
                         =\operatorname{dist}(a,b)\}.
\]
Thus \(I_X(a,b)\) is the union of the shortest \(a\)-\(b\) paths, not necessarily the vertex set of one path.

**Theorem.** Let \(G\) be a finite connected graph of order \(n\) and diameter \(d\), and put \(q=2^d\). Suppose \(k\ge4\) and
\[
5n(q-1)(2k+1)\ \le\ 2^{\lfloor k/2\rfloor}. \tag{1}
\]
Then
\[
p(G\Box H)\le p(G)p(H)
\qquad\text{for }H=P_{k+1},\ C_{2k},\ C_{2k+1}.
\]
Moreover, for either \(H=P_{k+1}\) or \(H=C_{2k}\),
\[
p(G\Box H)=2^{d+k}
\quad\Longleftrightarrow\quad
I_G(u,r)=V(G)\ \text{for every pair }u,r\text{ at distance }d. \tag{2}
\]

In particular, for any given \(G\), testing Graham’s conjecture against **all** paths and cycles reduces to finitely many lengths, with a cutoff computable without knowing \(p(G)\).

The distinction from the prior long-path bound is important. Lemmas 10–11 of Moews’s expanded manuscript already give an upper bound \(2^{d+k}+O_G(k)\) and reduce the possible worst targets for long paths to peripheral endpoints. This proves the eventual inequality if \(p(G)>2^d\), but not if \(p(G)=2^d\). Classical path and even-cycle results also apply under the odd two-pebbling hypothesis. The argument below handles the equality case without that hypothesis. ([djm.cc](https://www.djm.cc/dmoews/pebbling-graphs.pdf))

### 1. What one pebble can save

Let \(a,b\) be at distance \(h\) in any graph. If \(v\in I(a,b)\), then **one pebble at \(v\)** reduces the number needed from a pile at \(a\) to
\[
2^h-2^{\operatorname{dist}(a,v)}. \tag{3}
\]
Indeed, writing \(j=\operatorname{dist}(a,v)\), use that many pebbles at \(a\) to send \(2^{h-j}-1\) pebbles to \(v\), then send one to \(b\).

Conversely, if \(v\notin I(a,b)\), then \(2^h-1\) pebbles at \(a\) and one at \(v\) **cannot** reach \(b\). To see this, give each pebble at \(x\) weight \(W(x)=2^{\operatorname{dist}(a,x)}\). Total weight never increases. Mark the pebble at \(v\) and follow its descendant, treating a move as merging its two inputs. A pebble reaching \(b\) must have the marked ancestor: the pile at \(a\) alone has weight less than \(W(b)\). But along the marked descendant’s route there must be a first step that does not increase distance from \(a\); otherwise that route extends a shortest \(a\)-\(v\) path to a shortest \(a\)-\(b\) path. At that step the total weight drops by at least \(W(v)\), leaving less than \(2^h\). This proves the converse.

Consequently \(p(G)\ge q\), and if \(p(G)=q\), the interval condition in (2) is necessary. Under that condition, each vertex \(r\) of eccentricity \(d\) has a **unique** vertex \(u\) at distance \(d\): a second such vertex could not belong to \(I_G(u,r)\).

### 2. Projection to one fiber

Fix a target \((r,s)\in G\Box H\), and let \(D(x,y)\) be the initial configuration. Write
\[
b_x=2^{\operatorname{dist}_G(x,r)},\qquad
z_{xy}=\left\lfloor\frac{D(x,y)}{b_x}\right\rfloor,\qquad
D'(x,y)=b_xz_{xy},\qquad E=n(q-1)|V(H)|.
\]
Rounding discards at most \(E\) pebbles in total. Each group of \(b_x\) pebbles counted here can independently send one to \((r,y)\). Thus, if \(D\) cannot reach the target,
\[
\sum_{x,y}z_{xy}\le p(H,s)-1,\qquad
|D|\le \bigl(\max_x b_x\bigr)(p(H,s)-1)+E, \tag{4}
\]
where \(p(H,s)\) is the rooted pebbling number.

For the three choices of \(H\), condition (1) gives \(5E\le 2^{\lfloor k/2\rfloor}\), while \(p(H)\ge2^k\). Hence (4) proves Graham’s inequality immediately if \(p(G)\ge q+1\). It also rules out an unsolvable configuration of size \(q p(H)\) whenever \(r\) has eccentricity less than \(d\), since then \(\max b_x\le q/2\).

It remains to prove the stronger conclusions under the interval condition. This covers the remaining case \(p(G)=q\). We can take \(q\ge2\), since \(G=K_1\) is immediate, and take \(r\) peripheral with unique farthest vertex \(u\).

### 3. Odd cycles

Let \(H=C_{2k+1}\), and denote its \(q\)-pebbling number by \(p_q(H)\): this is the number sufficient to deliver \(q\) pebbles to any one target. The cycle formulas are
\[
p(H)=\frac{4\cdot2^k-(-1)^k}{3},\qquad
p_q(H)=p(H)+(q-1)2^k.
\]
See Herscovici’s cycle result as stated in Proposition 2.3 of *\(t\)-Pebbling and Extensions*. ([glennhurlbert.github.io](https://glennhurlbert.github.io/Papers/tPE.pdf))

If \(D\) is unsolvable, its restriction to \(\{u\}\times H\) contains at most \(p_q(H)-1\) pebbles. Otherwise we can put \(q\) on \((u,s)\) and send one to \((r,s)\). On the other hand, \(b_x\le q/2\) for every \(x\ne u\). Counting the rounded pebbles in these two parts gives
\[
2(|D|-E)
 \le 2|D'|
 \le q\sum_{x,y}z_{xy}+\sum_y D'(u,y)
 \le q(p(H)-1)+p_q(H)-1. \tag{5}
\]
The saving is
\[
q p(H)-p_q(H)=(q-1)(p(H)-2^k)
                 \ge \frac{2^k-1}{3}\ge 2E,
\]
where the last inequality follows from (1) and \(k\ge4\). Substitution in (5) yields \(|D|<q p(H)\), as required.

### 4. Paths and even cycles: attaining the diameter bound

Now \(H=P_{k+1}\) or \(C_{2k}\), so \(p(H)=2^k\). Set \(Q=q2^k\), and suppose an unsolvable \(D\) has exactly \(Q\) pebbles. For a path, the target coordinate \(s\) cannot be an interior vertex: if its distances to the ends are \(j,k-j>0\), then \(p(H,s)-1=2^j+2^{k-j}-2\le2^{k-1}\), contradicting (4). The rooted path and even-cycle formulas used here are classical. ([ajc.maths.uq.edu.au](https://ajc.maths.uq.edu.au/pdf/65/ajc_v65_p124.pdf))

Let \(a\) be the vertex of \(H\) opposite \(s\), put \(U=(u,a)\), \(R=(r,s)\), and let \(t\) be the number of pebbles outside \(U\). We first show that
\[
t<5E. \tag{6}
\]

For a path \(J\) with endpoint \(s\), a distribution \(c\) reaches \(s\) if \(\sum_y 2^{-\operatorname{dist}_J(y,s)}c(y)\ge1\): greedily carrying pairs toward \(s\) gives the floor of this sum at \(s\). Apply this test to the projected pebbles \(z_{xy}\). For \(H=P_{k+1}\), use \(J=H\). For \(H=C_{2k}\), use both spanning paths obtained by deleting one of the two edges incident to \(s\). Each test must fail. Denote by \(w(y)\) the average of \(2^{k-\operatorname{dist}_J(y,s)}\) over the paths used. Then
\[
\sum_{x,y}\frac{q}{b_x}w(y)D'(x,y)<Q. \tag{7}
\]
The endpoint path test is also the basic path weight inequality used in graph pebbling. ([glennhurlbert.github.io](https://glennhurlbert.github.io/Papers/WFLGPpub.pdf))

We have \(w(a)=1\) and \(w(y)\ge5/4\) for \(y\ne a\). For the cycle, a vertex at clockwise position \(i\ne0,k\) has average weight
\[
\frac{2^{k-i}+2^{i-k}}2\ge\frac54;
\]
the root itself has weight \(2^k\). For the path, every non-opposite vertex has weight at least \(2\). Since \(q/b_x\ge2\) for \(x\ne u\), **every coefficient in (7) except the one at \(U\) is at least \(5/4\)**. Consequently
\[
Q>|D'|+\tfrac14|D'|_{\text{outside }U}
  \ge Q-E+\tfrac14(t-E),
\]
which proves (6).

Return now to the **original**, unrounded configuration. Put \(\ell=\lfloor k/2\rfloor\). By (1) and (6), \(t\le2^\ell\). Every vertex of the product lies on a shortest \(U\)-\(R\) path, since distances add in a Cartesian product and each factor has the required interval property for these endpoints.

* If a pebble outside \(U\) is at a vertex \(v\) with \(\operatorname{dist}(U,v)\ge\ell\), it saves at least \(2^\ell\ge t\) pebbles from the pile by (3). The \(Q-t\) pebbles at \(U\) therefore suffice.
* Otherwise all \(t\) pebbles outside \(U\) are within distance \(<\ell\) of it. There are one or two length-\(k\) paths from \(a\) to \(s\) in \(H\), according as \(H\) is a path or even cycle. Choose one containing the second coordinates of at least \(m\ge t/2\) of these pebbles. On that path take the vertex \(y_0\) at distance \(\ell\) from \(s\), and put \(Z=(r,y_0)\). Each selected pebble lies in \(I(U,Z)\): its second coordinate is on the segment from \(a\) to \(y_0\), and its first coordinate belongs to \(I_G(u,r)\).

For the second case, we need \(B=2^\ell\) pebbles at \(Z\), each costing \(A=2^{d+k-\ell}\) from \(U\) without assistance. Assign the \(m\) selected pebbles to **distinct** deliveries; this is possible because \(m\le t\le B\). Each saves at least two pebbles from \(U\) by (3), since it is not itself at \(U\). The total cost from the pile is at most
\[
m(A-2)+(B-m)A=Q-2m\le Q-t.
\]
The deliveries can be performed with disjoint groups of pebbles, regardless of overlaps between their routes. The resulting \(B\) pebbles at \(Z\) reach \(R\). This contradiction proves \(p(G\Box H)=Q\) under the interval condition; the lower bound is the diameter bound.

Finally, if the interval condition fails, choose a diametral pair \(u,r\) and \(x\notin I_G(u,r)\). Then \((x,a)\notin I(U,R)\). By the converse in Step 1, \(Q-1\) pebbles at \(U\) and one at \((x,a)\) cannot reach \(R\). This proves the reverse implication in (2), in fact for every such path or even cycle, without a length restriction. \(\square\)

### Consequence for the Lemke square

The standard Lemke graph \(L\) has eight vertices, diameter three, and \(p(L)=8\). Thus it satisfies the interval condition. That condition passes to Cartesian products: diametral pairs project to diametral pairs in both factors, and their intervals are products of the two intervals. Hence \(L\Box L\) satisfies it **without assuming** \(p(L\Box L)=64\). ([ajc.maths.uq.edu.au](https://ajc.maths.uq.edu.au/pdf/65/ajc_v65_p124.pdf))

For \(G=L\Box L\) we have \(n=q=64\), and (1) holds for every \(k\ge42\) (check \(k=42,43\), then increase by two). Therefore
\[
\boxed{\quad
p(L\Box L\Box P_{k+1})
=p(L\Box L\Box C_{2k})
=64\cdot2^k \qquad(k\ge42).
\quad}
\]
This is an unrestricted-configuration result for the extended products. There is no cancellation step that removes the path or cycle and yields the pebbling number of \(L\Box L\).

### A separate consequence for Cartesian powers

The elementary estimate (4) also determines the exponential growth rate for powers of **any** fixed connected graph:
\[
\lim_{j\to\infty}p(G^{\Box j})^{1/j}=\max\{n,2^d\}.
\]
Indeed, put \(F_j=p(G^{\Box j})-1\), \(F_0=0\). Applying (4) with \(H=G^{\Box(j-1)}\) gives
\[
F_j\le qF_{j-1}+n(q-1)n^{j-1}.
\]
For \(M=\max(n,q)\), iteration yields \(F_j\le n(q-1)jM^{j-1}\). The lower bound \(p(G^{\Box j})\ge M^j\) follows from the order and diameter lower bounds. This sharpens, at the level of the exponential rate, the bounds explicitly stated in Asplund–Hurlbert–Kenter, Corollary 3.4, and Pleanmani–Nupo–Worawiset, Corollary 2.5. It does not imply the conjectured inequality at each finite exponent. ([ajc.maths.uq.edu.au](https://ajc.maths.uq.edu.au/pdf/71/ajc_v71_p246.pdf))