```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The general problem remains open, but equality holds after deleting any matching of size one or two from any complete graph or complete bipartite graph.",
  "would_publish": true,
  "caveats": "The proof uses the local detector theorem of Schaefer and Štefankovič from a November 2026 preprint; it does not give a redrawing theorem for arbitrary graphs.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Marcus Schaefer and Daniel Štefankovič, Crossing Numbers of Complete Graphs: the independent odd crossing number, arXiv:2611.21516",
    "Ankan Sadhu, The crossing number of K_{m,n} with one edge deleted, DOI:10.13140/RG.2.2.30591.44965",
    "Stefan Felsner, Antipodal Pairs and Crossing Numbers, DOI:10.4230/LIPIcs.GD.2026.22",
    "Oriol Solé Pi, Pair Crossing Number, Cutwidth, and Good Drawings on Arbitrary Point Sets, DOI:10.1007/s00454-024-00708-z",
    "Jacob Fox, János Pach, and Andrew Suk, From Local Pair-Crossing Number to Local Crossing Number, DOI:10.4230/LIPIcs.GD.2025.31"
  ],
  "new_relative_to": "Schaefer–Štefankovič prove equality for the intact complete and complete bipartite graphs. Sadhu and Kang give ordinary crossing-number formulas for one-edge deletions. The result below gives sharp lower bounds for independent oddly crossing pairs after one or two matching edges are deleted, including the two-edge bipartite case raised by Sadhu."
}
```

## Phase 1 — Status as of November 30, 2026

