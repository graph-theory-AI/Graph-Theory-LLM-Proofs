```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I prove a sharp prescribed-member result: if deleting an even subgraph C leaves at most four components, then C is a member of a five-cycle double cover exactly when contracting C gives a graph with a nowhere-zero 4-flow.",
  "would_publish": true,
  "caveats": "The four-component bound is sharp for a prescribed C. The argument does not produce a suitable C in every bridgeless graph.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Sang-il Oum, A proof of the cycle double cover conjecture by OpenAI: An exposition, arXiv:2607.16356, Theorem 18 and Conjecture 20",
    "Radek Hušek and Robert Šámal, Exponentially Many Circuit Double Covers, arXiv:2607.24724, Theorem 3.16",
    "Arthur Hoffmann-Ostenhof, Cun-Quan Zhang and Zhang Zhang, Cycle double covers and non-separating cycles, DOI 10.1016/j.ejc.2019.06.006, Theorem 3.1",
    "Jean Paul Zerafa, A tris of perfect matchings in bridgeless claw-free cubic graphs, arXiv:2609.28118",
    "Huaibin Zhou and Xiumei Wang, Covering Bridgeless Claw-Free Cubic Graphs with Perfect Matchings, arXiv:2610.01137v2",
    "Nikolay Ulyanov, Graph Puzzles III.2-preview: Strong five-cycle double covers, DOI 10.5281/zenodo.23189149",
    "Felipe Santibáñez-Leal, Exact Invariants of Five Counterexamples to the Petersen Coloring Conjecture: Covers, Flows, Defect Two and Unbounded Abnormal Edges, DOI 10.5281/zenodo.24239715"
  ],
  "new_relative_to": "Hoffmann-Ostenhof–Zhang–Zhang require G−E(C) to be connected; Ulyanov allows a disconnected complement when C is a single circuit in a cubic graph. The result below allows both sides to be disconnected, with no bound on the number of circuits of C, and determines the sharp uniform bound on the number of components of G−E(C)."
}
```

## Phase 1 — Status as of November 30, 2026

