```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The universal conjecture remains open, but a prescribed even edge set whose deletion leaves at most four components is a member of a 5-cycle double cover exactly when its contraction admits a nowhere-zero 4-flow, and four is sharp.",
  "would_publish": true,
  "caveats": "Sharpness concerns prescribing one member, not the unrestricted conjecture. I do not prove that every bridgeless graph has a prescribed member satisfying the criterion.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Sang-il Oum, A proof of the cycle double cover conjecture by OpenAI: An exposition, arXiv:2607.16356v3",
    "Radek Hušek and Robert Šámal, Exponentially Many Circuit Double Covers, arXiv:2607.24724",
    "Nikolay Ulyanov, Graph Puzzles III.2-preview: Strong five-cycle double covers, DOI:10.5281/zenodo.23189149",
    "Huaibin Zhou and Xiumei Wang, Covering Bridgeless Claw-Free Cubic Graphs with Perfect Matchings, arXiv:2610.01137v2",
    "Jan Goedgebeur, Jorik Jooken, Edita Máčajová, Davide Mattiolo, Giuseppe Mazzuoccolo and Nikolay Ulyanov, Disproving the Petersen Coloring Conjecture: Theoretical Analysis and an Infinite Family of Counterexamples, arXiv:2608.10028v4",
    "Felipe Santibáñez-Leal, Exact Invariants of Five Counterexamples to the Petersen Coloring Conjecture: Covers, Flows, Defect Two and Unbounded Abnormal Edges, DOI:10.5281/zenodo.24239715",
    "Arthur Hoffmann-Ostenhof, Cun-Quan Zhang and Zhang Zhang, Cycle double covers and non-separating cycles, DOI:10.1016/j.ejc.2019.06.006"
  ],
  "new_relative_to": "Hoffmann-Ostenhof–Zhang–Zhang, Theorem 3.1, proves sufficiency when the complement of the prescribed even set is connected. Ulyanov proves it for a single prescribed circuit in a cubic graph. The result below allows both sides to be disconnected: up to four complement components, or arbitrarily many under a cactus incidence condition."
}
```

## Phase 1 — Status as of November 30, 2026