**I found no resolution for arbitrary graphs.** The important advance since the May 8 review is Schaefer and Štefankovič’s November 16 preprint. Its Theorems 1 and 2 prove that the *independent odd crossing number* \(\operatorname{iocr}\) equals \(\operatorname{cr}\) for every \(K_N\) and \(K_{m,n}\). Since
\[
\operatorname{iocr}(G)\leq \operatorname{pair\text{-}cr}(G)\leq \operatorname{cr}(G),
\]
this settles the question for both families. Section 10 explicitly leaves the general pair-crossing question open. The authors credit ChatGPT 5.6 Pro and build on OpenAI’s September 23 manuscripts, which treated the ordinary crossing number. ([arxiv.org](https://arxiv.org/pdf/2611.21516))

The best general bound I found is still Solé Pi’s \(O(\operatorname{pair\text{-}cr}^{3/2})\). The Fox–Pach–Suk result concerns a maximum **per edge**, not the total in this problem. ([link.springer.com](https://link.springer.com/article/10.1007/s00454-024-00708-z))

There is also recent work directly relevant to an attack by edge deletion. Sadhu’s Theorem 1.1 gives the **ordinary** crossing number of \(K_{m,n}-e\); the paper ends by asking about deletion of two or more edges, in particular a matching. Kang’s Theorem A, MathDB:2610.00027v2, gives the ordinary formula for \(K_N-e\), using two polynomial spaces that vanish on the missing edge in different argument positions. Felsner gives drawings for \(K_N\) minus a matching of arbitrary size. Thus the ordinary one-edge formulas and the complete-graph drawing constructions are **not** the novelty claimed below. ([researchgate.net](https://www.researchgate.net/publication/415807828_The_crossing_number_of_K_with_one_edge_deleted))

## Phase 2 — Equality after deleting a short matching

Write
\[
 A_j=\left\lfloor j/2\right\rfloor,\qquad
 a_j=\left\lfloor (j-1)/2\right\rfloor,\qquad
 C_j=\binom{A_j}{2},\qquad c_j=\binom{a_j}{2}.
\]

**Theorem.** Let \(F\) be a matching of size \(d\in\{1,2\}\) in \(H\). For each of the following families, the three crossing numbers have the indicated common value:
\[
\begin{array}{c|l}
 H & \operatorname{iocr}(H-F)=\operatorname{pair\text{-}cr}(H-F)=\operatorname{cr}(H-F)\\ \hline
 K_{m,n}
 & A_ma_m A_na_n-d\,a_ma_n
       +\mathbf1_{\{m,n\ \mathrm{both\ odd}\}}\binom d2\\[2mm]
 K_N
 & C_Nc_N-d\,c_N+\mathbf1_{\{N\ \mathrm{odd}\}}\binom d2 .
\end{array}
\]

For example, deleting two disjoint edges from \(K_{7,7}\) leaves a graph drawable with \(64\) crossings, and **every** drawing has at least \(64\) independent edge pairs crossing oddly. Adjacent edges are allowed to cross in the lower-bound argument.

The idea is to put the deleted edges back in arbitrary positions, use a crossing identity for the complete graph, and choose the polynomials so that the added edges make no contribution. With two deletions, placing one vanishing condition in each argument, rather than both in the same argument, recovers the \(+1\) in the odd cases.

### Algebraic inputs and counting principle

Use a distinct indeterminate for each vertex and work over the rational-function field in these indeterminates over \(\mathbb F_2\). We need two results of Schaefer–Štefankovič:

1. A drawing has a bilinear edge-chain pairing \(R\) which vanishes on pairs of cycles. On independent edges it is their crossing parity. On the edges of a star, \(L_{pq}=R(e_p,e_q)\) satisfies \(L_{pq}+L_{qp}=1\) for \(p\ne q\). This last property holds **even when adjacent edges cross**. ([arxiv.org](https://arxiv.org/html/2611.21516v1))
2. Write \(\mathcal P_{h,k}\) for bivariate polynomials of individual degrees at most \(h,k\). For vertex labels \(z_1,\ldots,z_\ell\), put \(\lambda_p=\prod_{q\ne p}(z_p+z_q)^{-1}\). If \(L\) is any tournament matrix, then the pairing
   \[
   (f,g)\longmapsto
   \sum_{p\ne q} L_{pq}\lambda_p\lambda_q(z_p+z_q)
                    f(z_p,z_q)g(z_p,z_q)
   \tag{1}
   \]
   is nondegenerate between \(\mathcal P_{h,k}\) and \(\mathcal P_{k,h}\), where
   \(h=\lceil(\ell-3)/2\rceil,\ k=\lfloor(\ell-3)/2\rfloor\), for \(\ell\ge3\). This is their Theorem 3 and Corollary 4.1. Its determinant stays nonzero on adjoining the other vertex labels. ([arxiv.org](https://arxiv.org/pdf/2611.21516))

Fix any drawing of \(H-F\) and extend it to \(H\) without changing crossings among the old edges. For instance, one can first realize the planarization polygonally with its rotations preserved and then add generic polygonal arcs. Let \(T\) consist of the **ordered** pairs of independent old edges crossing oddly. Thus \(|T|=2w\), where \(w\) is the number of unordered such pairs.

We evaluate polynomials \(P(x,u,y,v)\) at the endpoint labels of the two edges. Write \(W^\tau\) for the space obtained from \(W\) by exchanging the two edge arguments. We use this counting principle:

> If evaluation on \(T\) is injective on \(W\), and the evaluation images of \(W,W^\tau\) are orthogonal for a nonsingular diagonal bilinear form on the coordinate space of \(T\), then \(w\ge\dim W\).

Indeed, swapping the two edges permutes \(T\), so both images have dimension \(\dim W\). Orthogonality gives \(2\dim W\le |T|\).

### Complete bipartite graphs

The cases \(\min(m,n)\le2\) are planar. Assume \(m,n\ge3\), and abbreviate
\[
 A=A_m,\quad a=a_m,\quad B=A_n,\quad b=a_n.
\]
Label the two parts by \(t_i\) and \(z_p\), with respective Lagrange weights \(\alpha_i,\beta_p\). Denote the edge \(ip\) by \(e_{ip}\).

For every polynomial \(J(x,u,y,v)\) of degrees at most \(m-2\) in each of \(x,y\) and \(n-2\) in each of \(u,v\), the completed drawing satisfies
\[
 \sum_{i,k,p,q}\alpha_i\alpha_k\beta_p\beta_q
 R(e_{ip},e_{kq})J(t_i,z_p,t_k,z_q)=0.                   \tag{2}
\]
Indeed, the chains \(\sum_{i,p}\alpha_i\beta_p t_i^r z_p^s e_{ip}\) have zero boundary for \(r\le m-2,\ s\le n-2\): the relevant sums of powers against the Lagrange weights vanish. Pair two such cycles and extend from monomials by linearity. This derivation of the identity uses neither parity assumption on \(m,n\). ([arxiv.org](https://arxiv.org/html/2611.21516v1))

Partition \(F=F_1\sqcup F_2\) with \(|F_1|\le A,\ |F_2|\le a\). Take \(W\) to have individual degree bounds
\[
 (A-1,B-1,a-1,b-1)
\]
in \((x,u,y,v)\), and impose the following polynomial identities:
\[
 \begin{aligned}
 P(t_i,z_p,y,v)&=0 &&(e_{ip}\in F_1),\\
 P(x,u,t_i,z_p)&=0 &&(e_{ip}\in F_2).
 \end{aligned}                                                \tag{3}
\]
The space is the tensor product of the two corresponding evaluation kernels. Within either set of constraints the first-class endpoints are distinct, so interpolation in that endpoint alone makes the evaluations independent. Consequently
\[
 \dim W=(AB-|F_1|)(ab-|F_2|).                                \tag{4}
\]

**Orthogonality.** Apply (2) to \(J=(x+y)(u+v)PQ\), for \(P\in W,\ Q\in W^\tau\). The degree bounds hold since \(A+a=m-1,\ B+b=n-1\). The first two factors kill shared endpoints. If either edge is missing, one of \(P,Q\) kills the term by (3). What remains is the pairing on \(T\) with diagonal entries
\[
 \alpha_i\alpha_k\beta_p\beta_q(t_i+t_k)(z_p+z_q),
\]
all nonzero.

**Injectivity.** Suppose a nonzero \(P\in W\) vanishes on \(T\), and choose one of minimum \(x\)-degree. Fix a first-class vertex \(j\) incident to no deleted edge. Partition the other \(m-1\) first-class indices into sets \(I,J_0\) of sizes \(a,A\), respectively, putting the first endpoints of \(F_2\) in \(I\) and those of \(F_1\) in \(J_0\). This is possible because \(F\) is a matching. Let \(U,V\) be the products of the linear factors with roots indexed by \(I,J_0\), respectively, normalized to take value \(1\) at \(t_j\).

For arbitrary \(S\in\mathcal P_{b-1,B-1}\), apply (2) to
\[
 (u+v)P(x,u,y,v)U(x)V(y)S(u,v).                              \tag{5}
\]
The \(x,y\) degrees are at most \(A+a-1=m-2\); the \(u,v\) degrees are at most \(B+b-1=n-2\). A missing edge in the first position is killed by \(P\) or \(U\), and one in the second position by \(P\) or \(V\). For independent old edges the product \(RP\) vanishes. The factor \(u+v\) kills a shared second-class endpoint. Thus only \(i=k\) can survive, and \(U(t_i)V(t_i)\) then forces \(i=k=j\).

After cancellation of \(\alpha_j^2\), the resulting equation is exactly (1) at the star of \(j\), with \(f(u,v)=P(t_j,u,t_j,v)\) and \(g=S\). Its degree parameters are \(B-1,b-1\). Nondegeneracy gives
\[
 P(t_j,u,t_j,v)\equiv0.
\]
There are at least \(m-2\) such indices \(j\), whereas \(P(x,u,x,v)\) has \(x\)-degree at most \(m-3\). Hence \(x+y\) divides \(P\).

Dividing by \(x+y\) preserves (3): after either edge specialization the divisor is still a nonzero polynomial in the unspecialized arguments. The quotient still vanishes on \(T\), since \(t_i+t_k\ne0\) on \(T\). This contradicts minimality of the \(x\)-degree and proves injectivity.

The counting principle now gives (4) as a lower bound on \(w\). For one deletion take \(F_1=F\). For two deletions with an even part, interchange the parts if necessary so that \(m\) is even; then \(A\ge2\), and again take \(F_1=F\). For two deletions with both parts odd, put one edge in each set. In this case \(AB=ab\), and the bound is \((ab-1)^2\). These are precisely the three claimed lower bounds.

**Attaining them.** Use the balanced-axis drawing: split each part as evenly as possible between the two rays of its coordinate axis, with generic distances. Its crossing count is \(AaBb\), by choosing two points on each bounding ray of a quadrant. In a quadrant on the two larger rays, the edge from the nearest horizontal point to the farthest vertical point crosses exactly \(ab\) edges. This is the one-edge construction of Chia and Lee. ([combinatorialpress.com](https://combinatorialpress.com/article/ars/Volume%20121/volume-121-paper-35.pdf))

For two deletions with both parts odd, use that edge and the edge from the farthest horizontal point to the nearest vertical point in the same quadrant. Each has \(ab\) crossings and they cross one another, so deletion saves \(2ab-1\). If \(m\) is even, use the two different horizontal rays and the same larger vertical ray: take nearest-to-farthest in one quadrant and farthest-to-nearest in the other. These edges have distinct endpoints and do not cross, so deletion saves \(2ab\).

### Complete graphs

For \(N\le4\) the formula follows from planarity. Assume \(N\ge5\). Use labels \(t_1,\ldots,t_N\) with weights \(\alpha_i\), and put
\[
 h=A_N-2,\qquad k=a_N-2,\qquad h+k=N-5.
\]
Use (2) with both lists equal to the \(t\)-list, \(e_{ip}=e_{pi}\), and \(e_{ii}=0\). There is also a version summed over \(i<p,\ k'<q\) instead of both endpoint orders, when the test polynomial is symmetric in each edge’s endpoints and vanishes on its diagonal. To see this, group the cycle coefficients on an unordered edge: a monomial gives \(x^r u^s+x^s u^r\). Products of two such expressions span precisely the separately symmetric, separately diagonal-vanishing tests. Thus the unordered identity follows by pairing cycles, **not** by dividing an ordered sum by four in characteristic two. These are the two identities of Schaefer–Štefankovič, Lemma 5.1. ([arxiv.org](https://arxiv.org/html/2611.21516v1))

Choose \(F_1,F_2\) as follows: for one deletion put it in \(F_1\); for two deletions split them if \(N\) is odd and put both in \(F_1\) if \(N\) is even. Temporarily exclude \(N=6,d=2\).

Take \(W\) symmetric within each edge argument, of individual degrees at most \(h,h,k,k\), with the first argument vanishing on \(F_1\) and the second on \(F_2\) as in (3). The symmetric two-variable spaces have dimensions \(C_N,c_N\). When two conditions occur in the same argument, \(N\ge8\), and \(1,x+u\) distinguish the two missing edges because their endpoint-label sums are distinct. Hence
\[
 \dim W=(C_N-|F_1|)(c_N-|F_2|).                              \tag{6}
\]
For orthogonality multiply \(PQ\), \(P\in W,\ Q\in W^\tau\), by the product of all six pairwise differences of \(x,u,y,v\). The result is a valid test for the unordered identity, of individual degree at most \(h+k+3=N-2\). Only pairs in \(T\) contribute and their diagonal coefficients are nonzero.

For injectivity, again take a nonzero kernel polynomial \(P\) of minimum \(x\)-degree. At any vertex \(j\) outside the matching, partition the other vertices into sets of sizes \(k+2,h+2\), placing **both endpoints** of each \(F_2\)-edge in the first set and both endpoints of each \(F_1\)-edge in the second. The choices above ensure capacity: two edges in \(F_1\) require \(h+2\ge4\), which holds for even \(N\ge8\). Form normalized root products \(U,V\) as before. In the ordered identity use the test
\[
 P(x,u,y,v)(u+v)(u+y)(v+x)U(x)V(y)S(u,v),
 \qquad S\in\mathcal P_{h,k+1}.
\]
The four degree bounds are respectively
\[
 N-2,\quad 2h+2,\quad N-2,\quad 2k+3,
\]
all at most \(N-2\). Missing edges are killed in either orientation. Independent old edges give zero, loops give zero, and the three displayed linear factors eliminate all shared-endpoint cases except \(x=y\). The root products then force \(x=y=t_j\).

The remaining identity is (1) on the \(N-1\) labels other than \(t_j\): the factors \(u+t_j,v+t_j\) change \(\alpha_p\) into the correct reduced-list weight \((t_p+t_j)\alpha_p\). The detector degrees on that list are \(k+1,h\). Since \(h\in\{k,k+1\}\), the polynomial \(P(t_j,u,t_j,v)\) is in \(\mathcal P_{k+1,h}\), and we tested against the entire opposite rectangle. It follows that \(P(t_j,u,t_j,v)=0\) identically.

There are at least \(N-4\) intact vertices, more than the diagonal degree \(h+k=N-5\). Thus \(x+y\) divides \(P\). By the two endpoint symmetries, the product
\[
 (x+y)(x+v)(u+y)(u+v)
\]
divides \(P\). Dividing by this product preserves both symmetries and the missing-edge specializations, and preserves vanishing on \(T\), where all four labels are distinct. The quotient contradicts the minimal degree choice. This proves injectivity.

Equation (6) now gives the claimed value as a lower bound. In the excluded case \(K_6-F\) with \(d=2\), the claimed value is \(1\): the graph contains \(K_{3,3}\), by placing one missing pair on each side and one remaining vertex on each side. Hence its independent odd crossing number is at least \(1\). ([arxiv.org](https://arxiv.org/html/2611.21516v1))

Finally, the matching ordinary upper bounds are attained by the drawings in Felsner, *Antipodal Pairs and Crossing Numbers*, §6.2 for even orders and Proposition 18 for odd orders. Only the **constructions**, not the conjectured optimality of those drawings, are needed here. This finishes the proof. ([drops.dagstuhl.de](https://drops.dagstuhl.de/storage/00lipics/lipics-vol396-gd2026/LIPIcs.GD.2026.22/LIPIcs.GD.2026.22.pdf))

**Limitation.** The number two enters the proof at a specific step: after two deletions there are still more intact stars than the degree of the diagonal polynomial. Three disjoint deletions need not leave enough. More fundamentally, independent odd crossings cannot certify the ordinary crossing number for every graph: examples with \(\operatorname{iocr}<\operatorname{cr}\) are known. The partial theorem therefore does not imply either answer to the general pair-crossing question. ([jgaa.info](https://jgaa.info/index.php/jgaa/article/view/paper266))