**I found no proof or disproof of the five-cycle double cover conjecture.** The best universal bound I could verify is **eight**. The September review was already out of date about the ordinary cycle double cover conjecture: OpenAI’s July 2026 proof establishes it, and Oum’s exposition states the eight-member bound as Theorem 18 and the five-member problem separately as Conjecture 20. I checked the original proof, which credits GPT-5.6 Sol Ultra, as well as the `openai/math` preprint index. ([cdn.openai.com](https://cdn.openai.com/pdf/04d1d1e4-bc75-476a-97cf-49055cd98d31/cdc_proof.pdf))

The most relevant advance after September 10 is **Ulyanov’s prescribed-circuit theorem**, deposited October 6. For a circuit \(C\) in a connected cubic graph, \(C\) is itself a member of a five-cycle double cover if and only if \(G/C\) has a nowhere-zero \(\mathbb F_2^2\)-flow; equivalently, \(G-V(C)\) is 3-edge-colourable. The paper explicitly describes its AI-assisted proof development. For disconnected even subgraphs \(C\), the earlier theorem of Hoffmann-Ostenhof, Zhang and Zhang gives sufficiency when \(G-E(C)\) is connected. Hušek and Šámal’s Theorem 3.16 identifies the relevant obstruction for a fixed three-bit flow: a parity must vanish **separately in each component** of the edge-complement. ([zenodo.org](https://zenodo.org/records/23189149))

There are also advances in the equivalent formulation asking for four perfect matchings to cover every bridgeless claw-free cubic graph. Zerafa proved the existence of three perfect matchings with empty common intersection; Zhou and Wang proved that five cover all edges and four cover at least \(299/315\) of them. Neither proves that four cover all edges. In November, Santibáñez-Leal reported explicit five-cycle double covers for five counterexamples to the *Petersen coloring* conjecture, so those graphs are not counterexamples here. ([arxiv.org](https://arxiv.org/pdf/1807.08138))

I also searched under “\((5,2)\)-cycle cover,” “five even subgraphs,” and the names of the prescribed-cycle papers. One apparent general claim, Ishihara’s Theorem 102, refers to induction but gives no step lifting a cover while retaining five members; I do not count it as a resolution. ([jstage.jst.go.jp](https://www.jstage.jst.go.jp/article/jsaisigtwo/2025/AGI-031/2025_01/_article/-char/en))

## Phase 2 — A sharp four-component extension theorem

Write \(G/C\) for the graph obtained by contracting each edge-containing component of \(C\) to a vertex, deleting the edges of \(C\), and retaining all other edges, including resulting loops. A **five-cover** below means a double cover by at most five even subgraphs. Saying that \(C\) is a *member* means exactly \(C\), not a larger even subgraph containing it.

**Theorem.** Let \(G\) be a finite bridgeless graph, \(C\) an even subgraph, and \(H=(V(G),E(G)\setminus E(C))\). Suppose that either

1. \(C\) has at most one edge-containing component, or
2. \(H\) has at most four components.

Then \(G\) has a five-cover with \(C\) as a member **if and only if** \(G/C\) has a nowhere-zero \(\mathbb F_2^2\)-flow. In the second condition, four cannot be replaced by five, even for simple cubic graphs and even when \(C\) consists of just two circuits.

The new case is when both \(C\) and \(H\) are disconnected. The main point is that a *given* flow on \(G/C\) need not have the right component parities. We can repair them by rescaling the flow on groups of components of \(H\), then adding constants along Euler tours of \(C\).

### 1. The parity that suffices

Use the additive group \(A=\mathbb F_4\), identified with \(\mathbb F_2^2\). In characteristic two the flow equation just says that the incident values sum to zero, counting a loop twice.

Necessity holds without either component bound. Given a five-cover, label its four members other than \(C\) by the elements of \(A\), padding with empty members if necessary. On each edge take the sum of the labels of the members using it. This is a flow because each member is even. Every edge outside \(C\) has two distinct labels, hence nonzero sum. Contracting \(C\) gives the required nowhere-zero flow.

For sufficiency, suppose we can construct a flow \(f\) on \(G\), nonzero on \(H\), such that its zero set \(M\subseteq E(C)\) satisfies
\[
 p_j:=\#\{\text{ends of edges of }M\text{ in }K_j\}\pmod 2=0
 \qquad\text{for every component }K_j\text{ of }H. \tag{1}
\]
Here is the cover this gives. Write \(\partial M\) for the set of odd-degree vertices of \(M\). By (1), the vertices of \(\partial M\) can be paired inside the components of \(H\). The symmetric difference of paths joining the pairs gives \(P\subseteq E(H)\) with \(\partial P=\partial M\). Thus
\[
 Y=M\cup P,\qquad Z=C\mathbin{\triangle}Y
\]
are even, and \(C\cap Y=M\).

Let \(D_1,D_2,D_3\) be the supports obtained by applying the three nonzero binary linear functionals on \(A\) to \(f\). Each \(D_i\) is even. A nonzero edge of \(f\) belongs to exactly two of them, and a zero edge belongs to none. The five members are
\[
 \boxed{C,\quad Y,\quad Z\triangle D_1,\quad Z\triangle D_2,\quad Z\triangle D_3.} \tag{2}
\]
An edge of \(M\) occurs in \(C,Y\) only. An edge of \(Z\) occurs in one of \(C,Y\) and in one of the last three members. Every remaining edge occurs in two of the last three. This is the usual final conversion from a flow and a parity join; the issue is to achieve (1). ([math.wvu.edu](https://www.math.wvu.edu/~cqzhang/Publication-files/my-paper/EJC-2019-Hoffmann-CDC.pdf))

### 2. Lifting a contraction flow

Fix a nowhere-zero flow \(g\) on \(G/C\), regarding its values as assigned to \(E(H)\). Let \(C_1,\ldots,C_r\) be the edge-containing components of \(C\), and \(K_1,\ldots,K_k\) the components of \(H\). Put
\[
 d(v)=\sum_{\text{\(H\)-edge ends at }v}g(e),\qquad
 s_{ij}=\sum_{v\in V(C_i)\cap V(K_j)}d(v),\qquad
 s_j=(s_{1j},\ldots,s_{rj})\in A^r.
\]
The flow equation on the contracted vertex \(C_i\) says that \(\sum_j s_{ij}=0\). In particular,
\[
 \sum_{j=1}^k s_j=0. \tag{3}
\]
Also \(d(v)=0\) outside the support of \(C\).

Fix an Euler tour in each \(C_i\). At one visit to each vertex \(v\) of that tour prescribe the increment \(d(v)\); at its other visits prescribe increment zero. Starting with value zero on the edge immediately before the first visit, assign successive edge values by adding the prescribed increment at each visit. The tour closes consistently by (3). At \(v\), the sum of the incident tour-edge values is \(d(v)\), so together with \(g\) these values give a flow on \(G\).

We will use two ways of changing this lift. Keep the tours, starting positions, and designated visits fixed throughout.

**Rescaling groups of components.** Suppose \(\mathcal B\) is a partition of \(\{1,\ldots,k\}\) such that
\[
 \sum_{j\in B}s_j=0\quad\text{for each }B\in\mathcal B. \tag{4}
\]
Then there are scalars \(t_B\in A^\times\) such that, after multiplying \(g\) on each \(K_j\), \(j\in B\), by \(t_B\) and lifting as above,
\[
 \sum_{j\in B}p_j=0\quad\text{for every }B\in\mathcal B. \tag{5}
\]

Here is a parity-counting proof of this rescaling assertion. Temporarily allow \(t_B=0\), and count only zero-edge ends **on the tours** when computing \(p_j\). Condition (4) ensures that every tour still closes, for every choice of scalars. Each tour-edge value is binary-linear in the two coordinates of the scalars. Since
\[
 {\bf1}_{x=0}=(1+x_1)(1+x_2),
\]
each block parity \(q_B=\sum_{j\in B}p_j\) is a binary polynomial of degree at most two. Two identities matter:

- \(\sum_B q_B=0\), since each zero tour edge has two ends.
- If \(t_B=0\), then \(q_B=0\): at every visit in that block the increment is zero, so the incoming and outgoing zero indicators cancel.

Allow only the scalars in a nonempty subset of \(m\) blocks to vary and fix the others to zero. One of the \(m\) parity equations is redundant. The indicator that the other \(m-1\) equations hold is the product of their \(1+q_B\), a polynomial of degree at most \(2m-2\) in \(2m\) bits. Its sum over the binary cube is zero modulo two: every monomial misses a variable. Thus the number of solutions on each such coordinate subspace is even. On the subspace with no free blocks it is one. Summing these counts modulo two over all subsets counts each solution of proper support an even number of times and each full-support solution once. Hence there is a full-support solution. This proves (5).

**Translating the tours.** For the current contraction flow, add a constant \(y_i\in A\) to every edge value on tour \(C_i\). This preserves the flow equation. Write \([x,y]=x_1y_2+x_2y_1\). At a visit with incoming value \(x\) and increment \(d\), the change in the parity of zero ends is
\[
 {\bf1}_{x=0}+{\bf1}_{x+d=0}
 +{\bf1}_{x+y_i=0}+{\bf1}_{x+d+y_i=0}=[y_i,d].
\]
Consequently the change in \(p_j\) is \(\sum_i[y_i,s_{ij}]\), using the **current**, rescaled columns \(s_j\). By nondegeneracy of the pairing, the translations can kill \(p\) exactly when
\[
 \sum_j\lambda_jp_j=0
 \quad\text{for every }\lambda\in\mathbb F_2^k
 \text{ with }\sum_j\lambda_js_j=0. \tag{6}
\]
Indeed, the displayed dependencies are precisely the annihilator of the image of the translation map.

### 3. Why four components suffice

If all \(s_j=0\), rescale using singleton blocks. Equation (5) is then (1). This already proves the case \(r\le1\): when \(r=1\), \(s_{1j}=\sum_{v\in V(K_j)}d(v)=0\), since each edge of \(K_j\) contributes twice.

Now suppose \(k\le4\), and let \(T=\{j:s_j\ne0\}\). If \(T\ne\varnothing\) has no proper nonempty zero-sum subset, use \(T\) as one block and each zero column as a singleton. After rescaling, the only nontrivial binary dependency on the nonzero columns is still the sum over \(T\). Equation (5) therefore gives every condition in (6), and translations finish.

There is just one remaining case. By (3), a proper nonempty zero-sum subset of \(T\) and its complement each contain at least two indices. Thus \(k=4\), and the columns form **two equal pairs**. Rescale using those pairs as blocks. The parities now sum to zero on each pair. If the two resulting column values are distinct, they are binary-linearly independent, so the pair sums are all the conditions in (6).

Suppose instead that all four columns now have the same value \(a\ne0\). If \(p\) is constant, translations kill it: their image is precisely \(\{0000,1111\}\). Otherwise take a pair \(B\) whose two parities differ. Both \(B\) and its complement have column sum zero, so rescale again, this time on \(B\) and \(B^c\). **The two new scalars must differ.** Equal scalars would scale every tour-edge value uniformly, leaving the odd parity on \(B\) unchanged, contrary to (5). The new column values on the two pairs are therefore distinct nonzero multiples of \(a\). As before, the pair sums are now the only dependencies, and translations kill all four parities.

This gives (1) in every stated case, and (2) proves the theorem. Given the contraction flow and \(k\le4\), the proof is constructive: each rescaling can be found by at most \(3^4\) trials, followed by binary linear algebra.

### A graph class, sharpness, and the remaining gap

**A case with no flow hypothesis to check.** Suppose a bridgeless cubic graph is the edge-disjoint union of two vertex-disjoint circuits \(C_1,C_2\) and a spanning forest with at most four components. Then it has a five-cover with \(C_1\cup C_2\) as **one member**. Indeed, in \(G/(C_1\cup C_2)\), deleting the two contracted vertices leaves a forest, every other vertex has degree three, and contraction preserves bridgelessness. Proposition 3.3(2) and Lemma 2.5 of Hoffmann-Ostenhof–Zhang–Zhang give a nowhere-zero 4-flow on this quotient. The theorem applies. ([math.wvu.edu](https://www.math.wvu.edu/~cqzhang/Publication-files/my-paper/EJC-2019-Hoffmann-CDC.pdf))

**Sharpness.** In the Petersen graph take \(C\) to be the union of the outer and inner pentagons. Its complement consists of five independent spokes, and its contraction is two vertices joined by five parallel edges. These admit the nowhere-zero values \(a,a,a,b,a+b\), for independent \(a,b\in A\). But the two pentagons cannot both be prescribed even in an unrestricted circuit double cover. At a cubic vertex each of the three pairs of incident edges must be used exactly once. After the pentagons are used, every remaining circuit must therefore alternate spokes and pentagon edges, crossing between the pentagons an even number of times. Its length is divisible by four, hence is eight by the girth and order of the Petersen graph. The remaining edge occurrences total \(2\cdot15-10=20\), not divisible by eight. This is the classical Petersen obstruction, here showing sharpness at exactly five complement components. ([arxiv.org](https://arxiv.org/pdf/2511.07285))

For the original conjecture, the result imposes a restriction on **every** nowhere-zero \(\mathbb F_2^3\)-flow of a hypothetical counterexample. In any choice of coordinates, let \(C\) be the support of its first coordinate. The other two coordinates induce a nowhere-zero flow on \(G/C\): off \(C\), their pair cannot vanish. Thus \(C\) must have at least two edge-containing components **and** \(G-E(C)\) must have at least five components. Three-bit flows always exist in the bridgeless setting; what I cannot show is that one can choose a flow and a coordinate escaping these two restrictions. The sharpness example obstructs prescribing a particular \(C\), not the five-cover conjecture itself. ([arxiv.org](https://arxiv.org/pdf/2607.16356))