**I found advances, but no proof or disproof of the universal \((5,2)\) conjecture.** The best universal bound I found is still eight. One correction to the supplied review matters for attempts to improve it: the July construction uses **all eight elements** of \(\mathbb F_2^3\) as possible cover labels, not seven nonzero labels and a padding slot. Oum states the eight-member result as Theorem 18 and the five-member problem as Conjecture 20. I also checked the OpenAI manuscript and searched the `openai/math` manuscript index and release history for a subsequent improvement. ([arxiv.org](https://arxiv.org/pdf/2607.16356))

Three findings bear directly on the attack:

- **Prescribing a member.** Ulyanov’s October 6 working paper proves that, for a circuit \(C\) of a connected cubic graph, \(C\) is itself a member of a 5-cycle double cover if and only if \(G/C\) admits a nowhere-zero \(\mathbb F_2^2\)-flow. This goes beyond the earlier dominating-circuit attempt. Hušek and Šámal, §3.4, Theorem 3.16, had also given a component-parity test for a *fixed* three-bit flow. The argument below uses component parity but changes the flow to satisfy the test. ([zenodo.org](https://zenodo.org/records/23189149))
- **The matching formulation.** Zhou and Wang, October 9 revision, Theorems 1.5–1.6, record that the conjecture is equivalent to covering every bridgeless claw-free cubic graph by four perfect matchings. They prove that four cover at least \(299/315\) of the edges, not that they cover all edges. ([arxiv.org](https://arxiv.org/abs/2610.01137v2))
- **The Petersen-coloring counterexamples are not counterexamples here.** Goedgebeur et al., §5.5, checked 5-cycle double covers on the five examples of orders \(52,52,68,112,112\). Santibáñez-Leal’s November 15 version reports explicit cover witnesses for all five. ([arxiv.org](https://arxiv.org/html/2608.10028))

## Phase 2 — A sharp four-component extension theorem

Write \(F\subseteq E(G)\) for a binary cycle, possibly disconnected. Write \(G/F\) for the graph obtained by contracting each edge-containing component of \(F\) to a vertex, deleting the edges of \(F\), and retaining all other edges, including resulting loops. A *5-CDC with member \(F\)* means that one of the five entries is **exactly** \(F\).

**Theorem.** Let \(G\) be a finite connected bridgeless graph and \(H=(V(G),E(G)\setminus F)\). If \(H\) has at most four components, then
\[
 F\text{ is a member of a 5-CDC of }G
 \quad\Longleftrightarrow\quad
 G/F\text{ admits a nowhere-zero }\mathbb F_2^2\text{-flow}.
 \tag{1}
\]
The bound four cannot be replaced by five.

There is also a version without a numerical bound. Form the **simple bipartite incidence graph** \(B\) between the components of \(H\) and the edge-containing components of \(F\), joining two components if they share a vertex of \(G\). Then (1) holds if **no edge of \(B\) belongs to two distinct simple cycles**.

The connected-\(H\) case of sufficiency is Theorem 3.1 of Hoffmann-Ostenhof, Zhang and Zhang. The new point is to handle parity obstructions in different components of \(H\) simultaneously. In particular, neither \(F\) nor \(H\) needs to be connected. ([math.wvu.edu](https://www.math.wvu.edu/~cqzhang/Publication-files/my-paper/EJC-2019-Hoffmann-CDC.pdf))

### 1. What must be balanced

Use the additive group \(A=\mathbb F_4\), which is \(\mathbb F_2^2\). For necessity, label the four members other than \(F\) by the four elements of \(A\). On each edge sum the labels of those members containing it. This gives a flow because each member is even. Outside \(F\) the sum is of two distinct labels, hence is nonzero. Contracting \(F\) gives the required flow.

For sufficiency, start with a nowhere-zero flow on \(G/F\). We will construct a flow \(g\) on \(G\), nonzero outside \(F\), whose zero set \(Z\subseteq F\) satisfies
\[
 b_i:=\sum_{v\in V(K_i)}\deg_Z(v)=0\pmod 2
 \qquad\text{for every component }K_i\text{ of }H.
 \tag{2}
\]

Here is why that suffices. In each \(K_i\), pair the odd-degree vertices of \(Z\) and take the symmetric difference of paths joining the pairs. The resulting \(J\subseteq E(H)\) has the same odd-degree vertices as \(Z\). Thus \(Y=J\cup Z\) and \(L=F\mathbin{\triangle}Y\) are even. Let \(D_1,D_2,D_3\) be the supports obtained by applying the three nonzero binary linear functionals on \(A\) to \(g\). They cover every edge outside \(Z\) twice and every edge of \(Z\) zero times. Now take
\[
 F,\qquad Y,\qquad L\triangle D_1,\qquad L\triangle D_2,\qquad L\triangle D_3.
 \tag{3}
\]
An edge of \(Z=F\cap Y\) is covered by the first two members. An edge of \(L\) occurs once in the first two and once in the last three. Every other edge occurs twice in the last three. This proves the claim.

### 2. Translating a flow on each component of \(F\)

Let \(\mathcal D\) be the set of edge-containing components of \(F\). Choose an Euler tour and a starting position in each \(D\in\mathcal D\). At a vertex \(v\) of \(F\), sum the incident values of the given flow on the edges of \(H\), counting incidences. Assign that sum to one visit of the tour to \(v\), and assign zero to its other visits. Denote these increments by \(y_j\). On each tour they sum to zero by conservation at its contracted vertex.

Give successive tour edges values \(x_j\) by the rule
\[
 x_j=x_{j-1}+y_j.
\]
This extends the outside values to a flow on \(G\). Initially take the value before the first visit to be zero. We can later translate all edge values on tour \(D\) by any \(a_D\in A\).

Associate to \(K_i\) a row \(s_i\in A^{\mathcal D}\):
\[
 s_{iD}=\sum_{\substack{j\text{ on }D\\v_j\in K_i}} y_j .
\]
In particular, \(\sum_i s_i=0\). Put \(q(x)=\mathbf1_{x\ne0}\in\mathbb F_2\). Its polarization
\[
 [x,y]=q(x+y)+q(x)+q(y)
\]
is the nondegenerate alternating form on the binary plane \(A\): it is one precisely when \(x,y\) are linearly independent over \(\mathbb F_2\).

A visit contributes \(q(x_{j-1})+q(x_j)\) to \(b_i\), since among two incidences the parity of the number of zeros equals that of the number of nonzeros. Consequently translation changes \(b_i\) by
\[
 \sum_{D\in\mathcal D}[a_D,s_{iD}].
\]
It follows that translations can make every \(b_i\) zero **if and only if**
\[
 \sum_{i\in I}s_i=0\quad\Longrightarrow\quad \sum_{i\in I}b_i=0
 \qquad\text{for every subset }I.
 \tag{4}
\]
Indeed, (4) says exactly that the assignments \(s_i\mapsto b_i\) define a binary linear functional on the row span. Extend it to \(A^{\mathcal D}\) and use nondegeneracy to represent it by the \(a_D\).

### 3. Rescaling blocks of components

We need one more freedom besides translation. Partition the indices \(i\) into blocks \(P\) such that \(\sum_{i\in P}s_i=0\) for each block. Multiply all outside flow values in block \(P\) by a scalar \(t_P\in A^\times\). This preserves the flow on \(G/F\): conservation holds separately for each block at every contracted vertex. It replaces \(s_i\) by \(t_Ps_i\) for \(i\in P\).

**Balancing claim.** The scalars can be chosen to give \(\sum_{i\in P} b_i=0\) in every block, before the translations of Step 2.

For distinct blocks \(P,R\), define the binary bilinear form
\[
 \beta_{PR}(r,t)=
 \sum_{D\in\mathcal D}
 \ \sum_{\substack{h<j\text{ on }D\\v_h\text{ in block }R,\;v_j\text{ in block }P}}
       [r y_j,t y_h].
\]
Then \(\beta_{PR}(r,t)=\beta_{RP}(t,r)\): adding the two expressions pairs the total increments from \(P\) and \(R\) on each tour, and both totals vanish. With the initial tour values set to zero, expanding the contributions to (2) gives
\[
 \sum_{i\in P}b_i=\sum_{R\ne P}\beta_{PR}(t_P,t_R).
 \tag{5}
\]
To see the cancellation of the terms internal to \(P\), follow the partial sum of just the increments from \(P\) around one tour. The changes in \(q\) of that partial sum telescope to zero. Each earlier increment from a different block contributes exactly the displayed polar term.

Equation (5) is where Ulyanov’s bilinear balancing lemma applies. Here is a parity proof for completeness. Sum
\[
 \prod_P\left(1+\sum_{R\ne P}\beta_{PR}(t_P,t_R)\right)
 \quad\text{over }(t_P)_P\in(A^\times)^{\#\text{blocks}},
\]
in \(\mathbb F_2\). In an expanded term, draw \(P\to R\) for each selected factor \(\beta_{PR}\). A vertex of degree one makes the sum of that term zero, since the three nonzero elements of \(A\) sum to zero. Otherwise, since each selected vertex has just one outgoing arc, the nonisolated vertices must form disjoint directed cycles: the number of edges equals the number of tails, and all nonisolated degrees are at least two. A directed 2-cycle contributes \(\beta_{PR}^2=\beta_{PR}\) and again sums to zero. The remaining nonempty terms cancel in pairs by reversing the cycle containing the first nonisolated vertex, using transpose symmetry. Only the empty term remains, with sum one. Thus some scalar choice makes every right-hand side of (5) zero. ([raw.githubusercontent.com](https://raw.githubusercontent.com/gexahedron/graph-puzzles-lean/main/papers/strong-five-cdc/strong_five_cycle_double_covers.tex))

### 4. Why four components suffice

All row dependencies below are over \(\mathbb F_2\).

First suppose the nonzero rows form a *minimal* zero-sum family: they sum to zero, but no nonempty proper subfamily does. Put them in one block and put each zero row in its own block. After balancing, (4) holds: the only dependencies are generated by these blocks, and a common nonzero rescaling of the nonzero rows preserves their dependencies. If all rows vanish, use singleton blocks and the same argument.

If there are at most four rows, the only case left, up to order, is
\[
 s_1=s_2=u\ne0,\qquad s_3=s_4=v\ne0.
\]
Indeed, a proper zero-sum subfamily of nonzero rows and its complement each require at least two rows. Balance the two pairs as blocks. If the resulting pair values are distinct, they are binary linearly independent. The pair dependencies generate all dependencies, so (4) holds.

It remains to handle four rows with the **same** nonzero value \(w\). If their \(b_i\) are all equal, (4) already holds, since every dependency has even cardinality. Otherwise choose a pair \(P\) with unequal \(b_i\), and let \(R\) be the other pair. Keep \(R\) fixed and rescale \(P\) by \(r\). By (5), the new sum on \(P\) is the binary linear function \(\beta_{PR}(r,1)\). Its value at \(r=1\) is one. Its kernel therefore contains a nonzero \(r\ne1\). For that choice both pair sums vanish, while the pair values are now \(rw\) and \(w\), which are distinct. Again (4) holds.

Translations now give (2), and (3) is the desired cover. In particular this proof is constructive given the contraction flow: with at most four components one can simply test the at most \(3^4\) componentwise rescalings for conservation and condition (4).

### 5. The cactus incidence condition

Label each incidence edge \(K_iD\) of \(B\) by \(s_{iD}\). These labels form an \(A\)-flow on \(B\). Conservation at \(D\) was shown above; at \(K_i\) it follows by summing the outside-flow incidences throughout \(K_i\), so each edge of \(H\) is counted twice.

On a cactus, any such flow is constant on each simple cycle and zero off the cycles. Indeed, the support of each binary coordinate decomposes into simple cycles, and distinct simple cycles share no edges. Call a cycle *active* if its value is nonzero.

Now \(\sum_i\lambda_i s_i=0\), with \(\lambda_i\in\mathbb F_2\), exactly when the labels \(\lambda_i s_{iD}\) still form a flow: only conservation at the \(D\)-vertices needs testing. By the cactus property, this says exactly that \(\lambda_i\) is constant among the \(K_i\) on each active cycle. Take as blocks the equivalence classes generated by those equalities. The row dependencies are precisely the unions of blocks. Rescaling a whole block preserves the active cycles and hence preserves this description of the dependencies. Block balancing therefore gives (4), proving the second assertion.

### An unconditional case, and sharpness

**Two circuits and a forest.** Suppose a connected bridgeless cubic graph decomposes into two vertex-disjoint circuits \(F=C_1\cup C_2\) and a spanning forest with at most four components. Then it has a 5-CDC with **\(C_1\cup C_2\) as one member**. Indeed, in \(G/F\), deleting the two contracted vertices leaves a forest, and every other vertex has degree three. Proposition 3.3(2) and Lemma 2.5 of Hoffmann-Ostenhof–Zhang–Zhang give a nowhere-zero 4-flow on this bridgeless contraction. The four-component theorem applies. ([math.wvu.edu](https://www.math.wvu.edu/~cqzhang/Publication-files/my-paper/EJC-2019-Hoffmann-CDC.pdf))

**Why not five components?** In the Petersen graph take \(F\) to be the outer pentagon and inner pentagram. Its complement consists of five separate spokes, and \(G/F\) has two vertices joined by five edges. It admits a nowhere-zero flow: use three copies of one nonzero value and one copy of each of the others. Nevertheless \(F\) cannot be a member even of an unrestricted CDC, a known Petersen obstruction. To see it directly, after taking out the member \(F\), every remaining circuit must alternate between spokes and edges of \(F\): at each vertex the two remaining spoke occurrences must pair with the two different \(F\)-edges. Contract the spokes. The projected circuits are simple, since revisiting a contracted vertex would reuse its spoke. They would partition the edges of \(K_5\) into even simple circuits alternating between its two pentagons. Each would have length four, whereas \(4\nmid 10\). ([math.wvu.edu](https://www.math.wvu.edu/~cqzhang/Publication-files/my-paper/EJC-2019-Hoffmann-CDC.pdf))

Thus four is the exact universal threshold for this **prescribed-member criterion**. The Petersen graph itself has a 5-CDC; it is the prescription that fails. What is missing for the original problem is a way to choose a suitable \(F\) in every bridgeless graph, not a way to extend an arbitrary \(F\). ([arxiv.org](https://arxiv.org/pdf/1209.0096))