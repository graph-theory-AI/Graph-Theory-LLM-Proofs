```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For a prescribed union F of circuits, I prove that a nowhere-zero 4-flow on G/F suffices to put F itself in a five-cycle double cover whenever G−E(F) has at most four components, and four is sharp.",
  "would_publish": true,
  "caveats": "The sharp bound concerns a fixed union F, not a single prescribed circuit C that is allowed to lie in a larger member. The general conjecture remains open.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Nikolay Ulyanov, Graph Puzzles III.2-preview: Strong five-cycle double covers, DOI 10.5281/zenodo.23189149",
    "Arthur Hoffmann-Ostenhof, A note on 5-cycle double covers, arXiv:1209.0096",
    "Arthur Hoffmann-Ostenhof, Cun-Quan Zhang and Zhang Zhang, Cycle double covers and non-separating cycles, arXiv:1711.10614",
    "Radek Hušek and Robert Šámal, Exponentially Many Circuit Double Covers, arXiv:2607.24724",
    "Sang-il Oum, A proof of the cycle double cover conjecture by OpenAI: An exposition, arXiv:2607.16356",
    "Huaibin Zhou and Xiumei Wang, Covering Bridgeless Claw-Free Cubic Graphs with Perfect Matchings, arXiv:2610.01137"
  ],
  "new_relative_to": "In cubic graphs, Hoffmann-Ostenhof–Zhang–Zhang's Theorem 3.1 gives the contraction implication when the edge complement of F is connected; Ulyanov gives it for a single circuit F with arbitrary complement. I allow multiple circuits and up to four complementary components, or arbitrarily many under a cactus incidence condition."
}
```

## Phase 1 — Status as of November 30, 2026

**I found a post-review advance, but no proof or disproof of the full conjecture.** On October 6, 2026, Nikolay Ulyanov posted an AI-assisted working paper with the following exact-member criterion: a circuit \(C\) of a connected cubic graph \(G\) is **itself** a member of a 5-CDC if and only if \(G-V(C)\) is properly 3-edge-colourable, equivalently if \(G/C\) has a nowhere-zero 4-flow. The paper obtains the strong 5-CDC property for critical snarks, permutation snarks, and snarks of colouring defect three. In the last class, the member may be larger than \(C\). Thus the single-circuit deletion criterion in the earlier-attempt summary is not the new result claimed here. ([zenodo.org](https://zenodo.org/records/23189149))

I searched for “strong 5-cycle double cover,” “strong five-cycle double covers,” and “prescribed circuit” with 5-CDC and 4-flow terminology, including October–November arXiv results, papers citing the two references in the review, and the `openai/math` preprint list. OpenAI's July theorem is about the ordinary CDC. Zhou and Wang's October 9 revision explicitly distinguishes its eight-member bound from the still-open five-member bound, even **without** a prescribed circuit. ([github.com](https://github.com/openai/math/blob/main/overview.tex))

## Phase 2 — A sharp contraction theorem for an enlarged member

The distinction between *member* and *component of a member* suggests prescribing \(F=C\cup D\), where \(D\) can help when \(G-V(C)\) is not 3-edge-colourable. The difficulty is that even a nowhere-zero 4-flow on \(G/F\) does not, in general, put \(F\) in a 5-CDC. Hoffmann-Ostenhof, Zhang and Zhang proved sufficiency when \(G-E(F)\) is connected. The following extends their result in the cubic setting. As usual, the five cover colours are indexed, and unused colours are allowed. ([par.nsf.gov](https://par.nsf.gov/servlets/purl/10144215))

**Theorem.** Let \(G\) be a connected bridgeless cubic graph, let \(F\) be a nonempty union of vertex-disjoint circuits, and put \(R=G-E(F)\), retaining all vertices. Contract each circuit of \(F\) to a separate vertex to form \(G/F\), retaining loops created from edges outside \(F\). Suppose either:

1. \(R\) has at most four components; or
2. the **simple bipartite incidence graph** between the circuits of \(F\) and the components of \(R\), with adjacency meaning that they share a vertex, is a cactus: each edge belongs to at most one circuit.

Then
\[
 F\text{ is a member of a 5-CDC of }G
 \quad\Longleftrightarrow\quad
 G/F\text{ has a nowhere-zero }\mathbb F_2^2\text{-flow}.
\]
The bound four in condition 1 cannot be increased to five.

In particular, **if the prescribed circuit \(C\) has a vertex-disjoint companion circuit \(D\) such that \(G-E(C\cup D)\) is a forest of at most four trees, then \(C\cup D\) is a member of a 5-CDC.** This conclusion does not require \(G-V(C)\) to be 3-edge-colourable.

### 1. The parity that must be corrected

Write \(K=\mathbb F_4\), using its additive group as \(\mathbb F_2^2\). Necessity holds without either structural hypothesis. Given a cover \(F,A_1,A_2,A_3,A_4\), assign the four distinct elements of \(K\) to the four \(A_i\). On each edge outside \(F\), add the labels of the two members containing it. The result is nonzero, and it is a flow on \(G/F\) because each \(A_i\) projects to an even edge set there.

For sufficiency, start with a nowhere-zero flow \(f\) on \(G/F\). Write \(D_1,\ldots,D_m\) for the circuits of \(F\) and \(R_1,\ldots,R_k\) for the components of \(R\). At \(v\in V(F)\), let \(y_v\) be the value on the unique incident edge outside \(F\). Define
\[
 h_{ai}=\sum_{v\in V(D_a)\cap V(R_i)}y_v,\qquad
 H_i=(h_{1i},\ldots,h_{mi})\in K^m.
\]
Conservation at each contracted vertex gives \(\sum_i h_{ai}=0\). Also \(\sum_a h_{ai}=0\) for each \(i\), by summing over \(R_i\): vertices outside \(F\) satisfy conservation, and each edge has two ends.

Choose a direction on each \(D_a\). Extend \(f\) over \(D_a\) by assigning its edges values \(x_e\) satisfying
\[
 x_{e_v^-}+x_{e_v^+}=y_v,
\]
where \(e_v^-,e_v^+\) are the preceding and following edges. The zero total of the increments around \(D_a\) makes this possible; the freedom is to translate every label on \(D_a\) by the same \(s_a\in K\).

Let \(p_i\in\mathbb F_2\) be the parity of the number of ends of zero-labelled \(F\)-edges in \(R_i\). **It suffices to make all \(p_i=0\).** This is the component-parity condition underlying the construction of Hušek and Šámal, Theorem 3.16. Here is the cover construction explicitly. ([arxiv.org](https://arxiv.org/pdf/2607.24724))

Let \(Z\) be the zero-edge set. Since \(y_v\ne0\), \(Z\) is a matching. When all \(p_i=0\), pair the ends of \(Z\) within their respective \(R_i\), and take the symmetric difference of paths joining the pairs. This gives \(J\subseteq E(R)\) with the same odd-degree vertices as \(Z\). Thus \(Y=Z\cup J\) is even and \(F\cap Y=Z\). For each of the three nonzero binary linear functionals \(\ell\) on \(K\), take the edges on which \(\ell\) of the extended flow is one. These three even sets cover every nonzero edge twice and every zero edge zero times. Toggle \(F\triangle Y\) in all three sets, then adjoin \(F\) and \(Y\). Edges of \(Z\) now occur in both \(F,Y\); edges of \(F\triangle Y\) occur once there and once in a toggled set; all other edges still occur twice.

To see what translations can correct, put
\[
 [u,v]=u_1v_2+u_2v_1,\qquad \delta(x)=\mathbf1_{\{x=0\}}
\]
in binary coordinates. Since \(\delta(x)=(1+x_1)(1+x_2)\),
\[
 \delta(x+s)+\delta(x'+s)
 =\delta(x)+\delta(x')+[s,x+x'].
\]
Translating the circuits by \(s_1,\ldots,s_m\) therefore changes \(p_i\) by
\[
 \sum_a[s_a,h_{ai}].
\]
The pairing on \(K^m\) in this expression is nondegenerate over \(\mathbb F_2\). Consequently translations can kill \(p\) **if and only if**
\[
 \sum_i c_i p_i=0
 \quad\text{whenever}\quad
 c_i\in\mathbb F_2,\qquad \sum_i c_iH_i=0. \tag{1}
\]
Indeed, this is precisely the condition that \(H_i\mapsto p_i\) extend to a binary linear functional on \(K^m\).

### 2. Balancing groups of complementary components

We also have the freedom to rescale the original flow. Partition \(\{1,\ldots,k\}\) into blocks \(B\) such that
\[
 \sum_{i\in B}H_i=0\quad\text{for every }B. \tag{2}
\]
Multiplying the flow on all \(R_i\) in block \(B\) by a common \(t_B\in K^\times\) preserves conservation on \(G/F\). The useful fact is that the scalars can be chosen so that
\[
 P_B:=\sum_{i\in B}p_i=0\quad\text{for every }B. \tag{3}
\]

Here are the details, including a property needed for the four-component case. Fix one base edge on each circuit. Let \(z^B_e\) be the circuit labels obtained by starting at zero on the base edge and using only increments from block \(B\), treating all other increments as zero. These labels close up separately on **each** circuit by (2). After rescaling, take \(x_e=\sum_B t_Bz^B_e\).

For \(B\ne L\), define the binary bilinear form
\[
 \beta_{BL}(r,s)=
 \sum_{\substack{v\in V(F)\\v\text{ belongs to block }B}}
       [r y_v,s z^L_{e_v^-}].
\]
At a vertex of block \(B\), all \(z^L\) for \(L\ne B\) are unchanged across the vertex. The identity for \(\delta\) therefore gives
\[
 P_B(t)=\sum_{L\ne B}\beta_{BL}(t_B,t_L). \tag{4}
\]
The terms involving only \(\delta(t_Bz^B)\) cancel around each circuit, since \(z^B\) changes only at vertices of block \(B\). Moreover,
\(\beta_{BL}(r,s)=\beta_{LB}(s,r)\): sum the changes of
\([r z^B_e,s z^L_e]\) around each circuit.

Equation (3) now follows from Ulyanov's bilinear balancing lemma. Its parity proof is short: temporarily allow zero scalars. If some scalars are fixed to zero and \(d>0\) remain free, the remaining \(d\) equations (4) sum identically to zero. The indicator of their common zero set is thus a product of only \(d-1\) factors \(1+P_B\), of total degree at most \(2d-2\) in \(2d\) binary variables. Its sum over all assignments is even, since each monomial misses a variable. If no scalar remains free, the number of solutions is one. Inclusion–exclusion modulo two now shows that the number of solutions with **every** scalar nonzero is odd. ([arxiv.org](https://arxiv.org/pdf/2607.13225))

### 3. Why four components suffice

Let \(A=\{i:H_i\ne0\}\). First suppose the nonzero columns have no binary dependence other than their total sum, or that \(A\) is empty. Make each zero column a singleton block and put all of \(A\), if nonempty, in one block. Balancing gives \(p_i=0\) at the zero columns and \(\sum_{i\in A}p_i=0\). Since all columns in \(A\) were rescaled together, their dependence space has not changed. Thus (1) finishes the construction.

This handles every case with \(|A|\le3\): the nonzero columns sum to zero, and a proper nonempty dependence among at most three would leave a single zero column on one side of the relation. It also handles four nonzero columns of binary rank three.

The only case left when \(k\le4\) is four nonzero columns with a proper dependence. That dependence and its complement must each have size two. Relabel so that
\[
 H_1=H_2=u,\qquad H_3=H_4=v.
\]
If \(v\notin K^\times u\), balance the two pairs as blocks. The two resulting column values remain distinct and nonzero, hence binary independent. The only required relations in (1) are the two pair relations, both satisfied by (3).

Suppose instead \(v\in K^\times u\). Rescale the last pair to make **all four columns equal to \(u\)**. Compute the parities with zero base labels. If the four parities are equal, (1) already holds. Otherwise form a pair \(I\) from two indices of different parities and let \(L\) be the complementary pair. Both pairs have column sum zero. Keep the scalar on \(I\) equal to one and vary the scalar \(s\) on \(L\). By (4),
\[
 P_I(1,s)=\beta_{IL}(1,s).
\]
This is a binary linear functional of \(s\in K\), and its value at \(1\) is one by the choice of \(I\). Its kernel therefore contains a nonzero \(s\ne1\). For this choice \(P_I=0\), and \(P_L=0\) as well, since the total number of ends of zero edges is even. The two pairs now have column values \(u\) and \(su\), which are binary independent. Once again (1) finishes the proof.

### 4. The cactus case

On the bipartite incidence graph, regard \(h_{ai}\) as the value on edge \(ai\). The two conservation identities above say that \(h\) is a \(K\)-flow. Discard its zero edges. On the remaining cactus, every \(K\)-flow is constant along each circuit: in either binary coordinate its support is an even subgraph, hence a union of circuits, and the circuits of a cactus are edge-disjoint.

A binary vector \(c\) is a relation among the \(H_i\) precisely when the edge values \(c_i h_{ai}\) are again a flow. Conservation on the \(R_i\) side is automatic; conservation on the \(D_a\) side is exactly the relation. Since \(h\) is nonzero on the retained edges, this means that \(c_i\) must be constant on the \(R_i\)-vertices of each retained circuit.

Partition the indices by the equivalence relation generated by lying on a common retained circuit. The binary relations among the columns are exactly the unions of these blocks. In particular, (2) holds. Balance the blocks. The rescaling preserves the support and is constant on each retained circuit, so the description of the relation space is unchanged. Equation (3) now gives every relation required by (1). This proves the theorem. \(\square\)

### Application, sharpness, and the remaining gap

For the **two-circuit forest corollary**, contract \(C,D\) to vertices \(u,v\). The quotient is bridgeless, deleting \(u,v\) leaves a forest, and all other vertices have degree three. Proposition 3.3(2) and Lemma 2.5 of Hoffmann-Ostenhof–Zhang–Zhang give a nowhere-zero 4-flow on this quotient. The four-component theorem applies. ([math.wvu.edu](https://www.math.wvu.edu/~cqzhang/Publication-files/my-paper/EJC-2019-Hoffmann-CDC.pdf))

This can genuinely require the extra circuit \(D\). For example, take a Hamilton circuit \(C\) in \(K_{3,3}\), and in the Petersen graph \(P\) take the hexagon \(D\) induced by the vertices at distance two from a fixed vertex. Delete one edge outside the chosen circuit in each graph and join the exposed ends across the two graphs in pairs. Before this operation the edge complements were three independent edges and a tree; afterwards the complement of \(C\cup D\) is a forest of four trees. Yet deleting \(V(C)\) leaves \(P-e\), which is not 3-edge-colourable: by parity the two degree-two vertices would be missing the same colour, extending any such colouring to \(P\). Thus \(C\) cannot itself be a member, although \(C\cup D\) can. ([arxiv.org](https://arxiv.org/pdf/1206.6690))

Finally, take \(F\) to be the two pentagons of the Petersen graph. Now \(R\) has **five** components, the five spokes. The quotient has two vertices joined by five parallel edges and admits a nowhere-zero \(K\)-flow: use values \(a,a,a,b,a+b\) for distinct nonzero \(a,b\). But \(F\) is not a member of any CDC. Indeed, after removing \(F\) from such a cover, every remaining circuit would alternate pentagon edges and spokes. Contracting the spokes would therefore partition the ten edges of \(K_5\) into simple circuits alternating between its two complementary pentagons. Each such circuit has length four, which cannot partition ten edges. This is the known Petersen obstruction, and it makes the four-component bound sharp. ([par.nsf.gov](https://par.nsf.gov/servlets/purl/10144215))

It does **not** obstruct either pentagon individually. What remains open is how, for an arbitrary prescribed \(C\) that cannot itself be a member, to choose additional disjoint circuits so that their union with \(C\) can be a member. The theorem settles that lifting step under its two hypotheses; it does not guarantee such a choice in every graph.